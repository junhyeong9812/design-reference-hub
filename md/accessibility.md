# 접근성·사용성 지침

디자인 요소마다 "이렇게 하라"는 지침과 그 근거를 모은 목록입니다. 근거 유형이 "논쟁 중"인 항목은 널리 알려졌지만 근거가 약하거나 반박된 것입니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `accessibility.html`을 엽니다.

전체 136개 항목이 아래 24개 유형으로 나뉘어 있습니다.

- 색·대비: 8개
- 색에만 의존하지 않기: 4개
- 글자·가독성: 9개
- 텍스트 확대·reflow: 3개
- 다국어·RTL: 4개
- 터치 타깃: 9개
- 모바일 한 손·엄지: 3개
- 포커스·키보드: 9개
- 폼: 17개
- 오류 예방·되돌리기: 4개
- 내비게이션·찾기 쉬움: 6개
- 헤딩·랜드마크·시맨틱: 4개
- 이미지 대체 텍스트·아이콘 레이블: 5개
- 스크린리더·ARIA: 6개
- 모션·깜빡임·자동 재생: 6개
- 다크 모드: 5개
- 모달·팝업·방해 요소: 3개
- 로딩·응답 시간: 5개
- 인지 부하·선택지 수: 5개
- 일관성·관례: 3개
- 읽기 패턴: 3개
- 신뢰·심미성: 4개
- 고령·저시력·운동·인지 장애 대응: 6개
- 법·표준 기준선: 5개

## 색·대비 (8개)

### 본문 텍스트와 배경의 명도 대비를 4.5:1 이상으로 맞춰라.

분류: 일반 텍스트 4.5:1 (반올림 금지) / 접근성 / 근거: 표준

WCAG 2.2 SC 1.4.3(AA)은 텍스트와 텍스트 이미지에 4.5:1 이상의 대비를 요구한다. 4.5:1은 정상 시력 기준 3:1(ISO 9241-3·ANSI-HFES-100)에 20/40 시력(약 80세 평균)의 대비 감도 손실 약 1.5배를 곱해 나온 값이다. 계산값은 반올림하지 않으므로 4.499:1은 불합격이다.

특히 중요한 사용자: 저시력, 고령

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 큰 텍스트(18pt 이상 또는 14pt 굵게)는 최소 3:1 대비를 지켜라.

분류: 18pt≈24px 또는 14pt 굵게≈18.66px → 3:1 / 접근성 / 근거: 표준

큰 글자는 획이 굵어 낮은 대비에서도 읽히므로 기준이 3:1로 완화된다. CSS로 환산하면 약 24px(보통) 또는 약 18.5~18.66px(굵게)이다. 얇거나 특이한 서체는 이 크기에서도 더 높은 대비가 필요할 수 있다.

특히 중요한 사용자: 저시력, 고령

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 가능하면 본문에 7:1 이상의 향상된 대비를 써라.

분류: 일반 7:1, 큰 텍스트 4.5:1 (AAA) / 접근성 / 근거: 표준

SC 1.4.6(AAA)은 일반 텍스트 7:1, 큰 텍스트 4.5:1을 요구한다. 법적 의무 수준(AA)은 아니지만 저시력·노안 사용자가 많은 서비스(공공·의료·금융)에서는 본문만이라도 7:1을 목표로 잡으면 여유가 생긴다.

특히 중요한 사용자: 저시력

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 버튼 테두리·입력창 경계·아이콘·체크박스 상태처럼 UI를 식별하는 시각 요소는 인접 색과 3:1 이상 대비를 줘라.

분류: UI 컴포넌트·그래픽 3:1 / 접근성 / 근거: 표준

SC 1.4.11 Non-text Contrast(AA)는 UI 컴포넌트와 그 상태를 식별하는 데 필요한 시각 정보, 의미 있는 그래픽에 3:1을 요구한다. 연회색 테두리만 있는 입력창, 옅은 아이콘 버튼이 흔한 위반이다. 비활성(disabled) 컴포넌트는 예외다.

특히 중요한 사용자: 저시력, 모든 사용자(햇빛 아래 모바일)

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 로고·장식·비활성 요소를 제외한 모든 텍스트가 대비 기준을 넘는지 자동 검사로 걸러라 — 가장 흔한 실패다.

분류: 홈페이지 83.9% 저대비, 평균 34건/페이지 (2026) / 접근성 / 근거: 연구

WebAIM Million 2026 조사에서 상위 100만 홈페이지의 83.9%에 저대비 텍스트가 있었고, 페이지당 평균 34건이었다. 저대비는 6년 넘게 1위 오류 유형이며 자동 도구로 잡을 수 있으므로 디자인 토큰 단계에서 막는 것이 효율적이다.

특히 중요한 사용자: 저시력, 고령

출처:

- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### 대비 기준으로 WCAG 3의 새 알고리즘(APCA 등)을 아직 법적 기준으로 쓰지 마라 — WCAG 2.x 비율을 기준으로 삼아라.

분류: 접근성 / 근거: 논쟁 중

WCAG 3.0은 2026-09 기준 Working Draft로, 문서 스스로 '사용할 대비 알고리즘은 아직 정해지지 않았다'고 밝힌다. 법령·조달 기준(EN 301 549, Section 508, ADA)은 모두 WCAG 2.x를 참조하므로 실무 합격선은 4.5:1/3:1이다. 새 알고리즘은 보조 검토용으로만 쓰는 것이 안전하다.

특히 중요한 사용자: 모든 사용자

출처:

- [W3C, WCAG 3.0 Working Draft (2026-09-10)](https://www.w3.org/TR/wcag-3.0/)
- [W3C WAI, Web Accessibility Laws & Policies](https://www.w3.org/WAI/policies/)

### 다크·라이트 두 모드 모두에서 대비를 따로 검사하고, 시스템 '대비 증가' 설정을 지원하라.

분류: ≤17pt 4.5:1, ≥18pt·굵게 3:1 / 접근성 / 근거: 플랫폼 가이드

Apple HIG는 17pt 이하 텍스트 4.5:1, 18pt 이상·굵은 텍스트 3:1을 권하며, 기본 대비가 부족하면 최소한 Increase Contrast 설정이 켜졌을 때 고대비 색 체계를 제공하라고 한다. 다크 모드를 지원하면 라이트·다크 두 모드 모두 확인해야 한다.

특히 중요한 사용자: 저시력

출처:

- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

### Windows 고대비(강제 색상) 모드에서 정보가 사라지지 않게 box-shadow·배경 이미지 대신 테두리·시스템 색으로 상태를 표현하라.

분류: 접근성 / 근거: 플랫폼 가이드

forced-colors: active일 때 color·background-color·border-color 등은 사용자 팔레트로 강제되고 box-shadow·text-shadow는 none, url이 아닌 background-image도 none이 된다. 그림자로만 표현한 버튼 경계·포커스는 사라지므로 border/outline을 쓰고, 필요하면 ButtonText·CanvasText 같은 시스템 색을 써라.

특히 중요한 사용자: 저시력, 광과민성

출처:

- [MDN — forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)


## 색에만 의존하지 않기 (4개)

### 색만으로 정보·상태·동작을 전달하지 말고 텍스트·아이콘·모양·패턴을 함께 써라.

분류: 남성 8%(1/12), 여성 0.5%(1/200) 색각 이상 / 접근성 / 근거: 표준

SC 1.4.1(A)은 색을 유일한 시각적 수단으로 쓰지 말라고 요구한다. 남성 약 12명 중 1명(8%), 여성 200명 중 1명이 색각 이상이며 대부분 적록 계열이다. 필수 입력란을 빨간색만으로 표시하지 말고 아이콘·'(필수)' 텍스트를 함께 둔다.

특히 중요한 사용자: 색각 이상, 고령, 흑백 화면 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Colour Blind Awareness — Colour Blindness](https://www.colourblindawareness.org/colour-blindness/)

### 본문 속 링크는 밑줄을 기본으로 하고, 색만으로 구분한다면 주변 텍스트와 3:1 대비를 확보하라.

분류: 링크↔본문 3:1 (색만 쓸 때) / 둘 다 / 근거: 표준

WCAG 기법 G183은 색만으로 구분되는 인라인 링크에 주변 텍스트 대비 3:1을 요구하며, F73은 색각 없이는 보이지 않는 링크를 실패로 규정한다. NN/g도 밑줄 친 파란 텍스트가 여전히 가장 잘 인식되는 링크 스타일이라고 본다.

특히 중요한 사용자: 색각 이상, 저시력

출처:

- [W3C, Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [NN/g — Writing Hyperlinks](https://www.nngroup.com/articles/writing-links/)

### 차트·그래프는 색 외에 직접 레이블·패턴·모양을 넣고, 적록·청주황 조합만으로 계열을 구분하지 마라.

분류: 접근성 / 근거: 플랫폼 가이드

Apple HIG는 색각 이상 사용자가 빨강-초록, 파랑-주황 조합을 특히 구분하기 어렵다고 지적하고, 모양·아이콘을 함께 쓰고 차트 색을 사용자가 바꿀 수 있게 하라고 권한다. WCAG Understanding 1.4.1의 예시도 색에 숫자와 범례를 더한 그림이다.

특히 중요한 사용자: 색각 이상

출처:

- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [W3C, Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

### 오류 표시는 빨간색만 쓰지 말고 아이콘·테두리·오류 문구를 함께 보여라.

분류: 둘 다 / 근거: 업계 관행

NN/g 오류 메시지 지침은 '오류를 색이나 애니메이션만으로 표시하지 말라'고 못박는다. GOV.UK도 위험 동작 버튼에 빨간색에만 기대지 말고 버튼 문구와 맥락으로 결과를 분명히 하라고 한다.

특히 중요한 사용자: 색각 이상, 모든 사용자

출처:

- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)
- [GOV.UK Design System, Button](https://design-system.service.gov.uk/components/button/)


## 글자·가독성 (9개)

### 본문 한 줄 길이를 대략 50~75자(라틴 문자 기준)로 제한하고 80자를 넘기지 마라.

분류: 50~75자 권장, 최대 80자 (CJK 40자) / 둘 다 / 근거: 표준

Baymard는 50~75자를 권하며 100자 이상 줄에서 사용자가 피로해 긴 문단을 건너뛰는 것을 관찰했다. WCAG 1.4.8(AAA)은 80자 이하(CJK 40자 이하)로 줄일 수 있는 수단을 요구한다. 너무 짧은 줄도 시선 왕복이 잦아 리듬을 깬다. 한글은 CJK 기준을 참고하라.

특히 중요한 사용자: 모든 사용자, 난독증, 저시력

출처:

- [Baymard Institute — Readability: The Optimal Line Length](https://baymard.com/blog/line-length-readability)
- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 장문의 행간은 글자 크기의 1.5배 이상으로 잡아라.

분류: 본문 line-height ≥ 1.5 / 둘 다 / 근거: 플랫폼 가이드

USWDS는 긴 텍스트의 line-height를 최소 1.5로, 제목·짧은 텍스트는 1~1.35로 권한다. WCAG 1.4.8(AAA)도 문단 내 행간 1.5 이상을 기준으로 든다. 줄이 길수록 행간을 조금 줄일 수 있다는 점도 함께 고려한다.

특히 중요한 사용자: 모든 사용자, 저시력, 난독증

출처:

- [U.S. Web Design System, Typography](https://designsystem.digital.gov/components/typography/)
- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 본문 글자 크기는 웹에서 최소 16px(실효 크기) 이상으로 하라.

분류: 웹 본문 ≥16px (GOV.UK 19px), iOS 기본 17pt/최소 11pt / 둘 다 / 근거: 플랫폼 가이드

USWDS는 대부분의 텍스트에 실효 크기 16px 이상을, GOV.UK는 본문을 19px(행간 25px), 작은 본문을 16px로 쓴다. Apple HIG는 iOS 기본 17pt·최소 11pt, 얇은 서체는 더 크게 쓰라고 한다. NN/g 고령 사용자 연구에서도 작은 글씨가 반복적으로 문제였다.

특히 중요한 사용자: 고령, 저시력, 모든 사용자

출처:

- [U.S. Web Design System, Typography](https://designsystem.digital.gov/components/typography/)
- [GOV.UK Design System, Type scale](https://design-system.service.gov.uk/styles/type-scale/)
- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [NN/g — Usability for Seniors](https://www.nngroup.com/articles/usability-for-senior-citizens/)

### 사용자가 행간·자간·단어 간격·문단 간격을 늘려도 글이 잘리거나 겹치지 않게 텍스트 컨테이너 높이를 고정하지 마라.

분류: 행간 1.5×, 문단 2×, 자간 0.12×, 단어 0.16× / 접근성 / 근거: 표준

SC 1.4.12(AA)는 행간 1.5배, 문단 간격 2배, 자간 0.12배, 단어 간격 0.16배로 덮어써도 콘텐츠·기능 손실이 없어야 한다고 요구한다(작성자가 이 값을 쓸 필요는 없다). 난독증·저시력 사용자가 사용자 스타일로 간격을 늘리기 때문이다. 고정 height·overflow:hidden 버튼과 카드가 흔한 실패다.

특히 중요한 사용자: 난독증, 저시력, 인지 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

### 본문을 양쪽 정렬하지 말고 왼쪽(RTL은 오른쪽) 정렬하라.

분류: 접근성 / 근거: 표준

WCAG 1.4.8(AAA)은 양쪽 정렬을 피할 수 있는 수단을 요구한다. 양쪽 정렬은 단어 간격이 들쭉날쭉해 빈 공간이 세로로 이어지는 '강(river)'을 만들어 난독증 사용자의 줄 추적을 방해한다.

특히 중요한 사용자: 난독증, 인지 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### '난독증 전용 서체'에 기대지 말고 일반적인 산세리프·충분한 크기·간격으로 가독성을 확보하라.

분류: 접근성 / 근거: 논쟁 중

Wery & Diliberto의 단일대상 실험에서 OpenDyslexic은 Arial·Times New Roman 대비 난독증 학생의 읽기 속도·정확도를 개선하지 못했고 선호한 학생도 없었다. Rello & Baeza-Yates(2013)는 서체 종류가 난독증 독자의 읽기에 영향을 준다고 보고했으나, 특수 서체의 효과는 근거가 약하다. 크기·간격·줄 길이 조정이 더 확실한 수단이다.

특히 중요한 사용자: 난독증

출처:

- [Wery & Diliberto (2016/2017) The effect of a specialized dyslexia font, OpenDyslexic, on reading rate and accuracy. Annals of Dyslexia](https://doi.org/10.1007/s11881-016-0127-1)
- [Rello & Baeza-Yates (2013) Good fonts for dyslexia. ASSETS](https://doi.org/10.1145/2513383.2513447)

### 본문에는 산세리프를 기본으로 하되, 사용자가 글꼴을 바꿀 수 있게 하라.

분류: 산세리프 선호 53.5% vs 세리프 12.0% (저시력, n=248) / 접근성 / 근거: 연구

WebAIM 저시력 사용자 설문(2018, n=248)에서 본문 글꼴로 산세리프 선호가 53.5%, 세리프 12.0%였다. 같은 설문에서 42.4%가 '읽기 불편해서 읽다 그만두는 일'이 주 몇 회 이상 있다고 답했다.

특히 중요한 사용자: 저시력

출처:

- [WebAIM, Survey of Users with Low Vision #2 (2018)](https://webaim.org/projects/lowvisionsurvey2/)

### 문단 간격은 최소 1em, 제목 위 여백은 아래 여백의 1.5배 이상으로 두어 구조가 보이게 하라.

분류: 문단 1em~1.5em, 제목 위:아래 ≥ 1.5:1 / 사용성 / 근거: 플랫폼 가이드

USWDS는 문단 간격 최소 1em(1.5em 초과는 흐름을 끊고 0.5em 미만은 부족), 목록 항목 간격 최소 0.5em, 제목 위 공간을 아래의 1.5배 이상으로 권한다. 제목이 다음 문단에 붙어 보여야 묶음 관계가 읽힌다.

특히 중요한 사용자: 모든 사용자

출처:

- [U.S. Web Design System, Typography](https://designsystem.digital.gov/components/typography/)

### 쉬운 단어·짧은 문장·한 문장 한 지시로 써라.

분류: 둘 다 / 근거: 표준

W3C COGA 지침은 흔한 단어, 단순한 시제·능동태, 이중 부정·중첩절 피하기, 지시를 하나씩 분리하기, 여백으로 훑어보기 쉽게 하기, 긴 문서의 요약 제공을 패턴으로 제시한다.

특히 중요한 사용자: 인지·학습 장애, 비원어민, 모든 사용자

출처:

- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)


## 텍스트 확대·reflow (3개)

### 브라우저 텍스트 확대 200%에서 내용·기능이 잘리지 않게 rem/em 단위와 유연한 레이아웃을 써라.

분류: 텍스트 200% (watchOS 140%) / 접근성 / 근거: 표준

SC 1.4.4(AA)는 보조기술 없이 텍스트를 200%까지 키워도 콘텐츠·기능 손실이 없어야 한다고 요구한다. Apple HIG도 최소 200%(watchOS 140%) 확대를 지원하라고 하며 Dynamic Type 채택을 권한다. px 고정 높이 컨테이너가 주된 실패 원인이다.

특히 중요한 사용자: 저시력, 고령

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

### 폭 320 CSS px(= 1280px 화면 400% 확대)에서 가로·세로 이중 스크롤 없이 내용이 재배치되게 하라.

분류: 폭 320 CSS px / 높이 256 CSS px (400% 확대) / 접근성 / 근거: 표준

SC 1.4.10 Reflow(AA)는 세로 스크롤 콘텐츠를 320 CSS px 폭에서, 가로 스크롤 콘텐츠(세로쓰기 등)를 256 CSS px 높이에서 2차원 스크롤 없이 쓸 수 있게 요구한다. 지도·데이터 표·도표처럼 2차원 배치가 본질인 콘텐츠만 예외이고, 그 안에서도 이중 스크롤은 해당 요소 내부로 가두어야 한다.

특히 중요한 사용자: 저시력

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

### 확대 사용자가 실제로 많다는 전제로 설계하라 — 저시력 사용자 다수가 화면 확대를 쓴다.

분류: 확대 자주 사용 48.4%, 400% 이상 17.9% / 접근성 / 근거: 연구

WebAIM 저시력 설문(2018)에서 48.4%가 화면 확대 소프트웨어·OS 확대를 자주 쓰고, 17.9%는 400% 이상 확대한다. 확대할 때 화면 밖으로 밀려나는 툴팁·고정 헤더·가로 스크롤을 점검하라.

특히 중요한 사용자: 저시력

출처:

- [WebAIM, Survey of Users with Low Vision #2 (2018)](https://webaim.org/projects/lowvisionsurvey2/)


## 다국어·RTL (4개)

### 번역으로 짧은 문구가 2~3배까지 길어질 수 있으니 버튼·탭·레이블에 고정 폭을 주지 마라.

분류: ≤10자 200~300%, 11~20자 180~200%, >70자 130% / 사용성 / 근거: 업계 관행

W3C i18n이 인용한 IBM 자료에 따르면 영어 원문 10자 이하는 평균 200~300%, 11~20자는 180~200%, 70자 초과는 130%로 늘어난다. 짧은 문자열일수록 많이 늘어나므로 고정 폭 탭·아이콘 옆 레이블이 깨지기 쉽다. DB 필드 길이도 여유 있게 잡는다.

특히 중요한 사용자: 다국어 사용자

출처:

- [W3C Internationalization, Text size in translation](https://www.w3.org/International/articles/article-text-size)

### RTL 언어는 html 요소에 dir="rtl"을 지정하고 CSS 논리 속성(start/end, margin-inline-start)으로 레이아웃을 뒤집어라.

분류: 둘 다 / 근거: 표준

W3C i18n은 방향을 CSS가 아니라 마크업으로 지정하라고 하며, left/right 대신 논리 속성을 써야 방향이 바뀔 때 레이아웃이 자동으로 미러링된다고 권한다. 사용자 입력처럼 방향을 모르는 텍스트는 dir="auto"와 bdi로 격리한다.

특히 중요한 사용자: 아랍어·히브리어 등 RTL 사용자

출처:

- [W3C Internationalization, Structural markup and right-to-left text in HTML](https://www.w3.org/International/questions/qa-html-dir)

### 페이지 기본 언어를 lang 속성으로 선언하고, 다른 언어 구절에도 lang을 붙여라.

분류: lang 누락 홈페이지 13.5% (2026) / 접근성 / 근거: 표준

SC 3.1.1(A)·3.1.2(AA)는 페이지와 구절의 언어를 프로그램으로 판별 가능하게 요구한다. 스크린리더가 올바른 발음 엔진을 고르는 근거다. WebAIM Million 2026에서 13.5%의 홈페이지가 문서 언어를 빠뜨렸다.

특히 중요한 사용자: 스크린리더 사용자, 다국어 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### 화면 방향(세로/가로)을 하나로 잠그지 마라.

분류: 접근성 / 근거: 표준

SC 1.3.4 Orientation(AA)은 필수인 경우가 아니면 콘텐츠를 세로나 가로 한 방향으로 제한하지 말라고 요구한다. 휠체어에 기기를 고정한 사용자는 방향을 바꿀 수 없다.

특히 중요한 사용자: 운동 장애(기기 고정 사용자)

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)


## 터치 타깃 (9개)

### 모든 포인터 타깃을 최소 24×24 CSS px 이상으로 하거나, 작다면 지름 24px 원이 이웃 타깃과 겹치지 않을 만큼 띄워라.

분류: 최소 24×24 CSS px (간격 예외: 지름 24px 원) / 접근성 / 근거: 표준

WCAG 2.2 SC 2.5.8(AA)의 기준이다. 문장 안 인라인 링크, 같은 기능의 큰 대체 컨트롤이 있는 경우, 브라우저 기본 컨트롤, 지도 핀처럼 본질적인 경우는 예외다. W3C는 24px이 최소일 뿐 간격이 충분해도 이 크기를 맞추라고 권한다.

특히 중요한 사용자: 손떨림·운동 장애, 고령, 모든 터치 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)

### 주요 버튼·자주 쓰는 컨트롤은 44×44 CSS px 이상을 목표로 하라.

분류: 44×44 CSS px (AAA) / iOS 44×44pt / 둘 다 / 근거: 표준

SC 2.5.5(AAA)는 44×44 CSS px를 요구하고, W3C Understanding 2.5.8은 중요한 링크·컨트롤에 이 기준을 목표로 하라고 권한다. Apple HIG도 iOS 기본 컨트롤 크기를 44×44pt(최소 28×28pt)로 둔다.

특히 중요한 사용자: 운동 장애, 고령, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

### Android 앱은 터치 타깃을 48×48dp 이상으로 하라 — 아이콘이 작아도 터치 타깃은 넓혀라.

분류: 48×48dp / 둘 다 / 근거: 플랫폼 가이드

Android 개발자 문서는 모든 인터랙티브 요소의 터치 타깃을 48dp×48dp 이상, 클수록 좋다고 권한다. Compose의 기본 Material 컴포넌트는 이를 자동으로 지키지만 커스텀 요소는 sizeIn(minWidth=48.dp, minHeight=48.dp) 등으로 직접 확보해야 한다.

특히 중요한 사용자: 모든 터치 사용자

출처:

- [Android Developers, Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps)

### 물리 크기로 최소 약 1cm×1cm를 확보하라 — 픽셀이 아니라 손가락 크기가 기준이다.

분류: ≈1cm (Parhi 2006: 단일 9.2mm, 연속 9.6mm) / 사용성 / 근거: 연구

NN/g는 Parhi·Karlson·Bederson(2006) 연구를 근거로 1cm×1cm를 권한다. 이 연구(참가자 20명, 한 손 엄지)는 단일 타깃 9.2mm, 연속 입력 9.6mm면 충분하다고 결론냈다. NN/g는 MIT Touch Lab을 인용해 평균 손가락 끝 폭이 1.6~2cm, 엄지 접촉 면적이 약 2.5cm라고 전한다.

특히 중요한 사용자: 모든 터치 사용자

출처:

- [NN/g — Touch Targets on Touchscreens](https://www.nngroup.com/articles/touch-target-size/)
- [Parhi, Karlson & Bederson (2006) Target size study for one-handed thumb use on small touchscreen devices. MobileHCI](https://doi.org/10.1145/1152215.1152260)

### 화면 가장자리·모서리의 타깃은 중앙보다 크게 만들어라.

분류: 중앙 7mm, 모서리 약 12mm (탭 95%가 타깃 안에 들어오는 크기) / 사용성 / 근거: 연구

Hoober(2017)의 관찰에서 사람들은 화면 중앙을 선호하고 중앙 터치가 더 정확했다. 탭의 약 95%가 타깃 안에 들어오려면 중앙 타깃은 7mm로 충분하지만 모서리 타깃은 약 12mm가 필요했다.

특히 중요한 사용자: 모든 터치 사용자

출처:

- [Hoober, S. (2017) Design for Fingers, Touch, and People, Part 1. UXmatters](https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php)

### 크기만큼 간격도 챙겨라 — 이웃 타깃 사이에 여백을 두되, 여백이 작은 크기를 보상하지는 못한다.

분류: iOS 베젤 有 12pt / 無 24pt, 최소 간격 ≈2mm / 사용성 / 근거: 플랫폼 가이드

Apple HIG는 '컨트롤 사이 간격을 크기만큼 중요하게' 보고 베젤 있는 요소 주변 약 12pt, 베젤 없는 요소 주변 약 24pt 여백을 권한다. NN/g는 흔히 권장되는 최소 간격을 약 2mm로 들면서, 먼저 타깃이 충분히 커야 한다고 강조한다.

특히 중요한 사용자: 운동 장애, 모든 터치 사용자

출처:

- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [NN/g — Touch Targets on Touchscreens](https://www.nngroup.com/articles/touch-target-size/)

### 아이콘과 텍스트 레이블을 함께 두고 전체를 하나의 클릭 영역으로 만들어라.

분류: T = a + b·log2(2D/W) / 사용성 / 근거: 연구

Fitts의 법칙(1954)에 따르면 이동 시간은 거리에 비례하고 타깃 폭에 반비례하는 로그 함수(T = a + b·log2(2D/W))다. NN/g는 아이콘+레이블 전체를 클릭 영역으로 만들어 타깃을 키우고, 관련 컨트롤(예: 마지막 입력란 옆 제출 버튼)을 가까이 두라고 권한다.

특히 중요한 사용자: 모든 사용자, 운동 장애

출처:

- [Fitts, P. M. (1954) The information capacity of the human motor system in controlling the amplitude of movement. J. Experimental Psychology](https://doi.org/10.1037/h0055392)
- [NN/g — Fitts's Law and Its Applications in UX](https://www.nngroup.com/articles/fitts-law/)

### 드래그·멀티터치·경로 제스처에는 한 번의 탭·클릭으로 되는 대안을 함께 제공하라.

분류: 접근성 / 근거: 표준

SC 2.5.1(A)은 다중 포인트·경로 기반 제스처를 단일 포인터로 대체할 수 있게, SC 2.5.7(AA, 2.2 신설)은 드래그 동작을 드래그 없이 단일 포인터로 할 수 있게 요구한다. 정렬 목록에 위/아래 버튼, 슬라이더에 숫자 입력 등을 둔다. GOV.UK도 범위 슬라이더에는 드래그 아닌 대안이 필요하다고 한다.

특히 중요한 사용자: 운동 장애, 스위치·헤드포인터 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [GOV.UK Design System, Question pages](https://design-system.service.gov.uk/patterns/question-pages/)

### 기기를 흔들거나 기울이는 동작으로만 실행되는 기능을 만들지 말고 UI 컨트롤 대안과 끄기 옵션을 줘라.

분류: 접근성 / 근거: 표준

SC 2.5.4 Motion Actuation(A)은 기기·사용자 움직임으로 작동하는 기능을 UI 컴포넌트로도 조작할 수 있고 움직임 반응을 끌 수 있게 요구한다. 기기를 고정한 사용자나 떨림이 있는 사용자의 오작동을 막는다.

특히 중요한 사용자: 운동 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)


## 모바일 한 손·엄지 (3개)

### 한 손 엄지 사용을 기본으로 가정하되, 사용자가 수시로 쥐는 법을 바꾼다는 점을 함께 고려하라.

분류: 한 손 49%, cradled 36%, 두 손 15% (n=1,333 관찰) / 사용성 / 근거: 연구

Hoober(2013)의 1,333건 관찰(화면 터치 780명)에서 한 손 49%, 받쳐 들기(cradled) 36%, 두 손 15%였고 한 손 사용자의 67%가 오른손 엄지였다. 사용자는 '몇 초마다' 쥐는 법을 바꾸기도 한다. 왼손 사용(20~30%)도 무시하지 말라고 Hoober는 강조한다.

특히 중요한 사용자: 모든 모바일 사용자

출처:

- [Hoober, S. (2013) How Do Users Really Hold Mobile Devices? UXmatters](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)

### 삭제 같은 위험하거나 드문 기능은 손이 쉽게 닿지 않는 곳에 두고, 자주 쓰는 핵심 동작은 화면 중앙~하단 가까이 두어라.

분류: 사용성 / 근거: 논쟁 중

Hoober는 위험하거나 우선순위 낮은 기능을 닿기 어려운 영역에 두라고 권한다. 다만 그는 2017년, 널리 퍼진 '엄지 영역' 도식이 부정확하다며 무시하라고 했다 — 사람들은 손가락을 옮겨 대부분의 영역에 닿고, 콘텐츠를 스크롤해 화면 중앙으로 가져온다.

특히 중요한 사용자: 모든 모바일 사용자

출처:

- [Hoober, S. (2013) How Do Users Really Hold Mobile Devices? UXmatters](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)
- [Hoober, S. (2017) Design for Fingers, Touch, and People, Part 1. UXmatters](https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php)

### 엄지·손가락이 가리는 영역을 고려해 터치 피드백과 레이블을 손가락 밖에 보이게 하라.

분류: 사용성 / 근거: 연구

Hoober는 레이블이 보이는지뿐 아니라 손가락·엄지가 무엇을 가리는지 확인하고, 실제 기기 크기 목업을 예상되는 각 쥐는 법으로 들고 테스트하라고 권한다.

특히 중요한 사용자: 모든 모바일 사용자

출처:

- [Hoober, S. (2013) How Do Users Really Hold Mobile Devices? UXmatters](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)


## 포커스·키보드 (9개)

### 모든 기능을 키보드만으로 조작할 수 있게 하라.

분류: 운동 장애 응답자 33.3% 키보드 주사용 (n=46) / 접근성 / 근거: 표준

SC 2.1.1(A)은 모든 기능을 특정 타이밍 없이 키보드 인터페이스로 조작할 수 있게 요구한다. WebAIM 운동 장애 사용자 설문(2013, n=46 — 작은 표본)에서 33.3%가 키보드를 주 입력 수단으로 썼다. Tab/Shift+Tab 이동, Enter 실행, Space 토글, 화살표로 그룹 내 이동, Esc로 닫기를 관례대로 지원한다.

특히 중요한 사용자: 운동 장애, 스크린리더 사용자, 파워유저

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)
- [WebAIM, Survey of Users with Motor Disabilities (2013)](https://webaim.org/projects/motordisabilitysurvey/)

### 포커스 표시를 outline:none으로 지우지 말고, 지운다면 더 잘 보이는 표시로 대체하라.

분류: 접근성 / 근거: 표준

SC 2.4.7(AA)은 키보드 포커스 표시가 보이는 모드를 요구한다. WebAIM은 outline:0/none 사용을 피하고 다시 디자인할 때 충분한 대비로 쉽게 감지되게 하라고 권한다. :focus-visible을 쓰면 마우스로 클릭할 때는 링을 숨기고 키보드를 쓸 때만 보일 수 있다.

특히 중요한 사용자: 키보드 사용자, 저시력

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)

### 포커스 링은 최소 2 CSS px 두께 둘레 면적과, 포커스 전후 3:1 이상의 대비 변화를 갖게 하라.

분류: 두께 2 CSS px 둘레, 전후 대비 3:1 / 접근성 / 근거: 표준

SC 2.4.13 Focus Appearance(AAA)의 기준이다. AAA라 의무는 아니지만 '포커스가 보인다'(2.4.7)를 구체 수치로 만들 때 실무 기준으로 쓰기 좋다. 비포커스 컴포넌트 대비 3:1(1.4.11)과 함께 적용한다.

특히 중요한 사용자: 키보드 사용자, 저시력

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 고정 헤더·푸터·쿠키 배너가 포커스된 요소를 완전히 가리지 않게 scroll-padding 등으로 여유를 줘라.

분류: 접근성 / 근거: 표준

WCAG 2.2 신설 SC 2.4.11(AA)은 포커스 받은 컴포넌트가 작성자 콘텐츠에 완전히 가려지지 않을 것을, 2.4.12(AAA)는 전혀 가려지지 않을 것을 요구한다. 기법 C43은 CSS scroll-padding으로 고정 레이어를 피해 스크롤하게 한다.

특히 중요한 사용자: 키보드 사용자, 저시력(확대)

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)

### 포커스 순서를 시각적 순서와 일치시키고 tabindex에 1 이상의 양수를 쓰지 마라.

분류: tabindex: 0 또는 -1만 / 접근성 / 근거: 표준

SC 2.4.3(A)은 의미·조작성을 보존하는 포커스 순서를 요구한다. WebAIM은 소스 순서를 먼저 올바르게 짜고 CSS로 배치하며, tabindex는 0과 -1만 쓰고 비인터랙티브 요소를 포커스 가능하게 만들지 말라고 권한다. 스크린리더 읽기 순서도 소스 순서를 따른다.

특히 중요한 사용자: 키보드·스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)

### 키보드 함정을 만들지 마라 — 어떤 컴포넌트든 표준 키로 빠져나올 수 있어야 한다.

분류: 접근성 / 근거: 표준

SC 2.1.2(A)는 포커스가 들어간 컴포넌트에서 키보드로 빠져나올 수 있어야 한다고 요구한다. 모달·메뉴처럼 포커스를 안에 가두는 영역도 Esc 등 표준 방식으로 나갈 수 있어야 하고, 비표준 키가 필요하면 안내해야 한다.

특히 중요한 사용자: 키보드 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)

### 포커스를 받거나 값이 바뀌는 것만으로 페이지 이동·새 창·제출 같은 맥락 변화를 일으키지 마라.

분류: 둘 다 / 근거: 표준

SC 3.2.1(A)은 포커스만으로, 3.2.2(A)는 사전 안내 없는 입력 변경만으로 맥락이 바뀌지 않게 요구한다. 셀렉트 박스 선택 즉시 페이지가 이동하는 패턴이 대표적 위반이다. 스크린리더 설문에서도 '예기치 않게 바뀌는 화면'이 주요 문제로 꼽혔다.

특히 중요한 사용자: 스크린리더·키보드 사용자, 인지 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)

### 한 글자 단축키를 만든다면 끄거나 재지정할 수 있게 하거나, 해당 컴포넌트에 포커스가 있을 때만 동작하게 하라.

분류: 접근성 / 근거: 표준

SC 2.1.4(A)는 문자·숫자·기호 한 개만으로 된 단축키에 끄기·재지정·포커스가 있을 때만 동작 중 하나를 요구한다. 음성 인식 사용자가 말한 단어가 단축키를 연쇄 실행하는 사고를 막는다.

특히 중요한 사용자: 음성 인식 사용자, 운동 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 반복되는 내비게이션을 건너뛸 '본문 바로가기' 링크를 제공하고 실제로 작동하는지 확인하라.

분류: 스킵 링크 보유 17.1%, 그중 약 10% 고장 (2026) / 접근성 / 근거: 표준

SC 2.4.1(A)은 반복 블록 우회 수단을 요구한다. WebAIM Million 2026에서 스킵 링크가 있는 홈페이지는 17.1%뿐이었고 그중 약 10%는 깨져 있었다. 키보드 사용자는 다른 집단보다 스킵 링크를 훨씬 유용하게 여긴다(운동 장애 설문). 반면 스크린리더 사용자 설문에서는 스킵 링크 부재가 문제 목록 최하위(12위)였다 — 이들은 헤딩으로 탐색하기 때문이다.

특히 중요한 사용자: 키보드 사용자, 운동 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [WebAIM, Survey of Users with Motor Disabilities (2013)](https://webaim.org/projects/motordisabilitysurvey/)
- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)


## 폼 (17개)

### 모든 입력란에 보이는 레이블을 입력란 밖(위)에 두고, placeholder를 레이블 대신 쓰지 마라.

분류: 레이블 누락 홈페이지 51% (2026) / 둘 다 / 근거: 표준

NN/g는 placeholder가 입력을 시작하면 사라져 기억 부담을 주고, 입력 확인·오류 수정을 어렵게 하며, 미리 채워진 값으로 오인되고, 연회색 저대비라 접근성 장벽이 된다고 지적한다. GOV.UK도 레이블을 위에 짧게 두고 placeholder를 힌트·예시로도 쓰지 말라고 한다. WebAIM Million 2026에서 51%의 홈페이지에 레이블 없는 입력란이 있었다.

특히 중요한 사용자: 인지 장애, 저시력, 스크린리더 사용자, 모든 사용자

출처:

- [NN/g — Placeholders in Form Fields Are Harmful](https://www.nngroup.com/articles/form-design-placeholders/)
- [GOV.UK Design System, Text input](https://design-system.service.gov.uk/components/text-input/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 오류는 해당 입력란 바로 옆에 텍스트로 무엇이 틀렸고 어떻게 고칠지 구체적으로 알려라.

분류: 둘 다 / 근거: 표준

SC 3.3.1(A)은 오류 항목을 식별하고 텍스트로 설명하라고, 3.3.3(AA)은 수정 제안을 알 수 있으면 제공하라고 요구한다. GOV.UK는 '오류가 발생했습니다' 같은 일반 문구를 피하고 빈 칸엔 지시('이름을 입력하세요'), 잘못된 값엔 설명('35자 이하')을 쓰라고 한다. 'invalid', 'oops', 'sorry' 같은 단어도 피한다.

특히 중요한 사용자: 모든 사용자, 인지 장애, 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [GOV.UK Design System, Error message](https://design-system.service.gov.uk/components/error-message/)
- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)

### 오류가 있으면 페이지 상단에 오류 요약을 두고 각 항목을 해당 입력란으로 연결하라.

분류: 둘 다 / 근거: 플랫폼 가이드

GOV.UK Design System은 모든 오류를 페이지 상단 Error summary에 모으고, 입력란 옆 메시지와 같은 문구를 쓰라고 한다. 스크린리더용으로 '오류:' 접두어를 시각적으로 숨겨 추가한다.

특히 중요한 사용자: 스크린리더 사용자, 모든 사용자

출처:

- [GOV.UK Design System, Error message](https://design-system.service.gov.uk/components/error-message/)

### 오류를 보여줄 때 사용자가 입력한 값을 지우지 마라.

분류: 둘 다 / 근거: 업계 관행

GOV.UK와 NN/g 모두 오류를 표시할 때 입력값을 보존해 사용자가 보고 고칠 수 있게 하라고 한다. 다시 처음부터 입력하게 만드는 것은 고령·인지 장애 사용자에게 특히 큰 비용이다.

특히 중요한 사용자: 고령, 인지 장애, 모든 사용자

출처:

- [GOV.UK Design System, Error message](https://design-system.service.gov.uk/components/error-message/)
- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)

### 인라인 검증은 입력 중이 아니라 입력란을 벗어날 때(blur) 하고, 오류가 고쳐지면 즉시 메시지를 없애라.

분류: 인라인 검증 없는 사이트 31% / 사용성 / 근거: 연구

Baymard 테스트에서 입력을 마치기 전에 오류를 띄우는 '조기 검증'이 경험을 해쳤다('아직 다 쓰지도 않았는데 왜 틀렸다고 하나'). 검증은 입력란을 떠날 때 하되 우편번호·카드번호처럼 길이가 정해진 값은 길이가 찼을 때 하고, 오류는 키 입력 단위로 갱신해 바로 사라지게 한다. 조사 대상 사이트의 31%는 인라인 검증이 아예 없었다.

특히 중요한 사용자: 모든 사용자

출처:

- [Baymard Institute — Usability Testing of Inline Form Validation](https://baymard.com/blog/inline-form-validation)

### 사용자 정보 입력란에는 autocomplete 속성(name, email, tel, postal-code 등)을 지정하라.

분류: 둘 다 / 근거: 표준

SC 1.3.5(AA)는 사용자 정보 입력란의 목적을 프로그램으로 판별 가능하게 요구한다. 브라우저 자동완성으로 기억·타이핑 부담을 줄여 인지·운동 장애 사용자에게 특히 도움이 되며, 보조기술이 목적별 아이콘을 표시할 수도 있다. GOV.UK는 실서비스에서 이를 필수로 둔다.

특히 중요한 사용자: 인지·기억 장애, 운동 장애, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.3.5 Identify Input Purpose](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html)
- [GOV.UK Design System, Text input](https://design-system.service.gov.uk/components/text-input/)

### 숫자 입력에는 type="number" 대신 inputmode="numeric"을 쓰고, 예상 길이에 맞춘 입력란 폭을 줘라.

분류: 사용성 / 근거: 플랫폼 가이드

GOV.UK는 정수에 inputmode="numeric", 소수에 inputmode="decimal"을 쓰고 type="number"는 연구로 필요가 입증될 때만 쓰라고 한다. 우편번호·전화번호처럼 길이가 알려진 입력은 고정 폭으로 길이를 암시한다. 이름·이메일·참조번호에는 맞춤법 검사를 끈다.

특히 중요한 사용자: 모든 사용자

출처:

- [GOV.UK Design System, Text input](https://design-system.service.gov.uk/components/text-input/)

### 전화번호·카드번호 등은 하이픈·공백·괄호를 섞어 입력해도 받아들여라.

분류: 사용성 / 근거: 연구

NN/g 고령 사용자 연구는 한 가지 형식만 받는 경직된 입력이 사용자에게 불이익을 준다고 지적했다(전화·카드번호에 하이픈·괄호를 넣으면 오류). 서버에서 정규화하면 된다.

특히 중요한 사용자: 고령, 모든 사용자

출처:

- [NN/g — Usability for Seniors](https://www.nngroup.com/articles/usability-for-senior-citizens/)

### 입력란에 붙여넣기를 막지 마라 — 특히 비밀번호·인증코드에서.

분류: 둘 다 / 근거: 표준

GOV.UK는 텍스트 입력에 붙여넣기를 절대 막지 말라고 한다. WCAG 2.2 SC 3.3.8(AA) 해설은 비밀번호 관리자 차단·붙여넣기 금지·'1, 3, 5번째 글자 입력' 요구를 실패로 본다. 인증코드도 붙여넣을 수 있어야 한다.

특히 중요한 사용자: 인지 장애, 운동 장애, 모든 사용자

출처:

- [GOV.UK Design System, Text input](https://design-system.service.gov.uk/components/text-input/)
- [W3C, Understanding SC 3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)

### 로그인에 기억·전사·계산·퍼즐 같은 인지 기능 테스트를 요구하지 말고 패스키·이메일 링크·OAuth 같은 대안을 줘라.

분류: 접근성 / 근거: 표준

SC 3.3.8(AA, 2.2 신설)은 인증 단계에서 인지 기능 테스트를 요구하지 않거나 대안·보조 수단을 주라고 한다. 이미지 속 사물 고르기 CAPTCHA는 AA에선 예외지만 AAA(3.3.9)에선 아니다. WebAIM 스크린리더 설문에서 CAPTCHA는 '큰 차이로' 가장 문제 되는 항목이었다.

특히 중요한 사용자: 인지·기억 장애, 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)
- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)

### 같은 과정에서 이미 입력한 정보를 다시 입력하게 하지 말고 자동으로 채우거나 선택하게 하라.

분류: 둘 다 / 근거: 표준

WCAG 2.2 신설 SC 3.3.7 Redundant Entry(A)의 요구다. 배송지=청구지 체크박스처럼 이전 값을 재사용하게 한다. 보안상 재입력이 필수이거나 이전 값이 더 이상 유효하지 않은 경우는 예외다.

특히 중요한 사용자: 인지 장애, 운동 장애, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 입력란 수를 최소화하라 — 결제 폼은 대개 8개 안팎이면 충분하다.

분류: 평균 11.3개 → 8개 권장, 복잡성 이탈 17% / 사용성 / 근거: 연구

Baymard(2024)는 평균 결제 흐름이 입력란 11.3개를 갖지만 대부분 8개면 충분하다고 본다. Baymard 조사에서 사용자의 17%가 결제 과정의 복잡함 때문에 이탈한 경험이 있었다.

특히 중요한 사용자: 모든 사용자

출처:

- [Baymard Institute — Checkout Optimization: Minimize Form Fields (2024)](https://baymard.com/blog/checkout-flow-average-form-fields)

### 폼은 한 열(single column)로 배치하라 — 시·도·우편번호처럼 한 덩어리인 2~3개 입력만 한 줄에 둬라.

분류: 다열 폼 사용 사이트 16% / 사용성 / 근거: 연구

Baymard 테스트에서 다열 폼은 필수 항목 누락·불필요 항목 입력·오독을 더 많이 일으켰고, 한 열 레이아웃이 입력과 검토 모두 쉬웠다. 2열 폼 레이아웃은 '절대 권장하지 않는다'고 하며, 벤치마크 대상의 16%가 결제에 다열 폼을 썼다.

특히 중요한 사용자: 모든 사용자, 저시력(확대)

출처:

- [Baymard Institute — Avoid Multi-Column Forms](https://baymard.com/blog/avoid-multi-column-forms)

### 복잡한 정부·신청형 폼은 '한 페이지에 질문 하나'로 시작하고, 질문을 페이지 제목(legend/label)으로 써라.

분류: 둘 다 / 근거: 플랫폼 가이드

GOV.UK는 한 페이지 한 질문으로 사용자가 질문에 집중하게 하고, 질문을 legend/label 겸 제목으로 써서 스크린리더가 한 번만 읽게 하라고 한다. 버튼은 'Next'가 아닌 'Continue', 왼쪽 정렬, 상단 Back 링크를 두되 브라우저 뒤로 가기를 깨지 마라. 내부 업무 시스템 등 연구로 근거가 있으면 묶어도 된다.

특히 중요한 사용자: 인지 장애, 모바일 사용자, 모든 사용자

출처:

- [GOV.UK Design System, Question pages](https://design-system.service.gov.uk/patterns/question-pages/)

### 제출 버튼을 비활성화해 두는 패턴을 피하고, 누르면 무엇이 빠졌는지 오류로 알려라.

분류: 둘 다 / 근거: 플랫폼 가이드

GOV.UK는 비활성 버튼이 대비가 낮고 일부 사용자를 혼란스럽게 하므로 연구로 이해를 돕는다는 근거가 있을 때만 쓰라고 한다. 버튼 문구는 수행 동작을 동사로('결제하기', '저장 후 계속') 쓰고 한 페이지에 기본 버튼은 하나만 둔다.

특히 중요한 사용자: 저시력, 인지 장애, 모든 사용자

출처:

- [GOV.UK Design System, Button](https://design-system.service.gov.uk/components/button/)

### 느린 응답에서 중복 제출이 일어나지 않게 진행 상태를 보여주고 서버에서도 중복을 막아라.

분류: 사용성 / 근거: 플랫폼 가이드

GOV.UK는 느린 피드백·옛 더블클릭 습관·운동 장애로 정보가 두 번 전송될 수 있다고 보고, 연구로 자주 일어난다는 것이 확인되면 두 번째 클릭을 무시하게 하되 JS가 꺼질 수 있으니 서버 측에서도 대비하라고 한다.

특히 중요한 사용자: 운동 장애, 고령, 저속 회선 사용자

출처:

- [GOV.UK Design System, Button](https://design-system.service.gov.uk/components/button/)

### 시간 제한을 두면 끄기·조정·연장(만료 20초 전 경고) 중 하나를 제공하라.

분류: 만료 전 ≥20초 경고, 20시간 초과는 예외 / 접근성 / 근거: 표준

SC 2.2.1(A)은 시간 제한을 끄거나, 기본값의 10배 이상 범위로 조정하거나, 만료 전 최소 20초 경고와 간단한 연장 동작을 제공하라고 요구한다. 실시간 경매 같은 필수 제한과 20시간 초과 제한은 예외다. COGA도 처음부터 다시 하게 만드는 타임아웃을 피하라고 한다.

특히 중요한 사용자: 인지 장애, 운동 장애, 스크린리더 사용자, 고령

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)


## 오류 예방·되돌리기 (4개)

### 법적·금전·데이터 제출은 되돌릴 수 있게 하거나, 입력 검사 또는 제출 전 확인·수정 단계를 둬라.

분류: 둘 다 / 근거: 표준

SC 3.3.4(AA)는 법적 약정·금융 거래·사용자 데이터 변경·시험 응답 제출에 대해 되돌리기, 입력 오류 검사 후 수정 기회, 최종 제출 전 검토·확인·수정 수단 중 하나 이상을 요구한다.

특히 중요한 사용자: 인지 장애, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 가능하면 확인 대화상자보다 실행 취소(Undo)를 제공하라.

분류: 사용성 / 근거: 연구

NN/g는 확인 대화상자가 오류를 줄일 수는 있어도 없애지 못하므로 대화상자가 있더라도 Undo를 제공하라고 한다. Nielsen 휴리스틱 3번 '사용자 통제와 자유'도 원치 않은 동작에서 벗어날 명확한 출구(undo/redo/cancel)를 요구한다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Confirmation Dialogs Can Prevent User Errors (If Not Overused)](https://www.nngroup.com/articles/confirmation-dialog/)
- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)

### 확인 대화상자는 되돌리기 어려운 중대한 동작에만 쓰고, 버튼에 결과를 적어라('예/아니오' 대신 '파일 삭제/유지').

분류: 사용성 / 근거: 연구

NN/g는 확인 대화상자가 잦으면 사용자가 습관적으로 승인해 가치를 잃는다고 경고한다. 대상과 결과를 명시하고, '예'를 기본 선택으로 두지 말며, 단어 입력 같은 강한 확인은 드물고 위험한 동작에만 쓴다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Confirmation Dialogs Can Prevent User Errors (If Not Overused)](https://www.nngroup.com/articles/confirmation-dialog/)

### 오류 발생 조건 자체를 없애는 설계를 먼저 하라 — 가능한 값만 고르게 하고, 위험한 동작 전엔 확인하라.

분류: 둘 다 / 근거: 업계 관행

Nielsen 휴리스틱 5번 '오류 예방'은 오류가 일어나기 쉬운 조건을 없애거나 위험 동작 전에 확인을 받으라고 한다. 9번은 오류가 나면 쉬운 말로 문제를 정확히 짚고 해결책을 제시하라고 한다. COGA도 설계로 폼 오류를 예방하고 되돌리기 쉽게 하라고 권한다.

특히 중요한 사용자: 모든 사용자, 인지 장애

출처:

- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)


## 내비게이션·찾기 쉬움 (6개)

### 데스크톱에서는 주요 내비게이션을 햄버거 메뉴에 숨기지 말고 보이게 두어라. 모바일에서도 가능한 일부를 노출하라.

분류: 노출형 89% vs 숨김형 44% 사용률 (모바일) / 사용성 / 근거: 연구

NN/g 연구는 전역 내비게이션을 숨기면 데스크톱·모바일 모두 경험이 나빠지며 모바일은 영향이 작다고 보고했다. 모바일에서 눈에 띄는 버튼과 하단 아이콘을 함께 쓴 사이트는 내비게이션 사용률 89%, 작은 메뉴 아이콘에 숨긴 사이트는 44%였다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Hamburger Menus and Hidden Navigation Hurt UX Metrics (mobile)](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/)

### 사이트 안 페이지를 찾는 방법을 두 가지 이상(메뉴·검색·사이트맵 등) 제공하라.

분류: 둘 다 / 근거: 표준

SC 2.4.5 Multiple Ways(AA)는 과정의 한 단계가 아닌 페이지를 찾는 방법을 하나 이상 더 요구한다. 검색과 탐색 선호는 사람마다 다르며, WebAIM Million 2026에서 search 랜드마크가 있는 홈페이지는 18.8%였다.

특히 중요한 사용자: 인지 장애, 스크린리더 사용자, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### '3클릭 규칙'에 맞추려고 구조를 억지로 얕게 만들지 마라 — 클릭 수보다 각 단계의 정보 향기(scent)가 중요하다.

분류: 44명, 620과제: 클릭 수↔성공·만족 무관 / 사용성 / 근거: 논쟁 중

Porter(2003)의 44명·620과제·8,000여 클릭 분석에서 클릭 수와 과제 성공·만족 사이 관계가 없었고, 3클릭 후 포기 확률이 12클릭 후보다 높지도 않았다. 불만의 원인은 클릭 수가 아니라 원하는 것을 못 찾는 데 있었다. 3클릭 규칙은 근거 없는 통념이다.

특히 중요한 사용자: 모든 사용자

출처:

- [Porter, J. (2003) Testing the Three-Click Rule. Center Centre/UIE](https://articles.centercentre.com/three_click_rule/)

### 링크 텍스트는 목적지를 설명하고 핵심어를 앞에 두어라 — '여기를 클릭', '더 보기'를 피하라.

분류: 둘 다 / 근거: 표준

SC 2.4.4(A)는 링크 목적을 텍스트나 맥락으로 알 수 있게 요구한다. NN/g는 사용자가 링크의 첫 두 단어를 주로 본다며 핵심어를 앞에 두고, 서로 다른 목적지에는 다른 텍스트를, 파일이면 형식(PDF)을 명시하라고 한다. 스크린리더 사용자는 링크 목록만 보고 탐색하기도 한다.

특히 중요한 사용자: 스크린리더 사용자, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [NN/g — Writing Hyperlinks](https://www.nngroup.com/articles/writing-links/)

### 고급·드문 기능은 점진적 공개로 2단계까지만 숨기고, 펼치는 컨트롤에는 분명한 레이블을 붙여라.

분류: 공개 단계 ≤ 2 / 사용성 / 근거: 업계 관행

NN/g는 점진적 공개가 학습성·효율·오류율을 개선한다고 본다. 자주 쓰는 것은 모두 첫 화면에, 숨기는 경로는 눈에 띄게, 분할은 사용 빈도 데이터로 정하고, 3단계 이상은 사용자를 길 잃게 하므로 피하라고 한다.

특히 중요한 사용자: 초보자, 인지 장애, 모든 사용자

출처:

- [NN/g — Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)

### 다단계 과정에서는 현재 위치와 진행 단계를 보여주되, 진행 표시가 실제로 도움이 되는지 테스트하라.

분류: 사용성 / 근거: 논쟁 중

COGA는 다단계 과정에서 진행과 단계를 보여주라고 권한다. 반면 GOV.UK는 진행 표시 없이 먼저 테스트하라며, Carer's Allowance 팀이 12단계 표시를 없앴을 때 완료율·완료 시간에 부정적 영향이 없었던 사례를 든다. 맥락에 따라 효과가 다르다.

특히 중요한 사용자: 인지 장애, 모든 사용자

출처:

- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)
- [GOV.UK Design System, Question pages](https://design-system.service.gov.uk/patterns/question-pages/)


## 헤딩·랜드마크·시맨틱 (4개)

### 의미 있는 헤딩 계층(h1~h6)을 순서대로 쓰고 단계를 건너뛰지 마라 — 스크린리더 사용자의 1차 탐색 수단이다.

분류: 헤딩 우선 탐색 71.6%, 단계 건너뜀 41.8% / 접근성 / 근거: 연구

WebAIM 스크린리더 설문(2024, n=1,539)에서 긴 페이지의 정보를 찾을 때 71.6%가 먼저 헤딩으로 이동했다(찾기 기능 13.6%, 랜드마크 3.7%). W3C는 헤딩 단계 건너뛰기를 피하라고 하지만 WebAIM Million 2026에서 41.8%의 홈페이지가 단계를 건너뛰었고 18.1%는 h1이 여러 개였다.

특히 중요한 사용자: 스크린리더 사용자, 훑어읽는 모든 사용자

출처:

- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)
- [W3C WAI Tutorials, Headings](https://www.w3.org/WAI/tutorials/page-structure/headings/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### 시각적으로 표현한 구조(목록·표·제목·그룹)를 마크업으로도 표현하라.

분류: 접근성 / 근거: 표준

SC 1.3.1(A)은 표현으로 전달하는 정보·구조·관계를 프로그램으로 판별 가능하게 요구한다. 굵은 글씨로 만든 가짜 제목, div로 만든 표는 보조기술에 구조가 전달되지 않는다. SC 2.4.6(AA)은 헤딩·레이블이 주제나 목적을 설명하게 요구한다.

특히 중요한 사용자: 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### header·nav·main·footer 같은 랜드마크를 쓰되, 랜드마크만으로 탐색 구조를 대신하지 마라.

분류: 랜드마크 자주 사용 31.8%, 1차 수단 3.7%; main 보유 46.1% / 접근성 / 근거: 연구

WebAIM 설문에서 31.8%가 랜드마크를 '가능할 때마다/자주' 쓰지만 1차 탐색 수단은 3.7%뿐이었다. WebAIM Million 2026에서 main 랜드마크가 있는 홈페이지는 46.1%였다. 랜드마크는 헤딩과 함께 쓰는 보조 구조다.

특히 중요한 사용자: 스크린리더·키보드 사용자

출처:

- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)

### 페이지마다 주제와 목적을 설명하는 고유한 제목(title)을 붙여라.

분류: 둘 다 / 근거: 표준

SC 2.4.2(A)는 페이지 제목이 주제나 목적을 설명하게 요구한다. 브라우저 탭이 여러 개일 때 페이지를 구분하는 정보이고, 스크린리더가 페이지에 들어가면 가장 먼저 읽는 정보다. COGA도 각 페이지 목적을 설명적 제목으로 분명히 하라고 한다.

특히 중요한 사용자: 스크린리더 사용자, 인지 장애, 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)


## 이미지 대체 텍스트·아이콘 레이블 (5개)

### 의미 있는 이미지에는 맥락상 의미를 전하는 alt를, 장식 이미지에는 alt=""를 줘라.

분류: 접근성 / 근거: 표준

SC 1.1.1(A)은 비텍스트 콘텐츠에 같은 목적의 대체 텍스트를 요구한다. W3C alt 결정 트리는 장식·주변 텍스트 중복은 alt="", 기능 이미지(링크·버튼)는 동작·목적지, 정보 이미지는 간단한 의미, 텍스트 이미지는 그 텍스트, 복잡한 도표는 페이지 내 별도 설명을 권한다.

특히 중요한 사용자: 스크린리더 사용자, 이미지 로딩 실패 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C WAI, An alt Decision Tree](https://www.w3.org/WAI/tutorials/images/decision-tree/)

### alt에 'image', 파일명, 주변 문장 복붙을 넣지 마라 — 누락만큼 흔한 실패다.

분류: alt 누락 이미지 16.2%, 부적절 10.8%, 누락 페이지 53.1% / 접근성 / 근거: 연구

WebAIM Million 2026에서 이미지의 16.2%가 alt가 없었고, alt가 있는 이미지의 10.8%는 'image'·파일명·주변 텍스트와 동일한 문구였다. 전체적으로 4개 중 1개 이상의 이미지가 누락·부적절·중복 alt를 가졌다. 홈페이지의 53.1%에 alt 누락이 있었다.

특히 중요한 사용자: 스크린리더 사용자

출처:

- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### 아이콘 버튼·아이콘 링크에는 반드시 접근 가능한 이름(aria-label·숨김 텍스트·contentDescription)을 줘라.

분류: 빈 링크 46.3%, 빈 버튼 30.6% (2026) / 접근성 / 근거: 연구

WebAIM Million 2026에서 빈 링크가 홈페이지의 46.3%, 빈 버튼이 30.6%에 있었다 — 대부분 텍스트 없는 아이콘이다. Android 문서는 설명에 '버튼' 같은 역할 이름을 덧붙이지 말고('제출 버튼'이 아니라 '제출'), 목록 항목마다 고유한 설명을 주라고 한다.

특히 중요한 사용자: 스크린리더 사용자

출처:

- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [Android Developers, Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps)

### 아이콘에는 항상 보이는 텍스트 레이블을 함께 붙여라 — 호버 툴팁으로 대신하지 마라.

분류: 5초 규칙 / 사용성 / 근거: 연구

NN/g는 보편적으로 인식되는 아이콘이 극소수(하트·별조차 사이트마다 의미가 다름)라며 맥락상 의미를 분명히 할 텍스트 레이블이 있어야 하고, 터치 기기에는 호버가 없으니 레이블이 항상 보여야 한다고 한다. 아이콘을 떠올리는 데 5초 넘게 걸리면 그 아이콘은 의미를 잘 전하지 못할 가능성이 크다.

특히 중요한 사용자: 모든 사용자, 인지 장애, 고령

출처:

- [NN/g — Icon Usability](https://www.nngroup.com/articles/icon-usability/)

### 보이는 레이블 텍스트를 접근 가능한 이름 안에 그대로(가능하면 맨 앞에) 포함시켜라.

분류: 접근성 / 근거: 표준

SC 2.5.3 Label in Name(A)은 텍스트가 있는 컴포넌트의 접근 가능한 이름이 보이는 텍스트를 포함하게 요구한다. 음성 인식 사용자가 화면에 보이는 '검색'을 말했는데 aria-label이 '찾기'면 작동하지 않는다.

특히 중요한 사용자: 음성 인식 사용자, 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)


## 스크린리더·ARIA (6개)

### ARIA보다 네이티브 HTML 요소(button, a, input, select, dialog 등)를 먼저 써라.

분류: ARIA 사용 페이지 평균 오류 59.1 vs 미사용 42 / 접근성 / 근거: 표준

ARIA 사용 제1규칙은 필요한 의미·동작을 가진 네이티브 요소가 있으면 그것을 쓰라는 것이다. APG는 'No ARIA is better than Bad ARIA'라며 role을 붙이면 그 역할이 기대하는 동작을 모두 제공해야 하므로 키보드 동작까지 직접 구현해야 한다고 경고한다. WebAIM Million 2026에서 ARIA를 쓴 페이지는 평균 59.1개, 안 쓴 페이지는 42개 오류였다(복잡도 영향 가능).

특히 중요한 사용자: 스크린리더 사용자

출처:

- [W3C, Using ARIA (Rules of ARIA use)](https://www.w3.org/TR/using-aria/)
- [W3C WAI-ARIA APG, Read Me First (No ARIA is better than Bad ARIA)](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)

### ARIA로 위젯 역할을 붙였다면 APG 패턴대로 키보드 조작을 모두 구현하라.

분류: role=menu의 22% 불완전 (2026) / 접근성 / 근거: 표준

ARIA 제3규칙은 모든 인터랙티브 ARIA 컨트롤이 키보드로 사용 가능해야 한다는 것이다. WebAIM Million 2026에서 role="menu"의 22%가 필요한 마크업·상호작용을 갖추지 못했다. 스크린리더 설문에서도 기대대로 동작하지 않는 메뉴·탭·대화상자가 주요 문제로 꼽혔다.

특히 중요한 사용자: 스크린리더·키보드 사용자

출처:

- [W3C, Using ARIA (Rules of ARIA use)](https://www.w3.org/TR/using-aria/)
- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)

### 포커스 가능한 요소에 aria-hidden="true"나 role="presentation"을 붙이지 마라.

분류: 접근성 / 근거: 표준

ARIA 제4규칙이다. 포커스는 가는데 의미가 없는 요소에 사용자가 도달하게 된다. 네이티브 의미를 바꾸는 것도 꼭 필요할 때만 한다(제2규칙 — 제목을 탭으로 바꾸려면 role=tab을 붙이지 말고 감싸라).

특히 중요한 사용자: 스크린리더 사용자

출처:

- [W3C, Using ARIA (Rules of ARIA use)](https://www.w3.org/TR/using-aria/)

### 커스텀 컴포넌트의 이름·역할·상태·값을 프로그램으로 노출하고 변경을 알려라.

분류: 접근성 / 근거: 표준

SC 4.1.2(A)는 모든 UI 컴포넌트의 이름과 역할을 판별 가능하게, 상태·속성·값을 설정 가능하게, 변경 알림을 보조기술이 받을 수 있게 요구한다. 토글에는 aria-pressed/aria-checked, 펼침에는 aria-expanded 같은 상태를 맞춘다.

특히 중요한 사용자: 스크린리더·음성 인식 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### '저장됨', '검색 결과 5건' 같은 상태 메시지는 포커스를 옮기지 않고 라이브 영역(role=status 등)으로 알려라.

분류: 접근성 / 근거: 표준

SC 4.1.3 Status Messages(AA)는 상태 메시지를 포커스 없이 보조기술이 전달할 수 있게 요구한다. 토스트·장바구니 수량 변경·비동기 검색 결과 수가 대표 사례다.

특히 중요한 사용자: 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 모바일 스크린리더(VoiceOver·TalkBack)로도 반드시 테스트하라.

분류: 모바일 스크린리더 사용 91.3%; JAWS 40.5%, NVDA 37.7% / 접근성 / 근거: 연구

WebAIM 스크린리더 설문(2024)에서 응답자의 91.3%가 모바일 기기에서 스크린리더를 썼다. 데스크톱 주 사용 스크린리더는 JAWS 40.5%, NVDA 37.7%, VoiceOver 9.7%였다. 표본이 통제되지 않았다는 한계가 있다.

특히 중요한 사용자: 스크린리더 사용자

출처:

- [WebAIM, Screen Reader User Survey #10 (2024)](https://webaim.org/projects/screenreadersurvey10/)


## 모션·깜빡임·자동 재생 (6개)

### 어떤 1초 구간에서도 3회 넘게 깜빡이는 콘텐츠를 만들지 마라.

분류: ≤3회/초, 섬광 면적 ≤ 341×256px(1024×768 기준) / 접근성 / 근거: 표준

SC 2.3.1(A)은 1초에 3회를 넘는 섬광을 금지한다(또는 일반·적색 섬광 임계값 이하). 임계값은 10도 시야의 25%(1024×768 화면 기준 341×256px 영역) 이하 면적이다. 뇌전증 환자의 약 3%가 광과민성이며 초당 3~30회(특히 16~25회) 깜빡임이 흔한 유발 요인이다.

특히 중요한 사용자: 광과민성 뇌전증

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [Epilepsy Society (UK) — Photosensitive epilepsy](https://epilepsysociety.org.uk/about-epilepsy/epileptic-seizures/seizure-triggers/photosensitive-epilepsy)

### 자동으로 시작해 5초 넘게 움직이거나 깜빡이거나 자동 갱신되는 콘텐츠에는 일시정지·정지·숨기기를 제공하라.

분류: 자동 시작 + 5초 초과 → 정지 수단 / 접근성 / 근거: 표준

SC 2.2.2(A)의 기준이다. 5초는 주의를 끌기엔 충분하고, 사용자가 방해를 참고 기다릴 수 있을 만큼 짧은 시간으로 정해졌다. 주의력 결핍, 읽기·인지 장애 사용자, 스크린리더에게 움직이는 콘텐츠는 방해가 된다.

특히 중요한 사용자: ADHD, 인지·학습 장애, 스크린리더 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

### 자동 회전 캐러셀을 피하고, 패널은 사용자가 요청할 때만 넘겨라.

분류: 한 패널 노출 비율 약 20% / 둘 다 / 근거: 연구

NN/g 연구에서 자동 회전 캐러셀은 광고처럼 보여 무시되고, 5초 간격 회전은 읽기에 너무 빨랐으며, 운동 장애 사용자는 클릭 전에 내용이 사라졌다. 한 항목이 노출되는 시간은 약 20%에 불과했다. 비원어민·저문해 사용자도 다 읽지 못한다.

특히 중요한 사용자: 운동 장애, 비원어민, 인지 장애, 모든 사용자

출처:

- [NN/g — Auto-Forwarding Carousels and Accordions Annoy Users](https://www.nngroup.com/articles/auto-forwarding/)
- [W3C, Understanding SC 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

### 3초 넘게 자동 재생되는 소리는 만들지 말거나, 정지·볼륨 조절 수단을 페이지 앞부분에 둬라.

분류: 자동 재생 오디오 > 3초 → 제어 수단 / 접근성 / 근거: 표준

SC 1.4.2 Audio Control(A)은 3초 넘게 자동 재생되는 오디오에 일시정지·정지 또는 시스템과 독립된 볼륨 조절을 요구한다. 스크린리더 음성이 배경 소리에 묻히는 것을 막는다.

특히 중요한 사용자: 스크린리더 사용자, 난청

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 1.4.2 Audio Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html)

### prefers-reduced-motion을 존중해 패럴랙스·확대·스크롤 연동 모션을 줄이거나 페이드로 바꿔라.

분류: 접근성 / 근거: 표준

SC 2.3.3(AAA)은 상호작용으로 촉발된 모션 애니메이션을 끌 수 있게 요구한다. 전정 장애 사용자는 패럴랙스·스크롤 연동 이동으로 어지럼·메스꺼움·두통, 심하면 편두통을 겪는다. Apple HIG는 Reduce Motion이 켜져 있으면 확대·회전·주변부 모션을 줄이고 x/y/z축 전환을 페이드로 바꾸며 흐림 전환을 피하라고 한다. 'reduce'는 모션 제거가 아니라 덜 자극적인 모션으로의 대체를 뜻한다.

특히 중요한 사용자: 전정 장애, 편두통, 주의력 장애

출처:

- [W3C, Understanding SC 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- [Apple Human Interface Guidelines, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

### 호버·포커스로 나타나는 툴팁·팝오버는 Esc로 닫을 수 있고, 포인터를 옮겨도 유지되며, 사용자가 닫기 전까지 사라지지 않게 하라.

분류: 접근성 / 근거: 표준

SC 1.4.13(AA)은 호버·포커스 콘텐츠가 dismissible(포인터 이동 없이 닫기), hoverable(그 위로 포인터 이동 가능), persistent(사용자가 닫거나 무효해질 때까지 유지)일 것을 요구한다. 확대 사용자는 툴팁을 읽으려 포인터를 옮겨야 한다.

특히 중요한 사용자: 저시력(확대), 운동 장애

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)


## 다크 모드 (5개)

### 일반 사용자 대상 서비스는 라이트 모드를 기본으로 하고, 다크 모드는 선택지로 제공하라.

분류: 사용성 / 근거: 연구

NN/g가 정리한 연구(Piepenbrock 외 2013)에서 정상 시력의 젊은층·고령층 모두 밝은 배경의 어두운 글자(positive polarity)에서 시력 과제와 교정 과제 성적이 더 좋았고, 글자가 작을수록 차이가 커졌다. 피로 점수 차이는 없었다. NN/g는 일반 대중 대상이면 다크 모드를 기본으로 하지 말라고 권한다.

특히 중요한 사용자: 정상 시력 사용자

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)

### 다크 모드는 반드시 제공하라 — 일부 저시력 사용자에게는 오히려 필요하다.

분류: 고대비 사용자 중 어두운 배경 선호 71.2% / 접근성 / 근거: 연구

NN/g가 인용한 Legge 외(1985)에서 백내장 등 혼탁 매질 참가자 7명 모두 어두운 배경에서 더 잘 읽었다(CRT 시대 연구라는 한계). WebAIM 저시력 설문에서도 고대비 모드 사용자의 71.2%가 어두운 배경의 밝은 글자를 선호했다. OS의 다크 모드 API(prefers-color-scheme)를 따르는 것이 좋다.

특히 중요한 사용자: 저시력(백내장·광과민성), 장시간 독서

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)
- [WebAIM, Survey of Users with Low Vision #2 (2018)](https://webaim.org/projects/lowvisionsurvey2/)

### 다크 테마 배경은 순수 검정 대신 짙은 회색(#121212 등)을 쓰고, 강조색은 채도를 낮추며, 고도(elevation)가 높은 표면일수록 밝게 표현하라.

분류: 배경 #121212, 최고 고도 표면에서도 4.5:1 / 둘 다 / 근거: 플랫폼 가이드

Material Design 2 다크 테마는 #121212 기본 표면, 고도가 높을수록 밝은 오버레이, 채도 높은 색 대신 200 톤 강조색을 권한다. 본문 텍스트는 약 15.8:1까지 대비를 내고, 가장 높은 표면에서도 텍스트 대비 4.5:1 이상을 지켜야 한다.

특히 중요한 사용자: 모든 다크 모드 사용자

출처:

- [Material Design 2, Dark theme](https://m2.material.io/design/color/dark-theme.html)

### 작은 글씨가 많은 화면은 다크 모드에서 글자를 더 키우거나 굵게 하라.

분류: 사용성 / 근거: 연구

NN/g가 인용한 Dobres 외(2017)에서 주간 시뮬레이션에서는 극성 차이가 없었지만, 야간에는 라이트 모드가 우세했고 작은 글씨는 다크 모드에서 훨씬 읽기 어려웠다. Piepenbrock 후속 연구도 글자가 작을수록 라이트 모드 이점이 커졌다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)

### '다크 모드가 눈에 좋다/근시를 막는다'는 주장을 근거로 내세우지 마라 — 장기 효과 연구는 초기 단계다.

분류: n=7 / 사용성 / 근거: 논쟁 중

NN/g가 인용한 Aleman 외(2018)는 라이트 모드 1시간 독서 후 맥락막이 얇아지고(근시 관련) 다크 모드에선 두꺼워졌다고 보고했지만 참가자는 7명이었다. 가능한 장기 효과이지 확립된 결론이 아니다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)


## 모달·팝업·방해 요소 (3개)

### 모달은 되돌릴 수 없는 오류 경고나 진행 중 과업에 꼭 필요한 정보 요청에만 쓰고, 뉴스레터·업셀·비핵심 정보에는 쓰지 마라.

분류: 사용성 / 근거: 연구

NN/g는 모달이 작업을 끊고 인지 부하를 높이며 뒤 콘텐츠를 가린다고 본다. 진입 3초 만에 뜨는 모달, 뉴스레터 가입 모달(사용자의 '본능적 혐오'), 결제 중 방해 모달을 나쁜 사례로 든다. 모달이 잦으면 사용자는 모달을 무시하는 법을 배운다.

특히 중요한 사용자: 모든 사용자, 인지 장애

출처:

- [NN/g — Modal & Nonmodal Dialogs](https://www.nngroup.com/articles/modal-nonmodal-dialog/)

### 모달 안에서는 Tab 포커스를 가두고, Esc로 닫히며, 닫으면 연 버튼으로 포커스를 돌려보내라.

분류: 접근성 / 근거: 표준

WAI-ARIA APG 대화상자 패턴은 Tab/Shift+Tab 순환, Esc 닫기, role="dialog"·aria-modal="true"·aria-labelledby로 이름 부여, 보이는 닫기 버튼, 닫을 때 호출 요소로 포커스 복귀를 규정한다. 초기 포커스는 첫 포커스 요소가 기본이되, 파괴적 동작이면 가장 덜 파괴적인 버튼에, 긴 내용이면 제목(tabindex=-1)에 둔다.

특히 중요한 사용자: 키보드·스크린리더 사용자

출처:

- [W3C WAI-ARIA APG, Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

### 쿠키 배너·채팅 위젯·고정 바가 본문과 포커스를 가리지 않게 하라.

분류: 둘 다 / 근거: 표준

WCAG Understanding 2.4.11은 쿠키 배너가 포커스 요소를 완전히 가리면 실패이며, 모달로 만들어 먼저 닫게 하거나 scroll-padding으로 겹치지 않게 하라고 한다. Stanford 웹 신뢰성 지침도 팝업을 피하고 광고·홍보를 절제하라고 권한다.

특히 중요한 사용자: 키보드 사용자, 저시력(확대), 모든 사용자

출처:

- [W3C, Understanding SC 2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)
- [Stanford Persuasive Tech Lab — Stanford Guidelines for Web Credibility](https://credibility.stanford.edu/guidelines/index.html)


## 로딩·응답 시간 (5개)

### 직접 조작(클릭·탭·키 입력)의 시각 반응은 0.1초 안에 보여라.

분류: 즉각 0.1초; INP ≤200ms 좋음, >500ms 나쁨 (p75) / 사용성 / 근거: 연구

Nielsen은 Miller(1968)와 Card 외(1991)를 근거로 0.1초를 '즉각 반응'으로 느끼는 한계로 본다. 이 안이면 결과 표시 외 특별한 피드백이 필요 없다. 웹 성능 지표 INP는 75백분위 기준 200ms 이하를 '좋음', 500ms 초과를 '나쁨'으로 본다.

특히 중요한 사용자: 모든 사용자

출처:

- [Nielsen, NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)
- [Miller, R. B. (1968) Response time in man-computer conversational transactions. AFIPS Fall Joint Computer Conference](https://doi.org/10.1145/1476589.1476628)
- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)

### 1초를 넘는 작업에는 '처리 중'임을 보여주고, 10초를 넘으면 진행률과 취소 수단을 줘라.

분류: 0.1초 / 1초 / 10초 / 사용성 / 근거: 연구

1초는 사고의 흐름이 끊기지 않는 한계, 10초는 주의를 붙잡아 둘 수 있는 한계다(Nielsen). 10초 이상 작업에는 퍼센트 진행 표시(가능하면 그래픽 막대)와 중단 수단이 필요하고, 2~10초는 로딩 표시 정도면 된다. 총량을 모르면 현재 처리 항목을 보여준다.

특히 중요한 사용자: 모든 사용자

출처:

- [Nielsen, NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

### 1초 미만 로딩에는 스피너·스켈레톤을 띄우지 말고, 2~10초 전체 페이지 로딩엔 스켈레톤을, 10초 이상엔 진행 막대와 예상 시간을 써라.

분류: <1초 표시 없음, 2~10초 스켈레톤/스피너, >10초 진행 막대 / 사용성 / 근거: 업계 관행

NN/g는 1초 미만에서 로딩 표시가 오히려 거슬린다고 하고, 2~10초는 모듈엔 스피너·페이지엔 스켈레톤, 10초 초과는 진행 막대와 명시적 예상 시간을 권한다. 헤더·푸터만 보이는 '프레임' 스켈레톤은 고장으로 오인될 수 있다. 업로드·변환에는 스켈레톤이 아닌 진행 막대를 쓴다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)

### 주요 콘텐츠는 2.5초 안에 그리고, 로딩 중 레이아웃이 밀리지 않게 하라(CLS 0.1 이하).

분류: LCP ≤2.5초, INP ≤200ms, CLS ≤0.1 (p75) / 사용성 / 근거: 플랫폼 가이드

Google Web Vitals는 75백분위 기준 LCP 2.5초 이내, INP 200ms 이하, CLS 0.1 이하를 권한다. 레이아웃 밀림은 오클릭을 일으키므로 이미지·광고 자리를 미리 확보한다.

특히 중요한 사용자: 모든 사용자, 저속 회선·저사양 기기 사용자

출처:

- [web.dev — Web Vitals](https://web.dev/articles/vitals)

### 시스템 상태를 항상 알려라 — 사용자가 한 행동의 결과를 적시에 피드백하라.

분류: 둘 다 / 근거: 업계 관행

Nielsen 휴리스틱 1번 '시스템 상태의 가시성'이다. 진행 표시는 시스템이 멈추지 않았다는 안심과 기다릴 시간 정보를 준다. 비동기 결과는 스크린리더에도 상태 메시지(4.1.3)로 전달한다.

특히 중요한 사용자: 모든 사용자

출처:

- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [Nielsen, NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)


## 인지 부하·선택지 수 (5개)

### '메뉴는 7±2개' 규칙을 쓰지 마라 — Miller(1956)는 메뉴 설계 근거가 아니다.

분류: Miller 7±2 → Cowan 약 4청크 (메뉴 항목 수와 무관) / 사용성 / 근거: 논쟁 중

Miller(1956)는 절대 판단과 즉시 기억 범위를 다룬 논문으로, 스스로 7이라는 수의 반복을 '해로운 피타고라스적 우연'일 수 있다고 했다. 이후 Cowan(2001)은 단기기억 용량을 약 4청크로 재추정했다. 메뉴는 회상이 아니라 재인을 쓰므로 NN/g는 필요하면 긴 메뉴도 괜찮다고 본다.

특히 중요한 사용자: 모든 사용자

출처:

- [Miller, G. A. (1956) The Magical Number Seven, Plus or Minus Two. Psychological Review 63](http://psychclassics.yorku.ca/Miller/)
- [Cowan, N. (2001) The magical number 4 in short-term memory. Behavioral and Brain Sciences](https://doi.org/10.1017/S0140525X01003922)
- [NN/g — Short-Term Memory and Web Usability](https://www.nngroup.com/articles/short-term-memory-and-web-usability/)

### 사용자가 기억에 의존하지 않게 필요한 정보·옵션을 화면에 보이게 하라(회상보다 재인).

분류: 둘 다 / 근거: 업계 관행

Nielsen 휴리스틱 6번이다. NN/g는 단기기억이 약 7청크를 담고 약 20초 안에 사라진다고 설명하며, 단계를 넘나들 때 이전 정보를 다시 보여주라고 한다. COGA 목표 6도 과정이 기억에 의존하지 않게 하라고 요구한다.

특히 중요한 사용자: 인지·기억 장애, 고령, 모든 사용자

출처:

- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [NN/g — Short-Term Memory and Web Usability](https://www.nngroup.com/articles/short-term-memory-and-web-usability/)
- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)

### 시간이 중요한 결정에서는 선택지를 줄이고 추천안을 강조하라 — 단 목록 탐색에는 Hick의 법칙이 그대로 적용되지 않는다.

분류: T = b·log2(n+1) (동등 확률 선택) / 사용성 / 근거: 연구

Hick(1952)·Hyman(1953)은 동등 확률 선택지에서 반응 시간이 log2(n+1)에 비례함을 보였다. 그러나 무작위 순서 목록을 하나씩 훑는 탐색은 선형으로 늘어나 이 법칙이 맞지 않고, 익숙한 언어 응답에선 증가가 거의 없었다. 선택지를 줄이되 지나친 추상화로 의미가 흐려지지 않게 한다.

특히 중요한 사용자: 모든 사용자

출처:

- [Hick, W. E. (1952) On the rate of gain of information. Quarterly Journal of Experimental Psychology](https://doi.org/10.1080/17470215208416600)
- [Wikipedia — Hick's law](https://en.wikipedia.org/wiki/Hick%27s_law)
- [Laws of UX — Hick's Law](https://lawsofux.com/hicks-law/)

### '선택지가 많으면 무조건 덜 산다(선택 과부하)'를 전제로 설계하지 마라 — 효과는 맥락에 따라 크게 다르다.

분류: 50개 실험 메타분석: 평균 효과 ≈ 0 / 사용성 / 근거: 논쟁 중

Scheibehenne 외(2010)의 메타분석(50개 실험, 63개 조건)에서 선택 과부하의 평균 효과 크기는 '사실상 0'이었고 연구 간 편차가 컸다. 선택지 수는 사용자 테스트로 정하고, 정렬·필터·추천으로 탐색 비용을 줄이는 편이 낫다.

특히 중요한 사용자: 모든 사용자

출처:

- [Scheibehenne, Greifeneder & Todd (2010) Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload. J. Consumer Research](https://academic.oup.com/jcr/article/37/3/409/1827427)

### 한 번에 너무 많은 내용을 보여주지 말고, 핵심 경로를 짧게 하며 방해 요소를 줄여라.

분류: 둘 다 / 근거: 표준

W3C COGA 목표 5 '집중 돕기'는 방해를 제한하고, 핵심 경로를 짧게 하고, 한꺼번에 너무 많은 콘텐츠를 보여주지 말라고 한다. Nielsen 휴리스틱 8번도 관련 없는 정보는 핵심 정보와 경쟁해 가시성을 떨어뜨린다고 본다.

특히 중요한 사용자: 인지 장애, ADHD, 모든 사용자

출처:

- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)
- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)


## 일관성·관례 (3개)

### 사용자가 다른 사이트에서 익힌 관례(로고=홈, 우상단 장바구니, 밑줄 링크 등)를 따르라.

분류: 사용성 / 근거: 업계 관행

Jakob의 법칙: 사용자는 대부분의 시간을 다른 사이트에서 보내므로 그곳에서 형성된 기대에 맞는 사이트를 쉽다고 느낀다. 새 디자인은 분명한 가치가 있을 때만 쓴다. Nielsen 휴리스틱 4번도 플랫폼·업계 관례를 따르라고 한다.

특히 중요한 사용자: 모든 사용자, 인지 장애

출처:

- [NN/g — Jakob's Law of Internet User Experience](https://www.nngroup.com/videos/jakobs-law-internet-ux/)
- [Nielsen, NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)

### 반복되는 내비게이션은 페이지마다 같은 상대 순서로 두고, 같은 기능에는 같은 이름·아이콘을 써라.

분류: 둘 다 / 근거: 표준

SC 3.2.3 Consistent Navigation(AA)과 3.2.4 Consistent Identification(AA)의 요구다. 같은 기능을 '검색'과 '찾기'로 섞어 쓰면 스크린리더·인지 장애 사용자가 다른 기능으로 오인한다.

특히 중요한 사용자: 인지 장애, 스크린리더 사용자, 저시력(확대)

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)

### 고객센터·연락처·FAQ·챗봇 같은 도움말은 페이지마다 같은 위치(상대 순서)에 둬라.

분류: 둘 다 / 근거: 표준

WCAG 2.2 신설 SC 3.2.6 Consistent Help(A)의 요구다. 도움을 제공할 의무는 없지만, 여러 페이지에 있다면 같은 순서로 둬야 과업 포기를 막는다. COGA도 사람의 도움을 쉽게 받을 수 있게 하라고 권한다.

특히 중요한 사용자: 인지·학습 장애, 고령

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C, Understanding SC 3.2.6 Consistent Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help.html)
- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)


## 읽기 패턴 (3개)

### F 패턴은 '따라야 할 레이아웃'이 아니라 '서식 없이 빽빽한 글에서 나타나는 증상'이다 — 첫 두 문단과 헤딩 첫 단어에 핵심을 두어라.

분류: 사용성 / 근거: 연구

NN/g(2006 발견, 이후 재확인)는 서식 없는 글에서 사용자가 위쪽 가로, 그 아래 짧은 가로, 왼쪽 세로로 훑는 F 패턴을 보이며 오른쪽·아래 내용을 놓친다고 본다. 핵심을 첫 두 문단에, 눈에 띄는 소제목을 정보가 많은 단어로 시작하고, 핵심어 굵게·목록·불필요한 글 삭제를 권한다. RTL 언어에선 좌우가 반전된다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — F-Shaped Pattern of Reading on the Web](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)

### 헤딩만 훑어도 내용이 파악되도록 설계하라(레이어 케이크 패턴).

분류: 사용성 / 근거: 연구

NN/g는 F 패턴 외에 제목·소제목만 훑는 레이어 케이크, 특정 항목(링크·숫자)을 찾아 건너뛰는 스팟 패턴, 거의 다 읽는 커밋먼트 패턴(동기가 높을 때만 — 기대하지 말 것)을 관찰했다. 레이어 케이크가 가장 효과적인 훑어읽기 방식이다.

특히 중요한 사용자: 모든 사용자, 스크린리더 사용자

출처:

- [NN/g — F-Shaped Pattern of Reading on the Web](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)

### 핵심 콘텐츠와 주요 CTA는 첫 화면에 두되, 아래에 더 있다는 단서를 남겨 '가짜 바닥'을 피하라.

분류: 첫 화면 57%, 처음 두 화면 74% (2018) / 사용성 / 근거: 연구

NN/g 2018 아이트래킹(120명, 13만여 응시점)에서 사용자는 보는 시간의 57%를 첫 화면(above the fold)에, 74%를 처음 두 화면에 썼다(2010년 첫 화면 80%). 잘린 텍스트 등으로 아래 콘텐츠를 암시한다.

특히 중요한 사용자: 모든 사용자

출처:

- [NN/g — Scrolling and Attention (2018)](https://www.nngroup.com/articles/scrolling-and-attention/)


## 신뢰·심미성 (4개)

### 시각적 완성도에 투자하라 — 사람들은 보기 좋은 UI를 더 쓰기 쉽다고 지각한다.

분류: 26개 ATM UI, 252명 (1995) / 사용성 / 근거: 연구

Kurosu & Kashimura(1995)는 ATM UI 26종을 252명에게 평가받아, 심미성 평가가 실제 사용 용이성보다 지각된 사용 용이성과 더 강하게 상관함을 보였다. Tractinsky 외(2000, 'What is beautiful is usable')도 이 효과를 다른 문화권에서 재검증한 연구로 자주 인용된다. 매력적인 디자인은 사소한 사용성 문제에 대한 관용을 높인다.

특히 중요한 사용자: 모든 사용자

출처:

- [Kurosu & Kashimura (1995) Apparent usability vs. inherent usability. CHI 95 Companion](https://doi.org/10.1145/223355.223680)
- [Tractinsky, Katz & Ikar (2000) What is beautiful is usable. Interacting with Computers](https://doi.org/10.1016/S0953-5438(00)00031-X)
- [NN/g — The Aesthetic-Usability Effect](https://www.nngroup.com/articles/aesthetic-usability-effect/)

### 심미성-사용성 효과를 사용성 문제를 덮는 데 쓰지 말고, 테스트에서 '말'보다 '행동'을 보라.

분류: 사용성 / 근거: 논쟁 중

NN/g는 이 효과가 사소한 문제만 덮어주며 큰 문제는 여전히 사용자를 좌절시킨다고 경고한다. 과업에 고전하고도 색·사진만 칭찬하며 쉽다고 평가한 참가자 사례처럼, 시각적 호감이 테스트에서 사용성 문제를 가릴 수 있다. 후속 연구에서도 효과 방향·크기에 대한 논쟁이 있다.

특히 중요한 사용자: 디자이너·연구자

출처:

- [NN/g — The Aesthetic-Usability Effect](https://www.nngroup.com/articles/aesthetic-usability-effect/)

### 첫인상은 수십~수백 ms 안에 형성된다고 보고, 첫 화면의 시각적 정돈·위계를 우선 다듬어라.

분류: 50ms 노출로 시각적 매력 판단 형성 / 사용성 / 근거: 연구

Lindgaard 외(2006)는 웹페이지를 50ms만 보여줘도 시각적 매력에 대한 판단이 형성된다고 보고했다(논문 제목: 'You have 50 milliseconds to make a good first impression!'). 시각적 매력 판단은 신뢰·사용성 지각으로 이어질 수 있다.

특히 중요한 사용자: 모든 사용자

출처:

- [Lindgaard, Fernandes, Dudek & Brown (2006) Attention web designers: You have 50 milliseconds to make a good first impression! Behaviour & Information Technology](https://doi.org/10.1080/01449290500330448)

### 신뢰를 위해 실제 조직·연락처·갱신일을 보여주고, 오타·깨진 링크·과도한 광고와 팝업을 없애라.

분류: 사용성 / 근거: 업계 관행

Stanford 웹 신뢰성 지침은 정확성 검증 가능(출처), 실재 조직 표시, 전문성, 실제 사람, 쉬운 연락, 목적에 맞는 전문적 디자인, 유용성, 최신성, 절제된 홍보(팝업 피하기), 오류 없음의 10가지를 제시한다.

특히 중요한 사용자: 모든 사용자

출처:

- [Stanford Persuasive Tech Lab — Stanford Guidelines for Web Credibility](https://credibility.stanford.edu/guidelines/index.html)


## 고령·저시력·운동·인지 장애 대응 (6개)

### 접근성 개선은 고령 사용자 대응과 거의 겹친다는 전제로 WCAG AA를 고령층 설계의 기준선으로 삼아라.

분류: 웹 사용 능력 연 0.8% 감소 (25~60세) / 둘 다 / 근거: 표준

W3C는 노화에 따른 대비 감도 저하·색 지각 변화(시각), 미세 운동 저하(작은 타깃 어려움), 고음 청취 저하, 단기기억·집중력 저하가 장애인의 요구와 겹친다고 정리한다. NN/g는 25~60세 사이에 웹 사용 능력이 연 0.8%씩 떨어진다고 보고했다.

특히 중요한 사용자: 고령

출처:

- [W3C WAI, Older Users and Web Accessibility](https://www.w3.org/WAI/older-users/)
- [NN/g — Usability for Seniors](https://www.nngroup.com/articles/usability-for-senior-citizens/)

### 고령 사용자에게는 큰 글씨·큰 타깃·높은 대비·눈에 띄는 오류 메시지를 함께 제공하라.

분류: 둘 다 / 근거: 연구

NN/g 고령 사용자 연구에서 작은 글씨, 너무 작은 버튼·드롭다운·링크, 작고 옅은 모바일 텍스트, 잘 보이지 않거나 모호한 오류 메시지가 반복적으로 문제였고, 고령 사용자는 젊은 사용자보다 실수가 많았다. 별도 보고서는 65세 이상을 위한 87개 지침을 담고 있다.

특히 중요한 사용자: 고령

출처:

- [NN/g — Usability for Seniors](https://www.nngroup.com/articles/usability-for-senior-citizens/)

### 전 세계 인구의 약 16%(13억 명)가 심각한 장애를 겪는다는 규모를 전제로 접근성을 '소수 기능'이 아닌 기본 품질로 다뤄라.

분류: 13억 명, 16% (WHO 2023) / 접근성 / 근거: 연구

WHO(2023)는 약 13억 명, 세계 인구의 16%가 심각한 장애를 경험한다고 추정한다. 여기에 일시적·상황적 제약(부상, 햇빛, 한 손 사용)까지 더하면 대상은 더 넓어진다.

특히 중요한 사용자: 모든 사용자

출처:

- [WHO Fact sheet — Disability (2023)](https://www.who.int/news-room/fact-sheets/detail/disability-and-health)

### 음성 인식·스위치 등 다양한 입력 장치 사용자를 위해 레이블을 정확히 연결하고(label for) 클릭 영역을 레이블까지 넓혀라.

분류: 음성 인식 주사용 13.3%, 레이블 도움 60.9% (n=46) / 접근성 / 근거: 연구

WebAIM 운동 장애 설문(n=46, 소표본)에서 13.3%가 음성 인식을 주 입력으로, 30.4%가 자주 사용했고, 60.9%가 레이블이 올바르게 연결된 폼 컨트롤이 폼을 쉽게 만든다고 답했다. 레이블 클릭으로 입력란이 포커스되는 것을 모르는 응답자도 30.4%였다.

특히 중요한 사용자: 운동 장애, 음성 인식 사용자

출처:

- [WebAIM, Survey of Users with Motor Disabilities (2013)](https://webaim.org/projects/motordisabilitysurvey/)

### 인지 장애 사용자를 위해 익숙한 용어·아이콘·레이아웃을 쓰고, 개인화(모션 제어·단순화 모드)를 허용하라.

분류: 접근성 / 근거: 표준

W3C COGA는 8가지 설계 목표(무엇이고 어떻게 쓰는지 이해, 찾기, 명확한 콘텐츠, 실수 예방·수정, 집중, 기억 비의존, 도움, 적응·개인화)를 제시한다. WCAG 적합성 요건은 아니지만 WCAG만으로는 충분히 다루지 못하는 요구를 보완한다.

특히 중요한 사용자: 인지·학습 장애

출처:

- [W3C, Making Content Usable for People with Cognitive and Learning Disabilities (WG Note, 2021)](https://www.w3.org/TR/coga-usable/)

### 저시력 사용자가 빛 번짐·대비 민감성을 많이 겪는다는 점을 고려해 사용자 지정 색·고대비 설정이 깨지지 않게 하라.

분류: 눈부심 민감 61.3%, 대비 민감 46.8%, 고대비 사용 51.4% / 접근성 / 근거: 연구

WebAIM 저시력 설문(2018)에서 61.3%가 빛·눈부심 민감성, 46.8%가 대비 민감성을 보고했고, 51.4%가 고대비 모드를 쓴다고 답했다. 18.5%는 사용자 스타일로 글자·배경색을 바꾼다. 하드코딩된 배경 이미지 위 텍스트, 그림자 의존 UI가 이런 설정에서 깨진다.

특히 중요한 사용자: 저시력, 광과민성

출처:

- [WebAIM, Survey of Users with Low Vision #2 (2018)](https://webaim.org/projects/lowvisionsurvey2/)
- [MDN — forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)


## 법·표준 기준선 (5개)

### EU 시장 제품·서비스는 EAA(2025-06-28 이후 제공분)를 전제로 WCAG 2.x AA 수준을 갖춰라.

분류: 2025-06-28 적용, 소기업 면제(<10인·≤200만 유로) / 접근성 / 근거: 표준

EU 접근성법(Directive 2019/882)은 2025년 6월 28일 이후 시장에 출시되는 제품과 소비자에게 제공되는 서비스에 적용되며, 전자상거래·은행·전자책·여객 운송 서비스 등을 포함한다. 서비스를 제공하는 소기업(10인 미만, 연매출 또는 대차대조표 200만 유로 이하)은 면제된다. W3C 정책 목록은 공공부문 웹 접근성 지침(2016/2102)이 EN 301 549를 통해 WCAG 2.1 AA를 그대로 포함한다고 정리한다.

특히 중요한 사용자: EU 시장 대상 서비스

출처:

- [Directive (EU) 2019/882 (European Accessibility Act), EUR-Lex](https://eur-lex.europa.eu/eli/dir/2019/882/oj)
- [European Commission, European Accessibility Act](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en)
- [W3C WAI Policies, European Union](https://www.w3.org/WAI/policies/european-union/)

### 미국 공공기관·연방 조달 대상은 각 규정이 참조하는 WCAG 버전(ADA Title II: 2.1 AA, Section 508: 2.0 AA)을 확인하라.

분류: ADA II: WCAG 2.1 AA (2027-04-26/2028-04-26), 508: WCAG 2.0 AA / 접근성 / 근거: 표준

미 법무부 ADA Title II 규칙은 주·지방정부의 웹 콘텐츠와 모바일 앱 기술 기준으로 WCAG 2.1 AA를 정했고, 2026년 4월 잠정 최종 규칙으로 준수 기한이 인구 5만 이상 2027-04-26, 미만·특별구 2028-04-26으로 조정되었다. 개정 Section 508은 WCAG 2.0 AA를 웹·비웹 전자 콘텐츠에 적용한다. 새 프로젝트는 상위 호환인 WCAG 2.2 AA를 목표로 하면 둘 다 충족한다.

특히 중요한 사용자: 미국 공공·조달 대상 서비스

출처:

- [U.S. DOJ, Fact Sheet: ADA Title II Web and Mobile App Accessibility Rule](https://www.ada.gov/resources/2024-03-08-web-rule/)
- [Section508.gov, Applicability & Conformance Requirements](https://www.section508.gov/develop/applicability-conformance/)

### 한국·일본 서비스도 WCAG 2.x 파생 국가 표준(KWCAG, JIS X 8341-3)을 기준선으로 삼아라.

분류: 접근성 / 근거: 표준

W3C 정책 목록에 따르면 한국은 장애인차별금지법(2008) 아래 WCAG 2.0 파생인 한국형 웹 콘텐츠 접근성 지침(W3C 페이지 기준 KWCAG 2.1)을, 일본은 WAIC가 작성한 JIS X 8341-3:2016(자율 준수, 공공부문은 운용 가이드라인으로 권고)을 쓴다. 최신 개정판 번호와 검사항목 수는 각국 공식 자료로 따로 확인하라.

특히 중요한 사용자: 한국·일본 사용자 대상 서비스

출처:

- [W3C WAI Policies, Republic of Korea](https://www.w3.org/WAI/policies/republic-of-korea/)
- [W3C WAI Policies, Japan](https://www.w3.org/WAI/policies/japan/)
- [W3C WAI, Web Accessibility Laws & Policies](https://www.w3.org/WAI/policies/)

### 신규 설계는 WCAG 2.2 AA를 기준으로 하고, 2.2에서 추가된 기준(2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7, 3.3.8)을 체크리스트에 넣어라.

분류: 접근성 / 근거: 표준

WCAG 2.2는 W3C 권고안으로 포커스 가림 방지, 드래그 대안, 타깃 최소 크기 24px, 일관된 도움말, 중복 입력 방지, 접근 가능한 인증 등을 AA 이하 수준에 새로 넣었다. 2.x는 하위 호환이라 2.2 AA를 지키면 2.0/2.1 AA 기반 법령도 대부분 충족된다.

특히 중요한 사용자: 모든 사용자

출처:

- [W3C, Web Content Accessibility Guidelines (WCAG) 2.2 (W3C 권고안, 2024-12-12판)](https://www.w3.org/TR/WCAG22/)
- [W3C WAI, Web Accessibility Laws & Policies](https://www.w3.org/WAI/policies/)

### 자동 검사 통과를 접근성 완료로 보지 말고 키보드·스크린리더 수동 테스트를 병행하라.

분류: 자동 감지 실패 95.9%, 평균 56.1건/페이지 (2026) / 접근성 / 근거: 연구

WebAIM Million 2026은 홈페이지의 95.9%에서 자동 감지 가능한 WCAG 실패를 찾았고(평균 56.1건), 이는 자동 도구가 잡을 수 있는 것만 센 하한값이다. WebAIM은 모든 상호작용을 키보드만으로, 모바일에서도 테스트하라고 권한다.

특히 중요한 사용자: 모든 사용자

출처:

- [WebAIM, The WebAIM Million (2026)](https://webaim.org/projects/million/)
- [WebAIM, Keyboard Accessibility](https://webaim.org/techniques/keyboard/)
