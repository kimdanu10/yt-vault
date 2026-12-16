# MOONIL — 문일고 유튜브 영상 보관함

유튜브 링크만 붙여넣으면 썸네일과 제목이 들어오는 영상 보관 사이트입니다. 이름은 **MOONIL**, 로고는 문일고등학교 교표(`logo.jpg`)입니다.

- 서버 없이 `index.html` 한 파일로 동작합니다. (GitHub Pages: `https://kimdanu10.github.io/yt-vault/`)
- **공유 DB(Supabase)** 를 연결하면 모든 기기·모든 사람이 같은 영상 목록·재생목록·리스트를 실시간으로 함께 봅니다.
- 아직 연결 전이면 `videos.json` + 브라우저 `localStorage` + `#share=` 링크로 동작합니다.

## 쓰는 법

1. 사이트를 연다. (`https://kimdanu10.github.io/yt-vault/`)
2. 오른쪽 위 **＋ 영상 추가** → 유튜브 링크(`youtu.be`, `watch?v=`, `shorts`, `live`, `embed`)를 붙여넣는다.
3. 제목·채널이 자동으로 채워지면 재생목록(`공부`, `통합사회2`, `통합과학2`, `한국사2`, 또는 직접 만든 재생목록)을 고르고, 원하면 세부 **리스트**도 고른 뒤 저장한다.

## 재생목록과 리스트 (2단계 구조)

- **재생목록**은 큰 분류입니다. 기본값은 `공부`, `통합사회2`, `통합과학2`, `한국사2` 4개이고, 칩 바의 `＋ 재생목록` 또는 사이드바의 재생목록 `⋮` 메뉴에서 **추가·이름 변경·비우기·삭제**할 수 있습니다.
- 재생목록을 누르면 칩 바 아래에 **리스트 바**(`전체` + 내가 만든 리스트들 + `＋ 리스트 추가` + `관리`)가 나타납니다.
  - **리스트는 선택 사항**입니다. `전체`를 고르면 그 재생목록의 모든 영상이 보이고, 특정 리스트를 고르면 그 리스트에 속한 영상만 보입니다.
  - `＋ 리스트 추가` 또는 `관리`에서 리스트를 직접 추가하고, `관리`에서 이름 변경·삭제할 수 있습니다.
  - 카드의 `⋮` → **리스트 지정**에서 영상을 리스트에 넣거나 뺄 수 있고, 그 자리에서 새 리스트를 만들어 지정할 수도 있습니다.
  - 영상을 추가·수정할 때도 재생목록을 고른 뒤 리스트를 `리스트 없음`(선택 안 함) · 기존 리스트 · `＋ 새 리스트 만들기` 중에서 고릅니다.
- 리스트를 지우면 그 안에 있던 영상은 삭제되지 않고 재생목록에 그대로 남습니다.

## 모든 기기에서 같이 쓰기 — 공유 DB (Supabase)

`index.html` 상단(스크립트 맨 위)에 설정 객체가 있습니다.

```js
const SUPABASE_URL = "";       // 예: "https://abcdefghijklm.supabase.co"
const SUPABASE_ANON_KEY = "";  // 예: "eyJhbGciOiJIUzI1NiIsInR5cCI6..."
```

### 준비 (한 번만)

1. <https://supabase.com> 에서 프로젝트를 하나 만든다.
2. Supabase 대시보드 → **SQL Editor** 에서 [`supabase_schema.sql`](supabase_schema.sql) 내용을 그대로 붙여넣고 실행한다.
   - `moonil_videos` (영상, `list_name` 포함), `moonil_playlists` (재생목록), `moonil_lists` (재생목록별 세부 리스트) 테이블과 공개 접근(RLS) 정책, 기본 재생목록 4개가 만들어진다.
3. **Project Settings → API** 의 **Project URL** 과 **anon public key** 를 복사해 위 두 값에 넣고 저장소에 올린다.

### 연결되면 달라지는 것

- 페이지를 열 때 `/rest/v1/moonil_videos`, `/rest/v1/moonil_playlists`, `/rest/v1/moonil_lists` 에서 목록을 불러옵니다. (영상이 하나도 없는 새 프로젝트면 이 기기의 목록을 시작 목록으로 올립니다.)
- 영상 추가·수정·삭제, 재생목록/리스트 추가·이름 변경·삭제, 재생목록·리스트 이동이 모두 공유 DB에 저장됩니다.
- 8초마다(그리고 창으로 돌아올 때마다) 공유 DB를 다시 읽어, 다른 기기에서 바뀐 내용이 자동으로 화면에 반영됩니다. 보던 영상이 그대로면 재생은 끊지 않습니다.
- 사이드바 아래 문구가 **“모든 기기와 실시간 공유 중입니다.”** 로 바뀝니다.
- 두 값이 비어 있으면 공유 DB를 전혀 호출하지 않고 기존 방식(`videos.json` + `localStorage` + `#share=`)으로 안전하게 동작합니다.

> 공유 DB는 로그인 없이 anon key 로 누구나 읽고 쓸 수 있는 공개 보관함입니다. (anon key 는 공개되어도 되는 키이고, 쓰기 권한은 RLS 정책으로 위 세 테이블에만 열립니다.)

## 친구에게 링크로 공유 (#share=)

- 헤더(또는 모바일 홈 상단)의 **공유 링크 복사** 버튼을 누르면 지금 목록(영상·재생목록·리스트·메모)이 URL-safe Base64(gzip)로 압축되어 `https://kimdanu10.github.io/yt-vault/#share=...` 링크로 복사됩니다.
- 친구가 그 링크를 열면 **공유 모드**로 같은 영상 목록과 리스트가 뜹니다. 친구의 `localStorage`는 덮어쓰지 않고, 배너의 **내 목록으로 가져오기**를 누르면 친구 목록에 합쳐집니다. **내 목록 보기**를 누르면 원래 자기 목록으로 돌아갑니다.
- 공유 DB를 쓰는 중에는 링크를 보내지 않아도 같은 주소로 들어오는 모든 사람이 같은 목록을 봅니다.

## 기능

- 유튜브와 같은 레이아웃: 헤더 검색, 좌측 사이드바, 카테고리 칩, 16:9 카드 그리드, 재생 화면 + 우측 다음 영상
- 다크/라이트 테마 (기본 다크 `#0f0f0f`)
- 링크 → 썸네일 미리보기 + 제목·채널 자동 채움 (noembed → youtube oembed 순서, 실패 시 직접 입력)
- 재생목록(큰 분류) + 리스트(재생목록 안의 세부 분류, 선택 사항) — 둘 다 직접 추가·이름 변경·삭제
- 즐겨찾기(좋아요), 시청 기록
- JSON 백업 내보내기 / 불러오기 (기기 이동용, 영상·재생목록·리스트·즐겨찾기·기록 포함)
- 모바일: 하단 탭바 + 드로어 + FAB

## 데이터

| 저장소 | 키 | 내용 |
| --- | --- | --- |
| 공유 DB | `moonil_videos` | 영상 (제목·채널·재생목록 `category`·리스트 `list_name`·메모) |
| 공유 DB | `moonil_playlists` | 재생목록 이름과 순서 |
| 공유 DB | `moonil_lists` | 재생목록별 세부 리스트 이름과 순서 |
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

브라우저를 지우거나 시크릿 모드로 열면 로컬 데이터는 사라지므로, 기기를 옮기기 전에 **⋮ → JSON 내보내기**로 백업하세요. (공유 DB를 연결하면 DB에 남아 있습니다.)

## 배포

GitHub Pages — `main` 브랜치 루트를 그대로 올리면 됩니다. (`index.html`, `logo.jpg`, `videos.json`, `supabase_schema.sql`, `.nojekyll`)
