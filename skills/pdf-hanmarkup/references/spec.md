# 명세(JSON) 형식

좌표 단위는 pt(1/72인치). 원점은 쪽의 왼쪽 위, x는 오른쪽·y는 아래쪽으로 커진다. A4는 595 × 842. 쪽 번호는 1부터. 상대 경로는 명세 파일이 있는 폴더 기준. 각도는 도(°)이며 **0=오른쪽, 90=위, 180=왼쪽, 270=아래**(시계 반대 방향).

차례: [맨 위 항목](#맨-위-항목) · [본문 줄](#blocks--본문-줄) · [위치 지정](#위치-지정anchor) · [밑줄류](#글자에-붙는-표시) · [도형](#도형) · [주석](#note--색-글씨-주석) · [묶음선](#bracket--묶음선) · [화살표·선](#arrow--line--화살표--선) · [표](#table--표) · [글상자·흐름도·관계도](#textbox--flow--글상자와-흐름도) · [결과 읽기](#실행-결과-읽기)

모든 기능이 한 장에 든 보기: `assets/example_gallery.json`(그림 `assets/example_gallery.png`).

## 맨 위 항목

| 항목 | 뜻 |
|---|---|
| `output` | 저장할 PDF 경로(필수) |
| `source` | 표시를 얹을 기존 PDF. 없으면 새 문서 |
| `new` | 새 문서일 때 `{"width": 595, "height": 842, "pages": 1}` |
| `fonts` | `{"body": "경로.ttf", "note": "경로.ttf", "아무이름": …}` 생략하면 시스템의 명조/고딕 |
| `blocks` | 본문 줄 쓰기(먼저 그려짐) |
| `marks` | 표시 목록(적힌 순서대로 그려짐) |

## blocks — 본문 줄

```json
{"page": 1, "x": 90, "y": 250, "size": 13, "leading": 2.5, "blank": 1.2,
 "lines": ["첫 행", "둘째 행", "", "다음 연 첫 행"]}
```

- `leading`: 줄 간격(글자 크기의 배수). 줄 사이에 주석을 넣으려면 2.2 이상.
- `""`: 연 구분. `blank`만큼(글자 크기의 배수) 더 띈다.
- `width`를 주면 그 폭에서 줄을 나눈다(산문 지문). `font`(기본 `body`), `color`, `bold`.
- 실행 결과의 `next_y`가 이 블록이 끝난 y다.

## 위치 지정(anchor)

표시는 본문 글자를 기준으로 놓는다. **글자 찾기는 표시를 그리기 전의 문서에서만 한다** — 먼저 그린 주석의 글자와 헷갈리지 않는다.

| 쓰는 법 | 뜻 |
|---|---|
| `"find": "구절"` | 그 구절. 한 쪽에 여러 번 나오면 오류가 난다 |
| `"nth": 2` | 여러 번 나올 때 위에서 몇 번째인지 |
| `"in": "그 구절이 든 줄"` | 여러 번 나올 때 어느 줄 안의 것인지(`nth`보다 안전) |
| `"whole": true` | 한 구절이 두 줄에 걸쳐 조각났을 때 조각 전부 |
| `"rect": [x0,y0,x1,y1]` | 글자를 못 찾는 스캔본 등에서 직접 영역 지정 |
| `"ref": "id"` | 앞에서 `id`를 붙여 그린 표시(글상자·표·도형 등)의 영역 |
| `"page": 2` | 쪽(기본은 표시의 `page`, 그것도 없으면 1) |

`find`는 한 줄 안의 구절로 적는다. 구절 문자열만 써도 `{"find": …}`와 같다.

**점**이 필요한 곳(`note.at`, 도형의 `at`, `arrow`·`line`의 `from`/`to`)은 anchor에 `at`을 더한다.

- `at`: `top-left` `top-center` `top-right` `left` `center` `right` `bottom-left` `bottom-center` `bottom-right`
- `dx`, `dy`: 그 점에서의 미세 이동(pt)
- 글자와 무관한 좌표는 `[x, y]` 또는 `{"xy": [x, y], "page": 1}`

**id와 ref.** 어떤 표시든 `"id": "이름"`을 붙이면 뒤의 표시가 `{"ref": "이름"}`으로 그 영역을 가리킬 수 있다. 흐름도의 상자는 `"흐름id.1"`, `"흐름id.2"`…, 표의 칸은 `"표id.r2c3"`(2행 3열)으로 가리킨다.

## 공통 꾸밈

- `color`: `"#rrggbb"`, `[r,g,b]`(0~1), 또는 이름 `teal`(기본) `red` `blue` `green` `purple` `orange` `gray` `black` `navy` `yellow` `pink` `lightblue` `lightgray` `lightyellow` `white`
- `width`: 선 굵기(기본 0.7). 단, 표·글상자·흐름도에서는 `width`가 **가로 폭**이고 선 굵기는 `line_width`다.
- `style`: `solid`(기본) `dash`(파선) `dot`(점선)
- `fill`: `true`면 선 색으로 채움, 색 이름이면 그 색. `fill_opacity`(0~1).

## 글자에 붙는 표시

```json
{"type": "underline", "find": "달빛이 너무 환해서"}
{"type": "underline", "find": "어둠", "style": "wave", "color": "red"}
```

| type | 모양 | 주요 항목 |
|---|---|---|
| `underline` | 밑줄 | `style`: `solid` `dash` `dot` `double`(겹줄) `wave`(물결) `thick`(굵게). `gap`(글자 아래 간격, 기본 0.8) |
| `strike` | 취소선 | 기본 빨강 |
| `highlight` | 형광펜 | `color`(기본 노랑), `opacity`(기본 0.45) |
| `dots` | 방점(글자마다 위에 점) | `mark`: `dot` `circle` `triangle`. `below`: 아래에. `size`, `gap` |
| `box` | 네모 상자 | `pad`(기본 1.5), `radius`(둥근 모서리), `fill`, `style` |

겹줄·물결 아래에 주석을 달 때는 주석에 `dy: 2`를 준다.

## 도형

`circle`(동그라미) `triangle`(세모) `square`(네모) `diamond`(마름모) `star`(별) `check`(✓) `cross`(✗). `{"type": "shape", "shape": "circle"}`로 써도 같다.

쓰는 법이 두 가지다.

```json
{"type": "circle", "find": "보름달", "color": "red"}
{"type": "triangle", "at": [150, 300], "size": 13, "angle": 180, "fill": true}
{"type": "circle", "at": {"find": "달빛이", "at": "left", "dx": -10}, "size": 12, "fill": true, "text": "1"}
```

- **구절을 두르기**: `find`를 주면 그 구절을 둘러싼다. `pad`로 여유, 동그라미는 `round: true`면 정원(기본은 타원).
- **작은 기호로 찍기**: `at`(가운데 점)과 `size`(지름)를 준다. 줄 머리의 번호 동그라미, ▲▼ 표시, 범례 등에 쓴다.
- `angle`: 회전(도). 세모는 0=위 ▲, 180=아래 ▼, 90=왼쪽 ◀, 270=오른쪽 ▶.
- `text`: 도형 한가운데에 쓰는 글자(㉠, 1, A 등). 채운 도형이면 흰 글자.

## note — 색 글씨 주석

```json
{"type": "note", "text": "이유", "at": {"find": "달빛이 너무 환해서", "at": "bottom-center"}}
{"type": "note", "marker": true, "text": "1행~2행: 요약", "at": {"find": "저뭅니다", "at": "right", "dx": 14}}
```

글은 `at`이 가리키는 쪽에 **붙어서** 놓인다: `bottom-left`면 구절 아래에 왼쪽을 맞춰, `bottom-center`면 아래 가운데, `right`면 오른쪽에 세로 가운데, `top-*`이면 위. `[x, y]`로 주면 그 점이 글의 왼쪽 위.

`size`(기본 8.5), `marker`(앞에 ▶), `\n`으로 줄 바꿈, `max_width`(자동 줄 나눔), `gap`(기준에서 띄는 거리, 기본 3), `bold`, `rotate`(회전 각도, 90이면 아래에서 위로 읽는 세로 글씨), `frame: true`(둥근 테두리 상자, `fill`·`radius`·`text_color`와 함께), `line_align`(여러 줄의 줄 맞춤), `font`.

## bracket — 묶음선

```json
{"type": "bracket", "side": "right", "from": "망초 꽃까지", "to": "들판 한쪽이", "text": "시간적 배경: 보름밤\n공간적 배경: 들판"}
{"type": "bracket", "side": "left", "from": "둥글게 살지 못한", "to": "무엇엔가 찔려 본", "gap": 10, "depth": 10, "text": "대비"}
{"type": "bracket", "side": "bottom", "from": "달 보고 자꾸", "to": "절을 합니다", "text": "기원"}
```

- `side`: `right`·`left`는 **여러 줄**을 옆에서 묶는다(첫 줄 세로 가운데 ~ 끝 줄 세로 가운데). `top`·`bottom`은 **한 줄 안의 구절**을 위나 아래에서 묶는다.
- `shape`: `square`(꺾쇠, 기본) `curly`(중괄호 `}`) `round`(둥근 괄호 `)`).
- 옆 묶음의 세로선 위치는 그 사이 본문 줄들의 가장 바깥 글자에서 `gap`+`depth`만큼 떨어진 곳으로 자동 결정되어 글자를 가로지르지 않는다. 직접 정하려면 `x`(위·아래 묶음은 `y`).
- `depth`(꺾인 길이), `gap`, `text`(가운데에 붙는 설명), `nub`(설명 쪽 짧은 돌기, 0이면 없음), `span: "full"`(첫 줄 위 ~ 끝 줄 아래 전체).

## arrow / line — 화살표 / 선

끝점을 정하는 방법이 세 가지다.

```json
{"type": "arrow", "from": {"find": "달빛이 너무 환해서", "at": "bottom-right", "dy": 2},
 "to": {"find": "어둠을 내려놓았습니다", "at": "top-center", "dy": -2}}
{"type": "arrow", "from": {"find": "보름달", "at": "right", "dx": 3}, "angle": 30, "length": 40}
{"type": "arrow", "at": [300, 400], "dir": "left", "length": 24}
```

1. **`from` + `to`**: 두 점을 잇는다. `at` 없이 구절이나 `ref`만 주면 서로를 향한 가장자리를 자동으로 골라 잇는다(관계도에서 편하다).
2. **`from` + 방향 + `length`**: 시작점에서 지정한 방향으로 `length`만큼.
3. **`at` + 방향 + `length`**: `at`을 한가운데로 하는 화살표.

방향은 `angle`(0~360도 자유) 또는 `dir`(`right` `left` `up` `down` `up-right` `up-left` `down-right` `down-left`).

| 항목 | 뜻 |
|---|---|
| `head` | `end`(arrow 기본) `start` `both`(양쪽 ↔) `none`(line 기본) |
| `head_style` | `fill`(채운 세모, 기본) `open`(열린 ＞) `dot`(점) `bar`(막대) |
| `head_size` | 화살촉 크기(기본 4.5) |
| `curve` | 곡선. 숫자는 휘는 정도(pt). 양수면 진행 방향의 왼쪽, 음수면 오른쪽으로 볼록 |
| `via` | 꺾은선. `"h"` 가로 먼저, `"v"` 세로 먼저 |
| `block` | `true`면 굵은 화살표(⇨). `thickness`(기본 7), `fill: true`면 진하게 |
| `double_line` | 두 줄 선(＝) |
| `shorten` | 양 끝을 그만큼 줄임 |
| `text`, `text_at` | 선 가운데에 붙는 글. 가로에 가까우면 위, 세로에 가까우면 오른쪽이 기본 |

끝점은 글자에서 2~3pt 떼어야(`dx`·`dy`) 화살촉이 글자를 덮지 않는다.

## table — 표

```json
{"type": "table", "x": 60, "y": 330, "width": 475, "title": "갈등 구조", "cols": [1.1, 2, 2, 2],
 "header_row": true, "header_col": true,
 "rows": [
   ["구분", "인물 A", "인물 B", "의미"],
   ["가치관", "전통 질서 중시", "근대적 합리 추구", {"text": "두 인물의 대립은…", "rowspan": 2}],
   ["태도", "체념과 순응", "저항과 모색"],
   ["결말", {"text": "열린 결말", "colspan": 2, "fill": "lightyellow"}, {"text": "여운", "align": "center", "color": "red"}]
 ]}
```

- 칸은 문자열이거나, 꾸밈이 필요하면 객체다: `text`, `colspan`·`rowspan`(칸 합치기), `fill`, `color`, `align`(`left` `center` `right`), `valign`(`top` `center` `bottom`), `bold`, `head`(머리 칸 여부 직접 지정), `size`, `diagonal`(대각선).
- 합친 칸이 차지한 자리는 그 뒤 행에서 **건너뛰고** 적는다(위 보기의 셋째 행은 칸이 3개).
- 칸 높이는 글 길이에 맞춰 자동. 긴 글은 폭에 맞춰 줄을 나누고, `①`·`-`·`1.` 같은 머리표가 있으면 둘째 줄부터 내어 쓴다.
- `cols`: 열 폭 비율. 2열 기본은 `[0.2, 0.8]`. `aligns`: 열별 맞춤.
- `header_col`: 첫 열을 머리 칸(색 바탕·굵게·가운데)으로. 2열이면 기본 켜짐. `header_row`: 첫 행을 머리 칸으로.
- `radius`: 모서리 둥글기(기본 5, 0이면 직각). `title`: 왼쪽 위 꼬리표.
- 선: `line_width`, `border: false`(바깥 테두리 없음), `inner: false`(안쪽 선 없음), `row_lines`·`col_lines`(가로선·세로선만 따로), `inner_style`·`border_style`(`dash` `dot`).
- `size`(기본 9.5), `pad`(칸 안 여백, 기본 5), `min_row`(최소 행 높이), `wrap`(`char` 기본 / `word`), `color`(선), `header_fill`, `title_fill`, `text_color`.
- 실행 결과의 `rect` 넷째 값이 표의 아래 끝 y다.

자주 쓰는 표: 작품 개관(2열), 대비 표(`header_row`), 인물·갈등 정리(`header_row`+`header_col`), 시어·소재의 의미(3열), 구성 단계(`colspan`으로 묶기), 선지 판단표(칸 `color`로 ○× 강조).

## textbox / flow — 글상자와 흐름도

```json
{"type": "textbox", "id": "a", "x": 80, "y": 640, "width": 90, "title": "나", "text": "서술자, 관찰자"}
{"type": "flow", "id": "f", "x": 60, "y": 488, "width": 475,
 "items": [{"title": "기", "text": "이별의 상황 가정"}, {"title": "승", "text": "임에 대한 축복"}, "전", "결"],
 "labels": ["심화", "", "전환"]}
```

**textbox**: 둥근 글상자 하나. `x`·`y`(왼쪽 위) 또는 `at`(가운데 점), `width`, `text`, `title`(위쪽 머리 띠), `align`(기본 가운데), `fill`, `radius`(기본 5, 크게 주면 알약 모양), `style`(`dash` `dot`), `border: false`, `height`(최소 높이), `size`, `pad`.

**flow**: 상자를 늘어놓고 화살표로 잇는다. 시상 전개, 구성 단계, 사건 순서에 쓴다.
- `direction`: `h`(가로, 기본) / `v`(세로). 가로는 `width`를 상자 수로 나누고 높이를 맞춘다.
- `connector`: `arrow`(기본) `both`(↔) `line` `block`(⇨) `none`. `labels`: 화살표마다 붙는 글.
- `gap`(상자 사이), `connector_style`(화살표 꾸밈 객체), 그 밖의 상자 꾸밈은 textbox와 같고 항목별로도 줄 수 있다.

**관계도**는 글상자에 `id`를 붙여 배치한 다음 `arrow`의 `from`/`to`에 `{"ref": "id"}`만 주면 된다. 가장자리가 자동으로 이어진다. 관계 이름은 `text`, 쌍방은 `head: "both"`, 대립은 `color: "red"`, 약한 관계는 `style: "dot"`, 겹치는 선은 `curve`로 휜다.

## 실행 결과 읽기

`render`는 `output`, `previews`(확인 그림 경로), `items`(표시별 쪽과 차지한 영역)를 출력한다. `warning: 쪽 밖으로 나감`이 있으면 좌표를 고친다. 명세가 틀리면 `명세 오류: marks[3] (underline): …`처럼 몇 번째 표시가 왜 틀렸는지 알리고 아무것도 저장하지 않는다.
