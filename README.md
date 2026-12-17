# MOONIL — 문일고 유튜브 영상 보관함

유튜브 링크만 붙여넣으면 썸네일과 제목이 들어오는 영상 보관 사이트입니다. 이름은 **MOONIL**, 로고는 문일고등학교 교표(`logo.jpg`)입니다.

- 서버 없이 `index.html` 한 파일로 동작합니다. (GitHub Pages: `https://kimdanu10.github.io/yt-vault/`)
- **공유 DB(Supabase)** 를 연결하면 모든 기기·모든 사람이 같은 영상 목록·재생목록·리스트·댓글을 **실시간으로** 함께 봅니다. (2.5초마다 자동 동기화 — 새로고침 없이 1~3초 안에 반영)
- 아직 연결 전이면 `videos.json` + 브라우저 `localStorage` + `#share=` 링크로 동작합니다.
- 로그인 없이 **일반 모드**로 영상을 보고 검색하고 댓글을 달 수 있고, **상단 로고를 1초 안에 5번 연타**하면 **관리자 모드 ↔ 일반 모드**가 토글됩니다. 관리자 모드에서도 화면은 일반 유저와 똑같고, 편집 버튼(`+ 영상 추가`, `⋮`, `수정`, `고정`, `삭제` 등)만 함께 나타납니다.

## 쓰는 법

1. 사이트를 연다. (`https://kimdanu10.github.io/yt-vault/`)
2. 영상 카드를 누르면 조회수가 1 오르고 시청 화면이 열린다. 제목 아래 **조회수 N회**, 메모 아래에 **댓글 영역**이 있다.
3. 댓글은 로그인 없이 기기마다 자동으로 정해지는 랜덤 한글 닉네임(예: `졸린 나무늘보`, `용감한 수달`)으로 달린다. 입력창 옆 **닉네임 변경**으로 내 이름을 바꾸면(같은 기기의 모든 댓글 이름이 함께 바뀜) 어느 영상에서든 새 이름으로 보인다.
4. 댓글 카드의 **수정**으로 내 댓글 내용을 고치고, **닉네임 수정**으로 내 닉네임을 바꾸고, **삭제**로 지운다. 관리자 모드에서는 모든 댓글에 **고정 · 닉네임 수정 · 삭제**가 나타난다(남의 댓글 내용은 수정할 수 없다).
5. 편집(영상 추가·수정·삭제, 재생목록·리스트 관리)은 관리자 모드에서만 보인다. 오른쪽 위 **＋ 영상 추가** → 유튜브 링크(`youtu.be`, `watch?v=`, `shorts`, `live`, `embed`)를 붙여넣는다.

## 일반 모드 / 관리자 모드

- **일반 모드(기본)**: 영상 시청, 검색, 재생목록·세부 리스트 필터 탐색, 좋아요(즐겨찾기), 시청 기록, 댓글 작성(본인 댓글 수정·삭제)만 가능합니다. `＋ 영상 추가`, `＋ 재생목록`, `＋ 리스트 추가`, 리스트 `관리`, 카드 `⋮` 메뉴, 사이드바 재생목록 `⋮` 메뉴, 시청 화면의 `재생목록`·`수정`·`삭제`, 댓글 `고정` 등 추가·수정·삭제 UI는 모두 숨겨지고 액션도 막힙니다.
- **관리자 모드 토글**: 상단 문일고 로고(`.brand-logo`)를 **1000ms 안에 5번 이상** 클릭할 때마다 일반 모드 ↔ 관리자 모드가 바뀝니다.
  - 관리자 모드로 전환: 토스트 `관리자 모드로 전환했습니다`
  - 일반 모드로 전환: 토스트 `일반 모드로 전환했습니다` (다시 로고 5연타)
  - 상태는 `localStorage`의 `moonil_admin_v1`에 저장되어 새로고침해도 유지됩니다.
  - 로고를 한 번만 누르면(연타가 아니면) 예전처럼 홈으로 이동합니다.
- **같은 화면에서 관리**: 별도의 관리자 패널 모달은 없습니다. 관리자 모드일 때 일반 유저와 **똑같은 화면**에 편집 버튼이 그대로 나타납니다 — 헤더 `＋ 영상 추가`, `＋ 재생목록`, `＋ 리스트 추가`/`관리`, 카드 `⋮`(재생·수정·재생목록 이동·리스트 지정·즐겨찾기·삭제), 사이드바 재생목록 `⋮`(이름 변경·비우기·삭제), 시청 화면의 `재생목록`·`수정`·`삭제`, 댓글의 `수정`·`고정`·`삭제`.
- 상단에는 작은 **`관리자`** 배지만 표시됩니다(모바일에서는 로고 테두리 색 + 사이드바 배지).
- 모든 `⋮` 관리 버튼(카드, 사이드바 재생목록, 재생목록 칩, 세부 리스트 칩)은 **hover 없이 항상 보입니다**(터치 화면에서도 바로 누를 수 있음).
- **관리자 모드에서 달리는 댓글**은 노란 **`관리자`** 배지가 앞에 붙고 그 뒤에 내 닉네임이 표시됩니다(예: `[관리자] 졸린 여우`). 저장되는 `author`는 내 닉네임, `is_admin`은 `true`입니다. 댓글 입력창·목록 UI는 일반 유저와 똑같이 동작합니다.

## 재생목록 관리 (하단 `재생목록` 탭)

- 하단 탭바(모바일)의 **`재생목록`** 탭은 `#/playlists` 화면을 엽니다. 재생목록마다 영상 수·리스트 수가 보이고, 행을 누르면 그 재생목록으로 이동합니다.
- 관리자 모드에서는 이 화면의 각 행에 **`⋮`**(이름 변경 · 비우기 · 삭제)와 상단 **`새 재생목록`** 버튼이 나타납니다. 사이드바 `⋮`, 상단 재생목록 칩의 `⋮`에서도 같은 메뉴를 쓸 수 있습니다.
- 세부 리스트 바의 **`추가` · `관리`** 버튼은 `리스트` 라벨 바로 옆에 고정되어 있어 모바일에서 가로 스크롤을 끝까지 밀지 않아도 보입니다. 리스트 칩 안의 작은 `⋮`로 바로 **이름 변경 · 삭제**(오타 수정)를 할 수 있습니다.

## 영상 길이 표시

- 유튜브와 똑같이 각 영상 카드 썸네일 **우측 하단**에 길이 배지가 붙습니다(`12:34`, 1시간 이상은 `1:02:05`). 타입 배지(YouTube/Shorts/LIVE)는 겹치지 않게 좌측 하단으로 옮겼습니다.
- 홈·재생목록·세부 리스트·검색·즐겨찾기·시청 기록·시청 화면의 '다음 영상' 레일·영상 추가 미리보기 등 썸네일이 나오는 모든 곳에 표시됩니다.
- **어디서 오나**: ① `durations.json` — 저장소에 미리 조회해 둔 길이(기존 영상 30개) ② 공유 DB `moonil_videos.duration_seconds`(초) ③ 각 브라우저의 자동 조회 결과 `localStorage`(`moonil_durations_v1`).
- **자동 조회**: 길이를 모르는 영상(새로 추가한 영상, 친구가 새로 넣은 영상 등)은 API 키 없이 유튜브 공식 **IFrame Player API**(`YT.Player.getDuration()`)로 화면 뒤에서 하나씩 조회해 채웁니다. 임베드가 막힌 영상(error 150)은 배지 없이 넘어가고 다음 영상을 계속 조회합니다. 화면을 막지 않으며, 한 번 조회한 길이는 `localStorage`에 캐시됩니다.
- **모든 기기 동기화 (선택)**: Supabase `moonil_videos`에 `duration_seconds integer not null default 0` 컬럼이 있으면, 조회한 길이를 DB에 자동 저장(`PATCH`)하고 2.5초 폴링으로 모든 기기에 반영합니다. 컬럼이 아직 없으면 DB에는 쓰지 않고 이 기기 캐시·`durations.json`만으로 표시하므로 오류가 나지 않습니다. 컬럼을 나중에 추가하면 자동으로 감지해 이미 알고 있는 길이를 DB에 채워 넣습니다.

## 조회수와 댓글

- 영상을 열 때(`openVideo`) `moonil_videos.view_count`가 +1됩니다. 화면에는 즉시 반영되고, 공유 DB에는 최신 값을 읽어 +1 한 뒤 `PATCH`합니다. 홈 카드 메타와 시청 화면 제목 아래에 `조회수 N회`로 보입니다.
- **카드 댓글 수**: 모든 영상 카드 메타 라인에 `조회수 N회 · 댓글 N개`가 표시됩니다(댓글이 없어도 `댓글 0개`). 공유 DB `moonil_comments`를 2.5초마다 함께 읽어 센 값이라 다른 기기에서 댓글을 달거나 지우면 새로고침 없이 카드 댓글 수도 갱신됩니다. 댓글 테이블이 없는 구 스키마에서는 이 기기의 댓글 목록에서 셉니다.
- 댓글은 `moonil_comments` 테이블(`id`, `video_id`, `author`, `author_id`, `is_admin`, `is_pinned`, `content`, `created_at`)에 저장되고, 시청 화면에서 2.5초마다 다시 읽어 다른 기기의 새 댓글을 반영합니다. 시청 화면 댓글 헤더(`댓글 N개`)도 등록·삭제·폴링 때마다 함께 갱신됩니다.
- **댓글 내용 수정**: **본인 댓글만** 가능합니다(관리자도 남의 댓글 내용은 수정할 수 없음). 댓글 카드의 **수정**을 누르면 내용을 고쳐 저장합니다. 저장 즉시 로컬 목록과 Supabase `moonil_comments`(`PATCH ?id=eq.{id}`, `{ content }`)에 반영됩니다.
- **댓글 고정 (관리자 전용)**: 관리자 모드에서 모든 댓글에 `고정`/`고정 해제` 버튼이 나타납니다. 고정한 댓글은 그 영상의 다른 고정 댓글을 자동으로 해제하고 **영상당 1개**만 고정되며(`is_pinned`), 댓글 목록 **최상단**에 정렬되고 `📌 고정됨` 배지가 붙습니다.
- **댓글 삭제**: 일반 유저는 본인 댓글만, 관리자는 author_id가 다른 남의 댓글까지 모두 삭제할 수 있습니다. 로컬 목록과 Supabase `moonil_comments`에서 함께 지워집니다.
- **닉네임 변경**: 댓글 입력창 옆 **닉네임 변경**(또는 내 댓글의 **닉네임 수정**)으로 내 이름을 바꾸면 같은 `author_id`(기기 ID)로 달린 **모든 댓글**(다른 영상 포함)의 이름이 Supabase에서 일괄 `PATCH`되어 어느 기기에서 보든 새 이름으로 보입니다. 관리자는 **모든 댓글의 닉네임 수정** 버튼으로 그 작성자의 모든 댓글 이름을 바꿀 수 있습니다. 일반 유저는 `관리자`를 이름으로 쓸 수 없습니다.
- **아바타**: 댓글 왼쪽 원형 아바타의 첫 글자와 색상(`hue`)은 닉네임에서 나오므로, 닉네임을 바꾸면 아바타도 새 닉네임의 첫 글자·색으로 함께 바뀝니다(관리자 댓글도 동일).
- **다른 기기와 닉네임 동기화**: 관리자가(또는 다른 기기에서) 내 닉네임을 바꾸면, 이 기기는 댓글을 다시 읽을 때(2.5초 폴링) 같은 `author_id`의 댓글 이름을 보고 `guestNick`과 `localStorage`(`moonil_guest_nick_v1`)를 새 이름으로 자동 갱신합니다. 그래서 댓글 입력창의 내 이름과 이후 다른 영상에 다는 댓글도 새 닉네임을 씁니다.
- **영상 삭제**: 영상을 지우면 그 영상에 달린 댓글도 함께 삭제됩니다(Supabase `moonil_comments` 병렬 DELETE).
- 랜덤 닉네임은 형용사 30개 × 동물 30개 조합으로 기기마다 한 번 정해 `localStorage`(`moonil_guest_nick_v1`)에 보관합니다. 기기 식별자는 `moonil_guest_id_v1`(`author_id`)입니다.
- Supabase 미연결이거나 `view_count`·`moonil_comments`·`is_pinned` 컬럼/테이블이 아직 없는 스키마라면 앱이 멈추지 않고 **이 기기에만 저장**하는 폴백으로 동작하며 댓글 영역에 안내 문구가 옵니다. 나중에 SQL을 실행해 스키마가 생기면 자동으로 공유 DB를 씁니다.

## 실시간 동기화 (모든 접속자)

- 공유 DB에 연결되면 2.5초마다(그리고 창으로 돌아올 때) 영상·재생목록·리스트를 다시 읽고, 시청 화면에서는 댓글도 2.5초마다 다시 읽습니다.
- 다른 기기에서 영상을 추가·삭제·수정하거나 재생목록·리스트·댓글을 바꾸면 **새로고침 없이 1~3초 안에** 모든 접속자의 화면이 자동 갱신됩니다.
- 시청 중인 영상이 다른 기기에서 삭제되면 `보고 있던 영상이 삭제되어 목록으로 이동합니다` 안내 후 목록으로 돌아갑니다. 그 밖에는 재생을 끊지 않고 조회수·제목·다음 영상 목록·댓글만 실시간으로 갱신합니다.

## 주소 공유 (실시간 공유)

- 공유 DB가 연결되어 있으면 상단 버튼이 **`사이트 주소 복사`**로 바뀌고, `#share=` 스냅샷 링크 대신 **기본 사이트 주소**(`location.origin + location.pathname`)를 복사합니다. ("사이트 주소를 복사했습니다 — 접속하는 모든 사람과 실시간 공유됩니다") 시청 화면의 `공유`는 그 영상 주소(`…#/watch/{id}`)를 복사합니다.
- 공유 DB가 없을 때는 예전처럼 `#share=` 스냅샷 링크로 목록을 보냅니다.
- 공유 DB가 켜진 상태에서 구버전 `#share=` 링크로 들어오면, 배너의 **`실시간 공유 사이트 보기`** 버튼으로 바로 실시간 공유 사이트(메인 라이브 DB)로 나갈 수 있습니다.

## 재생목록과 리스트 (2단계 구조)

- **재생목록**은 큰 분류입니다. 기본값은 `공부`, `통합사회2`, `통합과학2`, `한국사2` 4개이고, 칩 바의 `＋ 재생목록` 또는 사이드바의 재생목록 `⋮` 메뉴에서 **추가·이름 변경·비우기·삭제**할 수 있습니다. (관리자 모드)
- 재생목록을 누르면 칩 바 아래에 **리스트 바**(`전체` + 내가 만든 리스트들 + `＋ 리스트 추가` + `관리`)가 나타납니다.
  - **리스트는 선택 사항**입니다. `전체`를 고르면 그 재생목록의 모든 영상이 보이고, 특정 리스트를 고르면 그 리스트에 속한 영상만 보입니다.
  - `＋ 리스트 추가` 또는 `관리`에서 리스트를 직접 추가하고, `관리`에서 이름 변경·삭제할 수 있습니다.
  - 카드의 `⋮` → **리스트 지정**에서 영상을 리스트에 넣거나 뺄 수 있고, 그 자리에서 새 리스트를 만들어 지정할 수도 있습니다.
- 리스트를 지우면 그 안에 있던 영상은 삭제되지 않고 재생목록에 그대로 남습니다.

## 모든 기기에서 같이 쓰기 — 공유 DB (Supabase)

`index.html` 상단(스크립트 맨 위)에 설정 객체가 있습니다.

```js
const SUPABASE_URL = "";       // 예: "https://abcdefghijklm.supabase.co"
const SUPABASE_ANON_KEY = "";  // 예: "eyJhbGciOiJIUzI1NiIsInR5cCI6..."
```

### 준비 (한 번만)

1. <https://supabase.com> 에서 프로젝트를 하나 만든다.
2. Supabase 대시보드 → **SQL Editor** 에서 [`supabase_schema.sql`](supabase_schema.sql) 내용을 그대로 붙여넣고 실행한다. (멱등이라 이미 만든 프로젝트에서 다시 실행해도 안전)
   - `moonil_videos` (영상, `list_name`·`view_count`·`duration_seconds` 포함), `moonil_playlists` (재생목록), `moonil_lists` (재생목록별 세부 리스트), `moonil_comments` (댓글, `author_id`·`is_admin`·`is_pinned` 포함) 테이블과 공개 접근(RLS) 정책, 기본 재생목록 4개가 만들어진다.
   - 이미 만들어 둔 프로젝트라면 아래 추가 SQL만 실행해도 된다.
     ```sql
     alter table public.moonil_videos add column if not exists view_count integer not null default 0;
     alter table public.moonil_videos add column if not exists duration_seconds integer not null default 0;
     create table if not exists public.moonil_comments (
       id text primary key, video_id text not null,
       author text not null default '' check (char_length(author) <= 60),
       author_id text not null default '', is_admin boolean not null default false,
       is_pinned boolean not null default false,
       content text not null default '' check (char_length(content) between 1 and 2000),
       created_at timestamptz not null default now()
     );
     alter table public.moonil_comments add column if not exists author_id text not null default '';
     alter table public.moonil_comments add column if not exists is_admin boolean not null default false;
     alter table public.moonil_comments add column if not exists is_pinned boolean not null default false;
     create index if not exists moonil_comments_video_idx on public.moonil_comments (video_id, created_at asc);
     create index if not exists moonil_comments_author_idx on public.moonil_comments (author_id);
     grant select, insert, update, delete on public.moonil_comments to anon, authenticated;
     alter table public.moonil_comments enable row level security;
     drop policy if exists "moonil_comments_public_all" on public.moonil_comments;
     create policy "moonil_comments_public_all" on public.moonil_comments for all to anon, authenticated using (true) with check (true);
     ```
3. **Project Settings → API** 의 **Project URL** 과 **anon public key** 를 복사해 위 두 값에 넣고 저장소에 올린다.

### 연결되면 달라지는 것

- 페이지를 열 때 `/rest/v1/moonil_videos`, `/rest/v1/moonil_playlists`, `/rest/v1/moonil_lists` 에서 목록을 불러옵니다.
- 영상 추가·수정·삭제, 재생목록/리스트 추가·이름 변경·삭제, 재생목록·리스트 이동, 조회수 증가, 댓글 등록·수정·고정·삭제·작성자 이름 일괄 수정이 모두 공유 DB에 저장됩니다.
- 2.5초마다 공유 DB를 다시 읽어 다른 기기의 변경이 새로고침 없이 자동 반영됩니다. 보던 영상이 그대로면 재생을 끊지 않고 조회수·제목·다음 영상만 갱신합니다. 댓글도 2.5초마다 갱신합니다.
- 사이드바 아래 문구가 **“모든 기기와 실시간 공유 중입니다.”** 로 바뀝니다.
- 두 값이 비어 있으면 공유 DB를 전혀 호출하지 않고 기존 방식(`videos.json` + `localStorage` + `#share=`)으로 안전하게 동작합니다.

> 공유 DB는 로그인 없이 anon key 로 누구나 읽고 쓸 수 있는 공개 보관함입니다. (anon key 는 공개되어도 되는 키이고, 쓰기 권한은 RLS 정책으로 위 네 테이블에만 열립니다.)

## 기능

- 유튜브와 같은 레이아웃: 헤더 검색, 좌측 사이드바, 카테고리 칩, 16:9 카드 그리드, 재생 화면 + 우측 다음 영상
- 조회수(카드 메타·시청 화면 제목 아래 `조회수 N회`, 영상을 열 때 +1)
- 카드 댓글 수(`댓글 N개` — 0개도 표시, 2.5초 폴링으로 실시간 갱신)
- 영상 길이 배지(`12:34` / `1:02:05`, 썸네일 우측 하단) — `durations.json` 사전 + YouTube IFrame API 자동 조회 + `localStorage` 캐시 + (컬럼이 있으면) Supabase `duration_seconds` 동기화
- 댓글: 기기별 랜덤 한글 닉네임, 원형 아바타(닉네임 첫 글자·색), 상대 시각, 내용 수정(본인만), 삭제(본인·관리자), 닉네임 수정(본인·관리자, 같은 `author_id` 모든 댓글 일괄 반영), 고정(관리자, 영상당 1개·최상단·`📌 고정됨`), 2.5초 폴링 동기화
- 관리자 댓글은 노란 `관리자` 배지 + 닉네임으로 표시
- 하단 `재생목록` 탭(`#/playlists`)에서 재생목록별 영상·리스트 수 확인과 관리자 모드 `⋮` 관리
- 관리자 모드(로고 1초 내 5연타 토글): 같은 화면에서 편집 UI 노출 / 일반 모드에서는 편집 UI 숨김·액션 차단, 작은 `관리자` 배지
- 실시간 동기화(2.5초 폴링): 영상·재생목록·리스트·댓글·조회수, 시청 중 영상 삭제 시 안내 후 목록 이동
- 사이트 주소 복사(실시간 공유) / 구버전 `#share=` 링크는 `실시간 공유 사이트 보기` 버튼 제공
- 다크/라이트 테마 (기본 다크 `#0f0f0f`)
- 링크 → 썸네일 미리보기 + 제목·채널 자동 채움 (noembed → youtube oembed 순서, 실패 시 직접 입력)
- 재생목록(큰 분류) + 리스트(재생목록 안의 세부 분류, 선택 사항) — 둘 다 직접 추가·이름 변경·삭제
- 즐겨찾기(좋아요), 시청 기록
- 모바일: 하단 탭바 + 드로어 + FAB

## 데이터

| 저장소 | 키 | 내용 |
| --- | --- | --- |
| 공유 DB | `moonil_videos` | 영상 (제목·채널·재생목록 `category`·리스트 `list_name`·메모·조회수 `view_count`·길이 `duration_seconds`(초, 선택 컬럼)) |
| 공유 DB | `moonil_playlists` | 재생목록 이름과 순서 |
| 공유 DB | `moonil_lists` | 재생목록별 세부 리스트 이름과 순서 |
| 공유 DB | `moonil_comments` | 댓글 (`video_id`, `author`, `author_id`, `is_admin`, `is_pinned`, `content`, `created_at`) |
| localStorage | `moonil_guest_nick_v1` | 이 기기의 랜덤 한글 닉네임 |
| localStorage | `moonil_guest_id_v1` | 이 기기의 `author_id` |
| localStorage | `moonil_admin_v1` | 관리자 모드 켜짐/꺼짐 |
| localStorage | `moonil_comments_local_v1` | 댓글 로컬 캐시(공유 DB 미연결/미생성 시 저장소) |
| localStorage | `moonil_durations_v1` | 이 브라우저가 조회한 영상 길이 캐시 (`{ ytId: 초 }`) |
| `durations.json` | — | 미리 조회해 둔 영상 길이 (`{ "durations": { ytId: 초 } }`) |
| localStorage | `yt_vault_videos_v1` | 내가 저장한 영상 (`listName` 포함) |
| localStorage | `yt_vault_playlists_v1` | 내 재생목록 이름 |
| localStorage | `yt_vault_lists_v1` | 재생목록별 세부 리스트 (`{ "공부": ["1단원"] }`) |
| localStorage | `yt_vault_theme_v1` | 다크/라이트 |
| localStorage | `yt_vault_liked_v1` | 즐겨찾기한 영상 id |
| localStorage | `yt_vault_history_v1` | 시청 기록 |
| localStorage | `yt_vault_dismissed_v1` | 기본 목록에서 삭제한 영상(다시 합쳐지지 않음) |
| localStorage | `yt_vault_migrated_v2` | v2(공부 전용) 마이그레이션 완료 표시 |
| sessionStorage | `yt_share_session_v2` | `#share=` 링크로 열어 본 공유 목록(탭을 닫으면 사라짐) |
| `videos.json` | — | 공유 DB 미연결 시 모든 방문자에게 보여 줄 기본 목록 |

## 배포

GitHub Pages — `main` 브랜치 루트를 그대로 올리면 됩니다. (`index.html`, `logo.jpg`, `videos.json`, `durations.json`, `supabase_schema.sql`, `.nojekyll`)

## 모바일 레이아웃

- 상단 헤더의 실제 높이를 JS가 `--hdr-h`로 반영하므로, 모바일 2줄 헤더에서도 재생목록 칩 바·세부 리스트 바·드로어 사이드바·본문 여백이 헤더에 틈 없이 붙습니다.
- 재생목록 칩 바와 세부 리스트 바는 `.topbars` 한 덩어리로 헤더 바로 아래에 고정되어, 아래로 스크롤해도 리스트 선택 칩이 사라지지 않습니다.
- 모바일(≤640px)에서는 세부 리스트 칩이 줄바꿈되어 가로로 잘리지 않고 모두 보입니다(데스크톱은 한 줄 유지).
