-- Puffy & Citrus: one saved town per player, plus club membership. Safe to run more than once.
create table if not exists public.saves (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null,
  session uuid not null,          -- the screen that is playing right now
  seq bigint not null default 0,  -- saves from one screen are numbered, so a late one can't undo a newer one
  updated_at timestamptz not null default now()
);
create table if not exists public.entitlements (
  user_id uuid primary key references auth.users(id) on delete cascade,
  club_until timestamptz,
  event_at timestamptz not null default now()
);
-- Players never touch the tables directly, only through the functions below.
alter table public.saves enable row level security;
alter table public.entitlements enable row level security;
revoke all on public.saves, public.entitlements from anon, authenticated;
grant select, insert, update, delete on public.saves, public.entitlements to service_role;

-- Opens the player's town on this screen. Any other screen stops saving from here on.
create or replace function public.load_game(p_session uuid) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); d jsonb;
begin
  if u is null then raise exception 'not signed in' using errcode = '28000'; end if;
  update public.saves set session = p_session, seq = 0 where user_id = u returning data into d;
  return jsonb_build_object('data', d, 'now', now(), 'club_until', (select club_until from public.entitlements where user_id = u));
end $$;

create or replace function public.save_game(p_session uuid, p_seq bigint, p_data jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u uuid := auth.uid(); s public.saves;
begin
  if u is null then raise exception 'not signed in' using errcode = '28000'; end if;
  if p_session is null or p_seq is null or jsonb_typeof(p_data) is distinct from 'object' or (p_data->>'v') is distinct from '1' or length(p_data::text) > 262144 then
    raise exception 'bad save' using errcode = '22023';
  end if;
  insert into public.saves (user_id, data, session, seq) values (u, p_data, p_session, p_seq) on conflict (user_id) do nothing;
  if found then return jsonb_build_object('ok', true); end if;
  select * into s from public.saves where user_id = u for update;
  if s.session <> p_session then return jsonb_build_object('ok', false, 'taken', true); end if;
  if p_seq > s.seq then update public.saves set data = p_data, seq = p_seq, updated_at = now() where user_id = u; end if;
  return jsonb_build_object('ok', true);
end $$;

-- Deletes the account and, through the foreign keys, everything saved with it.
create or replace function public.delete_account() returns void
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'not signed in' using errcode = '28000'; end if;
  delete from auth.users where id = auth.uid();
end $$;

revoke all on function public.load_game(uuid), public.save_game(uuid, bigint, jsonb), public.delete_account() from public, anon;
grant execute on function public.load_game(uuid), public.save_game(uuid, bigint, jsonb), public.delete_account() to authenticated;
