# 색 조합 세트

색을 어떻게 잡고 화면에 어떻게 배정하는지를 다룹니다. 절차와 원리를 먼저 읽고, 팔레트 세트에서 실제 색상값과 명도 대비를 확인한 뒤, 상황별 권고에서 만들려는 제품에 맞는 방향을 고르세요. 팔레트의 색상값은 출처에 있는 값 그대로입니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `color.html`을 엽니다.

전체 266개 항목이 아래 21개 유형으로 나뉘어 있습니다.

- 1. 색 세트를 잡는 절차: 10개
- 2. 색 관계(배색) 유형: 10개
- 3. 대비의 종류: 12개
- 4. 색 스케일을 만드는 시스템: 10개
- 5. 역할별 색 배정: 24개
- 6. 세트를 화면에 적용하는 법: 15개
- 7. 팔레트 세트 — 무채색+강조색: 27개
- 7. 팔레트 세트 — 단색: 7개
- 7. 팔레트 세트 — 유사색: 9개
- 7. 팔레트 세트 — 보색: 5개
- 7. 팔레트 세트 — 분할 보색: 5개
- 7. 팔레트 세트 — 삼각: 6개
- 7. 팔레트 세트 — 중성색 기반 다색: 5개
- 7. 팔레트 세트 — 데이터 시각화용 범주형: 7개
- 7. 팔레트 세트 — 관계 분류 없음: 1개
- 8. 조합 유형별 어울리는 상황: 14개
- 9. 업종·제품 유형별 색 방향: 17개
- 10. 화면·맥락별 권고: 14개
- 11. 문화권별 색 의미: 10개
- 12. 접근성 관점의 색 조합: 10개
- 13. 색 연구: 48개

## 1. 색 세트를 잡는 절차 (10개)

### 1단계 — 기준 정하기와 브랜드 색 분석

목표 기준(WCAG 2.2 AA를 최소로, 본문은 AAA 7:1 목표 여부)과 지원 모드(라이트·다크·고대비)를 먼저 정한다. 브랜드 색 1개를 OKLCH(또는 HCT)로 바꿔 명도·채도·색상각을 읽는다. 명도가 중간이면 흰 글자와 검정 글자 어느 쪽도 4.5:1이 안 나올 수 있으니 미리 확인한다.

통과 기준: 브랜드 색 위 흰 글자 또는 검정 글자 중 하나가 4.5:1 이상인가. 아니면 브랜드 색은 로고·장식용으로 두고, 버튼용으로 한 단계 진하거나 밝은 색을 따로 둔다.

쓰는 도구:

- [OKLCH Color Picker & Converter](https://oklch.com/)
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)

### 2단계 — 중성색 스케일 만들기

배경·표면·테두리·텍스트를 모두 맡을 회색 스케일을 10~12단계로 만든다. 브랜드 색상각을 아주 낮은 채도로 섞은 회색(Radix의 slate–blue, sand–yellow 짝처럼)을 쓸지, 순수 회색을 쓸지 정한다. 단계마다 용도를 미리 적는다(Radix: 1–2 배경, 3–5 컴포넌트 배경, 6–8 테두리, 11–12 텍스트).

통과 기준: 가장 진한 단계가 1·2단계 배경 위에서 7:1 이상(본문), 보조 텍스트 단계가 4.5:1 이상, 컨트롤 테두리 단계가 3:1 이상. Radix 기준이면 11단계 Lc 60, 12단계 Lc 90. Primer 기준이면 9단계가 0–4단계 배경 위 텍스트 최소.

쓰는 도구:

- [Radix Colors — Custom palette](https://www.radix-ui.com/colors/custom)
- [Leonardo](https://leonardocolor.io/theme.html)

### 3단계 — 주요 색 스케일 만들기

브랜드 색을 스케일의 '단색' 단계(Radix 9, Material 톤 40, Tailwind 500~600 부근)에 놓고, 색상각을 유지한 채 명도만 바꿔 나머지 단계를 만든다. 노랑·초록처럼 밝은 색상은 높은 명도에서만 높은 채도가 나오므로 단계마다 채도를 색역 안으로 줄인다.

통과 기준: 단색 단계 위 글자(on-primary)가 4.5:1 이상. HCT를 쓰면 단색 톤과 글자 톤 차가 50 이상. 단색 단계와 배경의 대비가 3:1 이상(버튼 외곽이 컨트롤 경계 역할을 할 때).

쓰는 도구:

- [Material Theme Builder](https://material-foundation.github.io/material-theme-builder/)
- [@adobe/leonardo-contrast-colors](https://github.com/adobe/leonardo/tree/main/packages/contrast-colors)

### 4단계 — 의미 색 스케일 만들기

오류·경고·성공·정보 스케일을 하나씩 만든다(기성 스케일을 가져와도 된다). 주요 색과 색상이 겹치는 의미 색은 다른 계열로 바꾸거나 별칭으로 나눈다. 필요하면 harmonize로 주요 색 쪽으로 최대 15° 돌린다.

통과 기준: 의미 색마다 배너 배경 위 텍스트 4.5:1, 아이콘·채운 버튼 3:1 이상, 채운 버튼 위 글자 4.5:1 이상. 경고 노랑은 어두운 글자로 검사한다. 색 외 단서(아이콘·문구)가 붙어 있는가(1.4.1).

쓰는 도구:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)
- [USWDS state tokens](https://designsystem.digital.gov/design-tokens/color/state-tokens/)

### 5단계 — 역할 배정(의미 토큰 만들기)

roles 목록의 역할마다 의미 토큰을 만들고 원시 단계를 가리키게 한다. 배경 토큰마다 짝 글자 토큰을 하나로 정한다. 이름 체계는 '속성-역할-강도-상태' 한 가지로 고정한다.

통과 기준: 컴포넌트 코드에 원시 토큰 참조가 0개(린트로 검사). 모든 배경 토큰에 짝 글자 토큰이 정해져 있다. 같은 색이 두 의미(예: 링크와 장식 텍스트)로 쓰이지 않는다.

쓰는 도구:

- [Design Tokens Format (W3C Community Group draft)](https://www.designtokens.org/tr/drafts/format/)

### 6단계 — 상태 색과 포커스 링

호버·눌림·선택·비활성·포커스를 단계 이동(Radix 3/4/5, 9/10, Carbon 반 단계·한 단계·두 단계)이나 반투명 층(호버 8%, 눌림 12%)으로 정한다. 포커스 링 색은 주요 색 버튼과 모든 표면 위에서 보이는 색 하나로 고른다.

통과 기준: 선택·켜짐 상태 표시가 인접 색과 3:1(1.4.11). 포커스 링이 모든 배경·표면·주요 버튼 위에서 3:1. AAA를 노리면 2 CSS px 둘레 넓이 이상 + 포커스 전후 3:1 변화(2.4.13). 비활성은 WCAG 예외지만 APCA Lc 30 이상.

쓰는 도구:

- [Chrome DevTools — Contrast ratio](https://developer.chrome.com/docs/devtools/accessibility/contrast)

### 7단계 — 대비 검사(짝 목록 전체)

배경 × 글자, 배경 × 테두리, 배경 × 포커스 링 짝을 모두 표로 뽑아 대비를 계산한다. 표면 단계가 여럿이면 가장 불리한 표면(라이트에서 가장 어두운 표면, 다크에서 가장 밝은 표면) 위에서 잰다. 반투명 색은 합성 후 색으로 잰다.

통과 기준: 텍스트 4.5:1(큰 텍스트 3:1), 비텍스트 3:1, 반올림 없음. 보조 지표로 APCA Lc 기록(본문 단락은 Lc 75가 최소, Lc 90이 권장).

쓰는 도구:

- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [APCA Contrast Calculator](https://apcacontrast.com/)

### 8단계 — 다크 모드 대응

같은 의미 토큰에 다크 값을 배정한다. 톤을 대칭으로 옮기고(Material: 40↔80, 90↔30, 98↔6), 배경은 짙은 회색, 표면은 높을수록 밝게 한다. 주요 색이 다크 배경에서 너무 눈부시면 채도를 한 곳에서 조절한다. 이미지·아이콘의 모드별 처리도 이 단계에서 한다.

통과 기준: 7단계의 짝 목록을 다크 값으로 다시 검사해 같은 기준을 통과한다. 층마다 배경과 구분되는가(Carbon: 층마다 한 단계). 대비 높이기를 켠 상태에서도 확인한다(Apple).

쓰는 도구:

- [Chrome DevTools — Emulate CSS media features](https://developer.chrome.com/docs/devtools/rendering/emulate-css)
- [Material Theme Builder](https://material-foundation.github.io/material-theme-builder/)

### 9단계 — 고대비·강제 색 모드 점검

`prefers-contrast: more`에서 보조 텍스트·테두리를 한 단계씩 진하게 하는 값을 둔다. `forced-colors: active`에서 그림자로만 만든 경계, 배경색으로만 표시한 선택 상태가 사라지지 않는지 본다.

통과 기준: 고대비 값에서 텍스트·대화형 요소 7:1 목표(Primer 고대비 테마 기준). 강제 색 모드에서 버튼·카드·입력창의 경계와 포커스 링이 보이고, 선택 상태가 Highlight 등 시스템 색으로 구분된다.

쓰는 도구:

- [Chrome DevTools — Emulate CSS media features (prefers-contrast, forced-colors)](https://developer.chrome.com/docs/devtools/rendering/emulate-css)
- [MDN — forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)

### 10단계 — 색각 이상·흑백 점검과 차트 팔레트

화면을 흑백으로 보고 의미(오류, 선택, 링크, 차트 계열)가 남는지 확인한다. 차트용 범주형·순차형·발산형 팔레트를 UI 토큰과 따로 정한다.

통과 기준: 흑백에서도 상태와 링크를 구분할 수 있다(색 외 단서 존재). 차트 범주색은 Okabe–Ito처럼 색각 이상 안전 세트이거나, 무늬·직접 라벨이 함께 있다. 순차형은 다크 모드에서 순서를 뒤집었다(Carbon).

쓰는 도구:

- [ColorBrewer](https://colorbrewer2.org/)
- [Okabe & Ito — Color Universal Design](https://jfly.uni-koeln.de/color/)
- [Carbon — Data visualization color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)


## 2. 색 관계(배색) 유형 (10개)

### 단색 배색

Monochromatic

분류: 색상 하나(색상 차 0°)에 명도·채도만 바꾼 색들. 디자인 시스템에서 말하는 '색 스케일'(Radix 12단계, Tailwind 50~950, Material 톤 0~100)이 곧 단색 배색이다.

색상 차이가 없어 차분하고 정돈된 인상을 준다. Wikipedia는 색상 대비가 없어 '더 은은하고 평온하다'고 설명한다.

UI에서 어울리는 쓰임: 브랜드 색 하나의 스케일로 배경(밝은 단계)·테두리(중간 단계)·버튼(진한 단계)·텍스트(가장 진한 단계)를 모두 채우는 기본 골격. 순차형 차트(값의 크고 작음)에도 단색 스케일을 쓴다.

흔한 실패: 명도 차가 작은 단계끼리 텍스트와 배경으로 짝지으면 대비가 모자란다. 색상이 하나뿐이라 오류·성공 같은 의미 색을 따로 들이지 않으면 상태를 구분할 수 없다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)
- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)

### 유사색 배색

Analogous

분류: 색상환에서 이웃한 색. 기준 색과 30°, 330°(즉 ±30°) 떨어진 세 색이 대표 조합이다.

온도(따뜻함·차가움)가 한쪽으로 모여 통일감 있고 '풍부한 반(半)단색' 느낌을 준다. 대신 보색 배색보다 대비와 생동감이 약하다.

UI에서 어울리는 쓰임: 일러스트·히어로 배경·그라디언트처럼 넓은 면을 부드럽게 채울 때, 브랜드 색과 그 옆 색으로 보조 색을 만들 때 쓴다.

흔한 실패: 유사색끼리는 색상 차가 작아 버튼과 배경, 차트 계열처럼 '구분'이 필요한 곳에 쓰면 서로 섞여 보인다. 구분이 필요하면 명도 차를 따로 벌려야 한다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)

### 보색 배색

Complementary

분류: 색상환의 정반대(색상 차 180°). 섞으면 회색이 되는 두 색이다.

채도가 높은 보색끼리는 색 대비가 가장 크다. 강하고 활기차지만 오래 보면 피곤하다.

UI에서 어울리는 쓰임: 화면 대부분을 한 색 계열로 두고, 시선을 모아야 하는 한 곳(주요 CTA, 알림 배지)에만 반대 색을 쓴다. 발산형 차트의 양 끝(예: 빨강–청록)도 보색 쌍을 쓴다.

흔한 실패: 같은 명도·높은 채도의 보색을 텍스트와 배경으로 겹치면 경계가 떨려 보이고 읽기 어렵다. WCAG 대비는 색상이 아니라 휘도로 계산하므로, 보색이라도 명도가 비슷하면 대비 기준을 통과하지 못한다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)
- [W3C — Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [Carbon — Data visualization color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)

### 분할 보색 배색

Split-complementary

분류: 기준 색 + 기준에서 150°, 210° 떨어진 두 색(보색의 양옆).

보색 배색만큼 대비가 뚜렷하지만 긴장감은 덜하다.

UI에서 어울리는 쓰임: 주요 색 하나와, 보조 색·강조 색 두 개가 필요한 마케팅 페이지나 일러스트. 두 보조 색 중 하나는 면적을 아주 작게 쓴다.

흔한 실패: 세 색을 비슷한 면적으로 나눠 쓰면 어느 색이 주인지 알 수 없다. 의미 색(빨강·초록)과 색상이 겹치면 장식 색이 오류·성공으로 오해된다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)

### 삼각 배색

Triadic

분류: 기준 색 + 120°, 240° 떨어진 두 색. 색상환을 삼등분한다.

대비가 뚜렷하면서도 균형 잡히고 색이 풍부하다.

UI에서 어울리는 쓰임: Material 3의 primary·secondary·tertiary처럼 서로 다른 역할의 강조 색 세 개를 둘 때 출발점으로 삼을 수 있다. 어린이·게임·엔터테인먼트처럼 다채로움이 장점인 화면.

흔한 실패: 세 색 모두 높은 채도로 넓게 쓰면 산만하다. 한 색을 주조로 두고 나머지 둘은 채도나 면적을 줄인다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)
- [Android Developers — Material Design 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)

### 사각 배색(직사각·정사각)

Tetradic (rectangle, square)

분류: 보색 쌍 두 개. 직사각은 기준 색 + 60°, 180°, 240°, 정사각은 기준 색 + 90° 간격 세 색.

색이 가장 많고 화려하다. Wikipedia는 '조화시키기 어렵고, 한 색이 주도하거나 나머지를 누그러뜨려야 한다'고 쓴다.

UI에서 어울리는 쓰임: UI 크롬(버튼·내비게이션)보다는 범주형 차트·태그·라벨 색처럼 여러 범주를 구분해야 하는 곳에서 색상 후보를 고를 때 쓴다.

흔한 실패: 네 색을 같은 비중으로 쓰기. 범주 구분용이라도 명도가 비슷한 색끼리 이웃하면 색각 이상 사용자에게는 같은 색으로 보인다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)

### 무채색 + 강조색 하나

Achromatic with a single accent

분류: 채도가 거의 0인 흰색·회색·검정 위에 색상 하나만 쓴다(색상 관계는 강조색 하나뿐).

콘텐츠가 앞에 나서고 UI는 물러난다. 강조색이 드물게 나와서 눈에 확 띈다.

UI에서 어울리는 쓰임: 업무용 도구·문서·쇼핑처럼 콘텐츠가 주인공인 화면. Apple HIG는 콘텐츠가 주로 단색인 앱이라면 브랜드 색을 앱 accent color로 쓰는 것이 효과적이라고 하고, 색은 상태 표시나 주요 동작처럼 강조가 꼭 필요한 요소에만 아껴 쓰라고 한다. 여러 컨트롤의 배경에 색을 칠하지 말라고도 한다.

흔한 실패: 강조색을 링크·버튼·장식 텍스트에 모두 쓰면 '눌리는 것'과 '그냥 색 있는 글자'를 구분할 수 없다(Apple: 같은 색을 다른 뜻으로 쓰지 말 것). 회색 단계만으로 보조 텍스트를 만들다 대비 4.5:1 밑으로 떨어뜨리는 실수가 흔하다.

출처:

- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [Wikipedia — Color scheme (Achromatic)](https://en.wikipedia.org/wiki/Color_scheme)

### 색이 섞인 중성색 기반

Tinted neutrals

분류: 회색 스케일에 주요 색의 색상을 아주 약하게(낮은 채도로) 섞는다. 색상 차는 거의 0°, 채도만 낮다.

순수한 회색보다 따뜻하거나 차가운 기운이 돌아, 주요 색과 회색이 한 세트처럼 보인다.

UI에서 어울리는 쓰임: Radix는 중립적인 인상이면 `gray`를, 더 색감 있는 인상이면 강조색 색상에 가까운 회색을 고르라고 한다. 짝: mauve–purple, slate–blue, sage–green, olive–lime, sand–yellow. 배경·표면·테두리·본문 텍스트가 이 중성색 스케일에서 나온다.

흔한 실패: 회색에 색을 너무 많이 섞으면 '회색'이 아니라 연한 주요 색이 되어, 강조 배경(선택 상태 등)과 구분되지 않는다.

출처:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)

### 웜/쿨 대비 배색

Warm–cool contrast (accented analogous)

분류: 따뜻한 색(빨강~노랑 쪽)과 차가운 색(초록~파랑~보라 쪽)을 맞세운다. Wikipedia의 '강조 유사색' 배색은 차가운 유사색 팔레트에 따뜻한 강조색 하나(또는 그 반대)를 넣는다.

따뜻한 색은 앞으로 나오고 차가운 색은 물러나 보여, 같은 명도라도 앞뒤 구분이 생긴다.

UI에서 어울리는 쓰임: 차가운 계열 UI(파랑·회색) 위의 주황 CTA, 따뜻한 계열 브랜드 위의 청록 링크. 차트에서는 Okabe·Ito가 '따뜻한 색과 차가운 색을 번갈아 쓰라'고 권한다.

흔한 실패: 따뜻한 색 둘(또는 차가운 색 둘)을 이웃시킬 때는 명도나 채도 차를 뚜렷하게 두라고 Okabe·Ito는 권한다. 빨강–초록 쌍은 웜/쿨 대비처럼 보여도 적록 색각 이상에서는 구분되지 않는다.

출처:

- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)
- [Okabe & Ito — Color Universal Design](https://jfly.uni-koeln.de/color/)

### 하모나이즈(의미 색을 주요 색 쪽으로 기울이기)

Harmonize (hue shift toward source color)

분류: 오류·성공 같은 고정 색의 색상을 주요 색 쪽으로 돌린다. Material Color Utilities의 `Blend.harmonize`는 두 색의 색상 차의 절반만큼, 최대 15°까지 돌리고 채도·톤은 그대로 둔다.

빨강은 여전히 빨강으로 읽히면서도 브랜드 색과 같은 세트처럼 보인다.

UI에서 어울리는 쓰임: 브랜드 색이 바뀌어도(다이내믹 컬러, 멀티 브랜드) 의미 색이 함께 어울리게 할 때.

흔한 실패: 15°보다 크게 돌리면 의미가 바뀐다(빨강이 주황으로 보여 경고와 혼동). 톤이 그대로라 대비는 유지되지만, 돌린 뒤 대비 검사는 다시 한다.

출처:

- [material-color-utilities — blend.ts (harmonize)](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/blend/blend.ts)


## 3. 대비의 종류 (12개)

### 명도 대비

Contrast of value (light–dark)

분류: WCAG 2: 텍스트 4.5:1, 큰 텍스트·비텍스트 3:1. HCT 톤 차 40 이상 → 3:1 이상, 50 이상 → 4.5:1 이상.

밝은 색과 어두운 색을 나란히 둘 때 생기는 대비. Itten의 7가지 대비 중 하나이며, 읽기 쉬움을 가장 크게 좌우한다.

UI에서 쓰는 법: 텍스트·아이콘·컨트롤 테두리가 배경에서 떨어져 보이게 하는 기본 수단. WCAG 2 대비 비율은 상대 휘도로 계산하며, W3C는 '색상과 채도는 읽기 성능에 거의 영향이 없다'고 설명한다. 그래서 스케일 단계(명도) 차이로 대비를 관리하는 규칙(Carbon 단계 수, USWDS magic number, Material 톤 차)이 성립한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [W3C — Understanding SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [material-color-utilities — hct.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/hct/hct.ts)

### 색상 대비

Contrast of hue

서로 다른 색상(빨강·파랑·노랑 등)을 나란히 둘 때의 대비.

UI에서 쓰는 법: 범주를 구분할 때(차트 계열, 태그, 사용자 아바타 색) 쓴다. 단, 색상 차만으로는 WCAG 대비를 얻지 못하므로 텍스트 가독성에는 기대지 않는다. ColorBrewer는 범주형 스킴을 '색상 차이로 범주를 나누고 명도 차이는 작게' 만든다고 설명한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [ColorBrewer — Scheme types](https://colorbrewer2.org/learnmore/schemes_full.html)

### 채도 대비

Contrast of saturation

선명한 색과 탁한 색(회색이 섞인 색)을 나란히 둘 때의 대비. 같은 색상이라도 채도가 높은 쪽이 앞으로 나와 보인다.

UI에서 쓰는 법: 주요 버튼은 채도가 가장 높은 단계(Radix 9단계는 스케일에서 채도가 가장 높고 흰색·검정이 가장 적게 섞인 단계), 배경·비활성은 채도를 낮춘 단계로 위계를 만든다. ColorBrewer의 Accent 스킴은 작은 범주나 중요한 범주를 더 선명한 색으로 강조한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
- [ColorBrewer — Scheme types](https://colorbrewer2.org/learnmore/schemes_full.html)

### 한난 대비

Contrast of temperature (warm–cool)

따뜻한 색과 차가운 색의 대비.

UI에서 쓰는 법: 차가운 계열 화면에서 따뜻한 CTA가 튀어나와 보이게 할 때, 차트에서 이웃 계열을 구분할 때. Okabe·Ito는 따뜻한 색과 차가운 색을 번갈아 배치하라고 권한다. Carbon의 발산형 팔레트 1(빨강–청록)은 '온도와 자연스럽게 연결되어' 덥고 추운 데이터에 쓰라고 한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [Okabe & Ito — Color Universal Design](https://jfly.uni-koeln.de/color/)
- [Carbon — Data visualization color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)

### 보색 대비

Complementary contrast

보색 쌍을 나란히 둘 때 서로를 더 선명하게 보이게 하는 대비. Itten은 섞으면 회색이 되는 '중화'로 설명한다.

UI에서 쓰는 법: 한 곳만 강하게 강조할 때. 넓은 면적에 쓰지 않고, 강조 대상이 텍스트라면 명도 차도 함께 확보한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [Wikipedia — Color scheme](https://en.wikipedia.org/wiki/Color_scheme)

### 동시 대비

Simultaneous contrast

같은 색이 둘러싼 배경에 따라 다르게 보이는 현상(Chevreul). 회색이 파란 배경 위에서는 노르스름해 보이는 식이다.

UI에서 쓰는 법: 같은 토큰 값도 놓이는 배경(표면 단계, 이미지, 반투명 재질)에 따라 달라 보인다. Apple HIG는 아트워크와 반투명 요소가 주변 색에 영향을 주므로, 툴바 같은 반투명 요소 뒤·위의 색을 따로 확인하라고 한다. 색 견본 한 장이 아니라 실제 화면 맥락에서 색을 검토한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 면적 대비

Contrast of extension (proportion)

분류: 60/30/10은 USWDS가 '대략'이라고 쓴 경험칙이며, 효과를 실험으로 보인 수치가 아니다.

색이 차지하는 면적의 비율이 만드는 대비(Goethe). 작은 면적의 강한 색은 큰 면적의 약한 색과 균형을 이룬다.

UI에서 쓰는 법: 강조색을 작은 면적에만 쓰면 그 색이 드물어서 눈에 띈다. USWDS는 primary·secondary·accent 계열을 '대략 60/30/10'으로 나누라고 하며, 이 비율은 base(중성색) 이외의 색에 대한 것이라고 적는다. Apple은 색을 굵은 텍스트와 넓은 면에 쓰라고(visionOS) 하고, 얇은 텍스트·작은 면적의 색은 알아보기 어렵다고 한다.

출처:

- [Wikipedia — Johannes Itten](https://en.wikipedia.org/wiki/Johannes_Itten)
- [USWDS — Theme color tokens](https://designsystem.digital.gov/design-tokens/color/theme-tokens/)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### WCAG 텍스트 대비(1.4.3 AA · 1.4.6 AAA)

WCAG 2.2 SC 1.4.3 Contrast (Minimum), SC 1.4.6 Contrast (Enhanced)

분류: AA: 일반 4.5:1, 큰 텍스트 3:1. AAA: 일반 7:1, 큰 텍스트 4.5:1. Apple은 최소 4.5:1, 직접 정한 색은 특히 작은 텍스트에서 7:1을 목표로 하라고 권한다.

텍스트와 텍스트 이미지가 배경과 갖는 상대 휘도 대비 비율(1:1~21:1). 4.5:1은 시력 약 20/40, 7:1은 약 20/80 수준의 대비 감도 저하를 보완하려고 고른 값이다.

UI에서 쓰는 법: 본문·보조 텍스트·플레이스홀더·버튼 라벨 모두 대상이다. 계산 값은 반올림하지 않는다(4.499:1은 4.5:1 미달). 큰 텍스트는 18pt(약 24px) 이상 또는 14pt(약 18.5px) 이상 굵게. 예외: 비활성 UI 컴포넌트의 텍스트, 순수 장식, 로고·브랜드 이름.

출처:

- [W3C — Understanding SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [W3C — Understanding SC 1.4.6](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)
- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)

### WCAG 비텍스트 대비(1.4.11 AA)

WCAG 2.2 SC 1.4.11 Non-text Contrast

분류: 3:1(2.999:1은 미달).

컨트롤을 알아보고 조작하는 데 필요한 시각 정보(입력창 테두리, 체크박스, 토글의 켜짐 상태, 포커스 표시)와 내용 이해에 필요한 그래픽 부분이 인접 색과 3:1 이상이어야 한다.

UI에서 쓰는 법: 입력창 테두리·체크박스 외곽선은 배경과 3:1. 선택·켜짐처럼 상태를 나타내는 색도 대상이다. 상태끼리(기본 vs 선택)는 서로 3:1일 필요는 없지만, 상태가 바뀌어도 인접 색과의 대비를 잃으면 안 된다. 호버는 포인터 위치가 1차 단서라서 3:1이 필요 없다. 예외: 비활성 컨트롤, 브라우저 기본 모양 그대로인 컨트롤, 로고·국기처럼 표현 자체가 본질인 그래픽.

출처:

- [W3C — Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

### 포커스 표시 대비(2.4.7 AA · 2.4.13 AAA)

Focus Visible, Focus Appearance

분류: 1.4.11: 3:1. 2.4.13: 2 CSS px 둘레 넓이 이상 + 전후 3:1.

2.4.7은 키보드 포커스가 보이기만 하면 되지만(AA), 포커스 표시는 대개 테두리·외곽선이라 1.4.11의 3:1도 함께 적용된다. 2.4.13(AAA)은 포커스 표시의 넓이와 변화량을 정한다.

UI에서 쓰는 법: 포커스 링 색은 주변 배경과 3:1 이상. AAA를 노리면 컴포넌트 둘레 2 CSS px 두께 이상의 넓이에서, 포커스 전후 같은 픽셀의 대비가 3:1 이상 바뀌어야 한다. Carbon은 라이트 테마에서 Blue 60 테두리, 다크 테마에서 흰색 테두리를 쓰고 3:1 통과를 필수로 둔다.

출처:

- [W3C — Understanding SC 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
- [W3C — Understanding SC 2.4.13](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)

### 링크와 주변 텍스트의 대비(1.4.1 A)

Use of Color — link vs. surrounding text

분류: 링크–주변 텍스트 3:1(G183).

1.4.1은 색을 정보 전달의 유일한 시각 수단으로 쓰지 말라는 기준이다. 밑줄 없이 색만으로 링크를 구분한다면, 명도 차로 3:1 이상 벌어져야 '추가 시각 단서'로 인정된다(기법 G183).

UI에서 쓰는 법: 본문 속 링크는 밑줄을 두는 것이 가장 쉽다. 밑줄을 뺀다면 링크 색과 주변 본문 색이 3:1, 링크 색과 배경이 4.5:1을 동시에 만족해야 하므로 고를 수 있는 색이 아주 좁아진다. 필수 입력·오류를 색으로만 표시하면 실패(F81)다.

출처:

- [W3C — Understanding SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

### APCA 지각 명도 대비

APCA (Accessible Perceptual Contrast Algorithm)

분류: Lc 90 본문 권장, 75 본문 최소(18px/400 이상), 60 본문 외 읽는 텍스트, 45 큰 제목, 30 플레이스홀더·비활성 최소, 15 비텍스트 최소.

글자 크기·굵기와 극성(밝은 배경의 어두운 글자인지 그 반대인지)을 반영해 Lc 값으로 대비를 계산하는 모델. 1차 산출에 단계별 Lc 표가 있다.

UI에서 쓰는 법: 현재 상태(2026-11 확인): WCAG 3.0 Working Draft(2026-09-10)는 '대비 알고리즘은 아직 정해지지 않았다'고 적고 APCA를 이름으로 언급하지 않는다. 텍스트 대비 요건은 '@@[contrast measure to be determined]'로 비어 있고, 크기·굵기 요소가 들어갈 것으로 가정만 한다. 따라서 법적·인증 판단은 WCAG 2.x 비율로 하고, APCA는 다크 모드 조정과 내부 품질 기준에 보조로 쓴다. Radix는 11·12단계를 같은 스케일 2단계 배경 위에서 Lc 60·Lc 90으로 보장한다고 밝힌다. Apple HIG 접근성 문서도 WCAG와 APCA를 대비 측정 표준으로 함께 소개한다.

출처:

- [W3C — WCAG 3.0 Working Draft (2026-09-10)](https://www.w3.org/TR/wcag-3.0/)
- [APCA — Why APCA](https://git.apcacontrast.com/documentation/WhyAPCA)
- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)


## 4. 색 스케일을 만드는 시스템 (10개)

### [HSL(한계)](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

색상(H)·채도(S)·명도(L) 원통 모델. sRGB를 단순 변환한 것이라 지각과 맞지 않는다.

규칙:

- L 값이 같아도 색상에 따라 실제 밝기가 다르다 — HSL은 모든 색상이 같은 최대 채도에 닿도록 색 공간을 비튼다(Evil Martians).
- 같은 +10% 명도 조정이 파랑과 보라에서 다른 결과를 낸다 — Sass `darken()` 류의 스케일 생성이 색상마다 고르지 않다.
- 오류 색을 만들려고 색상(H)만 바꾸면 명도가 함께 바뀌어 텍스트가 읽히지 않을 수 있다.
- Oklab 글은 HSV가 'D65 백색점 말고는 요구 조건을 하나도 충족하지 못한다'고 평가하고, 색상 그라디언트에서 노랑·마젠타·시안이 빨강·파랑보다 훨씬 밝아 보인다고 지적한다.
- 결론: 스케일을 만들거나 대비를 예측하는 데는 OKLCH·HCT를 쓰고, HSL은 이미 정한 값을 표기하는 용도로만 남긴다.

### [OKLab / OKLCH](https://bottosson.github.io/posts/oklab/)

Björn Ottosson이 2020-12-23에 발표한 지각 균일 색 공간 Oklab과 그 극좌표형 OKLCH(L 0~1, C 채도, H 색상각). CSS `oklch()`·`oklab()`으로 바로 쓴다.

규칙:

- CIELAB의 가장 큰 문제는 색상 예측, 특히 파랑이 흰색과 섞일 때 보라로 틀어지는 것이다. Oklab은 IPT 구조를 바탕으로 이를 줄이고 명도·채도 예측을 개선했다.
- L만 바꾸면 색상이 유지된다: `oklch(0.5 0.2 260)` → 호버 `oklch(0.6 0.2 260)`. Evil Martians는 호버에 L +0.1을 쓴다.
- Evil Martians: 'L≥87%인 배경은 모두 검정 텍스트와 대비가 좋다'. 단, OKLCH 명도만으로는 대비가 충분하지 않으므로 APCA 등으로 검사하라고 덧붙인다.
- 채도 C는 sRGB·P3 모두 0.37 미만. 색상각 기준점: 빨강 약 20, 노랑 약 90, 초록 약 140, 파랑 약 220, 보라 약 320.
- 색역 밖 값은 Chrome·Safari가 클리핑으로 처리해 색상이 틀어질 수 있으니 sRGB 값을 기본으로 두고 P3 값은 `@media (color-gamut: p3)` 안에 둔다(1차 산출 'Display P3' 항목 참고).
- Photoshop이 Oklab을 그라디언트 보간 기본값으로 쓴다고 2025년 서문에 적혀 있다.

### [Material 3 — HCT와 톤 팔레트](https://github.com/material-foundation/material-color-utilities)

HCT = CAM16의 색상(Hue)·채도(Chroma) + CIELAB L*의 톤(Tone 0~100). 키 색 5개(primary, secondary, tertiary, neutral, neutral variant) + error가 각각 톤 팔레트가 되고, Compose 문서 기준 팔레트마다 13개 톤을 컴포넌트에 쓴다.

규칙:

- 톤 차 40 이상이면 대비 3:1 이상, 50 이상이면 4.5:1 이상이 보장된다(hct.ts 주석). 톤이 L*라서 대비를 톤의 뺄셈으로 계산할 수 있다.
- 라이트/다크 톤 배정(color_spec_2021): primary 40/80, on-primary 100/20, primary-container 90/30, on-primary-container 30/90(theme_utils의 사용자 정의 색은 10/90), background·surface 98/6, on-surface 10/90, on-surface-variant 30/80, outline 50/60, outline-variant 80/30, inverse-surface 20/90.
- surface-container 단계(라이트, 기본 대비): lowest 100, low 96, container 94, high 92, highest 90. 다크: lowest 4, low 10, container 12, high 17, highest 22. surface-dim 87(라이트), surface-bright 24(다크).
- 대비 단계(contrast level −1, 0, 0.5, 1)마다 목표 대비가 바뀐다: on-surface 4.5→7→11→21(−1에서도 4.5), primary 3→4.5→7→7, outline 1.5→3→4.5→7.
- HCT로 표현할 수 없는 조합(예: 톤 100의 아주 진한 빨강)은 톤을 지키고 채도를 낮춰 표시 가능한 색으로 만든다.
- 다이내믹 컬러는 Android 12 이상에서 배경화면으로부터 색을 뽑는다. 생성은 Material Theme Builder 또는 material-color-utilities로 한다.

### [Radix Colors — 12단계 스케일](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)

색마다 12단계, 라이트·다크 스케일을 따로 제공(예: `blue.css`, `blue-dark.css`). 단계 번호가 곧 용도다.

규칙:

- 1–2 앱 배경·은은한 배경, 3–5 UI 요소 배경(3 기본, 4 호버, 5 눌림·선택), 6–8 테두리(6 비대화형 요소의 은은한 테두리, 7 대화형 요소 테두리, 8 더 강한 테두리·포커스 링), 9–10 단색 배경(9 기본, 10 호버), 11–12 텍스트(11 저대비, 12 고대비).
- 11·12단계는 같은 스케일 2단계 배경 위에서 APCA Lc 60·Lc 90을 보장한다.
- 9단계는 스케일에서 채도가 가장 높고 흰색·검정이 가장 적게 섞인 '가장 순수한' 단계다.
- 대부분 9단계는 흰 글자용이지만 Sky·Mint·Lime·Yellow·Amber의 9·10단계는 어두운 글자용으로 설계됐다.
- 투명 배경이 기본인 컴포넌트는 3단계를 호버로 쓴다.
- Radix 스케일은 수정해 쓰는 용도가 아니다. 브랜드 색은 Radix 회색·의미 색 옆에 직접 만든 스케일을 더한다(커스텀 생성기: radix-ui.com/colors/custom).

### [Tailwind CSS — 50~950](https://tailwindcss.com/docs/colors)

기본 팔레트 색마다 11단계(50, 100~900, 950). v4 기본값은 OKLCH로 정의된다(예: `--color-blue-500: oklch(62.3% 0.214 259.815);`).

규칙:

- 50이 가장 밝고 950이 가장 어둡다. 단계 번호 자체에는 대비 보장이 없으므로 짝마다 직접 검사한다.
- 색은 `--color-*` 네임스페이스의 CSS 변수로 노출되어 `var(--color-blue-500)`로 참조한다.
- `@theme { --color-midnight: #121063; }`로 색을 더하고, 같은 이름으로 기본값을 덮어쓰며, `--color-lime-*: initial;`로 지우고, `--color-*: initial;`로 팔레트 전체를 교체한다.
- 투명도는 `bg-black/75`, `bg-pink-500/[71.37%]`, `bg-cyan-400/(--my-alpha-value)`, CSS에서는 `--alpha(var(--color-gray-950) / 10%)`.
- black·white만 hex(`#000`, `#fff`)로 정의된다.

### [Adobe Leonardo — 대비 비율로 생성](https://github.com/adobe/leonardo/tree/main/packages/contrast-colors)

키 색(colorKeys)을 지정한 색 공간에서 보간해 명도 스케일을 만들고, 배경색에 대한 목표 대비 비율(ratios)에 맞는 색을 뽑는다. npm `@adobe/leonardo-contrast-colors`.

규칙:

- `new Color({ name, colorKeys, ratios: [3, 4.5] })`처럼 단계를 명도가 아니라 대비 비율로 정의한다. 배열이면 이름이 100 단위로 매겨지고(gray100, gray200), 객체면 `{'blue--largeText': 3, 'blue--normalText': 4.5}`처럼 이름을 직접 붙인다.
- 테마 전체 파라미터: `lightness`(배경 명도 0~100), `contrast`(전체 대비 배율, 기본 1), `saturation`(전체 채도 0~100, 기본 100). 사용자가 대비·밝기·채도를 조절하는 적응형 테마를 만들 수 있다.
- 보간 색 공간: LCH, LAB, CAM02, HSL, HSLuv, HSV, RGB. `smooth: true`로 베지어 보간.
- 출력: CSS 사용자 정의 속성, W3C 커뮤니티 형식의 디자인 토큰, SVG.
- README: WCAG 요건은 최소값이므로 최소보다 조금 더 접근성 높은 색이 생성되어도 괜찮다.

### [IBM Carbon — 등급 차로 대비 보장](https://carbondesignsystem.com/elements/color/overview/)

색마다 10~100의 10개 등급 + Black·White(총 12개 등급). 테마 4개(White, Gray 10 라이트 / Gray 90, Gray 100 다크).

규칙:

- 두 색 사이 최소 '단계 수'로 대비를 보장하는 표를 둔다: Gray 100은 White 쪽으로 5단계(Gray 50)면 4.5:1, 4단계면 3:1. Gray 50은 Black 쪽으로 4단계(Gray 90)면 4.5:1, 3단계(Gray 80)면 3:1. Black은 50~White(6단계)면 4.5:1, 60~White(5단계)면 3:1.
- 작은 텍스트(24px 미만) 4.5:1, 큰 텍스트(24px 초과)·그래픽 요소 3:1.
- 호버는 인접 등급의 '반 단계', 활성(active)은 두 단계, 선택은 한 단계 더 밝거나 어둡게. Black~70 사이 값의 호버는 반 단계 밝게.
- 레이어: 라이트 테마는 White와 Gray 10을 번갈아 쓰고(White 테마: 1층 Gray 10, 2층 White, 3층 Gray 10), 다크 테마는 층마다 한 단계 밝게(Gray 100 테마: Gray 90 → 80 → 70).
- 배경 토큰 `$background`: White #ffffff, Gray 10 #f4f4f4, Gray 90 #262626, Gray 100 #161616. 주요 동작 색은 Blue 60.
- 토큰 이름은 '요소 + 역할 + 상태'(`$text-primary`, `$border-subtle`, `$background-hover`). 토큰과 역할은 테마가 바뀌어도 변하지 않고 값만 바뀐다.

### [USWDS — 등급과 magic number](https://designsystem.digital.gov/design-tokens/color/overview/)

0(순백)~100(순흑)의 명도 등급. 색 계열마다 5~90 사이 10개 등급이 있고, 계열이 달라도 같은 등급이면 명도가 같도록 맞췄다.

규칙:

- magic number = 두 색의 등급 차. 40 이상이면 WCAG 2.0 AA 큰 텍스트 대비, 50 이상이면 AA(또는 AAA 큰 텍스트), 70 이상이면 AAA.
- 50등급 색은 순백·순흑 양쪽에 대해 Section 508 AA 대비를 만족한다.
- 토큰 3종: system(전체 색), theme(프로젝트용 역할 이름 부분집합 — base, primary, secondary, accent-warm, accent-cool), state(info, error, warning, success, emergency, disabled).
- theme 토큰 등급 이름: lightest, lighter, light, base, vivid, dark, darker, darkest(계열마다 일부만). `ink`는 base-darkest와 같은 색.
- state 토큰 예: error lighter red-warm-10 #f4e3db, base red-warm-50v #d54309, darker red-70 #6f3331. disabled는 gray-20 #c9c9c9 ~ gray-90 #1b1b1b.
- primary·secondary·accent는 '대략 60/30/10'으로 나누되, 이 비율은 base(중성 텍스트 색) 이외 색에 대한 것이다.

### [GitHub Primer — 중성색 단계 규칙](https://primer.style/foundations/color/overview)

base 토큰(`color-scale-pink-5` 등, 직접 사용 금지) → functional 토큰(`fgColor-*`, `bgColor-*`, `borderColor-*`) → component 토큰(`focus-outlineColor` 등, 최소한만). 라이트·다크를 포함해 테마 9개.

규칙:

- 중성색 0–5단계는 배경, 7–8단계는 테두리·구분선, 9–10단계는 텍스트·아이콘.
- 모든 텍스트·테두리 대비는 `bgColor-muted` 기준으로 계산한다.
- 8단계가 대화형 컨트롤 테두리의 최소 대비, 9단계가 0–4단계 배경 위 텍스트의 최소, 10단계가 5–6단계 배경 위 텍스트의 최소.
- 고대비 테마는 대부분의 텍스트·대화형 요소에 7:1 이상을 목표로 하고, 부드러운 배경이 필요하면 테두리를 더해 대비를 올린다. 라이트 고대비 테마는 배경 2–7단계, 테두리 10단계, 텍스트 11–13단계.
- 역할(role) × 강도: `accent`, `success`, `attention`, `severe`, `danger`, `open`, `closed`, `done`, `sponsors` 등에 `muted`(은은함)·`emphasis`(강함). emphasis 배경 위 글자는 항상 `fgColor-onEmphasis`.

### [Shopify Polaris — 16단계 + 용도형 토큰](https://github.com/Shopify/polaris/blob/main/polaris-tokens/src/themes/base/color.ts)

원시 색 계열마다 1~16단계(예: gray 1 = rgba(255,255,255,1) … gray 16 = rgba(26,26,26,1)). 그 위에 `color-bg-*`, `color-text-*`, `color-border-*`, `color-icon-*` 토큰을 둔다(CSS 변수는 `--p-` 접두사).

규칙:

- 배경을 둘로 나눈다: `color-bg-surface-*`(카드·영역 같은 표면)와 `color-bg-fill-*`(버튼처럼 채워진 컨트롤). 예: `color-bg-fill-brand`는 '주요 버튼 같은 주요 동작의 배경'.
- 채워진 배경 위 글자 짝을 이름에 넣는다: `color-text-brand-on-bg-fill`, `color-text-critical-on-bg-fill`.
- 의미 역할: brand, info, success, caution, warning, critical, emphasis, magic(AI 기능), inverse.
- 상태 접미사: `-hover`, `-active`, `-selected`, `-disabled`(예: `color-bg-fill-brand-hover`, `color-bg-surface-selected`).
- 텍스트 단계: `color-text`(기본), `color-text-secondary`(두 번째 중요도), `color-text-disabled`. 테두리: `color-border`, `color-border-secondary`(hr·구분선), `color-border-focus`.


## 5. 역할별 색 배정 (24개)

### 앱 배경

App background

화면 전체의 바탕. 다른 모든 색의 대비 기준이 된다.

어떤 색을 고르나: 중성색 스케일의 가장 밝은 단계(라이트) / 가장 어두운 단계 근처(다크). Material은 톤 98/6, Radix는 1단계(라이트 앱 배경은 흰색도 권함), Carbon은 #ffffff·#f4f4f4 / #262626·#161616. 다크에서도 순수 검정보다 짙은 회색을 쓴다(MDC Android: 그림자가 더 잘 보이고 밝은 텍스트의 눈 피로를 줄임).

시스템별 토큰 이름:

- Material 3: background / surface (톤 98 · 6)
- Apple: systemBackground (그룹 목록이면 systemGroupedBackground)
- Radix: 1
- Primer: bgColor-default

출처:

- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [Material Components Android — Dark theme](https://github.com/material-components/material-components-android/blob/master/docs/theming/Dark.md)

### 보조 배경(그룹 영역)

Secondary / subtle background

사이드바, 섹션 묶음, 코드 블록처럼 배경 안에서 영역을 나누는 면.

어떤 색을 고르나: 앱 배경에서 한 단계 떨어진 중성색. Apple은 primary(전체 화면) → secondary(그 안의 묶음) → tertiary(묶음 안의 묶음) 순으로 위계를 만든다. Radix 2단계, Primer는 대비 계산 기준이 `bgColor-muted`이므로 이 위에서도 텍스트 대비가 성립한다.

시스템별 토큰 이름:

- Material 3: surface-container-low (톤 96 · 10)
- Apple: secondarySystemBackground / secondarySystemGroupedBackground
- Radix: 2
- Primer: bgColor-muted (안으로 들어간 면은 bgColor-inset)

출처:

- [Apple HIG — Color (iOS, iPadOS)](https://developer.apple.com/design/human-interface-guidelines/color)
- [Primer — Color overview](https://primer.style/foundations/color/overview)

### 떠 있는 표면(카드·메뉴·시트)

Raised / overlay surface

배경 위에 올라온 카드, 팝오버, 모달, 메뉴.

어떤 색을 고르나: 라이트는 배경과 번갈아(흰색↔연회색) 또는 그림자로, 다크는 높을수록 밝게. Material 3는 surface-container-high/highest 톤으로, Apple iOS 다크 모드는 앞에 올라온 화면을 자동으로 base보다 밝은 elevated 배경으로 바꾼다. Atlassian은 `elevation.surface.raised`, `elevation.surface.overlay`, `elevation.surface.sunken`으로 높이를 이름에 담는다.

시스템별 토큰 이름:

- Material 3: surface-container-high · surface-container-highest (라이트 92·90 / 다크 17·22)
- Apple: systemBackground (다크에서 elevated 변형으로 자동 전환) · tertiarySystemBackground
- Radix: 미확인 — 1·2단계 + 그림자, 또는 alpha 스케일(Radix 별칭 예시는 `--panel: white` / 다크 `var(--slate-2)`)
- Primer: 미확인

출처:

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [Atlassian — All design tokens](https://atlassian.design/components/tokens/all-tokens)
- [Radix Colors — Aliasing](https://www.radix-ui.com/colors/docs/overview/aliasing)

### 컴포넌트 배경(기본·호버·눌림)

Component background

보조 버튼, 목록 행, 칩, 탭처럼 은은하게 채워진 대화형 요소의 배경.

어떤 색을 고르나: 배경보다 한 단계씩 진해지는 연속 3단계. Radix는 3(기본)·4(호버)·5(눌림·선택). Carbon은 호버 반 단계, 활성 두 단계. Material은 색을 바꾸지 않고 콘텐츠 색을 반투명으로 덮는 state layer(호버 8%, 포커스·눌림 12%)를 쓴다.

시스템별 토큰 이름:

- Material 3: surface-container-highest + state layer
- Apple: 미확인
- Radix: 3 / 4 / 5
- Primer: 미확인

출처:

- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
- [material-web — _md-sys-state.scss](https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-state.scss)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)

### 은은한 테두리·구분선

Subtle border / separator

카드 외곽, 목록 구분선, 헤더 아래 선처럼 장식적으로 영역을 나누는 선.

어떤 색을 고르나: 중성색 중간 밝은 단계. 장식용이라 1.4.11의 3:1 대상이 아니다. Material outline-variant는 톤 80/30이고 기본 대비 목표가 1(제약 없음)이다. Radix 6단계, Primer 7단계 부근.

시스템별 토큰 이름:

- Material 3: outline-variant (톤 80 · 30)
- Apple: separator (밑 콘텐츠가 비치는 선) / opaqueSeparator
- Radix: 6
- Primer: borderColor-muted

출처:

- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 컨트롤 테두리

Control border (inputs, checkboxes)

입력창·체크박스·라디오처럼 테두리가 있어야 컨트롤인 줄 아는 요소의 외곽선.

어떤 색을 고르나: 인접 배경과 3:1 이상(1.4.11). Material outline은 톤 50/60, 기본 대비 목표 3:1. Primer는 8단계를 대화형 컨트롤 테두리의 최소로 정한다. Radix 7(기본)·8(호버).

시스템별 토큰 이름:

- Material 3: outline (톤 50 · 60)
- Apple: 미확인
- Radix: 7 / 8(호버)
- Primer: borderColor-default

출처:

- [W3C — Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [Primer — Color overview](https://primer.style/foundations/color/overview)

### 본문 텍스트

Primary text

제목과 본문처럼 가장 중요한 글자.

어떤 색을 고르나: 중성색 가장 진한 단계(라이트) / 가장 밝은 단계(다크). 4.5:1 이상, 가능하면 7:1. Material on-surface는 톤 10/90, 기본 대비 목표 4.5. Radix 12단계(2단계 위 Lc 90). 다크에서 순백은 번져 보이므로 web.dev 예시는 rgb(250,250,250) 같은 약간 어두운 흰색을 쓴다.

시스템별 토큰 이름:

- Material 3: on-surface (톤 10 · 90)
- Apple: label
- Radix: 12
- Primer: fgColor-default

출처:

- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 보조 텍스트

Secondary text

부제, 설명, 메타 정보, 캡션.

어떤 색을 고르나: 본문보다 연하되 여전히 4.5:1 이상. Material on-surface-variant 톤 30/80(기본 대비 목표 4.5). Radix 11단계(Lc 60). Primer는 9단계가 0–4단계 배경 위 텍스트 최소. Apple은 secondaryLabel 아래로 tertiaryLabel, quaternaryLabel(워터마크 수준)까지 단계를 둔다.

시스템별 토큰 이름:

- Material 3: on-surface-variant (톤 30 · 80)
- Apple: secondaryLabel (더 낮게: tertiaryLabel, quaternaryLabel)
- Radix: 11
- Primer: fgColor-muted

출처:

- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
- [Primer — Color overview](https://primer.style/foundations/color/overview)

### 플레이스홀더

Placeholder text

입력창 안의 예시 문구.

어떤 색을 고르나: 읽어야 하는 텍스트이므로 WCAG 1.4.3 예외가 아니다(4.5:1). APCA 기준으로는 Lc 30이 절대 최소. Radix 별칭 예시는 `--gray-placeholder-text: var(--gray-9)`.

시스템별 토큰 이름:

- Material 3: 미확인(전용 역할 없음)
- Apple: placeholderText
- Radix: 9 (별칭 예시)
- Primer: 미확인

출처:

- [Radix Colors — Aliasing](https://www.radix-ui.com/colors/docs/overview/aliasing)
- [APCA — Why APCA](https://git.apcacontrast.com/documentation/WhyAPCA)

### 주요 색(주요 버튼·활성 상태)

Primary / brand

한 화면의 가장 중요한 동작(주요 버튼, FAB), 활성 탭, 진행 표시.

어떤 색을 고르나: 주요 색 스케일에서 채도가 가장 높은 단계. Radix 9(호버 10), Material primary 톤 40/80(가장 높은 표면 대비 목표 4.5). Carbon은 Blue 60. Primer는 주요 버튼에 `success`(초록) 역할을 쓴다는 점이 다르다. 한 화면의 주요 CTA는 하나로 둔다.

시스템별 토큰 이름:

- Material 3: primary (톤 40 · 80)
- Apple: 앱 accent color (macOS controlAccentColor — 사용자가 시스템 설정에서 바꾸면 그 색으로 대체됨)
- Radix: 9 / 10(호버)
- Primer: bgColor-accent-emphasis (주요 버튼은 bgColor-success-emphasis)

출처:

- [Android Developers — Material Design 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)
- [Apple HIG — Color (App accent colors)](https://developer.apple.com/design/human-interface-guidelines/color)
- [Primer — Color overview](https://primer.style/foundations/color/overview)

### 주요 색 위 글자

On-primary

주요 버튼 안의 라벨·아이콘.

어떤 색을 고르나: 주요 색과 4.5:1 이상. 주요 색과 짝을 고정해 함께 바꾼다. Material on-primary 톤 100/20(대비 목표 4.5). Radix는 대부분 흰색, Sky·Mint·Lime·Yellow·Amber 9단계 위에는 어두운 글자. Polaris는 짝을 이름에 넣는다(`color-text-brand-on-bg-fill`).

시스템별 토큰 이름:

- Material 3: on-primary (톤 100 · 20)
- Apple: 미확인
- Radix: 흰색 또는 어두운 글자(스케일별)
- Primer: fgColor-onEmphasis

출처:

- [material-web — Color](https://github.com/material-components/material-web/blob/main/docs/theming/color.md)
- [Radix Colors — Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)

### 연한 강조 배경

Primary container / accent subtle background

선택된 카드, 알림 배너 배경, 톤 버튼처럼 '주요 색이지만 덜 강한' 면.

어떤 색을 고르나: 주요 색 스케일의 밝은 단계 + 같은 스케일의 진한 텍스트. Material primary-container 톤 90/30 + on-primary-container 30/90(Reply 예제는 선택 항목에 이 짝을 씀). Radix 3–5 배경 + 11/12 텍스트. Primer는 `muted` 배경과 `muted` 테두리를 함께 써 은은한 강조를 만든다.

시스템별 토큰 이름:

- Material 3: primary-container + on-primary-container
- Apple: 해당 없음
- Radix: 3–5 + 11·12
- Primer: bgColor-accent-muted + fgColor-accent

출처:

- [Android Developers — Material Design 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)
- [Primer — Color usage](https://primer.style/product/getting-started/foundations/color-usage/)

### 보조 색

Secondary

필터 칩처럼 덜 두드러지는 컴포넌트, 주요 색을 보조하는 표현.

어떤 색을 고르나: Material은 secondary 키 색을 '필터 칩처럼 덜 두드러지는 컴포넌트'에 쓴다(톤 40/80, container 90/30). 웹 UI에서는 별도 색상 대신 중성색 버튼으로 대신하는 경우가 많다.

시스템별 토큰 이름:

- Material 3: secondary / secondary-container
- Apple: 해당 없음
- Radix: 중성색 스케일 또는 별도 스케일 9
- Primer: 해당 없음(중성색 버튼)

출처:

- [Android Developers — Material Design 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)

### 강조 색(제3의 색)

Tertiary / accent

주요·보조 색과 균형을 맞추거나 특정 요소에 별도 주목을 끄는 대비 강조.

어떤 색을 고르나: 주요 색과 색상이 충분히 다른 색(삼각·분할 보색 관계가 흔한 출발점). Material tertiary 톤 40/80. 의미 색과 색상이 겹치지 않게 고른다.

시스템별 토큰 이름:

- Material 3: tertiary / tertiary-container
- Apple: 해당 없음
- Radix: 별도 스케일 9
- Primer: done · sponsors 같은 전용 역할

출처:

- [Android Developers — Material Design 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3)
- [Primer — Color usage](https://primer.style/product/getting-started/foundations/color-usage/)

### 오류(위험)

Error / danger / critical

오류 메시지, 삭제 같은 위험 동작, 실패 상태.

어떤 색을 고르나: 빨강 계열 스케일 전체(진한 단계 = 버튼·아이콘, 밝은 단계 = 배너 배경, 텍스트 단계 = 메시지). Material error 톤 40/80, error-container 90/30. Radix 후보: red, ruby, tomato, crimson. USWDS error base #d54309. 색 외에 아이콘·문구를 함께 둔다(1.4.1).

시스템별 토큰 이름:

- Material 3: error / on-error / error-container / on-error-container
- Apple: systemRed (SwiftUI .red)
- Radix: red 등: 3–5 배경, 9 단색, 11 텍스트
- Primer: fgColor-danger / bgColor-danger-muted / bgColor-danger-emphasis

출처:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)
- [USWDS — State tokens](https://designsystem.digital.gov/design-tokens/color/state-tokens/)
- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)

### 성공

Success

완료, 저장됨, 통과 상태.

어떤 색을 고르나: 초록 계열 스케일. Material 3 기본 스킴에는 성공 역할이 없으므로 사용자 정의 색을 더하고 harmonize로 주요 색에 맞춘다. Radix 후보: green, teal, jade, grass, mint. Primer는 success를 주요 버튼에도 쓴다.

시스템별 토큰 이름:

- Material 3: 기본 역할 없음(사용자 정의 색)
- Apple: systemGreen (SwiftUI .green)
- Radix: green 등
- Primer: fgColor-success / bgColor-success-muted / bgColor-success-emphasis

출처:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)
- [material-color-utilities — theme_utils.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/utils/theme_utils.ts)

### 경고

Warning / attention

주의가 필요하지만 오류는 아닌 상태, 진행 중인 처리.

어떤 색을 고르나: 노랑·주황 계열. 노랑은 밝아서 흰 글자와 대비가 나오지 않으므로 어두운 글자를 쓴다(Radix: Yellow·Amber 9단계는 어두운 글자용). Polaris는 caution(노랑)과 warning(주황)을 나눈다. Primer attention은 경고와 진행 중 처리에 쓴다.

시스템별 토큰 이름:

- Material 3: 기본 역할 없음(사용자 정의 색)
- Apple: systemOrange · systemYellow
- Radix: yellow · amber · orange
- Primer: fgColor-attention / bgColor-attention-muted (더 강한 경고는 severe)

출처:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)
- [Shopify Polaris — color tokens (source)](https://github.com/Shopify/polaris/blob/main/polaris-tokens/src/themes/base/color.ts)

### 정보

Info

안내, 도움말, 중립적인 알림.

어떤 색을 고르나: 파랑·시안 계열. 주요 색이 파랑이면 정보 색과 겹치므로 Radix 별칭 예시처럼 같은 스케일을 별칭 둘로(`--accent-*`, `--info-*`) 나눠 의미만 구분하거나 다른 파랑(sky, cyan)을 쓴다. Primer는 중립 정보를 accent 역할에 배정한다.

시스템별 토큰 이름:

- Material 3: 기본 역할 없음(사용자 정의 색)
- Apple: systemBlue
- Radix: blue · indigo · sky · cyan
- Primer: fgColor-accent / bgColor-accent-muted

출처:

- [Radix Colors — Aliasing](https://www.radix-ui.com/colors/docs/overview/aliasing)
- [Primer — Color usage](https://primer.style/product/getting-started/foundations/color-usage/)

### 포커스 링

Focus ring

키보드 포커스가 어디 있는지 보여 주는 외곽선.

어떤 색을 고르나: 주변 배경과 3:1 이상, 선택 상태와 다른 색. material-web 포커스 링은 secondary 색·두께 3px. Carbon은 라이트 Blue 60 / 다크 흰색. Atlassian은 `color.border.focused`를 포커스 전용으로 두고 선택과 구분하라고 한다. Radix 표에서는 7단계, 설명에서는 8단계를 포커스 링에 쓴다.

시스템별 토큰 이름:

- Material 3: secondary (focus-ring 컴포넌트 토큰)
- Apple: keyboardFocusIndicatorColor (macOS)
- Radix: 7–8
- Primer: focus-outlineColor (component 토큰)

출처:

- [material-web — _md-comp-focus-ring.scss](https://github.com/material-components/material-web/blob/main/tokens/_md-comp-focus-ring.scss)
- [Atlassian — Color](https://atlassian.design/foundations/color)
- [W3C — Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

### 비활성

Disabled

지금 조작할 수 없는 컨트롤의 글자·배경·테두리.

어떤 색을 고르나: WCAG 1.4.3·1.4.11 모두 비활성 컨트롤을 예외로 둔다. 그래도 APCA는 Lc 30을 절대 최소로 본다. Material은 on-surface 색에 투명도를 준다(채운 버튼: 컨테이너 12%, 라벨 38%). USWDS disabled 토큰은 gray-20~gray-90.

시스템별 토큰 이름:

- Material 3: on-surface @ 38%(글자) · 12%(컨테이너)
- Apple: disabledControlTextColor (macOS 'Unavailable control text color')
- Radix: 미확인
- Primer: fgColor-disabled / bgColor-disabled / borderColor-disabled

출처:

- [material-web — _md-comp-filled-button.scss](https://github.com/material-components/material-web/blob/main/tokens/_md-comp-filled-button.scss)
- [W3C — Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [USWDS — State tokens](https://designsystem.digital.gov/design-tokens/color/state-tokens/)

### 링크

Link

본문 속 이동 링크.

어떤 색을 고르나: 배경과 4.5:1. 밑줄이 없으면 주변 본문과도 3:1(G183). 방문한 링크 색을 따로 두려면(Atlassian `color.link.visited`) 같은 조건을 다시 검사한다. Radix 별칭 예시의 `--accent-text: var(--blue-11)`.

시스템별 토큰 이름:

- Material 3: 전용 역할 없음
- Apple: link
- Radix: 11
- Primer: fgColor-link

출처:

- [W3C — Understanding SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 선택 상태

Selected

선택된 목록 행, 탭, 세그먼트, 선택한 텍스트.

어떤 색을 고르나: 연한 강조 배경 + 강조 테두리나 체크 표시 같은 색 외 단서. 선택 상태 표시는 1.4.11 대상이라 인접 색과 3:1. Radix 5단계, Carbon은 한 단계. macOS는 키 창(selectedContentBackgroundColor)과 비활성 창(unemphasizedSelectedContentBackgroundColor)을 나눈다.

시스템별 토큰 이름:

- Material 3: secondary-container 또는 primary-container
- Apple: selectedContentBackgroundColor · selectedTextBackgroundColor (macOS)
- Radix: 5
- Primer: bgColor-accent-muted + borderColor-accent-emphasis (텍스트 선택은 selection-bgColor)

출처:

- [Apple HIG — Color (macOS)](https://developer.apple.com/design/human-interface-guidelines/color)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)
- [Primer primitives — borderColor.json5](https://github.com/primer/primitives/blob/main/src/tokens/functional/color/borderColor.json5)

### 반전 표면

Inverse surface

스낵바, 툴팁처럼 주변과 반대 밝기로 떠서 눈에 띄어야 하는 작은 면.

어떤 색을 고르나: 현재 모드의 반대 끝 톤. Material inverse-surface 톤 20/90, inverse-on-surface 95/20(대비 목표 4.5), inverse-primary 80/40(반전 표면 위 링크·버튼).

시스템별 토큰 이름:

- Material 3: inverse-surface / inverse-on-surface / inverse-primary
- Apple: 해당 없음
- Radix: 12단계를 배경으로, 1단계를 글자로(조합 — 문서 근거 미확인)
- Primer: bgColor-inverse / fgColor-onInverse

출처:

- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [Primer primitives — fgColor.json5](https://github.com/primer/primitives/blob/main/src/tokens/functional/color/fgColor.json5)

### 스크림(모달 뒤 덮개)

Scrim / blanket

모달·드로어 뒤에서 나머지 화면을 어둡게 덮는 반투명 층.

어떤 색을 고르나: 검정(톤 0)에 투명도를 준다. Material scrim은 톤 0, Atlassian은 `color.blanket`(위험·선택 변형 `color.blanket.danger`, `color.blanket.selected`). Radix는 `black-a*` alpha 스케일.

시스템별 토큰 이름:

- Material 3: scrim (톤 0)
- Apple: 미확인
- Radix: black-a 스케일
- Primer: 미확인

출처:

- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [Atlassian — All design tokens](https://atlassian.design/components/tokens/all-tokens)


## 6. 세트를 화면에 적용하는 법 (15개)

### 토큰 3계층(원시 → 의미 → 컴포넌트)

색 값(원시 토큰)과 화면에서의 역할(의미 토큰)을 분리하고, 컴포넌트는 의미 토큰만 참조한다. 다크 모드·고대비·브랜드 교체는 의미 토큰이 가리키는 원시 토큰만 바꿔서 해결한다. 1차 산출 '의미 색·시맨틱 토큰' 항목의 요약 위에, 각 시스템이 계층을 어떻게 부르는지 정리한다.

구현 요령:

- 원시: `:root { --blue-9: oklch(0.55 0.18 255); --gray-12: oklch(0.21 0.01 255); }` — 모드와 무관한 값. Primer는 이 계층을 '절대 직접 쓰지 말 것'으로 둔다.
- 의미: `:root { --fg-default: var(--gray-12); --bg-accent-emphasis: var(--blue-9); --fg-on-emphasis: white; }` — Primer functional, USWDS theme·state, Carbon 역할 토큰에 해당.
- 컴포넌트: `.btn-primary { --btn-bg: var(--bg-accent-emphasis); background: var(--btn-bg); color: var(--fg-on-emphasis); }` — Primer는 component 토큰을 '제한적으로, functional로 부족할 때만' 쓴다.
- Radix는 별칭을 두 종류로 나눈다: 의미 별칭(`--accent-1: var(--blue-1)`)과 용도 별칭(`--accent-solid: var(--blue-9)`, `--accent-text: var(--blue-11)`). 'CardBg' 같은 컴포넌트 이름은 여러 곳에 재사용되므로 피하라고 한다.
- Carbon: 토큰과 역할은 테마가 바뀌어도 변하지 않고 값만 바뀐다 — 이름에 색 이름(blue, yellow)을 넣지 않는다(web.dev도 다크에서 '노랑'이 노랗지 않을 수 있다고 지적).

주의할 점:

- 컴포넌트 CSS에서 원시 토큰(`--blue-9`)을 직접 쓰면 다크 모드에서 그 자리만 바뀌지 않는다.
- 의미 토큰을 너무 잘게(컴포넌트마다) 만들면 3계층이 아니라 2계층 반복이 되어 관리 비용만 늘어난다.

출처:

- [Primer — Color overview](https://primer.style/foundations/color/overview)
- [Radix Colors — Aliasing](https://www.radix-ui.com/colors/docs/overview/aliasing)
- [USWDS — Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
- [Carbon — Themes overview](https://carbondesignsystem.com/elements/themes/overview/)

### 토큰 이름 체계 비교

다섯 시스템 모두 '무엇에 칠하나(속성) + 무슨 역할인가 + 얼마나 강한가 + 어떤 상태인가' 순서로 이름을 만든다. 순서와 낱말만 다르다. 새 시스템을 만들 때 이 축을 먼저 정하면 이름이 흔들리지 않는다.

구현 요령:

- Material 3: `--md-sys-color-<역할>` + 짝 `--md-sys-color-on-<역할>` (primary, primary-container, surface-container-high, outline-variant).
- Primer: `<속성>-<역할>-<강도>` — `fgColor-danger`, `bgColor-danger-muted`, `bgColor-danger-emphasis`, `borderColor-accent-emphasis`, 짝 글자 `fgColor-onEmphasis`.
- Polaris: `color-<속성>-<표면|채움>-<역할>-<상태>` — `color-bg-surface-critical-hover`, `color-bg-fill-brand-active`, 짝 글자 `color-text-brand-on-bg-fill`.
- Atlassian: `color.<속성>.<역할>.<강도>.<상태>` — `color.background.danger.bold.hovered`, `color.text.subtlest`, `color.border.focused`, 높이 `elevation.surface.raised`. 강도는 subtlest·subtler·subtle·bold·bolder·boldest.
- Carbon: `$<요소>-<역할>-<상태>` + 레이어 번호 — `$text-primary`, `$border-subtle-01`, `$layer-02`, `$background-hover`.

주의할 점:

- 강도 낱말(muted/subtle/weak)과 상태 낱말(hover/hovered)을 섞어 쓰면 검색과 자동 완성이 어긋난다 — 한 체계를 골라 끝까지 쓴다.

출처:

- [material-web — Color](https://github.com/material-components/material-web/blob/main/docs/theming/color.md)
- [Primer primitives — functional color tokens](https://github.com/primer/primitives/blob/main/src/tokens/functional/color/fgColor.json5)
- [Shopify Polaris — color tokens (source)](https://github.com/Shopify/polaris/blob/main/polaris-tokens/src/themes/base/color.ts)
- [Atlassian — All design tokens](https://atlassian.design/components/tokens/all-tokens)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)

### 배경–글자 짝 고정

대비는 색 하나가 아니라 짝의 속성이다. 배경 토큰마다 그 위에 올 글자 토큰을 하나로 정해 두면, 배경을 바꿀 때 글자가 같이 바뀌어 대비가 깨지지 않는다.

구현 요령:

- Material: 모든 역할에 `on-` 짝이 있다 — `.primary { background: var(--md-sys-color-primary); color: var(--md-sys-color-on-primary); }`.
- Android 문서의 나쁜 예: tertiary-container 배경에 primary-container 글자를 얹으면 대비가 낮은 버튼이 된다. 짝이 아닌 조합은 쓰지 않는다.
- Primer: emphasis 배경 위에는 '항상' `fgColor-onEmphasis`. Polaris: `-on-bg-fill`을 이름에 넣는다.
- 토큰 문서에 '배경 × 글자 × 대비 값' 표를 함께 둔다. 검사 대상은 짝 목록이지 색 목록이 아니다.

주의할 점:

- Material 3 기본 스킴의 짝은 기본 대비 단계 기준이다 — 짝이 아닌 surface 변형끼리 섞으면 보장이 없다.

출처:

- [Android Developers — Material Design 3 in Compose (Color accessibility)](https://developer.android.com/develop/ui/compose/designsystems/material3)
- [Primer — Color usage](https://primer.style/product/getting-started/foundations/color-usage/)

### 표면 단계와 높이 표현

배경 위에 카드, 그 위에 메뉴가 겹칠 때 각 층을 다른 색 단계로 칠해 깊이를 보여 준다. 라이트는 그림자와 번갈아 칠하기, 다크는 '높을수록 밝게'가 공통 규칙이다.

구현 요령:

- Material 3 라이트: surface-container lowest 100 → low 96 → container 94 → high 92 → highest 90. 다크: 4 → 10 → 12 → 17 → 22(톤이 커질수록 밝음).
- Carbon 라이트: White와 Gray 10을 층마다 번갈아. 다크: 층마다 한 단계 밝게(Gray 100 테마: 90 → 80 → 70). 입력창은 놓인 층보다 한 층 위 토큰(`$layer-02` 위 입력창은 `$field-03`).
- Apple iOS 다크: 앞으로 나온 화면(팝오버, 모달 시트)은 자동으로 elevated 배경. 직접 배경색을 정하면 이 구분이 사라진다고 경고한다.
- Atlassian: `elevation.surface.sunken` < `elevation.surface` < `elevation.surface.raised` < `elevation.surface.overlay`.
- CSS: `:root { --surface-0: oklch(0.99 0 0); --surface-1: oklch(0.96 0.005 255); } [data-theme=dark] { --surface-0: oklch(0.18 0.01 255); --surface-1: oklch(0.23 0.01 255); }`

주의할 점:

- 다크에서 그림자만으로 높이를 표현하면 어두운 배경과 대비가 낮아 거의 보이지 않는다(MDC Android).
- 층마다 텍스트 토큰을 따로 만들 필요는 없다 — Carbon은 텍스트·아이콘 토큰이 모든 층에서 통하도록 설계한다. 대신 가장 밝은 층(라이트)·가장 밝은 층(다크) 위 대비를 검사한다.

출처:

- [Carbon — Color usage (layering)](https://carbondesignsystem.com/elements/color/usage/)
- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [Material Components Android — Dark theme](https://github.com/material-components/material-components-android/blob/master/docs/theming/Dark.md)

### 다크 모드 색 배정

다크 팔레트는 '배경은 어둡게, 전경은 밝게'이지만 단순 반전이 아니다(Apple: 많은 색이 반전되지만 일부는 아니다). 공식 문서에서 확인한 규칙은 톤을 대칭으로 옮기는 것, 순검정 대신 짙은 회색, 표면을 밝기로 구분하는 것이다. '채도를 낮춘다'는 수치 규칙은 공식 문서에서 찾지 못했다.

구현 요령:

- 톤을 옮긴다(Material): primary 40→80, on-primary 100→20, container 90→30, background 98→6, outline 50→60. 즉 주요 색은 다크에서 더 밝은 톤으로 올라가고, 그 위 글자는 어두워진다.
- 배경은 짙은 회색: Material Dark 배경·표면은 검정이 아니라 짙은 회색(MDC Android), Carbon 다크 배경 #262626·#161616.
- Apple: 직접 정한 색은 asset catalog에 밝은·어두운 변형을, 각각에 대비 높이기(Increase Contrast) 변형까지 4개를 둔다. 한 가지 모드로만 출시해도 두 모드 색을 모두 제공하라고 한다.
- 이미지: 흰 배경 이미지는 살짝 어둡게(Apple), 다크에서만 `--image-filter: grayscale(50%);`(web.dev), 인라인 SVG는 `stroke="currentColor"`.
- 채도 조절이 필요하면 Leonardo `saturation`(0~100)이나 `oklch(from var(--accent) l calc(c * 0.8) h)`처럼 한 곳에서 조절하되, 바꾼 뒤 대비를 다시 잰다.

주의할 점:

- Apple: 다크 모드에서 대비 높이기를 켜면 오히려 어두운 글자와 어두운 배경의 대비가 줄어드는 곳이 생길 수 있다 — 두 설정을 각각, 그리고 함께 켜서 확인한다.
- 앱 자체에 별도 화면 모드 설정을 두면 사용자가 설정을 두 번 바꿔야 한다 — Apple은 피하라고 한다(웹에서는 web.dev가 시스템 설정을 따르되 사용자가 바꿀 수 있게 하라고 권한다).

출처:

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [material-color-utilities — color_spec_2021.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/color_spec_2021.ts)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### CSS로 라이트/다크 전환 구현

의미 토큰을 CSS 변수로 두고, 모드별로 변수 값만 바꾼다. 시스템 설정(`prefers-color-scheme`)을 기본으로 따르고, 사용자가 고른 값(`data-theme`)이 있으면 그것을 우선한다. `light-dark()`의 문법 세부는 1차 산출에 있다.

구현 요령:

- :root { color-scheme: light dark; --bg: light-dark(#ffffff, #161616); --fg: light-dark(#161616, #f4f4f4); }
- :root[data-theme="light"] { color-scheme: light; } :root[data-theme="dark"] { color-scheme: dark; }
- @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --surface-1: var(--gray-dark-2); } }
- Radix 방식: 라이트 스케일은 `:root, .light, .light-theme`, 다크 스케일은 `.dark, .dark-theme`에 같은 변수 이름으로 정의하고 `<body class="dark">`로 바꾼다.
- <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#161616"> — 브라우저 UI 색도 모드에 맞춘다(web.dev).

주의할 점:

- `light-dark()`는 `color-scheme: light dark`가 설정되어 있어야 동작한다(MDN). Baseline 2024-05.
- 쓰지 않는 모드의 CSS를 렌더링 경로에서 내려받게 하지 않는다 — web.dev는 `<link media="(prefers-color-scheme: dark)">`로 나눠 불러오는 방법을 보인다.

출처:

- [MDN — light-dark()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark)
- [Radix Colors — Usage](https://www.radix-ui.com/colors/docs/overview/usage)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 고대비 모드(forced-colors, prefers-contrast)

사용자가 OS에서 고대비를 켜면 두 가지가 일어난다. Windows 고대비 같은 강제 색 모드에서는 브라우저가 작성자 색을 시스템 색으로 덮고, 대비 선호(`prefers-contrast: more`)만 알리는 경우에는 작성자가 직접 더 높은 대비 값을 준다.

구현 요령:

- 강제 색 모드에서 덮이는 속성: color, background-color, border-color, outline-color, text-decoration-color, SVG fill·stroke 등. box-shadow·text-shadow는 none, url이 아닌 background-image도 none.
- 그림자로 만든 경계는 사라지므로 투명 테두리를 미리 둔다: `.card { border: 1px solid transparent; box-shadow: var(--shadow); }` — 강제 색 모드에서 테두리 색만 시스템 색으로 바뀌어 보인다.
- @media (forced-colors: active) { .btn { border: 2px solid ButtonText; } .selected { background: Highlight; color: HighlightText; } }
- 시스템 색 키워드: Canvas/CanvasText(문서), ButtonFace/ButtonText/ButtonBorder(컨트롤), Field/FieldText(입력), Highlight/HighlightText(선택), LinkText/VisitedText/ActiveText(링크), GrayText(비활성), Mark/MarkText, SelectedItem/SelectedItemText, AccentColor/AccentColorText.
- @media (prefers-contrast: more) { :root { --fg-muted: var(--gray-12); --border-default: var(--gray-10); } } — 값은 `more`, `less`, `custom`(강제 색 팔레트와 일치), `no-preference`.
- 디자인 시스템 기준: Primer 고대비 테마는 텍스트·대화형 요소 7:1 목표. Material은 대비 단계(−1/0/0.5/1)마다 목표 대비를 바꿔 스킴을 다시 만든다(on-surface 4.5→7→11→21). Apple은 대비 높이기용 색 변형을 따로 둔다.

주의할 점:

- MDN: `forced-colors`로 별도 디자인을 만들지 말고 작은 손질에만 쓴다. `forced-color-adjust: none`은 꼭 필요한 곳(색 견본 등)에만.
- 브라우저는 ARIA role이 아니라 HTML 요소 의미로 시스템 색을 고른다 — `div role="button"`은 ButtonText가 되지 않는다.

출처:

- [MDN — forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)
- [MDN — prefers-contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast)
- [MDN — <system-color>](https://developer.mozilla.org/en-US/docs/Web/CSS/system-color)
- [material-color-utilities — contrast_curve.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/dynamiccolor/contrast_curve.ts)

### 상태 색(호버·눌림·선택·비활성)

상태 색을 만드는 방법은 셋이다. 스케일의 다음 단계로 옮기기(Radix, Carbon), 같은 색을 반투명으로 덮기(Material state layer), 상태별 토큰을 미리 만들어 두기(Polaris, Atlassian). 어느 쪽이든 상태가 바뀌어도 인접 색과의 대비를 잃지 않아야 한다.

구현 요령:

- 단계 이동: Radix 배경 3→4→5, 단색 9→10. Carbon 호버 반 단계, 활성 두 단계, 선택 한 단계.
- 반투명 층(Material): 호버 8%, 포커스 12%, 눌림 12%, 드래그 16%. CSS: `.btn::before { content: ''; position: absolute; inset: 0; background: currentColor; opacity: 0; } .btn:hover::before { opacity: .08; } .btn:active::before { opacity: .12; }`
- 비활성(Material 채운 버튼): 컨테이너 on-surface 12%, 라벨 on-surface 38%. Compose 문서도 비활성에 on-x 색 + 알파를 써도 된다고 한다.
- 토큰형: Polaris `-hover`·`-active`·`-selected`·`-disabled`, Atlassian `.hovered`·`.pressed`, Carbon `$background-hover`.
- 상대 색 문법으로 한 줄 파생: `--btn-bg-hover: oklch(from var(--btn-bg) calc(l - 0.05) c h);`(다크에서는 +로 반대 방향).

주의할 점:

- WCAG 1.4.11: 호버는 3:1이 필요 없지만, 선택·켜짐처럼 상태를 나타내는 색은 인접 색과 3:1이 필요하다.
- 반투명 층을 이미 반투명한 배경 위에 쓰면 대비를 예측할 수 없다 — 합성한 뒤의 색으로 검사한다.

출처:

- [material-web — _md-sys-state.scss](https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-state.scss)
- [material-web — _md-comp-filled-button.scss](https://github.com/material-components/material-web/blob/main/tokens/_md-comp-filled-button.scss)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)
- [W3C — Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

### 포커스 링 색

포커스 링은 어떤 배경 위에 놓여도 보여야 한다. 모든 표면 단계와 주요 색 버튼 위에서 3:1을 넘는 색 하나, 또는 안팎 두 겹 링을 쓴다.

구현 요령:

- :focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; } — 2px 이상 두께면 2.4.13(AAA)의 넓이 조건(2 CSS px 둘레)도 채우기 쉽다.
- 두 겹 링: `box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--focus-ring);` — 밝은·어두운 배경 모두에서 한 겹은 대비가 나온다. 강제 색 모드에서 box-shadow는 사라지므로 `outline: 2px solid transparent;`를 함께 둔다.
- Carbon: 라이트 Blue 60, 다크 흰색 테두리. material-web: secondary 색, 두께 3px.
- Atlassian은 포커스 전용 토큰(`color.border.focused`)과 선택 토큰을 분리한다 — 포커스와 선택이 같은 색이면 키보드 사용자는 둘을 구분할 수 없다.

주의할 점:

- 주요 색과 같은 색 링을 주요 색 버튼에 두르면 버튼 테두리와 구분되지 않는다 — 버튼과 링 사이에 배경색 간격(offset)을 둔다.

출처:

- [W3C — Understanding SC 2.4.13](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)
- [W3C — Understanding SC 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
- [Carbon — Color overview](https://carbondesignsystem.com/elements/color/overview/)
- [Atlassian — Color](https://atlassian.design/foundations/color)

### 의미 색 설계

오류·경고·성공·정보는 색 하나가 아니라 스케일 하나씩으로 만든다. 배너 배경·테두리·아이콘·텍스트·채운 버튼에 각각 다른 단계가 필요하기 때문이다. 브랜드 색과 의미 색이 겹치지 않게, 겹치면 별칭으로 의미를 나눈다.

구현 요령:

- 스케일 후보(Radix): 오류 red·ruby·tomato·crimson, 성공 green·teal·jade·grass·mint, 경고 yellow·amber·orange, 정보 blue·indigo·sky·cyan.
- 단계 배정: 배너 배경 3, 배너 테두리 6, 아이콘·채운 버튼 9, 메시지 텍스트 11(Radix 기준). USWDS는 lighter·light·base·dark·darker 5등급(예: success base green-cool-40v #00a91c).
- 브랜드 색에 맞추기: Material `Blend.harmonize`로 색상을 최대 15° 주요 색 쪽으로 돌린다.
- Apple: 같은 색을 다른 뜻으로 쓰지 않는다 — 브랜드 색으로 버튼을 표시했다면 같은 색을 비대화형 텍스트에 쓰지 않는다.
- 문화 차이: Apple 주식 앱은 영어 환경에서 초록이 상승, 중국어 환경에서 빨강이 상승이다 — 오른다·내린다 같은 의미 색은 지역별로 바꿀 수 있게 토큰으로 둔다.

주의할 점:

- 경고 노랑의 9단계 위에 흰 글자를 올리면 대비가 나오지 않는다 — Radix는 Yellow·Amber 9단계를 어두운 글자용으로 설계했다.
- 주요 색이 빨강이면 오류 색과 겹친다 — 주요 버튼과 삭제 버튼이 구분되도록 오류 쪽에 아이콘·문구를 반드시 붙인다.

출처:

- [Radix Colors — Composing a palette](https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette)
- [USWDS — State tokens](https://designsystem.digital.gov/design-tokens/color/state-tokens/)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [material-color-utilities — blend.ts](https://github.com/material-foundation/material-color-utilities/blob/main/typescript/blend/blend.ts)

### 색에만 의존하지 않기

색각 이상(Apple은 적–녹, 청–주황 쌍을 특히 구분하기 어렵다고 함), 흑백 인쇄, 햇빛 아래 화면에서는 색 차이가 사라진다. 의미를 색 외의 단서(글자, 아이콘 모양, 위치, 무늬, 밑줄)로도 한 번 더 전달한다.

구현 요령:

- 오류: 빨간 테두리 + 오류 아이콘 + 'OO을 입력하세요' 문구 + `aria-invalid="true"`. 색만으로 필수·오류를 표시하면 WCAG 실패 F81.
- 링크: 본문 속 링크는 `text-decoration: underline;` 유지. 빼려면 주변 텍스트와 3:1(G183).
- 차트: 색 + 무늬(G111) + 직접 라벨. 범례만으로 색을 대응시키지 않는다.
- 상태 배지: 색 점 + 텍스트 라벨('실패', '진행 중'). Okabe·Ito: 모양·위치·선 종류·무늬를 색과 함께 쓰고, 색 이름을 화면에 적어 준다.
- 점검: 화면을 흑백으로 보고(web.dev 권장) 정보가 남아 있는지 확인한다.

주의할 점:

- 색을 '추가 단서'로 인정받으려면 명도 차 3:1이 필요하다 — 빨강·초록처럼 명도가 비슷한 쌍은 색이 달라도 단서가 되지 않는다(1.4.1).

출처:

- [W3C — Understanding SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Okabe & Ito — Color Universal Design](https://jfly.uni-koeln.de/color/)
- [web.dev — Learn Accessibility: Color and contrast](https://web.dev/learn/accessibility/color-contrast)

### 면적 비율(60-30-10)

중성색이 화면 대부분, 주요 색이 일부, 강조색이 아주 조금이라는 감각을 숫자로 적은 경험칙이다. 근거가 약하다: 공식 문서 중 USWDS만 '대략 60/30/10'을 언급하고, 그것도 중성 base 색을 뺀 나머지 색에 대한 비율이라고 적는다. 효과를 측정한 연구는 이번 조사에서 찾지 못했다.

구현 요령:

- 실제 규칙으로 쓰기 좋은 것은 비율보다 '강조색은 한 화면에 한두 곳'이다. Apple은 여러 컨트롤 배경에 색을 칠하지 말고, 주요 동작이라면 글자보다 배경에 색을 쓰라고 한다.
- USWDS식 해석: 텍스트·배경은 base(중성)로, primary : secondary : accent ≈ 60 : 30 : 10.
- 면적이 작을수록 채도·명도 대비를 더 크게 줘야 보인다(visionOS: 색은 굵은 텍스트와 넓은 면에 쓴다).

주의할 점:

- 픽셀 면적을 재서 맞추려 하지 않는다 — 1차 산출 '60-30-10' 항목과 같은 결론이다.
- 데이터 시각화·일러스트처럼 색이 정보를 나르는 영역에는 적용하지 않는다.

출처:

- [USWDS — Theme color tokens](https://designsystem.digital.gov/design-tokens/color/theme-tokens/)
- [Apple HIG — Color (Liquid Glass, visionOS)](https://developer.apple.com/design/human-interface-guidelines/color)

### 데이터 시각화 색(범주형·순차형·발산형)

데이터의 성격에 맞는 스킴을 고른다. 순서가 있는 값은 명도로(순차형), 의미 있는 중간값을 가진 값은 양쪽 색상으로(발산형), 순서가 없는 범주는 색상으로(범주형) 구분한다. UI 팔레트와 별도의 차트 팔레트를 토큰으로 둔다.

구현 요령:

- 순차형: 명도 변화가 주가 된다(ColorBrewer). Carbon: 라이트 테마에서는 가장 어두운 색이 가장 큰 값, 다크 테마에서는 가장 밝은 색이 가장 큰 값 — 모드에 따라 순서를 뒤집는다.
- 발산형: 중간(평균·중앙값·0)이 밝고 양 끝이 어두운 서로 다른 색상. Carbon 발산형은 라이트·다크에서 바뀌지 않는다. 빨강–청록은 온도처럼 덥고 추운 데이터, 보라–청록은 실적·변화율처럼 온도 연상이 없는 데이터에.
- 범주형: 색상으로 구분하고 명도 차는 작게(ColorBrewer). Carbon은 14색을 정해진 순서대로만 쓰고(이웃 색 대비를 최대로 하도록 설계), 범주 수를 미리 알면 단색 계열 옵션을 쓴다.
- 색각 이상 안전: Okabe–Ito 팔레트 `#000000 #E69F00 #56B4E9 #009E73 #F0E442 #0072B2 #D55E00 #CC79A7` (+ 회색 #999999, R `palette.colors()` 기본값). 빨강 대신 버밀리언, 초록 대신 청록 계열을 쓴다.
- 얇은 선·작은 글자에는 하늘색·노랑 대신 진한 파랑·주황(Okabe·Ito).
- CSS 토큰: `:root { --viz-cat-1: #E69F00; --viz-cat-2: #56B4E9; --viz-cat-3: #009E73; }` — UI 의미 색 토큰과 이름을 분리한다.

주의할 점:

- 여러 그라디언트를 한 차트에 쓰면 접근성이 떨어진다(Carbon은 권하지 않음). 그라디언트로 의미 있는 진행·발산을 표현하지 않는다.
- 범주가 많을수록 색만으로는 구분이 어려워진다 — 직접 라벨이나 묶기를 함께 쓴다. Carbon 14색도 정해진 순서를 지킬 때만 이웃 색 대비를 최대로 하도록 설계되어 있다.

출처:

- [ColorBrewer — Scheme types](https://colorbrewer2.org/learnmore/schemes_full.html)
- [Carbon — Data visualization color palettes](https://carbondesignsystem.com/data-visualization/color-palettes/)
- [Okabe & Ito — Color Universal Design](https://jfly.uni-koeln.de/color/)
- [R grDevices — colorstuff.R (Okabe-Ito hex)](https://github.com/wch/r-source/blob/trunk/src/library/grDevices/R/colorstuff.R)

### 대비 검사 자동화

색 세트는 짝이 수십 개라 눈으로 다 볼 수 없다. 배경 × 글자 짝 목록을 데이터로 두고, 토큰이 바뀔 때마다 대비를 다시 계산한다. 스케일을 만드는 단계부터 대비를 목표로 두면 검사가 거의 자동으로 통과한다.

구현 요령:

- 생성 단계에서 보장: Leonardo는 목표 대비(`ratios: [3, 4.5, 7]`)로 색을 뽑고, Material은 톤 차(40 → 3:1, 50 → 4.5:1)와 contrast curve로, Carbon·USWDS는 등급 차로 보장한다.
- 검사 단계: 짝마다 WCAG 비율을 계산하고 반올림 없이 비교한다(4.499 < 4.5). 반투명 색은 합성 후 색으로 계산한다.
- 브라우저: Chrome DevTools 색 선택기의 Contrast ratio(AA·AAA 선과 'Use suggested color'), CSS Overview의 Contrast issues, Lighthouse.
- 보조 지표로 APCA Lc도 함께 기록해 다크 모드 짝을 비교한다(법적 판단은 WCAG 2.x).

주의할 점:

- WCAG 2 공식은 어두운 색끼리의 조합을 실제보다 좋게 평가하는 알려진 한계가 있다(1차 산출 'WCAG 2.x 명도 대비' 항목) — 다크 모드는 눈으로도 확인한다.

출처:

- [Leonardo — contrast-colors README](https://github.com/adobe/leonardo/tree/main/packages/contrast-colors)
- [Chrome DevTools — Make your website more readable](https://developer.chrome.com/docs/devtools/accessibility/contrast)
- [W3C — Understanding SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 아이콘·이미지의 모드 대응

색 토큰을 바꿔도 이미지와 아이콘은 따라오지 않는다. 모드별 에셋이나 currentColor로 색을 물려받게 만든다.

구현 요령:

- 인라인 SVG 아이콘: `<svg stroke="currentColor">` — 글자 색 토큰을 그대로 따른다(img src나 CSS 배경으로 넣은 SVG에는 적용되지 않음).
- Apple: 보름달 아이콘은 라이트에서 어두운 외곽선이 필요하고 다크에서는 필요 없다 — 필요하면 모드별 아이콘을 따로 만든다.
- <picture><source srcset="chart-dark.png" media="(prefers-color-scheme: dark)"><img src="chart-light.png" alt="…"></picture>
- 흰 배경 사진은 다크에서 살짝 어둡게(Apple) — `img:not([src*='.svg']) { filter: var(--image-filter); }`(web.dev).

주의할 점:

- web.dev 인터뷰에서 사용자 모두 반전된 이미지를 싫어했다 — 사진에 `invert()`를 쓰지 않는다(아이콘에는 쓸 수 있다).

출처:

- [Apple HIG — Dark Mode (Icons and images)](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)


## 7. 팔레트 세트 — 무채색+강조색 (27개)

### IBM Carbon White — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

무채색 회색 층 위에 파란색 하나만 쓰는 절제되고 업무용다운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f4f4f4` |
| border | `#c6c6c6` |
| text | `#161616` |
| textMuted | `#525252` |
| primary | `#0f62fe` |
| onPrimary | `#ffffff` |
| accent | `#0f62fe` |
| success | `#24a148` |
| warning | `#f1c21b` |
| danger | `#da1e28` |
| info | `#0043ce` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 18.10:1 |
| 보조 글자 / 배경 | 7.81:1 |
| 본문 / 표면 | 16.45:1 |
| 주요 색 위 글자 / 주요 색 | 5.00:1 |
| 주요 색 / 배경 | 5.00:1 |
| 강조 / 배경 | 5.00:1 |

어울리는 상황: IBM 제품과 Carbon을 쓰는 기업용 대시보드·관리 화면에 쓰인다. 흰 바탕(White)과 아주 옅은 회색 바탕(Gray 10)은 라이트 화면용이다.

주의: warning(#f1c21b)은 노란색이라 밝은 바탕 위 글자·아이콘 색으로 쓰면 대비가 낮다.

원천 팔레트의 나머지 색: layer02 `#ffffff`, borderStrong01 `#8d8d8d`, focus `#0f62fe`, linkPrimary `#0f62fe`, highlight `#d0e2ff`, supportCautionMajor `#ff832b`

출처: [IBM Carbon Design System (@carbon/themes 11.86.0)](https://unpkg.com/@carbon/themes@11.86.0/js/generated/themes/white.js)

### IBM Carbon Gray 10 — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

무채색 회색 층 위에 파란색 하나만 쓰는 절제되고 업무용다운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#f4f4f4` |
| surface | `#ffffff` |
| border | `#e0e0e0` |
| text | `#161616` |
| textMuted | `#525252` |
| primary | `#0f62fe` |
| onPrimary | `#ffffff` |
| accent | `#0f62fe` |
| success | `#24a148` |
| warning | `#f1c21b` |
| danger | `#da1e28` |
| info | `#0043ce` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.45:1 |
| 보조 글자 / 배경 | 7.10:1 |
| 본문 / 표면 | 18.10:1 |
| 주요 색 위 글자 / 주요 색 | 5.00:1 |
| 주요 색 / 배경 | 4.55:1 |
| 강조 / 배경 | 4.55:1 |

어울리는 상황: IBM 제품과 Carbon을 쓰는 기업용 대시보드·관리 화면에 쓰인다. 흰 바탕(White)과 아주 옅은 회색 바탕(Gray 10)은 라이트 화면용이다.

주의: warning(#f1c21b)은 노란색이라 밝은 바탕 위 글자·아이콘 색으로 쓰면 대비가 낮다.

원천 팔레트의 나머지 색: layer02 `#f4f4f4`, borderStrong01 `#8d8d8d`, focus `#0f62fe`, linkPrimary `#0f62fe`, highlight `#d0e2ff`, supportCautionMajor `#ff832b`

출처: [IBM Carbon Design System (@carbon/themes 11.86.0)](https://unpkg.com/@carbon/themes@11.86.0/js/generated/themes/g10.js)

### IBM Carbon Gray 90 — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

무채색 회색 층 위에 파란색 하나만 쓰는 절제되고 업무용다운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#262626` |
| surface | `#393939` |
| border | `#6f6f6f` |
| text | `#f4f4f4` |
| textMuted | `#c6c6c6` |
| primary | `#4589ff` |
| onPrimary | `#ffffff` |
| accent | `#4589ff` |
| success | `#42be65` |
| warning | `#f1c21b` |
| danger | `#ff8389` |
| info | `#4589ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 13.76:1 |
| 보조 글자 / 배경 | 8.86:1 |
| 본문 / 표면 | 10.50:1 |
| 주요 색 위 글자 / 주요 색 | 3.35:1 |
| 주요 색 / 배경 | 4.52:1 |
| 강조 / 배경 | 4.52:1 |

어울리는 상황: IBM 제품과 Carbon을 쓰는 기업용 대시보드·관리 화면에 쓰인다. Gray 90·Gray 100은 다크 화면용이며 Gray 100이 가장 어둡다.

주의: 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.35:1.

원천 팔레트의 나머지 색: layer02 `#525252`, borderStrong01 `#8d8d8d`, focus `#ffffff`, linkPrimary `#78a9ff`, highlight `#002d9c`, supportCautionMajor `#ff832b`

출처: [IBM Carbon Design System (@carbon/themes 11.86.0)](https://unpkg.com/@carbon/themes@11.86.0/js/generated/themes/g90.js)

### IBM Carbon Gray 100 — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

무채색 회색 층 위에 파란색 하나만 쓰는 절제되고 업무용다운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#161616` |
| surface | `#262626` |
| border | `#525252` |
| text | `#f4f4f4` |
| textMuted | `#c6c6c6` |
| primary | `#4589ff` |
| onPrimary | `#ffffff` |
| accent | `#4589ff` |
| success | `#42be65` |
| warning | `#f1c21b` |
| danger | `#fa4d56` |
| info | `#4589ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.45:1 |
| 보조 글자 / 배경 | 10.59:1 |
| 본문 / 표면 | 13.76:1 |
| 주요 색 위 글자 / 주요 색 | 3.35:1 |
| 주요 색 / 배경 | 5.41:1 |
| 강조 / 배경 | 5.41:1 |

어울리는 상황: IBM 제품과 Carbon을 쓰는 기업용 대시보드·관리 화면에 쓰인다. Gray 90·Gray 100은 다크 화면용이며 Gray 100이 가장 어둡다.

주의: 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.35:1.

원천 팔레트의 나머지 색: layer02 `#393939`, borderStrong01 `#6f6f6f`, focus `#ffffff`, linkPrimary `#78a9ff`, highlight `#001d6c`, supportCautionMajor `#ff832b`

출처: [IBM Carbon Design System (@carbon/themes 11.86.0)](https://unpkg.com/@carbon/themes@11.86.0/js/generated/themes/g100.js)

### Shopify Polaris — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS / 커머스 / 정보 밀도 높음

주요 버튼까지 진회색으로 칠하고 색은 링크와 상태에만 쓰는 차분한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#f1f1f1` |
| surface | `#ffffff` |
| border | `#e3e3e3` |
| text | `#303030` |
| textMuted | `#616161` |
| primary | `#303030` |
| onPrimary | `#ffffff` |
| accent | `#005bd3` |
| success | `#047b5d` |
| warning | `#ffb800` |
| danger | `#c70a24` |
| info | `#91d0ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 11.69:1 |
| 보조 글자 / 배경 | 5.48:1 |
| 본문 / 표면 | 13.20:1 |
| 주요 색 위 글자 / 주요 색 | 13.20:1 |
| 주요 색 / 배경 | 11.69:1 |
| 강조 / 배경 | 5.41:1 |

어울리는 상황: 토큰 설명대로 Shopify 관리자(admin) 화면의 기본 바탕·카드·버튼 색이다. 상품·주문을 다루는 관리 화면처럼 정보가 많은 업무 화면에 맞다.

주의: info(#91d0ff)는 하늘색 채움 색이라 그 위에 흰 글자를 올리면 대비가 낮다.

원천 팔레트의 나머지 색: color-bg-fill-magic `#8051ff`, color-text-success `#014b40`, color-text-warning `#5e4200`, color-text-critical `#8e0b21`, color-text-info `#003a5a`

출처: [Shopify Polaris (@shopify/polaris-tokens 9.4.2)](https://unpkg.com/@shopify/polaris-tokens@9.4.2/dist/esm/src/themes/base/color.mjs)

### Adobe Spectrum — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

무채색 바탕에 파란 강조색 하나를 쓰는 작업 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f8f8f8` |
| border | `#dadada` |
| text | `#292929` |
| textMuted | `#505050` |
| primary | `#3b63fb` |
| onPrimary | `#ffffff` |
| accent | `#3b63fb` |
| success | `#05834e` |
| warning | `#fc7d00` |
| danger | `#d73220` |
| info | `#3b63fb` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 14.55:1 |
| 보조 글자 / 배경 | 8.06:1 |
| 본문 / 표면 | 13.70:1 |
| 주요 색 위 글자 / 주요 색 | 4.81:1 |
| 주요 색 / 배경 | 4.81:1 |
| 강조 / 배경 | 4.81:1 |

어울리는 상황: Adobe 제품 UI용 디자인 시스템 토큰이다. 무채색 바탕이라 이미지 같은 콘텐츠가 돋보여야 하는 편집 도구 화면에 맞다.

주의: warning(notice) 주황 채움 위 흰 글자는 대비가 낮을 수 있다.

원천 팔레트의 나머지 색: accent-content-color-default `#3b63fb`, negative-content-color-default `#d73220`, gray-500 `#8f8f8f`

출처: [Adobe Spectrum (@adobe/spectrum-tokens 15.9.1)](https://unpkg.com/@adobe/spectrum-tokens@15.9.1/src/color-aliases.json)

### Adobe Spectrum — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

무채색 바탕에 파란 강조색 하나를 쓰는 작업 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#111111` |
| surface | `#1b1b1b` |
| border | `#393939` |
| text | `#dbdbdb` |
| textMuted | `#afafaf` |
| primary | `#4069fd` |
| onPrimary | `#ffffff` |
| accent | `#4069fd` |
| success | `#068850` |
| warning | `#e06400` |
| danger | `#df3422` |
| info | `#4069fd` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 13.64:1 |
| 보조 글자 / 배경 | 8.61:1 |
| 본문 / 표면 | 12.44:1 |
| 주요 색 위 글자 / 주요 색 | 4.51:1 |
| 주요 색 / 배경 | 4.19:1 |
| 강조 / 배경 | 4.19:1 |

어울리는 상황: Adobe 제품 UI용 디자인 시스템 토큰이다. 무채색 바탕이라 이미지 같은 콘텐츠가 돋보여야 하는 편집 도구 화면에 맞다.

주의: warning(notice) 주황 채움 위 흰 글자는 대비가 낮을 수 있다. 4.5:1 미달 쌍: 주요 색/배경 4.19:1.

원천 팔레트의 나머지 색: accent-content-color-default `#5681ff`, negative-content-color-default `#fc432e`, gray-500 `#6d6d6d`

출처: [Adobe Spectrum (@adobe/spectrum-tokens 15.9.1)](https://unpkg.com/@adobe/spectrum-tokens@15.9.1/src/color-aliases.json)

### Ant Design 기본 테마 — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS / 대시보드·데이터 / 정보 밀도 높음

흰 바탕에 밝은 파랑을 쓰는 전형적인 업무용 웹 앱 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#ffffff` |
| border | `#d9d9d9` |
| text | `#1f1f1f` |
| textMuted | `#595959` |
| primary | `#1677ff` |
| onPrimary | `#ffffff` |
| accent | `#1677ff` |
| success | `#52c41a` |
| warning | `#faad14` |
| danger | `#ff4d4f` |
| info | `#1677ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.48:1 |
| 보조 글자 / 배경 | 7.00:1 |
| 본문 / 표면 | 16.48:1 |
| 주요 색 위 글자 / 주요 색 | 4.10:1 |
| 주요 색 / 배경 | 4.10:1 |
| 강조 / 배경 | 4.10:1 |

어울리는 상황: Ant Design 기본 테마 값이다. 표·폼이 많은 기업용 관리 화면에 맞다.

주의: success(#52c41a)·warning(#faad14)·danger(#ff4d4f)는 밝은 채움 색이라 흰 바탕 위 글자색으로 쓰면 4.5:1에 못 미친다. info와 주요 색이 같은 값이다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 4.10:1, 주요 색/배경 4.10:1. text는 원천의 반투명 값(rgba(0,0,0,0.88))을 #ffffff 위에 합성한 값 / 보조 글자는 원천의 반투명 값(rgba(0,0,0,0.65))을 #ffffff 위에 합성한 값.

원천 팔레트의 나머지 색: geekblue-6 `#2f54eb`, purple-6 `#722ed1`, blue-1 `#e6f4ff`, blue-7 `#0958d9`

출처: [Ant Design 6.7.2 (seed 토큰 + @ant-design/colors 8.0.1)](https://unpkg.com/antd@6.7.2/es/theme/themes/seed.js)

### 토스 TDS — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰) / 모바일 앱

회색 바탕 위에 토스 파랑 하나를 쓰는 산뜻한 금융 앱 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f2f4f6` |
| border | `#e5e8eb` |
| text | `#191f28` |
| textMuted | `#6b7684` |
| primary | `#3182f6` |
| onPrimary | `#ffffff` |
| accent | `#3182f6` |
| success | `#03b26c` |
| warning | `#fe9800` |
| danger | `#f04452` |
| info | `#3182f6` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.56:1 |
| 보조 글자 / 배경 | 4.62:1 |
| 본문 / 표면 | 15.02:1 |
| 주요 색 위 글자 / 주요 색 | 3.71:1 |
| 주요 색 / 배경 | 3.71:1 |
| 강조 / 배경 | 3.71:1 |

어울리는 상황: 토스가 배포한 TDS 색 패키지의 adaptive 색으로, 라이트·다크가 같은 토큰 이름으로 바뀐다. 숫자와 버튼이 중심인 모바일 금융 화면에 맞다.

주의: info와 주요 색이 같은 값이다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.71:1, 주요 색/배경 3.71:1.

원천 팔레트의 나머지 색: adaptiveBlue50 `#e8f3ff`, adaptiveBlue700 `#1b64da`, adaptiveGrey100 `#f2f4f6`, adaptiveYellow500 `#ffc342`, adaptivePurple500 `#a234c7`, adaptiveTeal500 `#18a5a5`

출처: [Toss Design System (@toss/tds-colors 0.1.0)](https://unpkg.com/@toss/tds-colors@0.1.0/colors.light.css)

### 토스 TDS — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰) / 모바일 앱

회색 바탕 위에 토스 파랑 하나를 쓰는 산뜻한 금융 앱 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#17171c` |
| surface | `#101013` |
| border | `#3c3c47` |
| text | `#ffffff` |
| textMuted | `#9e9ea4` |
| primary | `#3485fa` |
| onPrimary | `#ffffff` |
| accent | `#3485fa` |
| success | `#16bb76` |
| warning | `#f18600` |
| danger | `#f04251` |
| info | `#3485fa` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 17.86:1 |
| 보조 글자 / 배경 | 6.70:1 |
| 본문 / 표면 | 19.00:1 |
| 주요 색 위 글자 / 주요 색 | 3.57:1 |
| 주요 색 / 배경 | 5.00:1 |
| 강조 / 배경 | 5.00:1 |

어울리는 상황: 토스가 배포한 TDS 색 패키지의 adaptive 색으로, 라이트·다크가 같은 토큰 이름으로 바뀐다. 숫자와 버튼이 중심인 모바일 금융 화면에 맞다.

주의: info와 주요 색이 같은 값이다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.57:1.

원천 팔레트의 나머지 색: adaptiveBlue50 `#202c4d`, adaptiveBlue700 `#61b0ff`, adaptiveGrey100 `#2c2c35`, adaptiveYellow500 `#ffb134`, adaptivePurple500 `#ae3dd1`, adaptiveTeal500 `#2eaab2`

출처: [Toss Design System (@toss/tds-colors 0.1.0)](https://unpkg.com/@toss/tds-colors@0.1.0/colors.dark.css)

### 당근 SEED — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 모바일 앱 / 커머스

무채색 바탕에 당근 주황 하나를 쓰는 밝고 친근한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f3f4f5` |
| border | `#dcdee3` |
| text | `#1a1c20` |
| textMuted | `#555d6d` |
| primary | `#ff6600` |
| onPrimary | `#ffffff` |
| accent | `#ff6600` |
| success | `#079171` |
| warning | `#9b7821` |
| danger | `#fa342c` |
| info | `#217cf9` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 17.06:1 |
| 보조 글자 / 배경 | 6.62:1 |
| 본문 / 표면 | 15.49:1 |
| 주요 색 위 글자 / 주요 색 | 2.94:1 |
| 주요 색 / 배경 | 2.94:1 |
| 강조 / 배경 | 2.94:1 |

어울리는 상황: 당근 SEED 디자인 시스템 토큰이다. 사진과 글이 섞인 모바일 목록·피드 화면에 맞다.

주의: 주황 주요 색 위 흰 글자는 굵고 큰 버튼 글자에만 쓰는 편이 안전하다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 2.94:1 (3:1 미달), 주요 색/배경 2.94:1 (3:1 미달). 테두리는 원천의 반투명 값(#000f3323)을 #ffffff 위에 합성한 값.

원천 팔레트의 나머지 색: fg-brand `#ff6600`, bg-brand-weak `#fff2ec`, bg-positive-solid `#079171`, bg-critical-solid `#fa342c`, bg-informative-solid `#217cf9`

출처: [Daangn SEED Design (@seed-design/css 3.4.0)](https://unpkg.com/@seed-design/css@3.4.0/base.css)

### 당근 SEED — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 모바일 앱 / 커머스

무채색 바탕에 당근 주황 하나를 쓰는 밝고 친근한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#16171b` |
| surface | `#1d2025` |
| border | `#494e5a` |
| text | `#f3f4f5` |
| textMuted | `#dcdee3` |
| primary | `#ff6600` |
| onPrimary | `#ffffff` |
| accent | `#ff6600` |
| success | `#22b27f` |
| warning | `#ca901c` |
| danger | `#ff6e60` |
| info | `#41a2f9` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.26:1 |
| 보조 글자 / 배경 | 13.31:1 |
| 본문 / 표면 | 14.83:1 |
| 주요 색 위 글자 / 주요 색 | 2.94:1 |
| 주요 색 / 배경 | 6.10:1 |
| 강조 / 배경 | 6.10:1 |

어울리는 상황: 당근 SEED 디자인 시스템 토큰이다. 사진과 글이 섞인 모바일 목록·피드 화면에 맞다.

주의: 주황 주요 색 위 흰 글자는 굵고 큰 버튼 글자에만 쓰는 편이 안전하다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 2.94:1 (3:1 미달). 테두리는 원천의 반투명 값(#d0deff46)을 #16171b 위에 합성한 값.

원천 팔레트의 나머지 색: fg-brand `#ff6600`, bg-brand-weak `#31241f`, bg-positive-solid `#117956`, bg-critical-solid `#f73526`, bg-informative-solid `#1e82eb`

출처: [Daangn SEED Design (@seed-design/css 3.4.0)](https://unpkg.com/@seed-design/css@3.4.0/base.css)

### Apple 시스템 색 (iOS) — 라이트

분류: 라이트 / 무채색+강조색 / 해당 없음(역할 미배정) / 디자인 시스템 / 모바일 앱

옅은 회색 층과 파란 시스템 색만 쓰는 담백한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#f2f2f7` |
| surface | `#e5e5ea` |
| border | `#d1d1d6` |
| textMuted | `#8e8e93` |
| primary | `#0088ff` |
| accent | `#0088ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 보조 글자 / 배경 | 2.92:1 |
| 주요 색 / 배경 | 3.15:1 |
| 강조 / 배경 | 3.15:1 |

어울리는 상황: iOS·iPadOS 시스템 색이다. HIG는 이 값이 설계 참고용이며 릴리스마다 바뀔 수 있으니 앱에 값을 고정하지 말라고(시스템 색 API를 쓰라고) 안내한다.

주의: HIG 표는 label(본문 글자)·background 값을 숫자로 주지 않아 text·주요 색 위 글자가 비어 있다. 의미 색 역할도 정해 두지 않았다. Blue(#0088ff)는 흰 바탕 글자색으로 대비가 4.5:1에 못 미친다 — 고대비 설정 값 #1e6ef4가 따로 있다. 4.5:1 미달 쌍: 보조 글자/배경 2.92:1 (3:1 미달), 주요 색/배경 3.15:1. text가 비어 있어 본문 대비 등급을 매기지 않았다.

원천 팔레트의 나머지 색: Red `#ff383c`, Orange `#ff8d28`, Yellow `#ffcc00`, Green `#34c759`, Indigo `#6155f5`, Purple `#cb30e0`

출처: [Apple Human Interface Guidelines — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### Apple 시스템 색 (iOS) — 다크

분류: 다크 / 무채색+강조색 / 해당 없음(역할 미배정) / 디자인 시스템 / 모바일 앱

옅은 회색 층과 파란 시스템 색만 쓰는 담백한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#1c1c1e` |
| surface | `#2c2c2e` |
| border | `#3a3a3c` |
| textMuted | `#8e8e93` |
| primary | `#0091ff` |
| accent | `#0091ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 보조 글자 / 배경 | 5.22:1 |
| 주요 색 / 배경 | 5.26:1 |
| 강조 / 배경 | 5.26:1 |

어울리는 상황: iOS·iPadOS 시스템 색이다. HIG는 이 값이 설계 참고용이며 릴리스마다 바뀔 수 있으니 앱에 값을 고정하지 말라고(시스템 색 API를 쓰라고) 안내한다.

주의: HIG 표는 label(본문 글자)·background 값을 숫자로 주지 않아 text·주요 색 위 글자가 비어 있다. 의미 색 역할도 정해 두지 않았다.  text가 비어 있어 본문 대비 등급을 매기지 않았다.

원천 팔레트의 나머지 색: Red `#ff4245`, Orange `#ff9230`, Yellow `#ffd600`, Green `#30d158`, Indigo `#6d7cff`, Purple `#db34f2`

출처: [Apple Human Interface Guidelines — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### Radix Slate + Indigo — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS

푸른 기가 아주 살짝 도는 회색에 남색 강조를 쓴 차분한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fcfcfd` |
| surface | `#f9f9fb` |
| border | `#d9d9e0` |
| text | `#1c2024` |
| textMuted | `#60646c` |
| primary | `#3e63dd` |
| onPrimary | `#ffffff` |
| accent | `#3a5bc7` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 15.98:1 |
| 보조 글자 / 배경 | 5.79:1 |
| 본문 / 표면 | 15.58:1 |
| 주요 색 위 글자 / 주요 색 | 5.21:1 |
| 주요 색 / 배경 | 5.08:1 |
| 강조 / 배경 | 5.85:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 대시보드·SaaS 관리 화면에 맞다.

원천 팔레트의 나머지 색: indigo3 `#edf2fe`, indigo4 `#e1e9ff`, indigo5 `#d2deff`, indigo7 `#abbdf9`, indigo8 `#8da4ef`, indigo10 `#3358d4`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Sand + Amber — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 포트폴리오·브랜드

누런 기가 도는 회색에 호박색을 쓴 따뜻한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fdfdfc` |
| surface | `#f9f9f8` |
| border | `#dad9d6` |
| text | `#21201c` |
| textMuted | `#63635e` |
| primary | `#ffc53d` |
| onPrimary | `#21201c` |
| accent | `#ab6400` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.02:1 |
| 보조 글자 / 배경 | 5.93:1 |
| 본문 / 표면 | 15.48:1 |
| 주요 색 위 글자 / 주요 색 | 10.33:1 |
| 주요 색 / 배경 | 1.55:1 |
| 강조 / 배경 | 4.53:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 노란 계열 브랜드에 맞다.

주의: amber 9단계는 흰 글자가 아니라 어두운 글자와 짝을 이룬다. warning(amber)과 주요 색이 같은 스케일이라 경고와 주요 버튼이 색으로 구분되지 않는다. 4.5:1 미달 쌍: 주요 색/배경 1.55:1 (3:1 미달).

원천 팔레트의 나머지 색: amber3 `#fff7c2`, amber4 `#ffee9c`, amber5 `#fbe577`, amber7 `#e9c162`, amber8 `#e2a336`, amber10 `#ffba18`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Sage + Teal — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰)

초록빛 회색에 청록 강조를 쓴 산뜻한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fbfdfc` |
| surface | `#f7f9f8` |
| border | `#d7dad9` |
| text | `#1a211e` |
| textMuted | `#5f6563` |
| primary | `#12a594` |
| onPrimary | `#ffffff` |
| accent | `#008573` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.06:1 |
| 보조 글자 / 배경 | 5.83:1 |
| 본문 / 표면 | 15.51:1 |
| 주요 색 위 글자 / 주요 색 | 3.07:1 |
| 주요 색 / 배경 | 3.01:1 |
| 강조 / 배경 | 4.47:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 건강·금융 등 청록 계열 브랜드에 맞다.

주의: 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.07:1, 주요 색/배경 3.01:1.

원천 팔레트의 나머지 색: teal3 `#e0f8f3`, teal4 `#ccf3ea`, teal5 `#b8eae0`, teal7 `#83cdc1`, teal8 `#53b9ab`, teal10 `#0d9b8a`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Mauve + Violet — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

보랏빛 회색에 보라 강조를 쓴 부드러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fdfcfd` |
| surface | `#faf9fb` |
| border | `#dbd8e0` |
| text | `#211f26` |
| textMuted | `#65636d` |
| primary | `#6e56cf` |
| onPrimary | `#ffffff` |
| accent | `#6550b9` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 15.92:1 |
| 보조 글자 / 배경 | 5.77:1 |
| 본문 / 표면 | 15.53:1 |
| 주요 색 위 글자 / 주요 색 | 5.39:1 |
| 주요 색 / 배경 | 5.27:1 |
| 강조 / 배경 | 6.03:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 창작·생산성 도구처럼 보라 계열 브랜드에 맞다.

원천 팔레트의 나머지 색: violet3 `#f4f0fe`, violet4 `#ebe4ff`, violet5 `#e1d9ff`, violet7 `#c2b5f5`, violet8 `#aa99ec`, violet10 `#654dc4`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Olive + Grass — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 포트폴리오·브랜드

올리브빛 회색에 풀색 강조를 쓴 자연스러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fcfdfc` |
| surface | `#f8faf8` |
| border | `#d7dad7` |
| text | `#1d211c` |
| textMuted | `#60655f` |
| primary | `#46a758` |
| onPrimary | `#ffffff` |
| accent | `#2a7e3b` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.01:1 |
| 보조 글자 / 배경 | 5.84:1 |
| 본문 / 표면 | 15.56:1 |
| 주요 색 위 글자 / 주요 색 | 3.03:1 |
| 주요 색 / 배경 | 2.97:1 |
| 강조 / 배경 | 4.97:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 초록 계열 브랜드에 맞다.

주의: 주요 색(grass)와 success(green)가 비슷한 초록이라 주요 버튼과 성공 상태를 색만으로 구분하기 어렵다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.03:1, 주요 색/배경 2.97:1 (3:1 미달).

원천 팔레트의 나머지 색: grass3 `#e9f6e9`, grass4 `#daf1db`, grass5 `#c9e8ca`, grass7 `#94ce9a`, grass8 `#65ba74`, grass10 `#3e9b4f`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Slate + Indigo — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 대시보드·데이터 / 업무 도구·SaaS

푸른 기가 아주 살짝 도는 회색에 남색 강조를 쓴 차분한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#111113` |
| surface | `#18191b` |
| border | `#363a3f` |
| text | `#edeef0` |
| textMuted | `#b0b4ba` |
| primary | `#3e63dd` |
| onPrimary | `#ffffff` |
| accent | `#9eb1ff` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.25:1 |
| 보조 글자 / 배경 | 9.06:1 |
| 본문 / 표면 | 15.15:1 |
| 주요 색 위 글자 / 주요 색 | 5.21:1 |
| 주요 색 / 배경 | 3.62:1 |
| 강조 / 배경 | 9.15:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 대시보드·SaaS 관리 화면에 맞다.

주의: 4.5:1 미달 쌍: 주요 색/배경 3.62:1.

원천 팔레트의 나머지 색: indigo3 `#182449`, indigo4 `#1d2e62`, indigo5 `#253974`, indigo7 `#3a4f97`, indigo8 `#435db1`, indigo10 `#5472e4`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Sand + Amber — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 포트폴리오·브랜드

누런 기가 도는 회색에 호박색을 쓴 따뜻한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#111110` |
| surface | `#191918` |
| border | `#3b3a37` |
| text | `#eeeeec` |
| textMuted | `#b5b3ad` |
| primary | `#ffc53d` |
| onPrimary | `#eeeeec` |
| accent | `#ffca16` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.26:1 |
| 보조 글자 / 배경 | 9.01:1 |
| 본문 / 표면 | 15.14:1 |
| 주요 색 위 글자 / 주요 색 | 1.36:1 |
| 주요 색 / 배경 | 11.97:1 |
| 강조 / 배경 | 12.34:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 노란 계열 브랜드에 맞다.

주의: amber 9단계는 흰 글자가 아니라 어두운 글자와 짝을 이룬다. warning(amber)과 주요 색이 같은 스케일이라 경고와 주요 버튼이 색으로 구분되지 않는다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 1.36:1 (3:1 미달).

원천 팔레트의 나머지 색: amber3 `#302008`, amber4 `#3f2700`, amber5 `#4d3000`, amber7 `#714f19`, amber8 `#8f6424`, amber10 `#ffd60a`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Sage + Teal — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰)

초록빛 회색에 청록 강조를 쓴 산뜻한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#101211` |
| surface | `#171918` |
| border | `#373b39` |
| text | `#eceeed` |
| textMuted | `#adb5b2` |
| primary | `#12a594` |
| onPrimary | `#ffffff` |
| accent | `#0bd8b6` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.14:1 |
| 보조 글자 / 배경 | 8.98:1 |
| 본문 / 표면 | 15.16:1 |
| 주요 색 위 글자 / 주요 색 | 3.07:1 |
| 주요 색 / 배경 | 6.12:1 |
| 강조 / 배경 | 10.31:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 건강·금융 등 청록 계열 브랜드에 맞다.

주의: 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.07:1.

원천 팔레트의 나머지 색: teal3 `#0d2d2a`, teal4 `#023b37`, teal5 `#084843`, teal7 `#1c6961`, teal8 `#207e73`, teal10 `#0eb39e`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Mauve + Violet — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

보랏빛 회색에 보라 강조를 쓴 부드러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#121113` |
| surface | `#1a191b` |
| border | `#3c393f` |
| text | `#eeeef0` |
| textMuted | `#b5b2bc` |
| primary | `#6e56cf` |
| onPrimary | `#ffffff` |
| accent | `#baa7ff` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.25:1 |
| 보조 글자 / 배경 | 9.02:1 |
| 본문 / 표면 | 15.12:1 |
| 주요 색 위 글자 / 주요 색 | 5.39:1 |
| 주요 색 / 배경 | 3.49:1 |
| 강조 / 배경 | 9.02:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 창작·생산성 도구처럼 보라 계열 브랜드에 맞다.

주의: 4.5:1 미달 쌍: 주요 색/배경 3.49:1.

원천 팔레트의 나머지 색: violet3 `#291f43`, violet4 `#33255b`, violet5 `#3c2e69`, violet7 `#56468b`, violet8 `#6958ad`, violet10 `#7d66d9`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Olive + Grass — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 디자인 시스템 / 포트폴리오·브랜드

올리브빛 회색에 풀색 강조를 쓴 자연스러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#111210` |
| surface | `#181917` |
| border | `#383a36` |
| text | `#eceeec` |
| textMuted | `#afb5ad` |
| primary | `#46a758` |
| onPrimary | `#ffffff` |
| accent | `#71d083` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.11:1 |
| 보조 글자 / 배경 | 8.98:1 |
| 본문 / 표면 | 15.13:1 |
| 주요 색 위 글자 / 주요 색 | 3.03:1 |
| 주요 색 / 배경 | 6.20:1 |
| 강조 / 배경 | 9.89:1 |

어울리는 상황: Radix 문서의 "natural pairing"(강조색과 가장 가까운 색조의 회색을 고르는 방식)을 따른 조합이다. Radix Themes처럼 앱·웹 UI 전체를 칠하는 용도로 쓴다. 초록 계열 브랜드에 맞다.

주의: 주요 색(grass)와 success(green)가 비슷한 초록이라 주요 버튼과 성공 상태를 색만으로 구분하기 어렵다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.03:1.

원천 팔레트의 나머지 색: grass3 `#1b2a1e`, grass4 `#1d3a24`, grass5 `#25482d`, grass7 `#366740`, grass8 `#3e7949`, grass10 `#53b365`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### GitHub 브랜드 — 라이트

분류: 라이트 / 무채색+강조색 / 고대비(7:1 이상) / 브랜드 / 랜딩·마케팅 / 개발자 도구·문서

거의 무채색인 바탕에 밝은 초록 하나만 쓰는 기술적이고 담백한 인상(가이드: technical, sophisticated, neutral)

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#f2f5f3` |
| surface | `#e4ebe6` |
| border | `#b6bfb8` |
| text | `#101411` |
| textMuted | `#232925` |
| primary | `#0fbf3e` |
| onPrimary | `#101411` |
| accent | `#08872b` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.93:1 |
| 보조 글자 / 배경 | 13.52:1 |
| 본문 / 표면 | 15.33:1 |
| 주요 색 위 글자 / 주요 색 | 7.56:1 |
| 주요 색 / 배경 | 2.24:1 |
| 강조 / 배경 | 4.24:1 |

어울리는 상황: GitHub 마케팅·브랜드 자료의 색이다(제품 UI는 Primer). 개발자 대상 랜딩 페이지·발표 자료에 맞다.

주의: GitHub Green 위에 흰 글자를 쓰면 대비가 낮아 어두운 글자(Gray 6)를 올렸다. 의미 색은 브랜드 팔레트에 없다. 4.5:1 미달 쌍: 주요 색/배경 2.24:1 (3:1 미달).

원천 팔레트의 나머지 색: Green 1 `#bfffd1`, Green 2 `#8cf2a6`, Green 3 `#5fed83`, Green 6 `#0a241b`, Gray 4 `#909692`

출처: [GitHub Brand Toolkit (Primary palette)](https://brand.github.com/foundations/color)

### GitHub 브랜드 — 다크

분류: 다크 / 무채색+강조색 / 고대비(7:1 이상) / 브랜드 / 랜딩·마케팅 / 개발자 도구·문서

검정에 가까운 바탕에 밝은 초록 하나를 쓰는 선명한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#101411` |
| surface | `#232925` |
| border | `#909692` |
| text | `#f2f5f3` |
| textMuted | `#b6bfb8` |
| primary | `#0fbf3e` |
| onPrimary | `#101411` |
| accent | `#5fed83` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.93:1 |
| 보조 글자 / 배경 | 9.85:1 |
| 본문 / 표면 | 13.52:1 |
| 주요 색 위 글자 / 주요 색 | 7.56:1 |
| 주요 색 / 배경 | 7.56:1 |
| 강조 / 배경 | 12.32:1 |

어울리는 상황: 같은 브랜드 팔레트를 어두운 바탕에 배정한 구성이다. 개발자 대상 소개 페이지의 어두운 섹션에 맞다.

주의: 의미 색은 브랜드 팔레트에 없다.

원천 팔레트의 나머지 색: Green 1 `#bfffd1`, Green 2 `#8cf2a6`, Green 5 `#08872b`, Green 6 `#0a241b`, Gray 2 `#e4ebe6`

출처: [GitHub Brand Toolkit (Primary palette)](https://brand.github.com/foundations/color)

### Discord 브랜드 — 다크

분류: 다크 / 무채색+강조색 / 해당 없음(역할 미배정) / 브랜드 / 소셜·채팅

검정 바탕에 푸른 보라(Blurple)를 쓰는 선명한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#000000` |
| primary | `#5865f2` |
| accent | `#e0e3ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 주요 색 / 배경 | 4.56:1 |
| 강조 / 배경 | 16.60:1 |

어울리는 상황: Discord 브랜드 자료(배너·로고 배경)의 색이다. Discord 연동 버튼이나 커뮤니티 소개 페이지에 브랜드 색을 맞출 때 쓴다.

주의: 브랜드 페이지는 UI 역할 색을 공개하지 않아 대부분 비어 있다. Blurple 위 글자색은 정해져 있지 않다. text가 비어 있어 본문 대비 등급을 매기지 않았다.

원천 팔레트의 나머지 색: Blurple `#5865F2`, Light Blurple `#E0E3FF`, Black `#000000`

출처: [Discord Branding](https://discord.com/branding)


## 7. 팔레트 세트 — 단색 (7개)

### Radix Blue 단색 — 라이트

분류: 라이트 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 랜딩·마케팅

바탕부터 글자까지 파랑 한 색조로 칠한 통일감 있는 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fbfdff` |
| surface | `#f4faff` |
| border | `#acd8fc` |
| text | `#113264` |
| textMuted | `#0d74ce` |
| primary | `#0090ff` |
| onPrimary | `#ffffff` |
| accent | `#0d74ce` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 12.38:1 |
| 보조 글자 / 배경 | 4.67:1 |
| 본문 / 표면 | 12.00:1 |
| 주요 색 위 글자 / 주요 색 | 3.26:1 |
| 주요 색 / 배경 | 3.20:1 |
| 강조 / 배경 | 4.67:1 |

어울리는 상황: Radix 문서는 9단계를 웹사이트·앱 배경이나 헤더 배경으로도 쓸 수 있다고 안내한다. 한 스케일만 쓰면 브랜드 색이 화면 전체에 배어든다 — 랜딩 페이지·마케팅 섹션에 맞다.

주의: info(blue)와 주요 색이 같은 스케일이다. 넓은 면적에 색을 칠하므로 본문이 긴 화면에서는 무채색 바탕보다 눈에 띈다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.26:1, 주요 색/배경 3.20:1.

원천 팔레트의 나머지 색: blue3 `#e6f4fe`, blue4 `#d5efff`, blue5 `#c2e5ff`, blue7 `#8ec8f6`, blue8 `#5eb1ef`, blue10 `#0588f0`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Crimson 단색 — 라이트

분류: 라이트 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 랜딩·마케팅

바탕부터 글자까지 진홍 한 색조로 칠한 강렬한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fffcfd` |
| surface | `#fef7f9` |
| border | `#f3bed1` |
| text | `#621639` |
| textMuted | `#cb1d63` |
| primary | `#e93d82` |
| onPrimary | `#ffffff` |
| accent | `#cb1d63` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 12.16:1 |
| 보조 글자 / 배경 | 5.29:1 |
| 본문 / 표면 | 11.74:1 |
| 주요 색 위 글자 / 주요 색 | 3.85:1 |
| 주요 색 / 배경 | 3.78:1 |
| 강조 / 배경 | 5.29:1 |

어울리는 상황: 한 스케일만 쓰는 구성이라 브랜드 색이 화면 전체에 배어든다. 짧은 캠페인·이벤트 페이지에 맞다.

주의: danger(red)와 주요 색(crimson)가 가까운 색조라 오류와 주요 버튼이 색으로 구분되기 어렵다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.85:1, 주요 색/배경 3.78:1.

원천 팔레트의 나머지 색: crimson3 `#ffe9f0`, crimson4 `#fedce7`, crimson5 `#facedd`, crimson7 `#eaacc3`, crimson8 `#e093b2`, crimson10 `#df3478`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Blue 단색 — 다크

분류: 다크 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 랜딩·마케팅

바탕부터 글자까지 파랑 한 색조로 칠한 통일감 있는 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#0d1520` |
| surface | `#111927` |
| border | `#104d87` |
| text | `#c2e6ff` |
| textMuted | `#70b8ff` |
| primary | `#0090ff` |
| onPrimary | `#ffffff` |
| accent | `#70b8ff` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 14.02:1 |
| 보조 글자 / 배경 | 8.72:1 |
| 본문 / 표면 | 13.47:1 |
| 주요 색 위 글자 / 주요 색 | 3.26:1 |
| 주요 색 / 배경 | 5.62:1 |
| 강조 / 배경 | 8.72:1 |

어울리는 상황: Radix 문서는 9단계를 웹사이트·앱 배경이나 헤더 배경으로도 쓸 수 있다고 안내한다. 한 스케일만 쓰면 브랜드 색이 화면 전체에 배어든다 — 랜딩 페이지·마케팅 섹션에 맞다.

주의: info(blue)와 주요 색이 같은 스케일이다. 넓은 면적에 색을 칠하므로 본문이 긴 화면에서는 무채색 바탕보다 눈에 띈다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.26:1.

원천 팔레트의 나머지 색: blue3 `#0d2847`, blue4 `#003362`, blue5 `#004074`, blue7 `#205d9e`, blue8 `#2870bd`, blue10 `#3b9eff`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Radix Crimson 단색 — 다크

분류: 다크 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 랜딩·마케팅

바탕부터 글자까지 진홍 한 색조로 칠한 강렬한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#191114` |
| surface | `#201318` |
| border | `#6d2545` |
| text | `#fdd3e8` |
| textMuted | `#ff92ad` |
| primary | `#e93d82` |
| onPrimary | `#ffffff` |
| accent | `#ff92ad` |
| success | `#30a46c` |
| warning | `#ffc53d` |
| danger | `#e5484d` |
| info | `#0090ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 13.84:1 |
| 보조 글자 / 배경 | 8.81:1 |
| 본문 / 표면 | 13.41:1 |
| 주요 색 위 글자 / 주요 색 | 3.85:1 |
| 주요 색 / 배경 | 4.82:1 |
| 강조 / 배경 | 8.81:1 |

어울리는 상황: 한 스케일만 쓰는 구성이라 브랜드 색이 화면 전체에 배어든다. 짧은 캠페인·이벤트 페이지에 맞다.

주의: danger(red)와 주요 색(crimson)가 가까운 색조라 오류와 주요 버튼이 색으로 구분되기 어렵다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.85:1.

원천 팔레트의 나머지 색: crimson3 `#381525`, crimson4 `#4d122f`, crimson5 `#5c1839`, crimson7 `#873356`, crimson8 `#b0436e`, crimson10 `#ee518a`

출처: [Radix Colors 3.0.0](https://unpkg.com/@radix-ui/colors@3.0.0/index.js)

### Tailwind CSS v4 slate + indigo — 라이트

분류: 라이트 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS / 랜딩·마케팅

푸른 기가 살짝 도는 slate 회색에 남색 강조를 쓴 깔끔한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f8fafc` |
| border | `#e2e8f0` |
| text | `#0f172b` |
| textMuted | `#62748e` |
| primary | `#4f39f6` |
| onPrimary | `#ffffff` |
| accent | `#4f39f6` |
| success | `#00a63e` |
| warning | `#fe9a00` |
| danger | `#e7000b` |
| info | `#0084d1` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 17.83:1 |
| 보조 글자 / 배경 | 4.76:1 |
| 본문 / 표면 | 17.04:1 |
| 주요 색 위 글자 / 주요 색 | 6.46:1 |
| 주요 색 / 배경 | 6.46:1 |
| 강조 / 배경 | 6.46:1 |

어울리는 상황: Tailwind 기본 팔레트로 바로 만들 수 있는 구성이라 Tailwind를 쓰는 웹 앱·랜딩 페이지의 출발점으로 맞다.

주의: hex는 OKLCH를 변환한 값이라 넓은 색역(P3) 화면에서 보이는 색과 조금 다르다.

원천 팔레트의 나머지 색: indigo-50 `#eef2ff`, indigo-700 `#432dd7`, slate-100 `#f1f5f9`, slate-700 `#314158`, violet-600 `#7f22fe`, emerald-600 `#009966`

출처: [Tailwind CSS v4 기본 팔레트 (theme.css)](https://raw.githubusercontent.com/tailwindlabs/tailwindcss/main/packages/tailwindcss/theme.css)

### Tailwind CSS v4 slate + indigo — 다크

분류: 다크 / 단색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS / 랜딩·마케팅

푸른 기가 살짝 도는 slate 회색에 남색 강조를 쓴 깔끔한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#020618` |
| surface | `#0f172b` |
| border | `#1d293d` |
| text | `#f8fafc` |
| textMuted | `#90a1b9` |
| primary | `#615fff` |
| onPrimary | `#ffffff` |
| accent | `#7c86ff` |
| success | `#05df72` |
| warning | `#ffb900` |
| danger | `#ff6467` |
| info | `#00bcff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 19.27:1 |
| 보조 글자 / 배경 | 7.66:1 |
| 본문 / 표면 | 17.04:1 |
| 주요 색 위 글자 / 주요 색 | 4.58:1 |
| 주요 색 / 배경 | 4.40:1 |
| 강조 / 배경 | 6.44:1 |

어울리는 상황: Tailwind 기본 팔레트로 바로 만들 수 있는 구성이라 Tailwind를 쓰는 웹 앱·랜딩 페이지의 출발점으로 맞다.

주의: hex는 OKLCH를 변환한 값이라 넓은 색역(P3) 화면에서 보이는 색과 조금 다르다. 4.5:1 미달 쌍: 주요 색/배경 4.40:1.

원천 팔레트의 나머지 색: indigo-50 `#eef2ff`, indigo-700 `#432dd7`, slate-100 `#f1f5f9`, slate-700 `#314158`, violet-600 `#7f22fe`, emerald-600 `#009966`

출처: [Tailwind CSS v4 기본 팔레트 (theme.css)](https://raw.githubusercontent.com/tailwindlabs/tailwindcss/main/packages/tailwindcss/theme.css)

### Nord — 라이트

분류: 라이트 / 단색 / 고대비(7:1 이상) / 테마 팔레트 / 콘텐츠·읽기

흰 눈빛 바탕에 회청색 글자와 푸른 강조를 쓴 서늘하고 담백한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#eceff4` |
| surface | `#e5e9f0` |
| border | `#d8dee9` |
| text | `#2e3440` |
| textMuted | `#4c566a` |
| primary | `#5e81ac` |
| onPrimary | `#eceff4` |
| accent | `#81a1c1` |
| success | `#a3be8c` |
| warning | `#ebcb8b` |
| danger | `#bf616a` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.84:1 |
| 보조 글자 / 배경 | 6.40:1 |
| 본문 / 표면 | 10.26:1 |
| 주요 색 위 글자 / 주요 색 | 3.50:1 |
| 주요 색 / 배경 | 3.50:1 |
| 강조 / 배경 | 2.34:1 |

어울리는 상황: Nord의 밝은 화면 방식으로 문서·노트 앱처럼 읽는 화면에 맞다.

주의: Aurora 의미 색(nord13 노랑, nord14 초록)은 밝은 바탕에서 대비가 낮아 글자색으로 쓰기 어렵다. 주요 색(nord10) 위 글자 대비도 낮다. 4.5:1 미달 쌍: 주요 색 위 글자/주요 색 3.50:1, 주요 색/배경 3.50:1.

원천 팔레트의 나머지 색: nord7 `#8fbcbb`, nord8 `#88c0d0`, nord12 `#d08770`, nord15 `#b48ead`, nord1 `#3b4252`, nord2 `#434c5e`

출처: [Nord (Arctic Ice Studio)](https://www.nordtheme.com/docs/colors-and-palettes)


## 7. 팔레트 세트 — 유사색 (9개)

### Material 3 baseline — 라이트

분류: 라이트 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 모바일 앱

보라 기운의 주요 색과 같은 계열로 물든 중성색이 어우러진 부드러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fef7ff` |
| surface | `#f7f2fa` |
| border | `#cac4d0` |
| text | `#1d1b20` |
| textMuted | `#49454f` |
| primary | `#6750a4` |
| onPrimary | `#ffffff` |
| accent | `#7d5260` |
| danger | `#b3261e` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.23:1 |
| 보조 글자 / 배경 | 8.88:1 |
| 본문 / 표면 | 15.48:1 |
| 주요 색 위 글자 / 주요 색 | 6.44:1 |
| 주요 색 / 배경 | 6.12:1 |
| 강조 / 배경 | 6.15:1 |

어울리는 상황: Material 3 컴포넌트(@material/web)의 기본 색 토큰이다. 브랜드 색이 아직 없는 Material 기반 앱의 출발점으로 맞다.

주의: success·warning·info 역할이 Material 3 시스템 색에 없어 비어 있다. 의미 색이 필요하면 따로 정해야 한다.

원천 팔레트의 나머지 색: secondary `#625b71`, primary-container `#eaddff`, tertiary-container `#ffd8e4`, error-container `#f9dedc`, inverse-surface `#322f35`, outline `#79747e`

출처: [Material Design 3 (Google, @material/web 2.5.0 토큰)](https://unpkg.com/@material/web@2.5.0/tokens/versions/latest/sass/_md-sys-color.scss)

### Material 3 baseline — 다크

분류: 다크 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 모바일 앱

보라 기운의 주요 색과 같은 계열로 물든 중성색이 어우러진 부드러운 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#141218` |
| surface | `#211f26` |
| border | `#49454f` |
| text | `#e6e0e9` |
| textMuted | `#cac4d0` |
| primary | `#d0bcff` |
| onPrimary | `#381e72` |
| accent | `#efb8c8` |
| danger | `#f2b8b5` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 14.35:1 |
| 보조 글자 / 배경 | 10.91:1 |
| 본문 / 표면 | 12.57:1 |
| 주요 색 위 글자 / 주요 색 | 7.71:1 |
| 주요 색 / 배경 | 10.91:1 |
| 강조 / 배경 | 10.94:1 |

어울리는 상황: Material 3 컴포넌트(@material/web)의 기본 색 토큰이다. 브랜드 색이 아직 없는 Material 기반 앱의 출발점으로 맞다.

주의: success·warning·info 역할이 Material 3 시스템 색에 없어 비어 있다. 의미 색이 필요하면 따로 정해야 한다.

원천 팔레트의 나머지 색: secondary `#ccc2dc`, primary-container `#4f378b`, tertiary-container `#633b48`, error-container `#8c1d18`, inverse-surface `#e6e0e9`, outline `#938f99`

출처: [Material Design 3 (Google, @material/web 2.5.0 토큰)](https://unpkg.com/@material/web@2.5.0/tokens/versions/latest/sass/_md-sys-color__dark.scss)

### GitHub Primer Light — 라이트

분류: 라이트 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 개발자 도구·문서

흰 바탕에 초록 버튼과 파란 링크가 나뉘어 있는 깔끔한 개발 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f6f8fa` |
| border | `#d1d9e0` |
| text | `#1f2328` |
| textMuted | `#59636e` |
| primary | `#1f883d` |
| onPrimary | `#ffffff` |
| accent | `#0969da` |
| success | `#1a7f37` |
| warning | `#9a6700` |
| danger | `#d1242f` |
| info | `#0969da` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 15.80:1 |
| 보조 글자 / 배경 | 6.11:1 |
| 본문 / 표면 | 14.84:1 |
| 주요 색 위 글자 / 주요 색 | 4.52:1 |
| 주요 색 / 배경 | 4.52:1 |
| 강조 / 배경 | 5.19:1 |

어울리는 상황: GitHub 웹 화면이 실제로 쓰는 테마다. 코드 리뷰·문서처럼 글이 많은 개발 도구 화면에 맞다.

주의: 주요 색(초록)와 success(초록)가 같은 계열이라 버튼과 성공 상태를 색만으로는 구분하기 어렵다.

원천 팔레트의 나머지 색: bgColor-emphasis `#25292e`, bgColor-accent-emphasis `#0969da`, fgColor-done `#8250df`, fgColor-onEmphasis `#ffffff`

출처: [GitHub Primer (@primer/primitives 11.10.0)](https://unpkg.com/@primer/primitives@11.10.0/dist/css/functional/themes/light.css)

### GitHub Primer Dark — 다크

분류: 다크 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 개발자 도구·문서

푸른 기가 도는 검정 바탕에 초록 버튼·파란 링크를 쓰는 개발 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#0d1117` |
| surface | `#151b23` |
| border | `#3d444d` |
| text | `#f0f6fc` |
| textMuted | `#9198a1` |
| primary | `#238636` |
| onPrimary | `#ffffff` |
| accent | `#4493f8` |
| success | `#3fb950` |
| warning | `#d29922` |
| danger | `#f85149` |
| info | `#4493f8` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 17.39:1 |
| 보조 글자 / 배경 | 6.50:1 |
| 본문 / 표면 | 15.91:1 |
| 주요 색 위 글자 / 주요 색 | 4.63:1 |
| 주요 색 / 배경 | 4.09:1 |
| 강조 / 배경 | 6.11:1 |

어울리는 상황: GitHub 웹 화면이 실제로 쓰는 테마다. 개발 도구의 다크 모드 기본값으로 맞다.

주의: 주요 색(초록)와 success(초록)가 같은 계열이라 버튼과 성공 상태를 색만으로는 구분하기 어렵다. 4.5:1 미달 쌍: 주요 색/배경 4.09:1.

원천 팔레트의 나머지 색: bgColor-emphasis `#3d444d`, bgColor-accent-emphasis `#1f6feb`, fgColor-done `#ab7df8`, fgColor-onEmphasis `#ffffff`

출처: [GitHub Primer (@primer/primitives 11.10.0)](https://unpkg.com/@primer/primitives@11.10.0/dist/css/functional/themes/dark.css)

### GitHub Primer Light high contrast — 라이트

분류: 라이트 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 개발자 도구·문서

라이트 테마보다 글자·테두리를 더 진하게 한 선명한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#e6eaef` |
| border | `#454c54` |
| text | `#010409` |
| textMuted | `#454c54` |
| primary | `#055d20` |
| onPrimary | `#ffffff` |
| accent | `#023b95` |
| success | `#04591f` |
| warning | `#603700` |
| danger | `#960d1e` |
| info | `#023b95` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 20.54:1 |
| 보조 글자 / 배경 | 8.70:1 |
| 본문 / 표면 | 17.00:1 |
| 주요 색 위 글자 / 주요 색 | 8.10:1 |
| 주요 색 / 배경 | 8.10:1 |
| 강조 / 배경 | 10.18:1 |

어울리는 상황: GitHub 웹 화면이 실제로 쓰는 테마다. GitHub 설정에서 고를 수 있는 라이트 고대비 테마다.

주의: 주요 색(초록)와 success(초록)가 같은 계열이라 버튼과 성공 상태를 색만으로는 구분하기 어렵다.

원천 팔레트의 나머지 색: bgColor-emphasis `#25292e`, bgColor-accent-emphasis `#0349b4`, fgColor-done `#5e2bb4`, fgColor-onEmphasis `#ffffff`

출처: [GitHub Primer (@primer/primitives 11.10.0)](https://unpkg.com/@primer/primitives@11.10.0/dist/css/functional/themes/light-high-contrast.css)

### GitHub Primer Dark high contrast — 다크

분류: 다크 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 개발자 도구·문서

검정에 가까운 바탕에 밝은 글자를 쓴 가장 선명한 다크 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#010409` |
| surface | `#151b23` |
| border | `#b7bdc8` |
| text | `#ffffff` |
| textMuted | `#b7bdc8` |
| primary | `#006222` |
| onPrimary | `#ffffff` |
| accent | `#74b9ff` |
| success | `#2bd853` |
| warning | `#f0b72f` |
| danger | `#ff9492` |
| info | `#74b9ff` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 20.54:1 |
| 보조 글자 / 배경 | 10.88:1 |
| 본문 / 표면 | 17.31:1 |
| 주요 색 위 글자 / 주요 색 | 7.58:1 |
| 주요 색 / 배경 | 2.71:1 |
| 강조 / 배경 | 9.90:1 |

어울리는 상황: GitHub 웹 화면이 실제로 쓰는 테마다. GitHub 설정에서 고를 수 있는 다크 고대비 테마다.

주의: 주요 색(초록)와 success(초록)가 같은 계열이라 버튼과 성공 상태를 색만으로는 구분하기 어렵다. 4.5:1 미달 쌍: 주요 색/배경 2.71:1 (3:1 미달).

원천 팔레트의 나머지 색: bgColor-emphasis `#3d444d`, bgColor-accent-emphasis `#194fb1`, fgColor-done `#d3abff`, fgColor-onEmphasis `#ffffff`

출처: [GitHub Primer (@primer/primitives 11.10.0)](https://unpkg.com/@primer/primitives@11.10.0/dist/css/functional/themes/dark-high-contrast.css)

### Atlassian Design System — 라이트

분류: 라이트 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

파란 브랜드 색에 보라색 discovery 색을 더한 정돈된 협업 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#ffffff` |
| border | `#8c8f97` |
| text | `#292a2e` |
| textMuted | `#505258` |
| primary | `#1868db` |
| onPrimary | `#ffffff` |
| accent | `#964ac0` |
| success | `#5b7f24` |
| warning | `#fbc828` |
| danger | `#c9372c` |
| info | `#1868db` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 14.34:1 |
| 보조 글자 / 배경 | 7.81:1 |
| 본문 / 표면 | 14.34:1 |
| 주요 색 위 글자 / 주요 색 | 5.20:1 |
| 주요 색 / 배경 | 5.20:1 |
| 강조 / 배경 | 5.20:1 |

어울리는 상황: Atlassian 제품 UI용 디자인 토큰이다. 이슈 목록·보드처럼 상태 색이 많은 협업 도구 화면에 맞다.

주의: info와 주요 색이 같은 값(#1868db)이라 정보 배지와 주요 버튼이 색으로 구분되지 않는다.

원천 팔레트의 나머지 색: text-brand `#1868db`, link `#1868db`, text-danger `#ae2e24`, text-success `#4c6b1f`, text-warning `#9e4c00`, border-focused `#4688ec`

출처: [Atlassian Design System (@atlaskit/tokens 20.14.0)](https://unpkg.com/@atlaskit/tokens@20.14.0/dist/esm/artifacts/themes/atlassian-light.js)

### Atlassian Design System — 다크

분류: 다크 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 업무 도구·SaaS

파란 브랜드 색에 보라색 discovery 색을 더한 정돈된 협업 도구 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#1f1f21` |
| surface | `#242528` |
| border | `#7e8188` |
| text | `#cecfd2` |
| textMuted | `#a9abaf` |
| primary | `#669df1` |
| onPrimary | `#1f1f21` |
| accent | `#c97cf4` |
| success | `#94c748` |
| warning | `#fbc828` |
| danger | `#f87168` |
| info | `#669df1` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.56:1 |
| 보조 글자 / 배경 | 7.15:1 |
| 본문 / 표면 | 9.84:1 |
| 주요 색 위 글자 / 주요 색 | 6.00:1 |
| 주요 색 / 배경 | 6.00:1 |
| 강조 / 배경 | 6.01:1 |

어울리는 상황: Atlassian 제품 UI용 디자인 토큰이다. 이슈 목록·보드처럼 상태 색이 많은 협업 도구 화면에 맞다.

주의: info와 주요 색이 같은 값(#669df1)이라 정보 배지와 주요 버튼이 색으로 구분되지 않는다.

원천 팔레트의 나머지 색: text-brand `#669df1`, link `#669df1`, text-danger `#fd9891`, text-success `#b3df72`, text-warning `#fbc828`, border-focused `#8fb8f6`

출처: [Atlassian Design System (@atlaskit/tokens 20.14.0)](https://unpkg.com/@atlaskit/tokens@20.14.0/dist/esm/artifacts/themes/atlassian-dark.js)

### GOV.UK Design System — 라이트

분류: 라이트 / 유사색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰) / 처음 쓰는 사용자

흰 바탕에 검정 글자, 초록 버튼, 파란 브랜드 색만 쓰는 꾸밈없는 공공 서비스 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f4f8fb` |
| border | `#cecece` |
| text | `#0b0c0c` |
| textMuted | `#484949` |
| primary | `#0f7a52` |
| onPrimary | `#ffffff` |
| accent | `#1d70b8` |
| success | `#0f7a52` |
| danger | `#ca3535` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 19.59:1 |
| 보조 글자 / 배경 | 9.03:1 |
| 본문 / 표면 | 18.34:1 |
| 주요 색 위 글자 / 주요 색 | 5.35:1 |
| 주요 색 / 배경 | 5.35:1 |
| 강조 / 배경 | 5.17:1 |

어울리는 상황: 영국 정부 서비스(GOV.UK)의 신청·민원 화면 색이다. 누구나 써야 하는 공공 서비스의 입력 양식에 맞다.

주의: warning·info 기능 색이 없어 비어 있다. 포커스 표시는 노란색(#ffdd00)으로 따로 정해져 있다.

원천 팔레트의 나머지 색: focus (yellow) `#ffdd00`, link (blue shade-10) `#1a65a6`, orange `#f47738`, purple `#54319f`

출처: [GOV.UK Frontend 6.6.0](https://unpkg.com/govuk-frontend@6.6.0/dist/govuk/settings/_colours-functional.scss)


## 7. 팔레트 세트 — 보색 (5개)

### Nord — 다크

분류: 다크 / 보색 / 고대비(7:1 이상) / 테마 팔레트 / 대시보드·데이터 / 개발자 도구·문서

회청색 바탕에 얼음빛 하늘색을 쓴 차갑고 차분한 인상(Nord 문서가 Frost를 얼어붙은 극지의 물에 비유)

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#2e3440` |
| surface | `#3b4252` |
| border | `#434c5e` |
| text | `#d8dee9` |
| textMuted | `#4c566a` |
| primary | `#88c0d0` |
| onPrimary | `#2e3440` |
| accent | `#d08770` |
| success | `#a3be8c` |
| warning | `#ebcb8b` |
| danger | `#bf616a` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 9.25:1 |
| 보조 글자 / 배경 | 1.69:1 |
| 본문 / 표면 | 7.45:1 |
| 주요 색 위 글자 / 주요 색 | 6.24:1 |
| 주요 색 / 배경 | 6.24:1 |
| 강조 / 배경 | 4.39:1 |

어울리는 상황: Nord 문서가 색마다 UI 요소별 용도(주 강조, 보조 강조, 오류, 경고, 성공)를 정해 두어 다크 대시보드·개발 도구 UI에 옮기기 쉽다.

주의: 보조 글자로 쓴 nord3(주석 색)는 바탕 대비가 매우 낮아 보조 글자로 쓰기 어렵다 — 문서도 주석처럼 눈에 덜 띄어야 할 요소용이라고 한다. info 역할은 정해져 있지 않다. 4.5:1 미달 쌍: 보조 글자/배경 1.69:1 (3:1 미달).

원천 팔레트의 나머지 색: nord7 `#8fbcbb`, nord9 `#81a1c1`, nord10 `#5e81ac`, nord15 `#b48ead`, nord5 `#e5e9f0`, nord6 `#eceff4`

출처: [Nord (Arctic Ice Studio)](https://www.nordtheme.com/docs/colors-and-palettes)

### Solarized — 다크

분류: 다크 / 보색 / 표준(4.5:1 이상) / 테마 팔레트 / 개발자 도구·문서

짙은 청록 바탕에 명도 대비를 낮춘 글자를 쓴 눈부심 적은 인상(README: 밝기 대비는 낮추고 색상 대비는 유지)

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#002b36` |
| surface | `#073642` |
| border | `#586e75` |
| text | `#839496` |
| textMuted | `#586e75` |
| primary | `#268bd2` |
| onPrimary | `#002b36` |
| accent | `#cb4b16` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 4.75:1 |
| 보조 글자 / 배경 | 2.79:1 |
| 본문 / 표면 | 4.11:1 |
| 주요 색 위 글자 / 주요 색 | 4.08:1 |
| 주요 색 / 배경 | 4.08:1 |
| 강조 / 배경 | 3.26:1 |

어울리는 상황: 코드 편집기·터미널에서 오래 읽는 화면용으로 만들어졌다. 밝은 모드와 같은 강조색을 공유해 두 모드를 오가는 앱에 맞다.

주의: README가 밝기 대비를 일부러 낮췄다고 밝힌다. 의미 색 역할이 정해져 있지 않아 비어 있다. 4.5:1 미달 쌍: 보조 글자/배경 2.79:1 (3:1 미달), 주요 색 위 글자/주요 색 4.08:1, 주요 색/배경 4.08:1.

원천 팔레트의 나머지 색: yellow `#b58900`, red `#dc322f`, magenta `#d33682`, violet `#6c71c4`, cyan `#2aa198`, green `#859900`, base1 `#93a1a1`

출처: [Solarized (Ethan Schoonover)](https://raw.githubusercontent.com/altercation/solarized/master/README.md)

### Solarized — 라이트

분류: 라이트 / 보색 / 저대비(4.5:1 미만) / 테마 팔레트 / 개발자 도구·문서

누런 종이빛 바탕에 회청색 글자를 쓴 부드러운 인상(README가 그늘에서 종이책을 읽는 경험에 비유)

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fdf6e3` |
| surface | `#eee8d5` |
| border | `#93a1a1` |
| text | `#657b83` |
| textMuted | `#93a1a1` |
| primary | `#268bd2` |
| onPrimary | `#fdf6e3` |
| accent | `#cb4b16` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 4.13:1 |
| 보조 글자 / 배경 | 2.48:1 |
| 본문 / 표면 | 3.64:1 |
| 주요 색 위 글자 / 주요 색 | 3.41:1 |
| 주요 색 / 배경 | 3.41:1 |
| 강조 / 배경 | 4.27:1 |

어울리는 상황: 글을 오래 읽는 편집기·문서 화면에 맞다. 다크와 강조색이 같아 모드를 바꿔도 색 의미가 유지된다.

주의: README가 밝기 대비를 일부러 낮췄다고 밝힌다. 의미 색 역할이 정해져 있지 않아 비어 있다. 4.5:1 미달 쌍: 본문/배경 4.13:1, 보조 글자/배경 2.48:1 (3:1 미달), 주요 색 위 글자/주요 색 3.41:1, 주요 색/배경 3.41:1.

원천 팔레트의 나머지 색: yellow `#b58900`, red `#dc322f`, magenta `#d33682`, violet `#6c71c4`, cyan `#2aa198`, green `#859900`, base01 `#586e75`

출처: [Solarized (Ethan Schoonover)](https://raw.githubusercontent.com/altercation/solarized/master/README.md)

### Gruvbox — 라이트

분류: 라이트 / 보색 / 고대비(7:1 이상) / 테마 팔레트 / 개발자 도구·문서

누런 크림색 바탕에 진한 흙빛 원색을 쓴 따뜻한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fbf1c7` |
| surface | `#ebdbb2` |
| border | `#d5c4a1` |
| text | `#3c3836` |
| textMuted | `#7c6f64` |
| primary | `#af3a03` |
| onPrimary | `#fbf1c7` |
| accent | `#076678` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.22:1 |
| 보조 글자 / 배경 | 4.29:1 |
| 본문 / 표면 | 8.45:1 |
| 주요 색 위 글자 / 주요 색 | 5.40:1 |
| 주요 색 / 배경 | 5.40:1 |
| 강조 / 배경 | 5.82:1 |

어울리는 상황: 편집기의 밝은 모드로 쓰이며, 다크와 같은 색 구성을 유지해 모드 전환이 자연스럽다.

주의: 의미 색 역할이 정해져 있지 않아 비어 있다. 4.5:1 미달 쌍: 보조 글자/배경 4.29:1.

원천 팔레트의 나머지 색: faded_red `#9d0006`, faded_green `#79740e`, faded_yellow `#b57614`, faded_purple `#8f3f71`, faded_aqua `#427b58`

출처: [Gruvbox (morhetz)](https://raw.githubusercontent.com/morhetz/gruvbox/master/colors/gruvbox.vim)

### Tokyo Night Day — 라이트

분류: 라이트 / 보색 / 표준(4.5:1 이상) / 테마 팔레트 / 개발자 도구·문서

푸른 회색 바탕에 파란 글자를 쓴 서늘한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#e1e2e7` |
| surface | `#c4c8da` |
| border | `#a8aecb` |
| text | `#3760bf` |
| textMuted | `#6172b0` |
| primary | `#2e7de9` |
| onPrimary | `#e1e2e7` |
| accent | `#b15c00` |
| warning | `#8c6c3e` |
| danger | `#c64343` |
| info | `#07879d` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 4.52:1 |
| 보조 글자 / 배경 | 3.57:1 |
| 본문 / 표면 | 3.52:1 |
| 주요 색 위 글자 / 주요 색 | 3.11:1 |
| 주요 색 / 배경 | 3.11:1 |
| 강조 / 배경 | 3.69:1 |

어울리는 상황: Tokyo Night의 밝은 변형으로, 본문 글자부터 파란색이라 파랑 한 색조가 화면을 채운다.

주의: success 역할(hint는 있으나 성공 의미가 아님)이 없어 비어 있다. 4.5:1 미달 쌍: 보조 글자/배경 3.57:1, 주요 색 위 글자/주요 색 3.11:1, 주요 색/배경 3.11:1.

원천 팔레트의 나머지 색: magenta `#9854f1`, cyan `#007197`, green `#587539`, purple `#7847bd`, teal `#118c74`, red `#f52a65`

출처: [Tokyo Night (folke/tokyonight.nvim)](https://raw.githubusercontent.com/folke/tokyonight.nvim/main/extras/lua/tokyonight_day.lua)


## 7. 팔레트 세트 — 분할 보색 (5개)

### USWDS 기본 테마 — 라이트

분류: 라이트 / 분할 보색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰)

진한 파랑과 빨강을 함께 쓰는, 미국 국기를 떠올리게 하는 공공 사이트 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f0f0f0` |
| border | `#dfe1e2` |
| text | `#1b1b1b` |
| textMuted | `#565c65` |
| primary | `#005ea2` |
| onPrimary | `#ffffff` |
| accent | `#d83933` |
| success | `#00a91c` |
| warning | `#ffbe2e` |
| danger | `#d54309` |
| info | `#00bde3` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 17.22:1 |
| 보조 글자 / 배경 | 6.74:1 |
| 본문 / 표면 | 15.11:1 |
| 주요 색 위 글자 / 주요 색 | 6.72:1 |
| 주요 색 / 배경 | 6.72:1 |
| 강조 / 배경 | 4.61:1 |

어울리는 상황: 미국 연방 정부 웹사이트의 기본 테마다. USWDS 문서는 주요 색·secondary·강조색을 약 60/30/10 비율로 쓰라고 안내한다.

주의: secondary 빨강(#d83933)과 error(#d54309)가 가까운 색이라 강조와 오류를 색만으로 구분하기 어렵다. info·warning은 밝은 색이라 흰 바탕 글자색으로 쓰면 대비가 낮다.

원천 팔레트의 나머지 색: primary-vivid `#0050d8`, primary-dark `#1a4480`, accent-cool `#00bde3`, accent-warm `#fa9441`, base `#71767a`

출처: [U.S. Web Design System 3 (theme·state 토큰 표)](https://designsystem.digital.gov/design-tokens/color/theme-tokens/)

### KRDS 대한민국 정부 디자인 시스템 — 라이트

분류: 라이트 / 분할 보색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰)

흰 바탕(또는 검정 바탕)에 정부 파랑과 붉은 point 색을 쓰는 공공 서비스 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#ffffff` |
| surface | `#f4f5f6` |
| border | `#b1b8be` |
| text | `#1e2124` |
| textMuted | `#464c53` |
| primary | `#256ef4` |
| onPrimary | `#ffffff` |
| accent | `#d63d4a` |
| success | `#228738` |
| warning | `#ffb114` |
| danger | `#de3412` |
| info | `#0b78cb` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 16.18:1 |
| 보조 글자 / 배경 | 8.68:1 |
| 본문 / 표면 | 14.82:1 |
| 주요 색 위 글자 / 주요 색 | 4.55:1 |
| 주요 색 / 배경 | 4.55:1 |
| 강조 / 배경 | 4.54:1 |

어울리는 상황: 대한민국 디지털 정부 서비스용 디자인 시스템이다. 정부·공공기관 웹사이트의 기본 화면에 쓴다.

주의: point 빨강과 danger 빨강이 가까워 강조와 오류를 색만으로 구분하기 어렵다. warning(노랑)은 글자색으로 쓰기에 대비가 낮다.

원천 팔레트의 나머지 색: text-primary `#0b50d0`, text-point `#ab2b36`, surface-primary-subtler `#ecf2fe`, border-gray-dark `#58616a`

출처: [KRDS (krds-uiux 1.1.0, NIA 배포)](https://unpkg.com/krds-uiux@1.1.0/resources/css/token/krds_tokens.css)

### KRDS 대한민국 정부 디자인 시스템 — 고대비(high-contrast)

분류: 다크 / 분할 보색 / 고대비(7:1 이상) / 디자인 시스템 / 금융·공공(신뢰)

흰 바탕(또는 검정 바탕)에 정부 파랑과 붉은 point 색을 쓰는 공공 서비스 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#000000` |
| surface | `#131416` |
| border | `#464c53` |
| text | `#f4f5f6` |
| textMuted | `#cdd1d5` |
| primary | `#256ef4` |
| onPrimary | `#ffffff` |
| accent | `#d63d4a` |
| success | `#228738` |
| warning | `#ffb114` |
| danger | `#de3412` |
| info | `#0b78cb` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 19.24:1 |
| 보조 글자 / 배경 | 13.68:1 |
| 본문 / 표면 | 16.89:1 |
| 주요 색 위 글자 / 주요 색 | 4.55:1 |
| 주요 색 / 배경 | 4.62:1 |
| 강조 / 배경 | 4.63:1 |

어울리는 상황: 대한민국 디지털 정부 서비스용 디자인 시스템이다. KRDS 토큰의 high-contrast 모드 값으로, 검정 바탕에 밝은 글자를 쓴다.

주의: 주요 색 버튼 색이 라이트와 같은 값이라 검정 바탕 대비가 라이트보다 낮다. point 빨강과 danger 빨강이 가깝다.

원천 팔레트의 나머지 색: text-primary `#b1cefb`, text-point `#ebadb2`, surface-primary-subtler `#020f27`, border-gray-dark `#8a949e`

출처: [KRDS (krds-uiux 1.1.0, NIA 배포)](https://unpkg.com/krds-uiux@1.1.0/resources/css/token/krds_tokens.css)

### Dracula Alucard — 라이트

분류: 라이트 / 분할 보색 / 고대비(7:1 이상) / 테마 팔레트 / 개발자 도구·문서

아이보리 바탕에 Dracula 색을 진하게 낮춘 차분한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#fffbeb` |
| surface | `#cfcfde` |
| border | `#6c664b` |
| text | `#1f1f1f` |
| textMuted | `#6c664b` |
| primary | `#644ac9` |
| onPrimary | `#fffbeb` |
| accent | `#14710a` |
| danger | `#cb3a2a` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 15.89:1 |
| 보조 글자 / 배경 | 5.56:1 |
| 본문 / 표면 | 10.70:1 |
| 주요 색 위 글자 / 주요 색 | 6.02:1 |
| 주요 색 / 배경 | 6.02:1 |
| 강조 / 배경 | 5.96:1 |

어울리는 상황: Dracula의 공식 라이트 변형(Alucard)으로, 다크 Dracula를 쓰는 개발 도구에 라이트 모드를 더할 때 맞다.

주의: 명세에서 Red가 오류와 경고를 함께 맡아 warning을 따로 두지 않았다(없음). 보조 글자(Comment)는 대비가 낮다.

원천 팔레트의 나머지 색: Pink `#a3144d`, Cyan `#036a96`, Orange `#a34d14`, Yellow `#846e15`, Current Line `#6c664b`

출처: [Dracula Theme (공식 명세)](https://draculatheme.com/spec)

### Tokyo Night — 다크(Night)

분류: 다크 / 분할 보색 / 고대비(7:1 이상) / 테마 팔레트 / 개발자 도구·문서 / 대시보드·데이터

짙은 남색 바탕에 네온처럼 밝은 파랑·보라를 쓴 도시 야경 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#1a1b26` |
| surface | `#292e42` |
| border | `#3b4261` |
| text | `#c0caf5` |
| textMuted | `#565f89` |
| primary | `#7aa2f7` |
| onPrimary | `#1a1b26` |
| accent | `#ff9e64` |
| warning | `#e0af68` |
| danger | `#db4b4b` |
| info | `#0db9d7` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.59:1 |
| 보조 글자 / 배경 | 2.76:1 |
| 본문 / 표면 | 8.32:1 |
| 주요 색 위 글자 / 주요 색 | 6.79:1 |
| 주요 색 / 배경 | 6.79:1 |
| 강조 / 배경 | 8.40:1 |

어울리는 상황: Neovim 테마(VS Code 테마에서 이식)이며 Kitty·Alacritty·iTerm 등 터미널용 색도 제공한다. 다크 개발 도구·대시보드에 맞다.

주의: success 역할(hint는 있으나 성공 의미가 아님)이 없어 비어 있다. 보조 글자로 쓴 comment는 대비가 낮다. 4.5:1 미달 쌍: 보조 글자/배경 2.76:1 (3:1 미달).

원천 팔레트의 나머지 색: magenta `#bb9af7`, cyan `#7dcfff`, green `#9ece6a`, purple `#9d7cd8`, teal `#1abc9c`, red `#f7768e`

출처: [Tokyo Night (folke/tokyonight.nvim)](https://raw.githubusercontent.com/folke/tokyonight.nvim/main/extras/lua/tokyonight_night.lua)


## 7. 팔레트 세트 — 삼각 (6개)

### GitHub Primer Dark dimmed — 다크

분류: 다크 / 삼각 / 고대비(7:1 이상) / 디자인 시스템 / 개발자 도구·문서

순수 다크보다 바탕을 밝힌 회청색으로, 눈부심을 줄인 다크 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#212830` |
| surface | `#262c36` |
| border | `#3d444d` |
| text | `#d1d7e0` |
| textMuted | `#9198a1` |
| primary | `#347d39` |
| onPrimary | `#ffffff` |
| accent | `#478be6` |
| success | `#57ab5a` |
| warning | `#c69026` |
| danger | `#e5534b` |
| info | `#478be6` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.28:1 |
| 보조 글자 / 배경 | 5.11:1 |
| 본문 / 표면 | 9.70:1 |
| 주요 색 위 글자 / 주요 색 | 5.07:1 |
| 주요 색 / 배경 | 2.93:1 |
| 강조 / 배경 | 4.33:1 |

어울리는 상황: GitHub 웹 화면이 실제로 쓰는 테마다. GitHub 설정에서 고를 수 있는 다크 테마 중 대비가 낮은 쪽이다.

주의: 주요 색(초록)와 success(초록)가 같은 계열이라 버튼과 성공 상태를 색만으로는 구분하기 어렵다. 4.5:1 미달 쌍: 주요 색/배경 2.93:1 (3:1 미달).

원천 팔레트의 나머지 색: bgColor-emphasis `#3d444d`, bgColor-accent-emphasis `#316dca`, fgColor-done `#986ee2`, fgColor-onEmphasis `#f0f6fc`

출처: [GitHub Primer (@primer/primitives 11.10.0)](https://unpkg.com/@primer/primitives@11.10.0/dist/css/functional/themes/dark-dimmed.css)

### Dracula — 다크

분류: 다크 / 삼각 / 고대비(7:1 이상) / 테마 팔레트 / 개발자 도구·문서

어두운 보랏빛 바탕에 형광에 가까운 원색들을 쓴 화려한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#282a36` |
| surface | `#44475a` |
| border | `#6272a4` |
| text | `#f8f8f2` |
| textMuted | `#6272a4` |
| primary | `#bd93f9` |
| onPrimary | `#282a36` |
| accent | `#50fa7b` |
| danger | `#ff5555` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 13.36:1 |
| 보조 글자 / 배경 | 3.03:1 |
| 본문 / 표면 | 8.59:1 |
| 주요 색 위 글자 / 주요 색 | 5.90:1 |
| 주요 색 / 배경 | 5.90:1 |
| 강조 / 배경 | 10.38:1 |

어울리는 상황: 편집기·터미널용으로 만든 다크 테마이고, 명세가 색마다 용도를 정해 두었다. 개발 도구·코드 보기 화면에 맞다.

주의: 명세에서 Red가 오류와 경고를 함께 맡아 warning을 따로 두지 않았다(없음). 보조 글자(Comment)는 대비가 낮다. 4.5:1 미달 쌍: 보조 글자/배경 3.03:1.

원천 팔레트의 나머지 색: Pink `#ff79c6`, Cyan `#8be9fd`, Orange `#ffb86c`, Yellow `#f1fa8c`, Current Line `#6272a4`

출처: [Dracula Theme (공식 명세)](https://draculatheme.com/spec)

### Gruvbox — 다크

분류: 다크 / 삼각 / 고대비(7:1 이상) / 테마 팔레트 / 개발자 도구·문서

갈색 기운의 따뜻한 어두운 바탕에 레트로 느낌의 바랜 원색을 쓴 인상(README: "retro groove")

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#282828` |
| surface | `#3c3836` |
| border | `#504945` |
| text | `#ebdbb2` |
| textMuted | `#a89984` |
| primary | `#fe8019` |
| onPrimary | `#282828` |
| accent | `#83a598` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 10.75:1 |
| 보조 글자 / 배경 | 5.30:1 |
| 본문 / 표면 | 8.45:1 |
| 주요 색 위 글자 / 주요 색 | 5.84:1 |
| 주요 색 / 배경 | 5.84:1 |
| 강조 / 배경 | 5.48:1 |

어울리는 상황: Vim 테마로, README가 색끼리 쉽게 구분되는 것을 주된 목표로 밝힌다. 색 수가 많은 코드·로그 화면에 맞다.

주의: 의미 색 역할이 정해져 있지 않아 비어 있다.

원천 팔레트의 나머지 색: bright_red `#fb4934`, bright_green `#b8bb26`, bright_yellow `#fabd2f`, bright_purple `#d3869b`, bright_aqua `#8ec07c`, gray_245 `#928374`

출처: [Gruvbox (morhetz)](https://raw.githubusercontent.com/morhetz/gruvbox/master/colors/gruvbox.vim)

### Rosé Pine — 다크

분류: 다크 / 삼각 / 고대비(7:1 이상) / 테마 팔레트 / 콘텐츠·읽기 / 포트폴리오·브랜드

보랏빛 어두운 바탕에 장미·금빛 강조를 쓴 고요하고 세련된 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#191724` |
| surface | `#1f1d2e` |
| border | `#26233a` |
| text | `#e0def4` |
| textMuted | `#908caa` |
| primary | `#c4a7e7` |
| onPrimary | `#191724` |
| accent | `#f6c177` |
| warning | `#f6c177` |
| danger | `#eb6f92` |
| info | `#9ccfd8` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 13.39:1 |
| 보조 글자 / 배경 | 5.48:1 |
| 본문 / 표면 | 12.50:1 |
| 주요 색 위 글자 / 주요 색 | 8.43:1 |
| 주요 색 / 배경 | 8.43:1 |
| 강조 / 배경 | 10.77:1 |

어울리는 상황: 공식 소개대로 "절제된 미니멀리스트"를 겨냥한 테마로, 팔레트 패키지가 CSS 변수와 Tailwind 프리셋을 함께 배포한다. 장식이 적은 개인 블로그·노트 앱에 맞다.

주의: 강조색과 warning이 같은 gold다. success 역할이 정해져 있지 않아 비어 있다.

원천 팔레트의 나머지 색: rose `#ebbcba`, pine `#31748f`, foam `#9ccfd8`, love `#eb6f92`, gold `#f6c177`, muted `#6e6a86`

출처: [Rosé Pine (@rose-pine/palette 4.0.1)](https://unpkg.com/@rose-pine/palette@4.0.1/dist/index.js)

### Rosé Pine Dawn — 라이트

분류: 라이트 / 삼각 / 표준(4.5:1 이상) / 테마 팔레트 / 콘텐츠·읽기 / 포트폴리오·브랜드

따뜻한 아이보리 바탕에 바랜 장미·소나무 색을 쓴 차분한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#faf4ed` |
| surface | `#fffaf3` |
| border | `#f2e9e1` |
| text | `#575279` |
| textMuted | `#797593` |
| primary | `#907aa9` |
| onPrimary | `#faf4ed` |
| accent | `#ea9d34` |
| warning | `#ea9d34` |
| danger | `#b4637a` |
| info | `#56949f` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 6.66:1 |
| 보조 글자 / 배경 | 4.02:1 |
| 본문 / 표면 | 7.00:1 |
| 주요 색 위 글자 / 주요 색 | 3.47:1 |
| 주요 색 / 배경 | 3.47:1 |
| 강조 / 배경 | 2.05:1 |

어울리는 상황: 공식 소개대로 "절제된 미니멀리스트"를 겨냥한 테마로, 팔레트 패키지가 CSS 변수와 Tailwind 프리셋을 함께 배포한다. 장식이 적은 개인 블로그·노트 앱에 맞다.

주의: 강조색과 warning이 같은 gold다. success 역할이 정해져 있지 않아 비어 있다. 밝은 바탕에서 gold·foam은 글자색 대비가 낮다. 4.5:1 미달 쌍: 보조 글자/배경 4.02:1, 주요 색 위 글자/주요 색 3.47:1, 주요 색/배경 3.47:1.

원천 팔레트의 나머지 색: rose `#d7827e`, pine `#286983`, foam `#56949f`, love `#b4637a`, gold `#ea9d34`, muted `#9893a5`

출처: [Rosé Pine (@rose-pine/palette 4.0.1)](https://unpkg.com/@rose-pine/palette@4.0.1/dist/index.js)

### One Dark — 다크

분류: 다크 / 삼각 / 표준(4.5:1 이상) / 테마 팔레트 / 개발자 도구·문서

회청색 어두운 바탕에 채도를 조금 낮춘 원색을 쓴 무난한 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#282c34` |
| surface | `#2c323c` |
| border | `#3e4452` |
| text | `#abb2bf` |
| textMuted | `#5c6370` |
| primary | `#61afef` |
| onPrimary | `#282c34` |
| accent | `#98c379` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 6.57:1 |
| 보조 글자 / 배경 | 2.32:1 |
| 본문 / 표면 | 6.05:1 |
| 주요 색 위 글자 / 주요 색 | 5.92:1 |
| 주요 색 / 배경 | 5.92:1 |
| 강조 / 배경 | 6.94:1 |

어울리는 상황: Vim용 다크 테마로, 상태줄·터미널용 색도 함께 제공한다. 코드 보기 화면에 맞다.

주의: 의미 색 역할이 정해져 있지 않아 비어 있다. 보조 글자(comment_grey)는 대비가 낮다. 4.5:1 미달 쌍: 보조 글자/배경 2.32:1 (3:1 미달).

원천 팔레트의 나머지 색: red `#e06c75`, yellow `#e5c07b`, purple `#c678dd`, cyan `#56b6c2`, dark_yellow `#d19a66`, dark_red `#be5046`

출처: [onedark.vim (joshdick)](https://raw.githubusercontent.com/joshdick/onedark.vim/main/autoload/onedark.vim)


## 7. 팔레트 세트 — 중성색 기반 다색 (5개)

### Catppuccin Latte — 라이트

분류: 라이트 / 중성색 기반 다색 / 고대비(7:1 이상) / 테마 팔레트 / 업무 도구·SaaS

채도를 낮춘 파스텔 강조색 14가지를 쓴 부드러운 인상(공식 소개: "soothing pastel")

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#eff1f5` |
| surface | `#ccd0da` |
| border | `#9ca0b0` |
| text | `#4c4f69` |
| textMuted | `#6c6f85` |
| primary | `#1e66f5` |
| onPrimary | `#eff1f5` |
| accent | `#7287fd` |
| success | `#40a02b` |
| warning | `#df8e1d` |
| danger | `#d20f39` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 7.06:1 |
| 보조 글자 / 배경 | 4.37:1 |
| 본문 / 표면 | 5.17:1 |
| 주요 색 위 글자 / 주요 색 | 4.34:1 |
| 주요 색 / 배경 | 4.34:1 |
| 강조 / 배경 | 2.81:1 |

어울리는 상황: 스타일 가이드가 배경·글자·링크·상태 색의 역할을 정해 두어 웹 앱 테마로 옮기기 쉽다. 팔레트 패키지가 CSS 변수로 값을 제공한다.

주의: Latte의 yellow·green은 밝은 바탕에서 글자색으로 쓰기에 대비가 낮다. 4.5:1 미달 쌍: 보조 글자/배경 4.37:1, 주요 색 위 글자/주요 색 4.34:1, 주요 색/배경 4.34:1.

원천 팔레트의 나머지 색: mauve `#8839ef`, pink `#ea76cb`, peach `#fe640b`, teal `#179299`, sky `#04a5e5`, rosewater `#dc8a78`, mantle `#e6e9ef`, crust `#dce0e8`

출처: [Catppuccin (@catppuccin/palette 1.8.0)](https://unpkg.com/@catppuccin/palette@1.8.0/css/catppuccin.css)

### Catppuccin Frappé — 다크

분류: 다크 / 중성색 기반 다색 / 고대비(7:1 이상) / 테마 팔레트 / 업무 도구·SaaS

채도를 낮춘 파스텔 강조색 14가지를 쓴 부드러운 인상(공식 소개: "soothing pastel")

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#303446` |
| surface | `#414559` |
| border | `#737994` |
| text | `#c6d0f5` |
| textMuted | `#a5adce` |
| primary | `#8caaee` |
| onPrimary | `#303446` |
| accent | `#babbf1` |
| success | `#a6d189` |
| warning | `#e5c890` |
| danger | `#e78284` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 8.06:1 |
| 보조 글자 / 배경 | 5.55:1 |
| 본문 / 표면 | 6.19:1 |
| 주요 색 위 글자 / 주요 색 | 5.34:1 |
| 주요 색 / 배경 | 5.34:1 |
| 강조 / 배경 | 6.72:1 |

어울리는 상황: 스타일 가이드가 배경·글자·링크·상태 색의 역할을 정해 두어 웹 앱 테마로 옮기기 쉽다. 팔레트 패키지가 CSS 변수로 값을 제공한다.

주의: 강조색이 파스텔이라 그 위 글자는 어두운 base를 써야 한다(스타일 가이드의 On Accent = Base).

원천 팔레트의 나머지 색: mauve `#ca9ee6`, pink `#f4b8e4`, peach `#ef9f76`, teal `#81c8be`, sky `#99d1db`, rosewater `#f2d5cf`, mantle `#292c3c`, crust `#232634`

출처: [Catppuccin (@catppuccin/palette 1.8.0)](https://unpkg.com/@catppuccin/palette@1.8.0/css/catppuccin.css)

### Catppuccin Macchiato — 다크

분류: 다크 / 중성색 기반 다색 / 고대비(7:1 이상) / 테마 팔레트 / 업무 도구·SaaS

채도를 낮춘 파스텔 강조색 14가지를 쓴 부드러운 인상(공식 소개: "soothing pastel")

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#24273a` |
| surface | `#363a4f` |
| border | `#6e738d` |
| text | `#cad3f5` |
| textMuted | `#a5adcb` |
| primary | `#8aadf4` |
| onPrimary | `#24273a` |
| accent | `#b7bdf8` |
| success | `#a6da95` |
| warning | `#eed49f` |
| danger | `#ed8796` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 9.92:1 |
| 보조 글자 / 배경 | 6.62:1 |
| 본문 / 표면 | 7.55:1 |
| 주요 색 위 글자 / 주요 색 | 6.57:1 |
| 주요 색 / 배경 | 6.57:1 |
| 강조 / 배경 | 8.17:1 |

어울리는 상황: 스타일 가이드가 배경·글자·링크·상태 색의 역할을 정해 두어 웹 앱 테마로 옮기기 쉽다. 팔레트 패키지가 CSS 변수로 값을 제공한다.

주의: 강조색이 파스텔이라 그 위 글자는 어두운 base를 써야 한다(스타일 가이드의 On Accent = Base).

원천 팔레트의 나머지 색: mauve `#c6a0f6`, pink `#f5bde6`, peach `#f5a97f`, teal `#8bd5ca`, sky `#91d7e3`, rosewater `#f4dbd6`, mantle `#1e2030`, crust `#181926`

출처: [Catppuccin (@catppuccin/palette 1.8.0)](https://unpkg.com/@catppuccin/palette@1.8.0/css/catppuccin.css)

### Catppuccin Mocha — 다크

분류: 다크 / 중성색 기반 다색 / 고대비(7:1 이상) / 테마 팔레트 / 업무 도구·SaaS

채도를 낮춘 파스텔 강조색 14가지를 쓴 부드러운 인상(공식 소개: "soothing pastel")

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#1e1e2e` |
| surface | `#313244` |
| border | `#6c7086` |
| text | `#cdd6f4` |
| textMuted | `#a6adc8` |
| primary | `#89b4fa` |
| onPrimary | `#1e1e2e` |
| accent | `#b4befe` |
| success | `#a6e3a1` |
| warning | `#f9e2af` |
| danger | `#f38ba8` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 11.34:1 |
| 보조 글자 / 배경 | 7.37:1 |
| 본문 / 표면 | 8.69:1 |
| 주요 색 위 글자 / 주요 색 | 7.79:1 |
| 주요 색 / 배경 | 7.79:1 |
| 강조 / 배경 | 9.17:1 |

어울리는 상황: 스타일 가이드가 배경·글자·링크·상태 색의 역할을 정해 두어 웹 앱 테마로 옮기기 쉽다. 팔레트 패키지가 CSS 변수로 값을 제공한다.

주의: 강조색이 파스텔이라 그 위 글자는 어두운 base를 써야 한다(스타일 가이드의 On Accent = Base).

원천 팔레트의 나머지 색: mauve `#cba6f7`, pink `#f5c2e7`, peach `#fab387`, teal `#94e2d5`, sky `#89dceb`, rosewater `#f5e0dc`, mantle `#181825`, crust `#11111b`

출처: [Catppuccin (@catppuccin/palette 1.8.0)](https://unpkg.com/@catppuccin/palette@1.8.0/css/catppuccin.css)

### Rosé Pine Moon — 다크

분류: 다크 / 중성색 기반 다색 / 고대비(7:1 이상) / 테마 팔레트 / 콘텐츠·읽기 / 포트폴리오·브랜드

기본(main)보다 바탕을 조금 밝힌 보랏빛 다크에 여섯 가지 강조색을 고르게 쓰는 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| bg | `#232136` |
| surface | `#2a273f` |
| border | `#393552` |
| text | `#e0def4` |
| textMuted | `#908caa` |
| primary | `#c4a7e7` |
| onPrimary | `#232136` |
| accent | `#c4a7e7` |
| warning | `#f6c177` |
| danger | `#eb6f92` |
| info | `#9ccfd8` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 본문 / 배경 | 11.86:1 |
| 보조 글자 / 배경 | 4.86:1 |
| 본문 / 표면 | 10.90:1 |
| 주요 색 위 글자 / 주요 색 | 7.47:1 |
| 주요 색 / 배경 | 7.47:1 |
| 강조 / 배경 | 7.47:1 |

어울리는 상황: 공식 소개대로 "절제된 미니멀리스트"를 겨냥한 테마로, 팔레트 패키지가 CSS 변수와 Tailwind 프리셋을 함께 배포한다. 장식이 적은 개인 블로그·노트 앱에 맞다.

주의: success 역할이 정해져 있지 않아 비어 있다.

원천 팔레트의 나머지 색: rose `#ea9a97`, pine `#3e8fb0`, foam `#9ccfd8`, love `#eb6f92`, gold `#f6c177`, muted `#6e6a86`

출처: [Rosé Pine (@rose-pine/palette 4.0.1)](https://unpkg.com/@rose-pine/palette@4.0.1/dist/index.js)


## 7. 팔레트 세트 — 데이터 시각화용 범주형 (7개)

### Okabe-Ito — 범주형 9색(R 정의)

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: Okabe·Ito의 배색을 옮긴 범주형 색으로, R palette.colors()의 기본 팔레트다(소스 주석이 Okabe·Ito의 jfly color 페이지를 출처로 단다). 선·막대 그래프의 계열 구분에 맞다.

주의: yellow(#f0e442)·skyblue는 흰 바탕에서 대비가 낮아 얇은 선·작은 글자에는 맞지 않는다.

원천 팔레트의 나머지 색: black `#000000`, orange `#e69f00`, skyblue `#56b4e9`, bluishgreen `#009e73`, yellow `#f0e442`, blue `#0072b2`, vermillion `#d55e00`, reddishpurple `#cc79a7`, gray `#999999`

출처: [Okabe-Ito](https://raw.githubusercontent.com/wch/r-source/trunk/src/library/grDevices/R/colorstuff.R)

### Paul Tol Bright — 범주형

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: 색각 이상에도 구분되도록 고른 기본 범주형 세트로, 선·점 그래프에 맞다.

주의: yellow·cyan은 흰 바탕에서 대비가 낮다. grey는 결측값용으로 쓴다.

원천 팔레트의 나머지 색: blue `#4477aa`, red `#ee6677`, green `#228833`, yellow `#ccbb44`, cyan `#66ccee`, purple `#aa3377`, grey `#bbbbbb`

출처: [Paul Tol Bright](https://raw.githubusercontent.com/Descanonge/tol_colors/master/src/tol_colors/colors.json)

### Paul Tol Vibrant — 범주형

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: Bright보다 채도가 높은 범주형 세트로, 진한 선·점이 필요한 그래프에 맞다.

주의: grey는 결측값용이다. cyan은 흰 바탕에서 대비가 낮다.

원천 팔레트의 나머지 색: orange `#ee7733`, blue `#0077bb`, cyan `#33bbee`, magenta `#ee3377`, red `#cc3311`, teal `#009988`, grey `#bbbbbb`

출처: [Paul Tol Vibrant](https://raw.githubusercontent.com/Descanonge/tol_colors/master/src/tol_colors/colors.json)

### Paul Tol Muted — 범주형

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: 색 수가 많은(9색) 범주형 세트로, 계열이 많은 그래프에 맞다.

주의: 색이 서로 비슷해지는 쌍(rose·wine 등)이 있어 작은 점에는 맞지 않는다. pale_grey는 결측값용이다.

원천 팔레트의 나머지 색: rose `#cc6677`, indigo `#332288`, sand `#ddcc77`, green `#117733`, cyan `#88ccee`, wine `#882255`, teal `#44aa99`, olive `#999933`, purple `#aa4499`, pale_grey `#dddddd`

출처: [Paul Tol Muted](https://raw.githubusercontent.com/Descanonge/tol_colors/master/src/tol_colors/colors.json)

### ColorBrewer Set2 — 범주형 8색

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: 파스텔에 가까운 범주형 세트로, 넓은 면(막대·영역)을 칠하는 그래프에 맞다.

주의: ColorBrewer 데이터는 3색일 때만 색각 이상 안전(blind=1), 4~6색은 불확실(2), 7색 이상은 안전하지 않음(0)으로 표시한다.

원천 팔레트의 나머지 색: 1 `#66c2a5`, 2 `#fc8d62`, 3 `#8da0cb`, 4 `#e78ac3`, 5 `#a6d854`, 6 `#ffd92f`, 7 `#e5c494`, 8 `#b3b3b3`

출처: [ColorBrewer Set2](https://colorbrewer2.org/colorbrewer_schemes.js)

### ColorBrewer Dark2 — 범주형 8색

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: 진한 범주형 세트로, 흰 바탕 위 선·점 그래프에 맞다.

주의: ColorBrewer 데이터는 3색일 때만 색각 이상 안전, 4~6색은 불확실, 7색 이상은 안전하지 않음으로 표시한다.

원천 팔레트의 나머지 색: 1 `#1b9e77`, 2 `#d95f02`, 3 `#7570b3`, 4 `#e7298a`, 5 `#66a61e`, 6 `#e6ab02`, 7 `#a6761d`, 8 `#666666`

출처: [ColorBrewer Dark2](https://colorbrewer2.org/colorbrewer_schemes.js)

### ColorBrewer Paired — 범주형 12색

분류: 데이터 시각화용 범주형 / 해당 없음(역할 미배정) / 색각 안전 / 대시보드·데이터

서로 다른 색상을 고르게 띄워 범주를 구분하는 데이터 시각화용 색 묶음

어울리는 상황: 밝은 색·진한 색이 짝을 이루는 세트로, 두 단계씩 묶이는 범주(예: 작년·올해)를 나타내는 그래프에 맞다.

주의: ColorBrewer 데이터는 3~4색일 때만 색각 이상 안전, 5~9색은 불확실, 10색 이상은 안전하지 않음으로 표시한다. 빨강·초록 짝이 함께 들어 있다.

원천 팔레트의 나머지 색: 1 `#a6cee3`, 2 `#1f78b4`, 3 `#b2df8a`, 4 `#33a02c`, 5 `#fb9a99`, 6 `#e31a1c`, 7 `#fdbf6f`, 8 `#ff7f00`, 9 `#cab2d6`, 10 `#6a3d9a`, 11 `#ffff99`, 12 `#b15928`

출처: [ColorBrewer Paired](https://colorbrewer2.org/colorbrewer_schemes.js)


## 7. 팔레트 세트 — 관계 분류 없음 (1개)

### 카카오 로그인 버튼 — 라이트

분류: 라이트 / 관계 분류 없음 / 해당 없음(역할 미배정) / 브랜드 / 처음 쓰는 사용자

노란 바탕에 검정 글자를 쓰는 눈에 잘 띄는 버튼 인상

아래 표는 역할별 색상값입니다.

| 역할 | 색상값 |
|---|---|
| primary | `#fee500` |
| onPrimary | `#262200` |
| accent | `#fee500` |

아래 표는 WCAG 2.x 식으로 계산한 명도 대비입니다.

| 색 쌍 | 대비 |
|---|---|
| 주요 색 위 글자 / 주요 색 | 12.52:1 |

어울리는 상황: 카카오 로그인 버튼 전용 색이다. 가이드는 이 색 규정을 벗어난 색을 쓰지 말라고 한다 — 로그인 화면의 소셜 로그인 버튼에만 쓴다.

주의: 화면 전체 팔레트가 아니라 버튼 한 개의 색 규정이라 다른 역할은 비어 있다. 주요 색 위 글자는 원천의 반투명 값(rgba(0,0,0,0.85))을 #fee500 위에 합성한 값. text가 비어 있어 본문 대비 등급을 매기지 않았다.

원천 팔레트의 나머지 색: 심볼 `#000000`

출처: [Kakao Developers 카카오 로그인 디자인 가이드](https://developers.kakao.com/docs/latest/ko/kakaologin/design-guide)


## 8. 조합 유형별 어울리는 상황 (14개)

### 단색(모노크로매틱)

Monochromatic

분류: 근거: 업계 관행

한 색상의 명도·채도 단계만 쓰므로 정돈되고 차분하며, 브랜드 색이 강하게 기억된다.

어울리는 상황:

- 브랜드 색 하나를 각인시키려는 랜딩·브랜드 사이트
- 정보 밀도가 높은 앱에서 계층을 명도 단계로만 나눌 때
- 디자인 토큰을 처음 만드는 작은 팀(명도 단계표 하나로 시작)

어울리지 않는 상황:

- 상태(성공·경고·오류)를 구분해야 하는 화면을 이 색만으로 처리할 때
- 범주가 여러 개인 차트

접근성 주의: 색상이 하나라 구분은 명도 차이에만 기대게 된다. 글자와 바탕은 4.5:1, 컴포넌트 경계는 3:1 이상이 되도록 단계 간격을 벌린다(USWDS·KRDS의 매직넘버 50 이상 차이 = 4.5:1).

출처:

- [USWDS — Color overview (grades, magic number)](https://designsystem.digital.gov/design-tokens/color/overview/)
- [KRDS 색상 지침](https://www.krds.go.kr/html/site/style/style_02.html)
- [WCAG 2.2 Understanding 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

### 유사색

Analogous

분류: 근거: 연구

색상환에서 이웃한 색끼리라 조화롭고 부드럽다. 대비가 약해 강조점은 잘 생기지 않는다.

어울리는 상황:

- 웰니스·명상처럼 긴장을 낮추려는 제품
- 배경 그라디언트·일러스트처럼 분위기를 만드는 면
- 자연·여행 사진과 어울리는 브랜드 톤

어울리지 않는 상황:

- CTA를 주변과 확실히 떼어 보여야 하는 화면
- 서로 다른 의미의 상태 색을 나란히 둘 때

접근성 주의: 이웃한 색상은 명도도 비슷하기 쉬워, 색각 이상 사용자에게는 같은 색으로 보일 수 있다. 의미 구분에는 쓰지 않는다.

출처:

- [Schloss & Palmer (2010) Aesthetic response to color combinations: preference, harmony, and similarity](https://doi.org/10.3758/s13414-010-0027-0)

### 보색

Complementary

분류: 근거: 연구

색상환 반대편끼리라 긴장감과 에너지가 크다. 넓은 면적에 같은 비중으로 쓰면 거칠고 눈이 피로하다.

어울리는 상황:

- 중성 바탕 위에서 CTA·알림 배지처럼 작은 면적을 강조할 때
- 스포츠·이벤트·게임 프로모션처럼 강한 에너지가 필요한 화면
- 두 집단을 대비하는 차트(발산형 색 체계의 양 끝)

어울리지 않는 상황:

- 보색 두 색을 같은 면적으로 깔거나 글자와 바탕에 쓰는 경우(특히 빨강 글자/초록 바탕)
- 장시간 읽는 화면

접근성 주의: 빨강-초록 보색 쌍은 적록 색각 이상에서 구분되지 않는다. Buchner & Baumgartner(2007)는 빨강 글자/초록 바탕의 색 대비가 명도 대비 부족을 메우지 못한다고 보고했다.

출처:

- [Schloss & Palmer (2010) Aesthetic response to color combinations](https://doi.org/10.3758/s13414-010-0027-0)
- [Buchner & Baumgartner (2007) Text–background polarity affects performance irrespective of ambient illumination and colour contrast](https://doi.org/10.1080/00140130701306413)

### 분할 보색

Split-complementary

분류: 근거: 업계 관행

보색의 긴장을 남기면서도 한쪽을 두 색으로 나눠 덜 공격적이다. 다채롭지만 통제된 느낌.

어울리는 상황:

- 일러스트·마케팅 그래픽이 많은 소비자 앱
- 교육·어린이 제품의 캐릭터·보상 그래픽
- 주색 하나 + 보조 강조 두 개가 필요한 브랜드

어울리지 않는 상황:

- 업무 도구의 기본 UI 크롬(툴바·사이드바)
- 상태 색과 브랜드 색이 겹쳐 의미가 헷갈리는 경우

접근성 주의: 세 색 중 두 색이 명도가 비슷하면 색각 이상에서 합쳐진다. 흑백으로 바꿔 보고 구분되는지 확인한다.

출처:

- [NN/g — Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/)

### 삼각(트라이어드)

Triadic

분류: 근거: 업계 관행

색상환을 셋으로 나눈 색이라 밝고 장난스럽고 다채롭다. 세 색이 같은 비중이면 산만해진다.

어울리는 상황:

- 어린이·가족용 제품, 게임
- 축제·컨퍼런스 아이덴티티
- 한 색을 주색으로, 나머지 둘을 작은 강조로 쓸 때

어울리지 않는 상황:

- 금융·의료처럼 신중함이 필요한 화면의 기본 톤
- 데이터가 많은 대시보드

접근성 주의: 세 색을 모두 고채도로 쓰면 글자 대비가 떨어지기 쉽다. 글자에는 어두운 중성색을 쓴다.

출처:

- [NN/g — Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/)

### 무채색 + 강조색 하나

Neutral with single accent

분류: 근거: 연구

회색·흰색·검정 위에 한 색만 쓰므로 정돈되고 시선이 강조색으로 바로 간다.

어울리는 상황:

- 랜딩 페이지 CTA 집중
- SaaS·생산성 도구의 기본 UI
- 데이터 대시보드(중성 배경 + 의미 색 절제)
- 이커머스 상품 목록(상품 사진이 색을 담당)

어울리지 않는 상황:

- 강조색을 링크·버튼·장식·비활성 글자에 두루 써서 강조 의미가 사라지는 경우

접근성 주의: 강조색 버튼이라도 글자 대비(4.5:1)와 버튼 경계 대비(3:1)를 맞춘다. 강조를 색으로만 하지 말고 크기·굵기·위치도 함께 쓴다.

출처:

- [NN/g — Using Color to Enhance Your Design (60-30-10, 강조색은 가장 눈에 띄어야 할 것에만)](https://www.nngroup.com/articles/color-enhance-design/)
- [Laws of UX — Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)
- [Hunt (1995) The subtlety of distinctiveness: What von Restorff really did](https://doi.org/10.3758/bf03214414)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 파스텔

Pastel

분류: 근거: 연구

명도가 높고 채도가 낮아 부드럽고 친근하며 각성 수준이 낮다.

어울리는 상황:

- 뷰티·라이프스타일 브랜드(예: Rare Beauty, Glossier)
- 웰니스·여성 건강·육아 앱
- 온보딩·빈 상태 일러스트

어울리지 않는 상황:

- 파스텔 색을 글자·아이콘 색으로 쓰는 경우
- 긴급함을 전해야 하는 경고·오류

접근성 주의: 흰 바탕 위 파스텔은 거의 항상 3:1에 못 미친다. 파스텔은 면(배경)에만 쓰고, 그 위 글자는 어두운 색으로 한다.

출처:

- [Valdez & Mehrabian (1994) Effects of color on emotions](https://doi.org/10.1037/0096-3445.123.4.394)
- [Gorn, Chattopadhyay, Yi & Dahl (1997) Effects of Color as an Executional Cue in Advertising](https://doi.org/10.1287/mnsc.43.10.1387)

### 고채도 비비드

High-saturation vivid

분류: 근거: 연구

채도가 높아 흥분·활력이 크고 눈에 확 띈다. 젊고 대담하지만 오래 보면 피로하다.

어울리는 상황:

- 젊은 층 대상 소비자 앱·캠페인(예: Cash App 네온 그린, The Verge 네온 컬러)
- 이벤트·페스티벌
- 작은 면적의 배지·태그·보상 표시

어울리지 않는 상황:

- 장시간 쓰는 업무 도구의 넓은 면
- 교육 수준이 높은 전문가 대상 B2B 첫 화면(색이 많은 사이트 선호가 낮아지는 경향 — Reinecke & Gajos 2014)
- 광과민 사용자가 있을 수 있는 깜빡이는 영역

접근성 주의: 포화된 빨강의 깜빡임은 WCAG 2.3.1에서 따로 제한한다(초당 3회 이하). 고채도 색끼리 맞닿으면 경계가 떨려 보일 수 있다.

출처:

- [Valdez & Mehrabian (1994) Effects of color on emotions](https://doi.org/10.1037/0096-3445.123.4.394)
- [Gorn et al. (1997) Effects of Color as an Executional Cue in Advertising](https://doi.org/10.1287/mnsc.43.10.1387)
- [Reinecke & Gajos (2014) Quantifying visual preferences around the world](https://doi.org/10.1145/2556288.2557052)
- [WCAG 2.2 Understanding 2.3.1 Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

### 어스 톤

Earth tones

분류: 근거: 업계 관행

갈색·올리브·테라코타·베이지처럼 흙과 식물에서 온 색이라 따뜻하고 차분하며 수공예·자연스러운 인상을 준다.

어울리는 상황:

- 뷰티·라이프스타일 럭셔리(예: Aesop의 차분한 어스톤)
- 친환경·아웃도어 브랜드
- 식음료·카페·레스토랑
- 호텔·리조트

어울리지 않는 상황:

- 기술 신뢰나 속도를 앞세워야 하는 핀테크·개발자 도구의 첫인상
- 탁한 갈색을 넓게 쓰는 경우(평균적으로 갈색·탁한 노랑은 선호가 낮다 — Palmer & Schloss 2010)

접근성 주의: 어스 톤은 중간 명도가 많아 글자 대비가 모자라기 쉽다. 갈색·올리브·주황은 적록 색각 이상에서 서로 비슷해 보인다.

출처:

- [Palmer & Schloss (2010) An ecological valence theory of human color preference](https://doi.org/10.1073/pnas.0906172107)
- [Wikipedia — Color blindness (적록 색각 이상의 혼동 색: 빨강·초록·주황·갈색)](https://en.wikipedia.org/wiki/Color_blindness)

### 다크 + 네온

Dark with neon accents

분류: 근거: 업계 관행

검정에 가까운 바탕 위의 형광 강조색이라 기술적·미래적·야간 분위기를 만든다.

어울리는 상황:

- 개발자 도구·인프라 랜딩(예: Neon의 네온 그린 하이라이트 다크 랜딩)
- 게임·e스포츠·음악
- 크립토·웹3
- 제품 데모·코드가 주인공인 히어로 섹션

어울리지 않는 상황:

- 긴 본문 읽기
- 고령 사용자가 많은 서비스의 기본 모드
- 공공 서비스

접근성 주의: 밝은 바탕에 어두운 글자보다 어두운 바탕에 밝은 글자의 읽기 성적이 대체로 낮다(Piepenbrock 2013·Buchner 2007). Material은 어두운 면에서 고채도 색을 피하고 채도를 낮춘 색을 권한다.

출처:

- [Material Design 2 — Dark theme](https://m2.material.io/design/color/dark-theme.html)
- [Piepenbrock et al. (2013) Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 모노크롬 + 사진

Monochrome UI with photography

분류: 근거: 업계 관행

UI를 흑백으로 비워 사진·작품이 색을 전부 맡는다. 절제되고 편집 디자인 같은 고급스러운 인상.

어울리는 상황:

- 럭셔리 패션 편집숍(예: SSENSE의 흑백 모노톤 UI)
- 미술관·갤러리(예: 리움미술관의 흑백 톤과 큰 작품 이미지)
- 이커머스 상품 목록
- 포트폴리오

어울리지 않는 상황:

- 사진이 부족하거나 품질이 고르지 않은 서비스
- 상태·피드백이 많은 업무 도구

접근성 주의: 사진 위에 글자를 올릴 때 사진의 밝은 부분에서 대비가 무너진다. 어두운 스크림을 깔거나 글자를 사진 밖에 둔다.

출처:

- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 그라디언트 중심

Gradient-led

분류: 근거: 업계 관행

색이 이어지며 변해 움직임·새로움·기술의 인상을 준다. 2010년대 후반 이후 SaaS·AI 랜딩에서 자주 쓰인다.

어울리는 상황:

- AI 제품·SaaS 랜딩 히어로(예: Stripe의 움직이는 그라디언트 메시, Lovable의 그라디언트 배경)
- 브랜드 일러스트·배경 면
- 다크 랜딩의 깊이감(예: Linear)

어울리지 않는 상황:

- 그라디언트 위에 본문 글자를 올리는 경우
- 데이터 값의 크기를 무지개 그라디언트로 나타내는 차트(Borland & Taylor 2007)

접근성 주의: 그라디언트 위 글자는 가장 대비가 낮은 지점에서 4.5:1을 넘어야 한다. 움직이는 그라디언트는 동작 줄이기 설정을 따른다.

출처:

- [Borland & Taylor (2007) Rainbow Color Map (Still) Considered Harmful](https://doi.org/10.1109/mcg.2007.323435)
- [Reinecke et al. (2013) Predicting users' first impressions of website aesthetics](https://doi.org/10.1145/2470654.2481281)

### 흑백 고대비

Black-and-white high contrast

분류: 근거: 업계 관행

검정과 흰색만으로 정밀하고 기술적이며 단호하다. 타이포와 그리드가 그대로 드러난다.

어울리는 상황:

- 개발자 제품 마케팅(예: Vercel의 흑백 고대비·Geist 서체)
- 소셜 피드처럼 콘텐츠가 주인공인 UI(예: Threads의 흑백 톤)
- 타입 파운드리·에디토리얼

어울리지 않는 상황:

- 상태 색이 반드시 필요한 업무 화면을 흑백만으로 처리
- 아주 큰 흰 면에 순수 검정 글자로 장문을 길게 깔 때 눈부심을 호소하는 사용자

접근성 주의: 대비는 충분하지만 줄무늬처럼 반복되는 고대비 패턴은 시각적 불편과 두통을 일으킬 수 있다(Wilkins 1984). NHS는 눈부심을 줄이려고 흰색 대신 옅은 회색 페이지 배경을 쓴다.

출처:

- [Wilkins et al. (1984) A neurological basis for visual discomfort](https://doi.org/10.1093/brain/107.4.989)
- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)

### 따뜻한 뉴트럴(베이지·크림) + 세리프

Warm neutrals

분류: 근거: 업계 관행

흰색 대신 크림·베이지 바탕을 써서 종이처럼 따뜻하고 사람 냄새 나는 인상을 준다.

어울리는 상황:

- AI 대화 제품처럼 차갑게 보이지 않으려는 기술 제품(예: Claude의 따뜻한 베이지 톤과 세리프)
- 출판·에디토리얼·긴 글 읽기
- 프리미엄 B2B 금융(예: Mercury의 세리프+그라디언트)

어울리지 않는 상황:

- 베이지 바탕에 회색 글자를 써서 대비가 모자라는 경우
- 의료·공공처럼 깨끗하고 중립적인 인상이 우선인 화면

접근성 주의: 난독증 유무와 관계없이 따뜻한 배경색(복숭아·주황·노랑)이 차가운 배경색보다 읽기 성적이 좋았다는 연구가 있다(Rello & Bigham 2017). 글자 대비는 따로 확인한다.

출처:

- [Rello & Bigham (2017) Good Background Colors for Readers](https://doi.org/10.1145/3132525.3132546)


## 9. 업종·제품 유형별 색 방향 (17개)

### 핀테크·은행

분류: 근거: 업계 관행

파랑 계열 주색 + 흰 바탕 + 중성 회색이 가장 흔하다. 최근 핀테크는 노랑(카카오뱅크)·네온 그린(Cash App)처럼 한 가지 강한 브랜드 색으로 차별화하기도 한다.

이유: 파랑은 평균적으로 선호가 높고(Palmer & Schloss 2010, Valdez & Mehrabian 1994), 매장 실험에서 파랑 환경이 빨강보다 구매 결과가 좋았다(Bellizzi & Hite 1992). 파랑-유능함 연상은 Labrecque & Milne의 논문 제목이 내건 주장이다(초록은 이번에 읽지 못함). '파랑 = 신뢰'를 직접 측정한 UI 연구는 확인하지 못했으므로 관행으로 본다.

피할 것: 잔액·손익을 빨강/초록으로만 표시하는 것(색각 이상·문화권 차이) — 부호(+/−)와 화살표를 함께 쓴다.

실제 사례:

- [토스 (Toss)](https://toss.im)
- [Mercury](https://mercury.com)
- [Wise](https://wise.com)
- [카카오뱅크](https://www.kakaobank.com)
- [Cash App](https://cash.app)

출처:

- [Palmer & Schloss (2010) An ecological valence theory of human color preference](https://doi.org/10.1073/pnas.0906172107)
- [Bellizzi & Hite (1992) Environmental color, consumer feelings, and purchase likelihood](https://doi.org/10.1002/mar.4220090502)
- [Labrecque & Milne (2012) Exciting red and competent blue](https://doi.org/10.1007/s11747-010-0245-y)

### 주식·투자·크립토

분류: 근거: 연구

중성 바탕(다크 모드 비중이 높음) 위에 상승/하락 두 의미 색만 강하게 쓴다. 상승/하락 색은 지역 관행을 따라야 한다: 미국·유럽은 상승 초록/하락 빨강, 중국 본토·대만·한국은 상승 빨강.

이유: Apple HIG는 영어 Stocks 앱에서는 초록이, 중국어 Stocks 앱에서는 빨강이 상승을 뜻한다고 예로 든다. 빨강으로 금융 데이터를 보여 주면 위험 선호·수익 기대·매매 결정이 달라지고, 이 효과는 빨강이 번영을 뜻하는 중국에서 약해졌다(Bazley et al. 2021). 한국어 위키백과는 양봉 빨강/음봉 파랑을 보통 표기로 적는다.

피할 것: 상승/하락 색을 코드에 하드코딩하는 것 — 로케일과 사용자 설정에 따라 바꾸고, 부호·화살표를 함께 둔다.

실제 사례:

- [Robinhood](https://robinhood.com)
- [업비트 (Upbit)](https://upbit.com)
- [Coinbase](https://www.coinbase.com)
- [Phantom](https://phantom.com)

출처:

- [Apple HIG — Color (Stocks 앱 지역별 상승 색 예시)](https://developer.apple.com/design/human-interface-guidelines/color)
- [Bazley, Cronqvist & Mormann (2021) Visual Finance: The Pervasive Effects of Red on Investor Behavior](https://doi.org/10.1287/mnsc.2020.3747)
- [중국어 위키백과 — K线](https://zh.wikipedia.org/wiki/K线)
- [한국어 위키백과 — 주식 투자](https://ko.wikipedia.org/wiki/주식_투자)

### 헬스케어·의료(병원·공공 의료)

분류: 근거: 업계 관행

파랑 주색 + 옅은 회색 바탕 + 어두운 글자, 빨강은 오류와 긴급에만 쓴다.

이유: NHS 디자인 시스템은 파랑(#005eb8 링크, #003087 dark blue)을 쓰고, 눈부심을 줄이려고 흰색 대신 옅은 회색(#f0f4f5) 페이지 배경을 쓰며, 빨강(#d5281b)은 오류 상태와 긴급 진료 카드에만 쓰라고 한다. 대비는 AA를 지키고 가능하면 AAA를 목표로 한다.

피할 것: 브랜드 색으로 빨강을 넓게 써서 오류·긴급 신호와 섞이는 것.

실제 사례:

- [굿닥 (goodoc)](https://www.goodoc.co.kr)
- [Flo](https://flo.health)

출처:

- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)

### 웰니스·명상·수면

분류: 근거: 연구

파랑·초록·보라 계열의 저채도, 명도가 높거나(낮 모드) 아주 어두운(수면) 톤. 자연 사진·영상을 배경으로 많이 쓴다.

이유: Valdez & Mehrabian(1994)에서 파랑·청록·초록·보라 계열이 가장 쾌적했고, 채도가 높을수록 각성이 커졌다. Gorn et al.(2004)은 더 이완된 느낌을 주는 색이 대기 시간을 짧게 느끼게 했다고 보고했다. 사례로 Calm(자연 영상 배경과 차분한 블루 톤), Headspace(오렌지 캐릭터 일러스트), Oura(다크 기반 헬스 데이터)가 있다.

피할 것: 고채도 빨강·주황을 넓게 깔아 각성을 높이는 것, 수면 전 사용 화면에 밝은 흰 바탕.

실제 사례:

- [Calm](https://www.calm.com)
- [Headspace](https://www.headspace.com)
- [Oura](https://ouraring.com)
- [Gentler Streak](https://gentler.app)

출처:

- [Valdez & Mehrabian (1994) Effects of color on emotions](https://doi.org/10.1037/0096-3445.123.4.394)
- [Gorn et al. (2004) Waiting for the Web: How Screen Color Affects Time Perception](https://doi.org/10.1509/jmkr.41.2.215.28668)

### 교육·어린이

분류: 근거: 업계 관행

밝은 원색·삼각 조합과 캐릭터 색을 많이 쓰고, 학습 본문 영역은 흰 바탕 + 어두운 글자로 차분하게 둔다.

이유: 밝고 다채로운 색은 관행이다. '빨강이 시험 성적을 떨어뜨린다'(Elliot et al. 2007)는 자주 인용되지만, 67개 효과 크기 메타분석은 출판 편향을 보정하면 근거가 남지 않는다고 결론 냈다(Gnambs 2020). 오답·오류를 빨강으로 표시하는 것 자체를 연구로 금지할 근거는 약하다.

피할 것: 학습 본문까지 고채도 배경을 깔아 읽기를 방해하는 것, 정답/오답을 초록/빨강만으로 구분하는 것.

실제 사례:

- [Duolingo](https://www.duolingo.com)
- [Khan Academy](https://www.khanacademy.org)
- [Quizlet](https://quizlet.com)
- [Synthesis](https://www.synthesis.com)

출처:

- [Elliot et al. (2007) The effect of red on performance attainment](https://doi.org/10.1037/0096-3445.136.1.154)
- [Gnambs (2020) Limited evidence for the effect of red color on cognitive performance: A meta-analysis](https://doi.org/10.3758/s13423-020-01772-1)

### 이커머스·리테일

분류: 근거: 연구

흰 바탕과 무채색 UI로 상품 사진이 색을 맡게 하고, 장바구니·구매 버튼에 브랜드 강조색 하나를 쓴다. 일부는 단일 브랜드 색으로 강하게 기억시킨다(컬리의 보라).

이유: Hall & Hanna(2004)에서 선호되는 색(파랑·유채색)이 심미 평가와 구매 의도를 높였고, 심미 평가가 구매 의도와 관련됐다. Pelet & Papadopoulou(2012)는 색상과 명도가 기분을 거쳐 기억과 구매 의도에 영향을 준다고 보고했다. Baymard는 카드 입력 영역을 테두리·배경색으로 감싸 구분하면 보안이 더 느껴진다고 한다.

피할 것: 할인·품절·경고에 모두 빨강을 써서 의미가 섞이는 것, 상품 사진 색을 왜곡하는 색 배경.

실제 사례:

- [컬리 Kurly](https://www.kurly.com/)
- [MUJI 無印良品](https://www.muji.com/)
- [29CM](https://www.29cm.co.kr/)
- [HAY](https://www.hay.com/)
- [Allbirds](https://www.allbirds.com/)

출처:

- [Hall & Hanna (2004) The impact of web page text-background colour combinations](https://doi.org/10.1080/01449290410001669932)
- [Pelet & Papadopoulou (2012) The effect of colors of e-commerce websites](https://doi.org/10.1057/ejis.2012.17)
- [Baymard — How Users Perceive Security During the Checkout Flow](https://baymard.com/blog/perceived-security-of-payment-form)

### 럭셔리·패션

분류: 근거: 업계 관행

흑백 모노톤 또는 아주 절제된 중성색 UI에 큰 사진. 브랜드 시그니처 색 하나를 UI에 쓰기도 한다(Bottega Veneta의 시그니처 그린).

이유: 주로 업계 관행이다. Bottomley & Doyle(2006)은 감각·사회적 제품에는 감각·사회적 색이, 기능적 제품에는 기능적 색이 더 적절하게 지각된다고 보고해 '제품 성격에 맞는 색'이라는 원칙을 뒷받침한다.

피할 것: 할인 배너용 고채도 빨강·노랑을 넓게 쓰는 것(가격 중심 리테일 인상).

실제 사례:

- [SSENSE](https://www.ssense.com/)
- [Bottega Veneta](https://www.bottegaveneta.com/)
- [Hermès](https://www.hermes.com/)
- [COS](https://www.cos.com/)

출처:

- [Bottomley & Doyle (2006) The interactive effects of colors and products on perceptions of brand logo appropriateness](https://doi.org/10.1177/1470593106061263)

### 뷰티

분류: 근거: 업계 관행

파스텔·밀레니얼 핑크(Glossier, Rare Beauty) 또는 어스 톤·세리프(Aesop)로 나뉜다. 쉐이드 선택처럼 색 자체가 상품인 화면은 UI를 중성으로 비운다(Fenty Beauty).

이유: 업계 관행이다. 피부톤 쉐이드처럼 색을 비교해 고르는 화면에서는 주변 색이 색 지각을 바꾸므로 중성 배경이 낫다는 것은 색 지각의 일반 원리지만 UI 실험은 확인하지 못했다.

피할 것: 파스텔 바탕 위 파스텔 글자.

실제 사례:

- [Glossier](https://www.glossier.com/)
- [Rare Beauty](https://www.rarebeauty.com/)
- [Aesop](https://www.aesop.com/)
- [Fenty Beauty](https://fentybeauty.com/)

출처:

- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 식음료·배달

분류: 근거: 연구

따뜻한 색(빨강·주황·노랑) 강조나 브랜드 색 하나 + 음식 사진. 식품 D2C는 패키지 색을 그대로 웹으로 가져온다(Graza의 초록 병, Fishwife의 레트로 일러스트).

이유: Spence(2015)는 색이 음식의 맛·향 기대를 정하는 가장 중요한 제품 내부 감각 단서이며, 색이 맛과 맞지 않으면 기대가 어긋나 부정적인 경험이 된다고 정리했다. Singh(2006) 리뷰는 색으로 식욕을 높이거나 낮출 수 있다고 적지만 리뷰 수준의 주장이다.

피할 것: 음식 사진에 파랑·보라 계열 색 필터를 씌우는 것(음식 색 기대와 어긋남).

실제 사례:

- [배달의민족](https://www.baemin.com)
- [DoorDash](https://www.doordash.com)
- [Graza](https://www.graza.co/)
- [Blue Bottle Coffee](https://bluebottlecoffee.com/)
- [Oatly](https://www.oatly.com/)

출처:

- [Spence (2015) On the psychological impact of food colour](https://doi.org/10.1186/s13411-015-0031-3)
- [Singh (2006) Impact of color on marketing](https://doi.org/10.1108/00251740610673332)

### SaaS·생산성

분류: 근거: 업계 관행

중성 회색 UI + 브랜드 강조색 하나, 라이트/다크 모두 지원. 마케팅 페이지는 다크 + 그라디언트(Linear)나 대담한 컬러 블록(Figma)을 쓴다.

이유: 업계 관행이다. 앱 안에서는 색을 상태·선택·CTA에 아껴 써야 위계가 선다(NN/g). Apple HIG는 브랜드 색으로 상호작용 요소를 나타냈다면 같은 색을 비상호작용 글자에 쓰지 말라고 한다.

피할 것: 앱 안에서 브랜드 색을 장식으로 넓게 써서 상태 색·CTA가 묻히는 것.

실제 사례:

- [Linear](https://linear.app)
- [Notion](https://www.notion.com)
- [Figma](https://www.figma.com)
- [Miro](https://miro.com)

출처:

- [NN/g — Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 개발자 도구·인프라

분류: 근거: 업계 관행

검정·다크 바탕 + 흑백 고대비 타이포, 강조색 하나(초록·보라·주황 등). 코드 스니펫과 제품 화면을 그대로 보여 준다.

이유: 업계 관행이다(Vercel 흑백 고대비, Supabase 다크 그린, Neon 네온 그린, Resend 검정 배경·세리프). 개발자가 다크 테마 편집기를 많이 쓰는 데서 온 관행으로 보이지만, 다크 모드가 낮 시간 작업 생산성을 높인다는 근거는 확인되지 않았다(Pedersen et al. 2020에서 차이 없음).

피할 것: 문서(docs)까지 다크 고정으로 내보내는 것 — 긴 읽기는 라이트 기본 + 전환 제공이 낫다.

실제 사례:

- [Vercel](https://vercel.com)
- [Supabase](https://supabase.com)
- [Neon](https://neon.com)
- [Resend](https://resend.com)
- [Warp](https://www.warp.dev)

출처:

- [Pedersen et al. (2020) User Interfaces in Dark Mode During Daytime](https://doi.org/10.1007/978-3-030-49282-3_13)
- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)

### AI 제품

분류: 근거: 업계 관행

두 갈래다. 따뜻한 뉴트럴 + 세리프로 사람 같은 인상을 주는 쪽(Claude)과, 다크 + 그라디언트로 기술·미래 인상을 주는 쪽(Cursor, Lovable). 대화 영역 자체는 중성색으로 비운다.

이유: 업계 관행이다. 연구 근거는 확인하지 못했다. 대화형 UI는 긴 글 읽기에 가까우므로 '긴 글 읽기' 맥락의 근거를 따른다.

피할 것: 답변 본문 뒤에 그라디언트·색 면을 까는 것.

실제 사례:

- [Claude](https://claude.ai)
- [ChatGPT](https://chatgpt.com)
- [Cursor](https://cursor.com)
- [Lovable](https://lovable.dev)
- [Perplexity](https://www.perplexity.ai)

출처:

- [Piepenbrock, Mayr & Buchner (2014) Smaller pupil size and better proofreading performance with positive than with negative polarity displays](https://doi.org/10.1080/00140139.2014.948496)

### 미디어·뉴스

분류: 근거: 연구

흰 바탕(또는 브랜드 종이색) + 검정 본문, 섹션을 색으로 구분하거나(The Guardian) 브랜드 바탕색을 쓴다(Financial Times의 살몬 핑크). 일부 테크 미디어는 네온 컬러로 대담하게 간다(The Verge).

이유: 긴 본문은 밝은 바탕에 어두운 글자가 읽기 성적에 유리하다(Piepenbrock 2013, Buchner 2007). NN/g는 책·잡지·뉴스 사이트에 다크 모드 전환을 제공하라고 권한다.

피할 것: 섹션 색을 본문 링크 색과 같게 써서 링크가 구분되지 않는 것.

실제 사례:

- [The Guardian](https://www.theguardian.com/)
- [Financial Times](https://www.ft.com/)
- [The New York Times](https://www.nytimes.com/)
- [The Verge](https://www.theverge.com/)

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)
- [Piepenbrock et al. (2013) Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)

### 엔터테인먼트·스트리밍·게임

분류: 근거: 업계 관행

스트리밍은 다크 고정 UI로 포스터·앨범 아트가 색을 맡게 한다(Spotify는 앨범 아트에서 색을 뽑아 씀, Netflix·Letterboxd 다크 톤). 게임·가족 엔터테인먼트는 밝은 원색(Nintendo).

이유: Apple HIG는 몰입형 미디어 감상 앱에서는 UI가 물러나도록 항상 어두운 모양만 쓰는 것이 맞을 수 있다고 한다. 나머지는 업계 관행이다.

피할 것: 작품 이미지와 같은 계열의 강조색을 써서 재생 버튼·자막이 묻히는 것.

실제 사례:

- [Spotify](https://www.spotify.com)
- [Netflix](https://www.netflix.com)
- [Letterboxd](https://letterboxd.com)
- [Nintendo](https://www.nintendo.com/)
- [Twitch](https://www.twitch.tv)

출처:

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)

### 공공·정부

분류: 근거: 업계 관행

흰 바탕 + 거의 검정 글자 + 파랑 링크 + 노랑 포커스, 상태 색(오류 빨강·성공 초록)은 정해진 토큰으로만. 고대비(선명한 화면) 모드를 따로 둔다(KRDS).

이유: GOV.UK는 본문 #0b0c0c, 링크 #1a65a6, 오류 #ca3535, 성공 #0f7a52, 포커스 #ffdd00을 정해 두고 hex를 복사하지 말고 함수로 쓰라고 한다. USWDS는 색 없이 흑백으로 시작해 색을 더하라고 하고, 약 4.5%가 색 구분에 어려움이 있으니 색만으로 의미를 전하지 말라고 한다. KRDS는 기본 모드 본문에 매직넘버 50(4.5:1), 선명한 화면 모드 본문에 90(15:1)을 적용한다.

피할 것: 기관 홍보용 그라디언트·사진 위 글자를 민원 신청 흐름에 섞는 것.

실제 사례:

- [GOV.UK Design System](https://design-system.service.gov.uk/)
- [KRDS 범정부 UI/UX 디자인 시스템](https://www.krds.go.kr/)
- [U.S. Web Design System (USWDS)](https://designsystem.digital.gov/)
- [デジタル庁 Digital Agency](https://www.digital.go.jp/)

출처:

- [GOV.UK Design System — Colour](https://design-system.service.gov.uk/styles/colour/)
- [USWDS — Color overview](https://designsystem.digital.gov/design-tokens/color/overview/)
- [KRDS 색상 지침](https://www.krds.go.kr/html/site/style/style_02.html)

### 친환경·ESG·아웃도어

분류: 근거: 업계 관행

초록·어스 톤·자연 사진이 흔하다. 강한 브랜드는 색보다 소재·서사를 앞세운다(Allbirds, Patagonia, Snow Peak).

이유: 사람들은 색과 개념의 연상을 이용해 색 코드의 뜻을 추론한다(Schloss et al. 2018, 재활용 통 색 실험). 초록-자연 연상은 넓게 공유되지만 '초록이면 친환경으로 믿는다'는 효과를 UI에서 잰 연구는 확인하지 못했다.

피할 것: 브랜드 초록과 '성공' 상태 초록이 같아 의미가 섞이는 것.

실제 사례:

- [Patagonia](https://www.patagonia.com/)
- [Allbirds](https://www.allbirds.com/)
- [Too Good To Go](https://www.toogoodtogo.com)
- [Snow Peak](https://www.snowpeak.com/)

출처:

- [Schloss, Lessard, Walmsley & Foley (2018) Color inference in visual communication: the meaning of colors in recycling](https://doi.org/10.1186/s41235-018-0090-y)

### 여행·숙박·모빌리티

분류: 근거: 업계 관행

흰 바탕 + 큰 사진, 브랜드 강조색 하나를 검색·예약 버튼에. 럭셔리 호텔은 어스 톤·모노크롬 + 사진.

이유: 업계 관행이다. 사람들이 맑은 하늘·깨끗한 물과 연결된 파랑을 평균적으로 좋아한다는 결과(Palmer & Schloss 2010)는 여행 사진의 하늘·바다 색이 호감을 주는 이유를 설명하지만 UI 실험은 아니다.

피할 것: 가격 캘린더를 빨강/초록만으로 싸고 비쌈을 구분하는 것 — 숫자와 범례를 함께 둔다.

실제 사례:

- [Airbnb](https://www.airbnb.com)
- [Booking.com](https://www.booking.com)
- [Hopper](https://hopper.com)
- [Aman](https://www.aman.com/)
- [Citymapper](https://citymapper.com)

출처:

- [Palmer & Schloss (2010) An ecological valence theory of human color preference](https://doi.org/10.1073/pnas.0906172107)


## 10. 화면·맥락별 권고 (14개)

### 긴 글 읽기(문서·기사·전자책)

분류: 본문 대비 4.5:1 이상(AAA 7:1). 줄 길이 80자 이하(CJK 40자), 줄 간격 150% 이상(WCAG 1.4.8). / 근거: 연구

기본은 밝은 바탕에 어두운 글자로 두고 다크 모드 전환을 제공한다. 순수 흰색이 눈부시다면 옅은 회색·크림 바탕을 쓴다.

출처:

- [Buchner & Baumgartner (2007) Text–background polarity affects performance](https://doi.org/10.1080/00140130701306413)
- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)
- [WCAG 2.2 Understanding 1.4.8 Visual Presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)

### 데이터 대시보드

분류: 차트 요소 간·요소와 배경 간 3:1 이상(WCAG 1.4.11). / 근거: 연구

배경·축·격자는 중성 회색으로 두고, 색은 상태(정상·경고·오류)와 지금 봐야 할 계열에만 쓴다. 값의 크기는 무지개가 아니라 명도가 한 방향으로 변하는 순차형 색으로 나타낸다.

출처:

- [Borland & Taylor (2007) Rainbow Color Map (Still) Considered Harmful](https://doi.org/10.1109/mcg.2007.323435)
- [Harrower & Brewer (2003) ColorBrewer.org](https://doi.org/10.1179/000870403235002042)
- [WCAG 2.2 Understanding 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

### 범주형 데이터 색 고르기

분류: 근거: 연구

범주에 뜻이 담긴 색이 있으면(바다=파랑, 사랑=분홍) 그 색을 쓰면 차트를 더 빨리 읽는다. 사람들은 색 코드 전체를 보고 어느 색이 어느 개념인지 추론하므로, 범례를 반드시 둔다.

출처:

- [Lin et al. (2013) Selecting Semantically-Resonant Colors for Data Visualization](https://doi.org/10.1111/cgf.12127)
- [Schloss et al. (2018) Color inference in visual communication](https://doi.org/10.1186/s41235-018-0090-y)

### 랜딩 페이지 CTA

분류: NN/g의 60-30-10(중성 60·보조 30·강조 10), 팔레트 3색 이내 권고. 버튼 글자 4.5:1, 버튼 경계 3:1. / 근거: 연구

중성 화면에 강조색 하나를 CTA에만 쓰고, 같은 색을 모든 화면의 CTA에 일관되게 쓴다. '빨강 버튼이 초록보다 전환율이 높다' 같은 특정 색 우열은 근거가 약하고, 효과는 주변과 얼마나 다른가에서 나온다.

출처:

- [NN/g — Using Color to Enhance Your Design](https://www.nngroup.com/articles/color-enhance-design/)
- [Laws of UX — Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)
- [Schloss & Palmer (2010) Aesthetic response to color combinations (전경색 선호는 배경과 색상 대비가 클수록 높아짐)](https://doi.org/10.3758/s13414-010-0027-0)

### 야간·저조도 사용

분류: Apple HIG 대비 최소 4.5:1. Dobres et al.(2017)은 어두운 환경에서 어두운 바탕에 밝은 글자일 때 읽기 임계 시간이 가장 길었다. / 근거: 연구

OS의 다크 모드 설정을 따르되, 앱 자체 모양 설정을 따로 두지 않는다(Apple HIG). 어두운 곳에서도 작은 글자는 다크 모드에서 더 읽기 어려우므로 글자를 키우고 대비를 확인한다.

출처:

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [Dobres, Chahine & Reimer (2017) Effects of ambient illumination, contrast polarity, and letter size on text legibility](https://doi.org/10.1016/j.apergo.2016.11.001)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 몰입형 미디어 감상(영상·사진·음악)

분류: 근거: 업계 관행

UI를 어둡게 고정해 콘텐츠가 앞에 나오게 한다. 다크 모드에서 사진은 약간 어둡게, 아이콘은 반전해도 되지만 사진은 반전하지 않는다.

출처:

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 어린이 사용자

분류: 근거: 통념(근거 약함)

보상·캐릭터 영역은 밝은 원색을 쓰되, 읽기·입력 영역은 대비가 높은 중성 바탕으로 둔다. 정오답은 색 + 아이콘·소리로 함께 알린다.

출처:

- [Gnambs (2020) Limited evidence for the effect of red color on cognitive performance](https://doi.org/10.3758/s13423-020-01772-1)
- [WCAG 2.2 Understanding 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

### 고령 사용자

분류: WCAG는 약 80세의 전형적 시력을 20/40으로 보고 4.5:1을 정했다. 수정체 광학 밀도(400nm)는 20~60세에 10년마다 0.12, 60세 이후 10년마다 0.40씩 높아진다(Pokorny 1987). / 근거: 연구

밝은 바탕에 어두운 글자를 기본으로 하고 대비를 AA보다 높게 잡는다. 수정체가 노랗게 변해 짧은 파장(파랑·보라)이 덜 들어오므로, 파랑 계열끼리·파랑과 검정의 구분에 의미를 싣지 않는다.

출처:

- [Piepenbrock et al. (2013) Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)
- [Pokorny, Smith & Lutze (1987) Aging of the human lens](https://doi.org/10.1364/ao.26.001437)
- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 오류·경고·파괴적 동작

분류: GOV.UK 오류 #ca3535, NHS 오류 #d5281b. 오류를 색으로만 표시하면 WCAG 1.4.1 실패(F81). / 근거: 업계 관행

오류 색(빨강)은 오류와 파괴적 동작에만 쓰고 다른 용도(그래프 데이터 등)에는 팔레트 색을 따로 쓴다. 오류 표시는 색 + 아이콘 + 문구로 한다.

출처:

- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)
- [GOV.UK Design System — Colour](https://design-system.service.gov.uk/styles/colour/)
- [WCAG 2.2 Understanding 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [KRDS 색상 지침](https://www.krds.go.kr/html/site/style/style_02.html)

### 결제·신뢰가 필요한 화면

분류: Baymard 조사에서 응답자 19%가 최근 3개월 안에 사이트를 믿지 못해 결제를 포기했다(1,026명, 2025). / 근거: 업계 관행

카드 입력 영역만 테두리·배경색으로 감싸 다른 입력과 다르게 보이게 하고, 그 안에 자물쇠·보안 아이콘 1~2개를 둔다. 레이아웃 깨짐은 피싱 의심을 부른다.

출처:

- [Baymard — How Users Perceive Security During the Checkout Flow](https://baymard.com/blog/perceived-security-of-payment-form)
- [Cyr, Head & Larios (2010) Colour appeal in website design within and across cultures](https://doi.org/10.1016/j.ijhcs.2009.08.005)

### 장시간 작업 도구(IDE·디자인 툴·업무 SaaS)

분류: Pedersen et al.(2020): 낮 시간 텍스트 입력 과제에서 다크/라이트 간 생산성·오류 수 차이 없음. / 근거: 연구

중성 회색 UI에 색은 선택·상태·CTA에만 쓰고, 라이트/다크/고대비를 모두 제공해 사용자가 고르게 한다. 다크 모드가 생산성을 높인다는 근거는 없으니 선호의 문제로 다룬다.

출처:

- [Pedersen et al. (2020) User Interfaces in Dark Mode During Daytime](https://doi.org/10.1007/978-3-030-49282-3_13)
- [Apple HIG — Color (light, dark, increased contrast 변형 제공)](https://developer.apple.com/design/human-interface-guidelines/color)

### 대기·로딩 화면

분류: 근거: 연구

로딩 배경에는 이완된 느낌을 주는 색(파랑 계열, 명도 높고 채도 낮은 색)을 쓰면 더 빨리 끝난 것처럼 느낄 수 있다.

출처:

- [Gorn et al. (2004) Waiting for the Web: How Screen Color Affects Time Perception](https://doi.org/10.1509/jmkr.41.2.215.28668)

### 링크와 포커스 표시

분류: 링크-주변 글자 3:1(G183), 포커스 표시 3:1(1.4.11). GOV.UK 포커스 #ffdd00, NHS 포커스·경고 노랑 #ffeb3b. / 근거: 업계 관행

본문 속 링크는 색 말고도 밑줄 등으로 구분하거나 주변 글자와 3:1 대비를 둔다. 포커스 표시는 맞닿은 색과 3:1이 되도록 하고, 공공 서비스는 노랑 포커스를 많이 쓴다.

출처:

- [WCAG 2.2 Understanding 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [WCAG 2.2 Understanding 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [GOV.UK Design System — Colour](https://design-system.service.gov.uk/styles/colour/)

### 첫인상이 중요한 홈·랜딩

분류: Reinecke et al.(2013): 450개 사이트·548명, 색채도·복잡도 모델과 인구 변수로 500ms 호감 평가 분산의 약 절반 설명. Reinecke & Gajos(2014): 약 4만 명의 240만 건 평가. / 근거: 연구

사람들은 50ms 안에 시각적 호감을 판단하고, 그 판단은 색채도와 시각적 복잡도로 상당 부분 설명된다. 대상 집단(성별·교육·국가)에 따라 가장 좋아하는 색채도 수준이 다르므로 타깃 사용자로 검증한다.

출처:

- [Lindgaard et al. (2006) Attention web designers: You have 50 milliseconds](https://doi.org/10.1080/01449290500330448)
- [Reinecke et al. (2013) Predicting users' first impressions of website aesthetics](https://doi.org/10.1145/2470654.2481281)
- [Reinecke & Gajos (2014) Quantifying visual preferences around the world](https://doi.org/10.1145/2556288.2557052)


## 11. 문화권별 색 의미 (10개)

### 빨강

오류·삭제 버튼의 빨강은 대부분 지역에서 통하지만, 가격·수익 표시에서는 지역에 따라 상승과 하락이 뒤바뀐다. Bazley et al.(2021)은 빨강으로 금융 데이터를 보여 주면 투자 판단이 달라지고 그 효과가 중국에서 약하다고 보고했다.

지역별 의미:

- 중국: 행운·부·기쁨. 설·결혼식에 쓰고, 장례에는 금기(Wikipedia, 출처 있음).
- 중국 본토·대만·한국 주식: 상승(중국어 위키백과 K线: 紅升綠跌). 일본은 같은 문서 안에서도 분류가 엇갈려 미확인.
- 미국·멕시코: 위험·경고.
- 미국·유럽 주식: 하락.
- 인도: 야망·욕망.
- 독일·나이지리아·차드: 불운(Wikipedia Color symbolism이 Aslam 2006을 근거로 인용).

출처:

- [Wikipedia — Color in Chinese culture](https://en.wikipedia.org/wiki/Color_in_Chinese_culture)
- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [중국어 위키백과 — K线](https://zh.wikipedia.org/wiki/K线)
- [Bazley et al. (2021) Visual Finance](https://doi.org/10.1287/mnsc.2020.3747)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 초록

'초록 = 성공·상승'은 서구 관행이다. 중국어권 금융 화면에서 초록은 손실로 읽힌다. 아바타·선물 아이템에 초록 모자를 넣을 때는 중국어권 사용자 반응을 확인한다.

지역별 의미:

- 미국·유럽 주식: 상승.
- 중국 본토·대만 주식: 하락(한국은 하락에 파랑을 보통 씀 — 한국어 위키백과).
- 미국: 돈·탐욕, 질투.
- 중국: 품질·신뢰. 단, 초록 모자는 아내의 외도를 뜻하는 표현(출처 있음).
- 말레이시아: 위험.
- 일본: 사랑(Wikipedia Color symbolism).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Wikipedia — Color in Chinese culture](https://en.wikipedia.org/wiki/Color_in_Chinese_culture)
- [한국어 위키백과 — 주식 투자](https://ko.wikipedia.org/wiki/주식_투자)

### 흰색

흰 바탕 UI 자체가 문제 되지는 않는다. 동아시아 대상 경조사·선물·추모 관련 그래픽에서 흰 꽃·흰 봉투 같은 상징을 쓸 때 맥락을 확인한다.

지역별 의미:

- 동아시아: 죽음·애도(중국의 전통 애도 색 — 다만 해당 위키백과 문장의 출처는 약함).
- 미국·호주: 순수. 미국에서 신부의 색.
- 호주·뉴질랜드: 행복.

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Wikipedia — Color in Chinese culture](https://en.wikipedia.org/wiki/Color_in_Chinese_culture)

### 검정

검정 기반 UI는 럭셔리·기술 인상을 주지만, 미국인과 아프리카계 미국인 모두에게서 흰색을 검정보다 자동으로 선호하는 경향이 측정됐다(Kareklas et al. 2013). 제품 색 선택 맥락의 결과이므로 UI 배경으로 일반화하지 않는다.

지역별 의미:

- 서구·미국: 죽음·슬픔·악. 미국의 애도 색.
- 중국: 대체로 중립, 부정적 맥락(조직 범죄를 '흑사회'라 부름)에도 쓰임 — 해당 절은 출처 없음 표시.
- 전 세계 패션·럭셔리: 고급·격식(업계 관행).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Kareklas, Brunel & Coulter (2013) Judgment is not color blind](https://doi.org/10.1016/j.jcps.2013.09.005)

### 노랑

UI에서 노랑은 경고·포커스(공공 디자인 시스템)로 많이 쓰인다. 흰 바탕 위 노랑 글자는 대비가 거의 항상 모자라므로 면이나 테두리로만 쓴다.

지역별 의미:

- 중국: 가장 고귀한 색, 황제의 색(출처 있음). 행복.
- 인도: 평화·지식(크리슈나와 연결).
- 미국: 따뜻함.
- 독일·러시아: 질투.
- 프랑스: 부정(외도).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Wikipedia — Color in Chinese culture](https://en.wikipedia.org/wiki/Color_in_Chinese_culture)
- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)

### 파랑

파랑은 여러 문화에서 평균 선호가 높아 가장 무난한 주색이다(Palmer & Schloss 2010; Hall & Hanna 2004). Cyr et al.(2010)은 같은 웹사이트 색 처리라도 문화권(캐나다·독일·일본)에 따라 신뢰·만족 반응이 달랐다고 보고했으므로, '파랑이면 어디서나 신뢰'로 일반화하지 않는다.

지역별 의미:

- 인도: 순수.
- 미국·스웨덴: 남성성.
- 네덜란드: 따뜻함·여성성(출처 필요 표시).
- 이란: 애도.
- 한국 주식: 하락(음봉을 보통 파란색으로 표시 — 한국어 위키백과).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Cyr, Head & Larios (2010) Colour appeal in website design within and across cultures](https://doi.org/10.1016/j.ijhcs.2009.08.005)
- [한국어 위키백과 — 주식 투자](https://ko.wikipedia.org/wiki/주식_투자)

### 보라

한국 이커머스(컬리)처럼 보라를 고급 브랜드 색으로 쓰는 사례가 있다. 파랑-보라는 적록 색각 이상에서 혼동되는 쌍이라 의미 구분에 쓰지 않는다.

지역별 의미:

- 중국·한국·일본: 신뢰·품질, 사랑.
- 일본: 악·외도의 연상도 있음. 역사적으로 짙은 보라(murasaki)는 일반인에게 금지됐던 색.
- 멕시코: 질투.
- 르네상스 유럽(역사): 애도(검정과 함께).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Wikipedia — Color blindness](https://en.wikipedia.org/wiki/Color_blindness)

### 주황

주황은 서구 UI에서 경고·주의 단계로 쓰이는 일이 많다(업계 관행). 종교적 의미가 있는 지역 대상 그래픽에서는 맥락을 확인한다.

지역별 의미:

- 불교·힌두교 문화권: 깨달음, 승려 법복의 신성한 색.

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)

### 분홍(분홍-파랑 성별 코드)

성별 선택 UI나 성별 통계 차트에 분홍/파랑을 자동으로 붙이지 않는다. 성별에 따른 색 선호 차이를 보고한 연구(Hurlbert & Ling 2007)도 있지만, 개인차가 크다.

지역별 의미:

- 영국·미국: 분홍=여아, 파랑=남아 코드가 1890년 무렵부터 대체로 일관됐다는 주장(Del Giudice 2012, Wikipedia가 인용).

출처:

- [Wikipedia — Color symbolism](https://en.wikipedia.org/wiki/Color_symbolism)
- [Hurlbert & Ling (2007) Biological components of sex differences in color preference](https://doi.org/10.1016/j.cub.2007.06.022)

### 공통(색-감정 연상 전반)

온도·무게 같은 감각적 색 연상은 지역 차이가 작고, 선호와 상징(행운·애도·금융)은 지역 차이가 크다. 다국어 제품은 상징이 걸린 색(상승/하락, 경조사)을 로케일별 토큰으로 분리한다.

지역별 의미:

- 30개국 4,598명: 색-감정 연상 패턴은 평균 유사도 r = .88로 대체로 보편적이지만, 국가가 그 이상을 예측했고 언어·지리적으로 가까운 나라일수록 비슷했다(Jonauskaite et al. 2020).
- 영국·중국: 따뜻함·무게·활동성 같은 색 감정은 두 문화에서 비슷했고, 긴장-이완과 좋음-싫음은 달랐다(Ou et al. 2004).

출처:

- [Jonauskaite et al. (2020) Universal Patterns in Color-Emotion Associations](https://doi.org/10.1177/0956797620948810)
- [Ou, Luo, Woodcock & Wright (2004) A study of colour emotion and colour preference. Part I](https://doi.org/10.1002/col.20010)
- [Madden, Hewett & Roth (2000) Managing Images in Different Cultures](https://doi.org/10.1509/jimk.8.4.90.19795)


## 12. 접근성 관점의 색 조합 (10개)

### 적록 색각 이상(1형·2형, protan·deutan)

빨강/초록, 빨강·초록·주황·갈색끼리, 파랑/보라, 청록/회색, 노랑/형광 연두가 비슷하게 보인다. 상승/하락, 성공/오류, 지도·차트 범주에서 사고가 잦다.

대안: 의미 구분을 색상만이 아니라 명도 차이(3:1 이상)·아이콘·패턴·텍스트로 함께 한다. 순차형 데이터는 Viridis·Cividis처럼 명도와 노랑-파랑이 함께 변하는 색 지도를 쓰고, 최소한 2형(deutan) 시뮬레이터로 확인한다.

출처:

- [Wikipedia — Color blindness](https://en.wikipedia.org/wiki/Color_blindness)
- [Birch (2012) Worldwide prevalence of red-green color deficiency](https://doi.org/10.1364/JOSAA.29.000313)
- [WCAG 2.2 Understanding 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

### 청황 색각 이상(3형, tritan)

노랑/회색, 파랑/초록, 짙은 파랑·보라/검정, 보라/연두가 혼동된다. 흔히 '안전한 대안'으로 쓰는 파랑-초록 조합도 이 사용자에게는 구분되지 않는다. 매우 드물고(0.01% 미만) 성별 차이가 없다.

대안: 파랑 계열이라고 자동으로 안전하다고 보지 않는다. 의미 색 세트를 3형 시뮬레이션으로도 확인하고, 노랑 경고 표시는 아이콘과 문구를 함께 둔다.

출처:

- [Wikipedia — Color blindness](https://en.wikipedia.org/wiki/Color_blindness)

### 저시력

대비가 낮은 회색 글자, 파스텔 글자, 사진·그라디언트 위 글자를 읽지 못한다. 입력창 테두리가 옅으면 입력창이 있는지도 모른다.

대안: 본문 4.5:1(AAA 7:1), 큰 글자 3:1, 컴포넌트·그래픽 3:1을 지킨다. 고대비 모드(KRDS 선명한 화면 모드, Apple Increase Contrast)에서 쓸 색 변형을 따로 정의한다.

출처:

- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [WCAG 2.2 Understanding 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [KRDS 색상 지침](https://www.krds.go.kr/html/site/style/style_02.html)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

### 고령 사용자(수정체 황변)

나이가 들며 수정체가 짧은 파장을 더 흡수해 파랑·보라가 어둡고 탁해지고, 남색 글자/검정 바탕, 파랑 계열 간 구분이 어려워진다. 대비 감도도 떨어진다.

대안: 밝은 바탕에 어두운 글자를 기본으로 하고 대비를 AA 이상으로 넉넉히 둔다. 파랑 단계 차이에 의미를 싣지 말고 명도 차이를 크게 둔다.

출처:

- [Pokorny, Smith & Lutze (1987) Aging of the human lens](https://doi.org/10.1364/ao.26.001437)
- [Piepenbrock et al. (2013) Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)
- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 백내장 등 눈 속 매체가 혼탁한 사용자

밝은 화면의 빛이 눈 속에서 산란해 흰 바탕이 뿌옇게 번진다.

대안: 다크 모드를 제공한다. NN/g가 인용한 Legge et al.(1985)에서 눈 속 매체가 혼탁한 참가자 7명 모두가 다크 모드에서 더 빨리 읽었다(CRT 시절 연구라는 한계 있음).

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)

### 난시가 있는 사용자(다크 모드)

어두운 바탕의 밝은 글자가 번져 보인다는 호소가 많다. 어두운 화면에서 동공이 커지고(Piepenbrock 2014) 동공이 크면 구면 수차로 상이 흐려진다(NN/g)는 기전은 확인되지만, 난시 사용자만 따로 잰 연구는 이번에 확인하지 못했다 — 통념(근거 약함).

대안: 라이트 모드를 기본으로 두고 다크 모드는 선택지로 제공한다. 다크 모드에서는 순수 흰 글자 대신 조금 어두운 흰색을 쓰고(web.dev는 rgb(250,250,250) 예시), 글자 굵기와 크기를 보강한다.

출처:

- [Piepenbrock, Mayr & Buchner (2014) Smaller pupil size and better proofreading performance](https://doi.org/10.1080/00140139.2014.948496)
- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)
- [web.dev — prefers-color-scheme](https://web.dev/articles/prefers-color-scheme)

### 광과민성 뇌전증

깜빡이는 콘텐츠, 특히 포화된 빨강의 깜빡임이 발작을 일으킬 수 있다.

대안: 초당 3회를 넘는 일반 깜빡임·빨강 깜빡임을 두지 않거나 면적을 임계값 아래로 줄인다. 포화된 빨강은 R/(R+G+B) ≥ 0.8인 상태로 정의된다.

출처:

- [WCAG 2.2 Understanding 2.3.1 Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

### 편두통·시각적 불편(visual stress)

고대비 줄무늬·반복 패턴, 고채도 색끼리 맞닿은 면이 불쾌감·착시·두통을 일으킬 수 있다.

대안: 고대비 줄무늬 배경과 촘촘한 반복 패턴을 피하고, 넓은 면에는 채도를 낮춘 색을 쓴다. 눈부심을 줄이려면 NHS처럼 흰색 대신 옅은 회색 페이지 배경을 쓴다.

출처:

- [Wilkins et al. (1984) A neurological basis for visual discomfort](https://doi.org/10.1093/brain/107.4.989)
- [NHS digital service manual — Colour](https://service-manual.nhs.uk/design-system/styles/colour)
- [Apple HIG — Color (몰입형 화면에서 고대비가 어둠에 적응한 눈에 불편을 줄 수 있음)](https://developer.apple.com/design/human-interface-guidelines/color)

### 난독증·인지 장애가 있는 사용자

흰 바탕-검정 글자 고정이 읽기를 어렵게 하는 사용자가 있고, 어떤 사용자는 낮은 대비나 아주 특정한 색 조합만 편하게 읽는다.

대안: 글자색·배경색을 사용자가 고를 수 있게 하고(WCAG 1.4.8), 따뜻한 배경색(복숭아·주황·노랑) 선택지를 둔다. 낮은 대비 테마를 제공하더라도 기준 대비로 돌아가는 방법을 함께 둔다(WCAG 1.4.3 이해 문서).

출처:

- [Rello & Bigham (2017) Good Background Colors for Readers](https://doi.org/10.1145/3132525.3132546)
- [WCAG 2.2 Understanding 1.4.8 Visual Presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
- [WCAG 2.2 Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 흑백·저색역 화면, 밝은 야외에서 보는 사용자

색만으로 표시한 링크·상태·필수 입력이 사라진다. 햇빛 아래에서는 색 차이가 줄어든다.

대안: 링크는 밑줄 또는 주변 글자와 3:1 대비, 필수·오류는 아이콘·문구를 함께 쓴다. Apple HIG는 맑은 날 야외와 어두운 곳 등 여러 조명에서 색을 테스트하라고 한다.

출처:

- [WCAG 2.2 Understanding 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)


## 13. 색 연구 (48개)

### [An ecological valence theory of human color preference](https://doi.org/10.1073/pnas.0906172107)

Stephen E. Palmer, Karen B. Schloss · 2010 · Proceedings of the National Academy of Sciences

사람들은 좋아하는 대상과 강하게 연결된 색(맑은 하늘·깨끗한 물의 파랑)을 좋아하고 싫어하는 대상과 연결된 색(배설물·썩은 음식의 갈색)을 싫어한다. 이 생태적 가치 이론이 다른 설명보다 데이터에 더 잘 맞았다.

UI 색 선택에 주는 시사점: 색 선호는 연상 대상에서 오므로, 같은 갈색이라도 커피·가죽 맥락에서는 다르게 읽힐 수 있다.

### [Color Psychology: Effects of Perceiving Color on Psychological Functioning in Humans](https://doi.org/10.1146/annurev-psych-010213-115035)

Andrew J. Elliot, Markus Maier · 2014 · Annual Review of Psychology

색이 감정·인지·행동에 영향을 줄 수 있다는 근거를 정리하면서도, 이 분야가 초기 단계라 경계 조건·조절 변인·현실 일반화 연구가 더 필요하며 그 전에는 강한 응용 권고를 하기 어렵다고 적었다.

UI 색 선택에 주는 시사점: '이 색은 이런 감정을 준다'는 규칙은 출발점일 뿐이며 자기 제품에서 검증해야 한다.

### [Effects of color on emotions](https://doi.org/10.1037/0096-3445.123.4.394)

Patricia Valdez, Albert Mehrabian · 1994 · Journal of Experimental Psychology: General

명도와 채도가 감정에 강하고 일관된 영향을 줬다: 쾌 = .69명도 + .22채도, 각성 = −.31명도 + .60채도. 파랑·청록·초록·적자·보라 계열이 가장 쾌적했고 노랑·연두가 가장 덜 쾌적했다.

UI 색 선택에 주는 시사점: 차분함은 색상보다 '명도 높이고 채도 낮추기'로, 활력은 '채도 높이기'로 만든다.

### [Exciting red and competent blue: the importance of color in marketing](https://doi.org/10.1007/s11747-010-0245-y)

Lauren I. Labrecque, George R. Milne · 2012 · Journal of the Academy of Marketing Science

초록은 확인하지 못했다(출판사가 초록을 공개 API에 제공하지 않음). 제목은 빨강-흥분, 파랑-유능함 연상을 내건다.

UI 색 선택에 주는 시사점: 브랜드 성격(흥분·유능함 등)에 맞는 색을 고른다는 관행의 근거로 자주 인용되지만, 세부 결과는 원문 확인이 필요하다.

### [Impact of color on marketing](https://doi.org/10.1108/00251740610673332)

Satyendra Narayan Singh · 2006 · Management Decision

문헌 리뷰로, 사람들이 첫 상호작용 90초 안에 판단하고 그 평가의 62~90%가 색에 기반한다고 적었다. 색으로 식욕·기분·대기 시간 지각을 조절할 수 있다고 정리했다.

UI 색 선택에 주는 시사점: 자주 인용되는 '62~90%' 수치는 이 리뷰 한 편에서 나오며 방법이 제시되지 않아 근거가 약하다(Wikipedia Color psychology도 같은 점을 지적).

### [The interactive effects of colors and products on perceptions of brand logo appropriateness](https://doi.org/10.1177/1470593106061263)

Paul A. Bottomley, John R. Doyle · 2006 · Marketing Theory

기능적 제품에는 기능적 색이, 감각·사회적 제품에는 감각·사회적 색이 더 적절하게 지각됐다. 브랜드가 어떻게 포지셔닝하는지 알면 그에 맞는 색을 더 적절하다고 봤다.

UI 색 선택에 주는 시사점: 업종별 '정답 색'보다 제품이 기능 중심인지 감각·사회 중심인지에 색을 맞춘다.

### [Colour appeal in website design within and across cultures: A multi-method evaluation](https://doi.org/10.1016/j.ijhcs.2009.08.005)

Dianne Cyr, Milena M. Head, Hector Larios · 2010 · International Journal of Human-Computer Studies

세 가지 웹사이트 색 처리를 문화적으로 다른 세 집단에 보여 주고 신뢰·만족·충성도를 비교했으며, 문화권 간 차이가 나타났다(Semantic Scholar 요약 기준, 초록 원문은 확인하지 못함).

UI 색 선택에 주는 시사점: 다국가 서비스의 주색은 대상 문화권별로 신뢰 반응을 따로 검증한다.

### [Attention web designers: You have 50 milliseconds to make a good first impression!](https://doi.org/10.1080/01449290500330448)

Gitte Lindgaard, Gary Fernandes, Cathy Dudek, Judith M. Brown · 2006 · Behaviour & Information Technology

웹 페이지의 시각적 호감 평가는 500ms와 50ms 노출에서 높게 상관했다. 시각적 호감은 약 50ms 안에 형성된다.

UI 색 선택에 주는 시사점: 첫 화면의 색 인상은 내용을 읽기 전에 정해지므로 히어로 영역의 색 조합이 중요하다.

### [Predicting users' first impressions of website aesthetics with a quantification of perceived visual complexity and colorfulness](https://doi.org/10.1145/2470654.2481281)

Katharina Reinecke, Tom Yeh, Luke Miratrix, Rahmatri Mardiko, Yuechen Zhao, Jenny Liu, Krzysztof Z. Gajos · 2013 · CHI 2013

450개 사이트를 548명이 평가한 데이터로 지각된 색채도·시각적 복잡도 모델을 만들었고, 인구 변수와 함께 500ms 호감 평가 분산의 약 절반을 설명했다.

UI 색 선택에 주는 시사점: 색을 '얼마나 많이 쓰는가'(색채도)가 첫인상을 크게 좌우하므로 대상 사용자에 맞는 색채도 수준을 고른다.

### [Quantifying visual preferences around the world](https://doi.org/10.1145/2556288.2557052)

Katharina Reinecke, Krzysztof Z. Gajos · 2014 · CHI 2014

약 4만 명의 240만 건 평가에서 호감이 가장 높은 색채도·복잡도 수준이 집단마다 크게 달랐다. 여성이 남성보다 다채로운 사이트를 더 좋아했고, 교육 수준이 높을수록 색채도 선호가 낮았으며, 마케도니아 참가자가 가장 다채로운 디자인을 좋아했다.

UI 색 선택에 주는 시사점: 보편적인 '좋은 색채도'는 없으므로 타깃 집단으로 첫인상을 테스트한다.

### [Linking objective design factors with subjective aesthetics: An experimental study on how structure and color of websites affect the facets of users' visual aesthetic perception](https://doi.org/10.1016/j.chb.2015.02.056)

Mirjam Seckler, Klaus Opwis, Alexandre N. Tuch · 2015 · Computers in Human Behavior

웹사이트의 구조 요인이 색 요인보다 지각된 심미의 여러 측면에 더 넓고 크게 영향을 줬다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: 색을 고치기 전에 레이아웃·정렬·밀도부터 정리하는 편이 심미 개선 효과가 크다.

### [The role of visual complexity and prototypicality regarding first impression of websites: Working towards understanding aesthetic judgments](https://doi.org/10.1016/j.ijhcs.2012.06.003)

Alexandre N. Tuch, Eva E. Presslaber, Markus Stöcklin, Klaus Opwis, Javier A. Bargas-Avila · 2012 · International Journal of Human-Computer Studies

시각적 복잡도와 원형성(그 장르다운 정도)이 17ms 노출에서도 심미 지각에 영향을 줬고, 복잡도 효과가 더 컸다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: 업종 관행 색(원형성)에서 너무 벗어나면 첫인상에서 손해를 볼 수 있다.

### [The impact of web page text-background colour combinations on readability, retention, aesthetics and behavioural intention](https://doi.org/10.1080/01449290410001669932)

Richard H. Hall, Patrick Hanna · 2004 · Behaviour & Information Technology

대비 비율이 큰 글자-배경 조합이 대체로 가독성이 좋았고, 색 조합은 기억에는 유의한 영향이 없었다. 선호되는 색(파랑·유채색)이 심미 평가와 구매 의도를 높였다.

UI 색 선택에 주는 시사점: 가독성은 대비로, 호감과 구매 의도는 선호 색으로 따로 챙긴다.

### [Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)

Cosima Piepenbrock, Susanne Mayr, Iris Mund, Axel Buchner · 2013 · Ergonomics

시력 검사와 교정 읽기 과제에서 밝은 바탕에 어두운 글자가 젊은 층과 고령층 모두에서 유리했다. 저자들은 모든 연령에 밝은 바탕을 권한다.

UI 색 선택에 주는 시사점: 고령 사용자가 많은 서비스도 기본은 라이트 모드로 둔다.

### [Smaller pupil size and better proofreading performance with positive than with negative polarity displays](https://doi.org/10.1080/00140139.2014.948496)

Cosima Piepenbrock, Susanne Mayr, Axel Buchner · 2014 · Ergonomics

밝은 바탕에서 동공이 더 작아지고 교정 성적이 더 좋았다. 밝은 화면 → 작은 동공 → 더 선명한 망막 상이라는 화면 휘도 가설과 맞는다.

UI 색 선택에 주는 시사점: 다크 모드에서 글자가 흐려 보이는 문제는 동공이 커지는 데서 올 수 있으므로 다크 모드에서는 글자 크기·굵기를 보강한다.

### [Text–background polarity affects performance irrespective of ambient illumination and colour contrast](https://doi.org/10.1080/00140130701306413)

Axel Buchner, N. Baumgartner · 2007 · Ergonomics

밝은 바탕에 어두운 글자의 교정 성적 우위는 주변 조명(어두움/사무실)과 색(흑백/파랑-노랑)에 관계없이 나타났다. 빨강 글자/초록 바탕의 색 대비는 명도 대비 부족을 메우지 못했다.

UI 색 선택에 주는 시사점: 색상이 달라도 명도 차이가 없으면 읽기 어렵다 — 대비는 명도로 확보한다.

### [Effects of ambient illumination, contrast polarity, and letter size on text legibility under glance-like reading](https://doi.org/10.1016/j.apergo.2016.11.001)

Jonathan Dobres, Nadine Chahine, Bryan Reimer · 2017 · Applied Ergonomics

흘끗 보는 읽기에서 어두운 환경 + 어두운 바탕에 밝은 글자 조합의 읽기 임계 시간이 가장 길었다(Semantic Scholar 요약 기준). NN/g 요약으로는 낮에는 극성 차이가 유의하지 않았다.

UI 색 선택에 주는 시사점: '밤에는 다크 모드가 무조건 읽기 쉽다'는 통념은 맞지 않으며, 다크 모드에서는 작은 글자를 피한다.

### [User Interfaces in Dark Mode During Daytime – Improved Productivity or Just Cool-Looking?](https://doi.org/10.1007/978-3-030-49282-3_13)

Lasse Apalnes Pedersen, Svavar Skuli Einarsson, Fredrik Arne Rikheim, Frode Eika Sandnes · 2020 · HCI International 2020 (LNCS)

낯선 배열의 가상 키보드 입력 과제에서 다크 모드와 라이트 모드 간 생산성·오류 수 차이가 없었다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: 다크 모드는 생산성 기능이 아니라 선호·환경 선택지로 제공한다.

### [Effects of Dark Mode on Visual Fatigue and Acuity in Optical See-Through Head-Mounted Displays](https://doi.org/10.1145/3357251.3357584)

Kangsoo Kim, Austin Erickson, Alexis Lambert, Gerd Bruder, Greg Welch · 2019 · ACM Symposium on Spatial User Interaction

빛을 더하는 방식의 투과형 HMD에서는 다크 모드 그래픽이 시력·피로·사용성에서 유의하게 유리했고, 선호는 주변 조명에 크게 좌우됐다.

UI 색 선택에 주는 시사점: 다크 모드의 유불리는 디스플레이 종류에 따라 다르다 — AR 기기는 일반 화면과 반대 결론이 나올 수 있다.

### [Good Background Colors for Readers: A Study of People with and without Dyslexia](https://doi.org/10.1145/3132525.3132546)

Luz Rello, Jeffrey P. Bigham · 2017 · ASSETS 2017

341명(난독증 89명) 실험에서 따뜻한 배경색(복숭아·주황·노랑)이 차가운 배경색(파랑·청회색·초록)보다 읽기 성적을 유의하게 높였다.

UI 색 선택에 주는 시사점: 읽기 앱에 따뜻한 톤 배경 선택지를 두면 난독증 사용자에게 특히 도움이 될 수 있다.

### [Worldwide prevalence of red-green color deficiency](https://doi.org/10.1364/JOSAA.29.000313)

Jennifer Birch · 2012 · Journal of the Optical Society of America A

유럽계 백인 남성 약 8%, 여성 약 0.4%가 적록 색각 이상이고, 중국·일본계 남성은 4~6.5%다.

UI 색 선택에 주는 시사점: 남성 사용자가 많은 서비스(개발자 도구·게임·금융)에서는 빨강/초록 구분에 의미를 싣지 않는다.

### [A Physiologically-based Model for Simulation of Color Vision Deficiency](https://doi.org/10.1109/TVCG.2009.113)

Gustavo M. Machado, Manuel M. Oliveira, Leandro A. F. Fernandes · 2009 · IEEE Transactions on Visualization and Computer Graphics

정상 색각·이상 삼색형·이색형을 하나의 틀로 다루는 생리 기반 색각 이상 시뮬레이션 모델을 제시하고 색각 이상 참가자로 검증했다. 약 2억 명이 색각 이상이라고 적었다.

UI 색 선택에 주는 시사점: 팔레트 검증에 이 모델 기반 시뮬레이터(브라우저 개발자 도구 등)를 쓴다.

### [Color and psychological functioning: The effect of red on performance attainment](https://doi.org/10.1037/0096-3445.136.1.154)

Andrew J. Elliot, Markus Maier, Arlen C. Moller, Ron Friedman, Jörg Meinhardt · 2007 · Journal of Experimental Psychology: General

중요한 시험 전에 빨강을 잠깐 보면 성적이 떨어지고, 빨강이 회피 동기와 연결된다는 결과를 보고했다.

UI 색 선택에 주는 시사점: 자주 인용되지만 뒤의 메타분석(Gnambs 2020)이 근거를 약하게 봤으므로 설계 규칙으로 삼지 않는다.

### [Limited evidence for the effect of red color on cognitive performance: A meta-analysis](https://doi.org/10.3758/s13423-020-01772-1)

Timo Gnambs · 2020 · Psychonomic Bulletin & Review

67개 효과 크기 메타분석에서 애너그램·지식 시험은 차이가 없었고 추론 시험만 d = −0.34였다. 초기 연구일수록 효과가 컸고, 출판 편향을 보정하면 빨강이 지적 수행에 주는 효과의 근거가 남지 않았다.

UI 색 선택에 주는 시사점: 교육 제품에서 '빨강 금지' 같은 규칙은 근거가 약하다 — 빨강의 의미 일관성과 접근성을 기준으로 정한다.

### [Blue or Red? Exploring the Effect of Color on Cognitive Task Performances](https://doi.org/10.1126/science.1169144)

Ravi Mehta, Rui Zhu · 2009 · Science

빨강은 회피 동기와 세부 과제 수행을, 파랑은 접근 동기와 창의 과제 수행을 높인다고 보고했다.

UI 색 선택에 주는 시사점: 직접 재현(Steele 2013)이 실패했으므로 '창의 도구는 파랑' 같은 규칙의 근거로 쓰지 않는다.

### [Failure to replicate the Mehta and Zhu (2009) color-priming effect on anagram solution times](https://doi.org/10.3758/s13423-013-0548-3)

Kenneth M. Steele · 2013 · Psychonomic Bulletin & Review

같은 애너그램·지시문·색으로 원 연구의 3배 넘는 참가자를 모아 직접 재현했으나 색 프라이밍 효과가 나타나지 않았다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: 색이 인지 성과를 바꾼다는 단일 연구는 재현 여부를 확인하고 쓴다.

### [Biological components of sex differences in color preference](https://doi.org/10.1016/j.cub.2007.06.022)

Anya C. Hurlbert, Yazhu Ling · 2007 · Current Biology

빠른 쌍대 비교 과제에서 문화권을 넘어 일관된 성별 간 색 선호 차이를 보고했다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: 집단 평균 차이는 있어도 개인차가 크므로 성별로 UI 색을 나누는 근거로 쓰지 않는다.

### [Universal Patterns in Color-Emotion Associations Are Further Shaped by Linguistic and Geographic Proximity](https://doi.org/10.1177/0956797620948810)

Domicelė Jonauskaitė 외 · 2020 · Psychological Science

30개국 4,598명에게 12개 색 이름과 20개 감정 개념의 연상을 물었더니 평균 유사도 r = .88로 보편적이었지만, 국가가 보편 패턴 이상을 예측했고 언어·지리적으로 가까울수록 비슷했다.

UI 색 선택에 주는 시사점: 색-감정 연상은 대부분 공유되지만 현지화 검증이 필요한 부분이 남는다.

### [Managing Images in Different Cultures: A Cross-National Study of Color Meanings and Preferences](https://doi.org/10.1509/jimk.8.4.90.19795)

Thomas J. Madden, Kelly Hewett, Martin S. Roth · 2000 · Journal of International Marketing

8개국 연구에서 색 선호와 색 의미 연상에 문화 간 비슷한 패턴과 다른 패턴이 모두 나타났다.

UI 색 선택에 주는 시사점: 글로벌 브랜드 색은 공통으로 통하는 의미와 지역에서 갈리는 의미를 구분해 관리한다.

### [Are You Selling the Right Colour? A Cross-cultural Review of Colour as a Marketing Cue](https://doi.org/10.1080/13527260500247827)

Mubeen Aslam · 2006 · Journal of Marketing Communications

색의 심리적·사회문화적 연상을 문화 간 관점에서 리뷰하고, 글로벌 마케팅 전략에는 문화 간 관점의 색 연구와 적용이 필수라고 주장했다.

UI 색 선택에 주는 시사점: Wikipedia의 지역별 색 의미 목록 상당수가 이 리뷰에서 나오므로, 2차 인용임을 알고 쓴다.

### [Ecological influences on individual differences in color preference](https://doi.org/10.3758/s13414-015-0954-x)

Karen B. Schloss, Daniel Hawthorne-Madell, Stephen E. Palmer · 2015 · Attention, Perception, & Psychophysics

초록을 읽지 못했다(공개 API에 초록 없음). 제목상 생태적 가치 이론으로 개인 간 색 선호 차이를 설명하는 연구다.

UI 색 선택에 주는 시사점: 세부 결과는 원문 확인 필요.

### [Aesthetic response to color combinations: preference, harmony, and similarity](https://doi.org/10.3758/s13414-010-0027-0)

Karen B. Schloss, Stephen E. Palmer · 2010 · Attention, Perception, & Psychophysics

색 쌍의 선호와 조화는 색상이 비슷할수록 높아졌고, 선호는 구성 색의 선호와 명도 대비에 더 크게 좌우됐다. 색상 대비가 큰 쌍은 선호·조화 모두 낮았지만, 배경 위 전경색의 선호는 배경과 색상 대비가 클수록 높아졌다.

UI 색 선택에 주는 시사점: 넓은 면은 유사색으로 조화를 만들고, 작은 강조(CTA)는 배경과 색상 대비를 크게 둔다.

### [A study of colour emotion and colour preference. Part I: Colour emotions for single colours](https://doi.org/10.1002/col.20010)

Li-Chen Ou, M. Ronnier Luo, Andrée Woodcock, Angela Wright · 2004 · Color Research & Application

영국인·중국인 31명이 20색을 10개 척도로 평가했다. 색 감정은 활동성·무게·온도 세 요인으로 묶였고, 따뜻함-차가움 등 네 가지 색 감정은 문화와 무관했다. 긴장-이완과 좋음-싫음은 두 집단이 달랐다.

UI 색 선택에 주는 시사점: '따뜻하다·무겁다' 같은 감각적 인상은 지역 차가 작고, 선호는 지역 차가 크다.

### [Effects of Color as an Executional Cue in Advertising: They're in the Shade](https://doi.org/10.1287/mnsc.43.10.1387)

Gerald J. Gorn, Amitava Chattopadhyay, Tracey Yi, Darren W. Dahl · 1997 · Management Science

명도(value)가 높은 색은 이완감을 거쳐 광고 호감을 높였고, 채도(chroma)가 높은 색은 흥분감을 거쳐 광고 호감을 높였다.

UI 색 선택에 주는 시사점: 명도로 편안함을, 채도로 흥분을 조절한다 — 목적에 따라 어느 축을 올릴지 정한다.

### [Waiting for the Web: How Screen Color Affects Time Perception](https://doi.org/10.1509/jmkr.41.2.215.28668)

Gerald J. Gorn, Amitava Chattopadhyay, Jaideep Sengupta, Shashank Tripathi · 2004 · Journal of Marketing Research

다운로드 중 배경 화면 색이 더 이완된 느낌을 줄수록 다운로드가 더 빠르다고 지각됐고, 이는 사이트 평가와 추천 의향에도 영향을 줬다.

UI 색 선택에 주는 시사점: 로딩·대기 화면에 자극적인 색 대신 차분한 색을 쓴다.

### [The effect of colors of e-commerce websites on consumer mood, memorization and buying intention](https://doi.org/10.1057/ejis.2012.17)

Jean-Éric Pelet, Panagiota Papadopoulou · 2012 · European Journal of Information Systems

색상과 명도가 기분을 거쳐 기억에 영향을 줬다. 배경·전경에 유채색을 쓰고 명도가 낮은 쪽으로 대비를 만들 때 기억과 구매 의도가 높았고, 부정적 기분은 기억을 높였지만 구매 의도를 낮췄다.

UI 색 선택에 주는 시사점: 쇼핑 화면 색은 미감뿐 아니라 기분을 통해 구매 의도에 영향을 주므로 A/B로 확인한다.

### [Environmental color, consumer feelings, and purchase likelihood](https://doi.org/10.1002/mar.4220090502)

Joseph A. Bellizzi, Robert E. Hite · 1992 · Psychology & Marketing

모의 매장 실험에서 파랑 환경이 빨강 환경보다 모의 구매가 많고 구매 미루기가 적었다. 각성보다 색의 감정적 지각이 원인으로 보였다.

UI 색 선택에 주는 시사점: 구매가 오래 걸리는 화면의 넓은 면에는 빨강보다 차분한 색이 유리할 수 있다.

### [Judgment is not color blind: The impact of automatic color preference on product and advertising preferences](https://doi.org/10.1016/j.jcps.2013.09.005)

Ioannis Kareklas, Frédéric F. Brunel, Robin A. Coulter · 2013 · Journal of Consumer Psychology

백인·아프리카계 미국인 모두에게서 검정보다 흰색에 대한 자동 선호가 측정됐고, 이것이 흰색 제품에 대한 자동 선호를 예측했다.

UI 색 선택에 주는 시사점: 제품 색 옵션의 기본값 순서를 정할 때 참고할 수 있지만 UI 배경으로 일반화하지 않는다.

### [The Marketers' Prismatic Palette: A Review of Color Research and Future Directions](https://doi.org/10.1002/mar.20597)

Lauren I. Labrecque, Vanessa M. Patrick, George R. Milne · 2013 · Psychology & Marketing

마케팅 분야의 색 연구가 적다고 지적하고, 색의 체화된 의미와 참조적 의미를 중심으로 통합 틀과 향후 연구 질문을 제시했다.

UI 색 선택에 주는 시사점: 색 의미는 몸의 반응(각성 등)과 학습된 연상(브랜드·문화) 두 층으로 나눠 생각한다.

### [On the psychological impact of food colour](https://doi.org/10.1186/s13411-015-0031-3)

Charles Spence · 2015 · Flavour

색은 음식·음료의 맛과 향 기대를 정하는 가장 중요한 제품 내부 감각 단서이며, 색이 맛과 맞지 않으면 기대가 어긋나 부정적 경험이 된다. 색의 의미는 연령·문화에 따라 다르다.

UI 색 선택에 주는 시사점: 식음료 UI는 음식 사진의 색을 왜곡하지 않고, 브랜드 색이 맛 기대와 맞는지 본다.

### [Visual Finance: The Pervasive Effects of Red on Investor Behavior](https://doi.org/10.1287/mnsc.2020.3747)

William J. Bazley, Henrik Cronqvist, Milica Milosavljevic Mormann · 2021 · Management Science

8개 실험에서 빨강으로 금융 데이터를 보여 주면 위험 선호·수익 기대·매매 결정이 달라졌다. 효과는 색맹 참가자에게 없었고, 빨강이 번영을 뜻하는 중국에서 약했으며, 노랑·파랑은 같은 효과를 내지 않았다.

UI 색 선택에 주는 시사점: 손익 색은 사용자의 판단을 실제로 바꾸므로 로케일별로 정하고 중립 표시 옵션을 고려한다.

### [Aging of the human lens](https://doi.org/10.1364/ao.26.001437)

Joel Pokorny, Vivianne C. Smith, Margaret Lutze · 1987 · Applied Optics

수정체의 광학 밀도는 400nm에서 20~60세에 10년마다 0.12, 60세 이후 10년마다 0.40씩 선형으로 높아진다.

UI 색 선택에 주는 시사점: 고령 사용자에게는 짧은 파장(파랑·보라) 색이 어둡고 탁하게 보이므로 파랑 계열 간 구분에 의미를 싣지 않는다.

### [A neurological basis for visual discomfort](https://doi.org/10.1093/brain/107.4.989)

Arnold J. Wilkins 외 · 1984 · Brain

특정 줄무늬 패턴은 보기 불쾌하고 색·모양·움직임 착시를 일으킨다. 두통이 잦은 사람이 착시를 더 많이 보고했고, 착시를 유발하는 패턴의 조건은 광과민성 뇌전증 환자의 이상 뇌파를 유발하는 조건과 비슷했다.

UI 색 선택에 주는 시사점: 고대비 줄무늬 배경·반복 패턴은 편두통·광과민 사용자를 위해 피한다.

### [Selecting Semantically-Resonant Colors for Data Visualization](https://doi.org/10.1111/cgf.12127)

Sharon Lin, Julie Fortuna, Chinmay Kulkarni, Maureen Stone, Jeffrey Heer · 2013 · Computer Graphics Forum (EuroVis)

전문가가 고른 의미에 맞는 색(바다=파랑 등)이 표준 팔레트보다 차트 읽기 속도를 높였고, 이미지 색 분포로 같은 효과를 내는 색을 자동으로 고르는 알고리즘을 제시했다.

UI 색 선택에 주는 시사점: 범주에 자연스러운 색 연상이 있으면 그 색을 쓴다.

### [Color inference in visual communication: the meaning of colors in recycling](https://doi.org/10.1186/s41235-018-0090-y)

Karen B. Schloss, Laurent Lessard, Charlotte S. Walmsley, Kathleen M. Foley · 2018 · Cognitive Research: Principles and Implications

라벨 없는 색 재활용 통 실험에서 사람들은 각 물건을 가장 연상되는 색에 넣는 대신, 전체 색-물건 연상이 최적이 되도록 배정했다(전역 배정 가설).

UI 색 선택에 주는 시사점: 상태 색 체계는 색 하나씩이 아니라 세트 전체로 사용자가 해석하므로 세트 단위로 설계하고 범례를 둔다.

### [Rainbow Color Map (Still) Considered Harmful](https://doi.org/10.1109/mcg.2007.323435)

David Borland, Russell M. Taylor II · 2007 · IEEE Computer Graphics and Applications

무지개 색 지도가 나쁜 선택인 특성을 다시 정리하고 단순한 데이터에서도 문제를 보여 주며, 표시 유형별 더 나은 색 지도를 권했다.

UI 색 선택에 주는 시사점: 연속 값은 무지개 대신 명도가 한 방향으로 변하는 색으로 나타낸다.

### [ColorBrewer.org: An Online Tool for Selecting Colour Schemes for Maps](https://doi.org/10.1179/000870403235002042)

Mark Harrower, Cynthia A. Brewer · 2003 · The Cartographic Journal

데이터 계급 수, 데이터 성격(순차형·발산형·질적), 출력 환경을 고려해 지도 색 체계를 고르게 돕는 도구를 제시했다.

UI 색 선택에 주는 시사점: 대시보드 색은 데이터 성격에 맞춰 순차형·발산형·범주형 중 하나를 고른다.

### [The subtlety of distinctiveness: What von Restorff really did](https://doi.org/10.3758/bf03214414)

R. Reed Hunt · 1995 · Psychonomic Bulletin & Review

von Restorff는 고립 효과에 지각적 두드러짐이 반드시 필요하지 않으며, 고립된 항목과 주변 항목의 차이는 유사성의 맥락 속에서 봐야 한다고 주장했다(Semantic Scholar 요약 기준).

UI 색 선택에 주는 시사점: CTA가 눈에 띄는 것은 특정 색 때문이 아니라 주변이 서로 비슷하고 그것만 다르기 때문이다.
