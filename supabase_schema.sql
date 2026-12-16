-- =========================================================
-- MOONIL 공유 DB 스키마 (Supabase / PostgreSQL)
-- ---------------------------------------------------------
-- Supabase 대시보드 → SQL Editor 에서 이 파일 전체를 한 번 실행하세요.
-- 그다음 index.html 상단의 SUPABASE_URL · SUPABASE_ANON_KEY 를 채우면
-- 모든 기기·모든 사람이 같은 영상 목록·재생목록·리스트를 실시간으로 함께 씁니다.
--
-- · moonil_videos    : 저장된 유튜브 영상 (재생목록 category + 세부 리스트 list_name)
-- · moonil_playlists : 재생목록 이름 (사용자가 추가·이름 변경·삭제)
-- · moonil_lists     : 재생목록 안의 세부 리스트 (선택 사항, 사용자가 추가·이름 변경·삭제)
--
-- 이 앱은 로그인 없이 anon key 로 누구나 읽고 쓰는 공개 보관함입니다.
-- 아래 RLS 정책은 anon 역할에 select/insert/update/delete 를 모두 허용합니다.
-- =========================================================

create table if not exists public.moonil_videos (
  id          text primary key,
  yt_id       text not null check (yt_id ~ '^[A-Za-z0-9_-]{11}$'),
  type        text not null default 'video' check (type in ('video', 'shorts', 'live')),
  title       text not null default '',
  channel     text not null default '',
  category    text not null default '',
  list_name   text not null default '',
  memo        text not null default '',
  added_at    timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

-- 이미 moonil_videos 를 만들어 둔 프로젝트라면 list_name 컬럼만 추가됨
alter table public.moonil_videos add column if not exists list_name text not null default '';

create table if not exists public.moonil_playlists (
  name       text primary key check (char_length(name) between 1 and 60),
  position   integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.moonil_lists (
  playlist   text not null,
  name       text not null check (char_length(name) between 1 and 80),
  position   integer not null default 0,
  created_at timestamptz not null default now(),
  primary key (playlist, name)
);

create index if not exists moonil_videos_added_at_idx on public.moonil_videos (added_at desc);
create index if not exists moonil_lists_position_idx on public.moonil_lists (playlist, position);

-- ---------- RLS 및 권한: anon 공개 접근 허용 ----------
grant usage on schema public to anon, authenticated;
grant select, insert, update, delete on public.moonil_videos, public.moonil_playlists, public.moonil_lists to anon, authenticated;

alter table public.moonil_videos enable row level security;
alter table public.moonil_playlists enable row level security;
alter table public.moonil_lists enable row level security;

drop policy if exists "moonil_videos_public_all" on public.moonil_videos;
create policy "moonil_videos_public_all" on public.moonil_videos
  for all to anon, authenticated using (true) with check (true);

drop policy if exists "moonil_playlists_public_all" on public.moonil_playlists;
create policy "moonil_playlists_public_all" on public.moonil_playlists
  for all to anon, authenticated using (true) with check (true);

drop policy if exists "moonil_lists_public_all" on public.moonil_lists;
create policy "moonil_lists_public_all" on public.moonil_lists
  for all to anon, authenticated using (true) with check (true);

-- ---------- 기본 재생목록 4개 (이미 있으면 그대로 둠) ----------
insert into public.moonil_playlists (name, position) values
  ('공부', 0), ('통합사회2', 1), ('통합과학2', 2), ('한국사2', 3)
on conflict (name) do nothing;

-- ---------- (선택) 기본 영상 2개도 함께 올려 두고 싶을 때만 주석을 풀어 실행 ----------
-- insert into public.moonil_videos (id, yt_id, type, title, channel, category, memo, added_at) values
--   ('seed-ted-creativity', 'iG9CE55wbtY', 'video', 'Do schools kill creativity? | Sir Ken Robinson | TED', 'TED', '공부', '영어 듣기 겸 TED 강연. 자막 켜고 보기.', '2026-12-14T21:10:00+09:00'),
--   ('seed-ted-procrastinator', 'arj7oStGLkU', 'video', 'Inside the Mind of a Master Procrastinator | Tim Urban | TED', 'TED', '공부', '미루는 습관에 관한 TED 강연. 영어 듣기 겸 공부.', '2026-12-15T21:30:00+09:00')
-- on conflict (id) do nothing;
