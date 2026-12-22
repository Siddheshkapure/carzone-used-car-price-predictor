create table saved_cars (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  car text not null,
  created_at timestamptz not null default now()
);
alter table saved_cars enable row level security;
create policy "own cars only" on saved_cars for all to authenticated
  using (auth.uid() = user_id) with check (auth.uid() = user_id);
grant select, insert, delete on saved_cars to authenticated;
