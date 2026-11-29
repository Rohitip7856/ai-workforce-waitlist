-- Business profile collected after someone joins the waitlist (pre-launch onboarding).
--
-- Security model:
-- * The referral code is public (it is in every invite link), so it must NOT be enough to edit a profile.
-- * Each signup gets a private edit_token. join_waitlist returns it only when the row is first created,
--   so typing someone else's email never reveals their token.
-- * waitlist_profiles is locked (RLS on, no policies, no grants). The only way in is save_waitlist_profile,
--   which needs the token, keeps only known keys and caps the size. Nothing reads profiles back to visitors.

alter table public.waitlist add column if not exists edit_token uuid not null default gen_random_uuid();
create unique index if not exists waitlist_edit_token_idx on public.waitlist (edit_token);

create table if not exists public.waitlist_profiles (
  waitlist_id bigint primary key references public.waitlist (id) on delete cascade,
  profile     jsonb not null check (jsonb_typeof(profile) = 'object' and pg_column_size(profile) <= 8192),
  updated_at  timestamptz not null default now()
);

alter table public.waitlist_profiles enable row level security;
revoke all on table public.waitlist_profiles from anon, authenticated;

create or replace function public.join_waitlist(p_email text, p_ref text default null)
returns json
language plpgsql
security definer
set search_path = public
as $$
declare
  v_email text := lower(trim(p_email));
  v_code  text;
  v_token uuid;
begin
  if v_email is null or length(v_email) > 254 or v_email !~* '^[^@\s]+@[^@\s]+\.[^@\s]{2,}$' then
    raise exception 'invalid_email';
  end if;

  select code into v_code from waitlist where email = v_email;
  if v_code is null then
    insert into waitlist (email, referred_by)
    values (v_email, (select code from waitlist where code = p_ref))
    returning code, edit_token into v_code, v_token;
  end if;

  if v_token is null then
    return waitlist_stats(v_code);
  end if;
  return (waitlist_stats(v_code)::jsonb || jsonb_build_object('edit_token', v_token))::json;
end;
$$;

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

revoke all on function public.join_waitlist(text, text) from public;
revoke all on function public.save_waitlist_profile(uuid, jsonb) from public;
grant execute on function public.join_waitlist(text, text) to anon, authenticated;
grant execute on function public.save_waitlist_profile(uuid, jsonb) to anon, authenticated;
