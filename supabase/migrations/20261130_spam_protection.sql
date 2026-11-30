-- Spam protection for the Veltrix waitlist.
--
-- Bots usually call the RPC directly instead of using the website, so the real limits live here:
-- * Network rate limits: each caller's IP is reduced to a salted SHA-256 hash (the IP itself is never stored).
--   Max 20 join calls/hour and 5 new signups/hour, 15/day per network; 300 new signups/hour site-wide.
-- * Email checks: stricter format + a blocklist of disposable / example domains.
-- * Bot signals from the form: a hidden honeypot field (p_hp) and time-on-form (p_t, ms).
-- * Referral abuse: no credit when the new signup comes from the referrer's own network, max 25 credits/day.
-- * Segment changes now need the private edit token, not the public invite code.
-- Errors are returned as {"error": "..."} (not raised) so attempt counters are kept even when a call is refused.

create table if not exists public.app_secrets (
  name  text primary key,
  value text not null
);
alter table public.app_secrets enable row level security;
revoke all on table public.app_secrets from anon, authenticated;
insert into public.app_secrets (name, value)
values ('ip_salt', encode(extensions.gen_random_bytes(24), 'hex'))
on conflict (name) do nothing;

alter table public.waitlist add column if not exists ip_hash text;
create index if not exists waitlist_ip_hash_idx on public.waitlist (ip_hash, created_at);
create index if not exists waitlist_created_at_idx on public.waitlist (created_at);

create table if not exists public.waitlist_attempts (
  id         bigint generated always as identity primary key,
  ip_hash    text not null,
  kind       text not null,
  created_at timestamptz not null default now()
);
create index if not exists waitlist_attempts_ip_idx on public.waitlist_attempts (ip_hash, kind, created_at);
create index if not exists waitlist_attempts_time_idx on public.waitlist_attempts (created_at);
alter table public.waitlist_attempts enable row level security;
revoke all on table public.waitlist_attempts from anon, authenticated;

create table if not exists public.blocked_email_domains (domain text primary key);
alter table public.blocked_email_domains enable row level security;
revoke all on table public.blocked_email_domains from anon, authenticated;
insert into public.blocked_email_domains (domain) values
  ('mailinator.com'), ('guerrillamail.com'), ('guerrillamail.net'), ('guerrillamail.org'), ('sharklasers.com'), ('grr.la'),
  ('10minutemail.com'), ('10minutemail.net'), ('temp-mail.org'), ('temp-mail.io'), ('tempmail.com'), ('tempmail.net'),
  ('tempmailo.com'), ('yopmail.com'), ('yopmail.net'), ('yopmail.fr'), ('trashmail.com'), ('trashmail.de'), ('getnada.com'),
  ('nada.email'), ('dispostable.com'), ('maildrop.cc'), ('mailnesia.com'), ('mintemail.com'), ('mohmal.com'), ('fakeinbox.com'),
  ('throwawaymail.com'), ('emailondeck.com'), ('mailcatch.com'), ('spamgourmet.com'), ('spambox.us'), ('mytemp.email'),
  ('tempinbox.com'), ('moakt.com'), ('tempail.com'), ('burnermail.io'), ('inboxkitten.com'), ('mail.tm'), ('mailpoof.com'),
  ('discard.email'), ('discardmail.com'), ('mailsac.com'), ('tmail.ws'), ('tmpmail.org'), ('tmpmail.net'), ('emailfake.com'),
  ('fakemail.net'), ('getairmail.com'), ('spam4.me'), ('mailtemp.net'), ('linshiyouxiang.net'), ('example.com'), ('example.net'),
  ('example.org'), ('test.com'), ('test.in')
on conflict (domain) do nothing;

-- Salted hash of the caller's network address (from the request headers PostgREST exposes).
create or replace function public._client_ip_hash()
returns text
language plpgsql
stable
security definer
set search_path = public, extensions
as $$
declare
  h    json;
  ip   text;
  salt text;
begin
  begin
    h := current_setting('request.headers', true)::json;
  exception when others then
    h := null;
  end;
  ip := coalesce(nullif(h->>'cf-connecting-ip', ''), nullif(trim(split_part(h->>'x-forwarded-for', ',', 1)), ''),
                 nullif(h->>'x-real-ip', ''), 'unknown');
  select value into salt from app_secrets where name = 'ip_salt';
  return encode(extensions.digest(ip || ':' || coalesce(salt, ''), 'sha256'), 'hex');
end;
$$;

drop function if exists public.join_waitlist(text, text);

create or replace function public.join_waitlist(p_email text, p_ref text default null, p_hp text default null, p_t integer default null)
returns json
language plpgsql
security definer
set search_path = public
as $$
declare
  v_email  text := lower(trim(coalesce(p_email, '')));
  v_ip     text := _client_ip_hash();
  v_code   text;
  v_token  uuid;
  v_ref    text;
begin
  delete from waitlist_attempts where created_at < now() - interval '2 days';
  insert into waitlist_attempts (ip_hash, kind) values (v_ip, 'join');

  if (select count(*) from waitlist_attempts where ip_hash = v_ip and kind = 'join' and created_at > now() - interval '1 hour') > 20 then
    return json_build_object('error', 'rate_limited');
  end if;

  -- bot signals from the form: hidden field filled in, or submitted faster than a person can type
  if coalesce(p_hp, '') <> '' or p_t is null or p_t < 1200 then
    return json_build_object('error', 'blocked');
  end if;

  if length(v_email) > 254
     or v_email !~ '^[a-z0-9._%+-]{1,64}@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,24}$'
     or v_email ~ '\.\.' or v_email ~ '^\.' or v_email ~ '\.@' then
    return json_build_object('error', 'invalid_email');
  end if;

  if exists (select 1 from blocked_email_domains where domain = split_part(v_email, '@', 2)) then
    return json_build_object('error', 'disposable_email');
  end if;

  select code into v_code from waitlist where email = v_email;
  if v_code is null then
    if (select count(*) from waitlist where ip_hash = v_ip and created_at > now() - interval '1 hour') >= 5
       or (select count(*) from waitlist where ip_hash = v_ip and created_at > now() - interval '1 day') >= 15 then
      return json_build_object('error', 'rate_limited');
    end if;
    if (select count(*) from waitlist where created_at > now() - interval '1 hour') >= 300 then
      return json_build_object('error', 'busy');
    end if;

    -- referral credit: not from the referrer's own network, max 25 credits per referrer per day
    select w.code into v_ref
    from waitlist w
    where w.code = p_ref
      and coalesce(w.ip_hash, '') <> v_ip
      and (select count(*) from waitlist r where r.referred_by = w.code and r.created_at > now() - interval '1 day') < 25;

    insert into waitlist (email, referred_by, ip_hash)
    values (v_email, v_ref, v_ip)
    returning code, edit_token into v_code, v_token;
  end if;

  if v_token is null then
    return waitlist_stats(v_code);
  end if;
  return (waitlist_stats(v_code)::jsonb || jsonb_build_object('edit_token', v_token))::json;
end;
$$;

drop function if exists public.set_waitlist_segment(text, text);

create or replace function public.set_waitlist_segment(p_token uuid, p_segment text)
returns void
language sql
security definer
set search_path = public
as $$
  update waitlist
  set segment = p_segment
  where edit_token = p_token
    and p_segment in ('Manufacturing', 'Services', 'Retail', 'Other');
$$;

-- Profile saves: ignore repeat saves within 3 seconds (cheap flood guard on top of the token check).
create or replace function public.save_waitlist_profile(p_token uuid, p_profile jsonb)
returns boolean
language plpgsql
security definer
set search_path = public
as $$
declare
  v_id    bigint;
  v_clean jsonb;
begin
  if p_token is null or p_profile is null or jsonb_typeof(p_profile) <> 'object'
     or pg_column_size(p_profile) > 8192 then
    raise exception 'invalid_profile';
  end if;

  select id into v_id from waitlist where edit_token = p_token;
  if v_id is null then
    return false;
  end if;

  if exists (select 1 from waitlist_profiles where waitlist_id = v_id and updated_at > now() - interval '3 seconds') then
    return true;
  end if;

  select coalesce(jsonb_object_agg(key, value), '{}'::jsonb)
  into v_clean
  from jsonb_each(p_profile)
  where key = any (array[
    'business_name', 'industry', 'city', 'team_size', 'sells', 'customers', 'territory',
    'goals', 'tone', 'brand_notes', 'languages', 'tools', 'approval', 'hours', 'version'
  ]);

  insert into waitlist_profiles (waitlist_id, profile)
  values (v_id, v_clean)
  on conflict (waitlist_id) do update set profile = excluded.profile, updated_at = now();
  return true;
end;
$$;

revoke all on function public._client_ip_hash() from public, anon, authenticated;
revoke all on function public.join_waitlist(text, text, text, integer) from public;
revoke all on function public.set_waitlist_segment(uuid, text) from public;
revoke all on function public.save_waitlist_profile(uuid, jsonb) from public;
grant execute on function public.join_waitlist(text, text, text, integer) to anon, authenticated;
grant execute on function public.set_waitlist_segment(uuid, text) to anon, authenticated;
grant execute on function public.save_waitlist_profile(uuid, jsonb) to anon, authenticated;
