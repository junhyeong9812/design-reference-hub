# 디자인 기법

화면을 설계할 때 쓰는 기법을 하나씩 정리한 목록입니다. 기법마다 무엇인지, 언제 쓰는지, 구현 요령과 주의할 점, 출처를 적었습니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `techniques.html`을 엽니다.

전체 309개 항목이 아래 23개 유형으로 나뉘어 있습니다.

- UI 스타일: 33개
- 최신 트렌드(2024~2026): 14개
- 시각 표현 기법: 13개
- 레이아웃: 22개
- 반응형: 25개
- 타이포그래피: 15개
- 컬러: 12개
- 모션 원칙: 9개
- 마이크로인터랙션: 12개
- 스크롤 연출: 13개
- 전환: 8개
- 표현 기법(3D·WebGL·SVG): 14개
- 모바일 제스처·앱 모션: 10개
- 구현 도구·성능: 9개
- 디자인 원칙·심리 법칙: 21개
- 내비게이션·정보구조: 10개
- 화면·컴포넌트 패턴: 20개
- 모바일 앱 설계: 8개
- 접근성: 8개
- 디자인 시스템·토큰: 8개
- UX 라이팅·다크 패턴: 7개
- AI UI 패턴: 10개
- 전환율·지각 성능: 8개

## UI 스타일 (33개)

### 플랫 디자인

Flat Design

분류: 2012~ (현재는 기본값) / 콘텐츠·읽기 / 포트폴리오·브랜드

광택·그림자·그라디언트 같은 입체 효과를 걷어내고 단색 면과 단순한 도형으로 화면을 구성하는 스타일. 디지털 매체 자체를 받아들인다는 태도로 2011~2012년 스큐어모피즘의 반동으로 등장했고 Windows 8(Metro)이 대중화했다. 깔끔하고 가벼운 인상을 준다.

언제 쓰나: 콘텐츠 중심 서비스, 아이콘·일러스트 체계를 단순하게 유지해야 하는 제품에 맞다. 버튼과 일반 텍스트의 구분이 중요한 업무형 화면에서 '완전한 플랫'은 피하고 플랫 2.0으로 간다.

어울리는 상황: 콘텐츠·읽기, 포트폴리오·브랜드

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 콘텐츠 중심 서비스와 단순한 아이콘 체계에 맞다고 하고, 업무형 화면에서는 완전한 플랫을 피하라고 적었다.

구현 요령:

- 면은 단색 fill, 그림자·하이라이트·그라디언트는 0(완전 플랫) — 상호작용 요소에만 예외를 둔다
- 링크는 색+밑줄, 버튼은 채워진 컨테이너(배경색+충분한 padding)로 클릭 가능성 신호를 남긴다
- 'Buy Now'처럼 행동형 레이블로 시각 신호의 빈자리를 보완
- 아이콘은 단순한 기하 도형·일정한 stroke로 통일

주의할 점:

- 시그니파이어 약화 — NN/g 연구에서 클릭 가능한 요소를 구별하지 못해 작업 효율이 떨어짐
- 텍스트처럼 보이는 버튼·고스트 버튼은 대비 부족으로 접근성 저하

출처:

- [NN/g — Flat Design: Its Origins, Its Problems, and Why Flat 2.0 Is Better for Users](https://www.nngroup.com/articles/flat-design/)
- [daisyUI Trends — Flat Design](https://trends.daisyui.com/trend/flat-design/)

### 플랫 2.0 / 머티리얼 디자인

Flat 2.0 (Semi-flat) / Material Design

분류: 2014~ (Material), 2021~ (M3) / 모든 유형

대체로 평평하지만 필요한 곳에만 미묘한 그림자·레이어·엘리베이션(elevation)을 더해 위계와 클릭 가능성을 드러내는 '거의 플랫' 스타일. Google Material Design이 대표이며, 물리 세계에서 착안한 일관된 깊이 규칙으로 계층을 표현한다.

언제 쓰나: 대부분의 앱·웹 제품의 안전한 기본값. 디자인 시스템이 필요하고 여러 플랫폼에 일관성을 줘야 할 때. 장식만을 위한 long shadow 같은 효과는 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 대부분의 앱·웹 제품에 안전한 기본값이라고 적었다.

구현 요령:

- 엘리베이션 단계(M3: Level 0~5)를 정해 카드·메뉴·대화상자에 일관 적용
- M3는 그림자 대신 '토널 엘리베이션'(높을수록 surface에 primary 톤을 더 섞음)을 기본으로 사용
- 그림자는 의미가 있을 때만 — 겹침·떠 있음·드래그 중 등 상태 표현
- 컴포넌트 라운드·간격은 토큰으로 관리(예: 4/8dp 그리드)

주의할 점:

- 정보 없는 장식 그림자(long shadow 등)는 오용
- 엘리베이션 규칙 없이 그림자를 남발하면 위계가 오히려 흐려짐

출처:

- [NN/g — Flat Design (Flat 2.0 section)](https://www.nngroup.com/articles/flat-design/)
- [Material Design 3 — Elevation](https://m3.material.io/styles/elevation/overview)
- [daisyUI Trends — Material Design](https://trends.daisyui.com/trend/material-design/)

### 스큐어모피즘

Skeuomorphism

분류: 2007~2013 전성, 2024~ 부분 부활 / 포트폴리오·브랜드 / 처음 쓰는 사용자

실제 사물의 질감·그림자·형태를 화면에 옮겨 새 도구를 익숙하게 만드는 방식. 2010년대 초 iBooks 책장, 가죽 메모장으로 정점을 찍었다. 휴지통·폴더 아이콘처럼 기능적 은유로는 지금도 살아 있고 2025~26년엔 '부드러운 스큐어모피즘'이 다시 언급된다.

언제 쓰나: 익숙함이 학습 비용을 줄여주는 도메인(악기·카메라·계산기·하드웨어 컨트롤 앱), 브랜드 감성이 중요한 프리미엄 제품. 정보 밀도가 높은 업무 화면에는 피한다.

어울리는 상황: 포트폴리오·브랜드, 처음 쓰는 사용자

맞지 않는 상황: 정보 밀도 높음, 업무 도구·SaaS

라벨 근거: when이 익숙함으로 학습 비용을 줄이는 도메인과 프리미엄 제품에 맞고 정보 밀도가 높은 업무 화면에는 피하라고 적었다.

구현 요령:

- 실물 은유는 '기능 단서'에 한정(다이얼·토글·종이 접힘 등)하고 장식적 텍스처는 최소화
- 단일 광원 기준으로 하이라이트(위)·그림자(아래) 일관 적용
- 텍스처 이미지는 압축된 WebP/AVIF, 가능하면 CSS 그라디언트로 대체
- Figma에서는 Inner shadow + Drop shadow + 미세 노이즈 fill 조합

주의할 점:

- 무거운 텍스처·그림자는 렌더링·로딩 성능 저하
- 디지털에서 어색한 물리 은유(예: 폰을 기울여 토핑 추가)는 사용성 저하
- 시간이 지나면 낡아 보이기 쉬움

출처:

- [NN/g — Skeuomorphism](https://www.nngroup.com/articles/skeuomorphism/)
- [Figma — What is skeuomorphism?](https://www.figma.com/resource-library/what-is-skeuomorphism/)

### 뉴모피즘 (소프트 UI)

Neumorphism (Soft UI)

분류: 2019말~2021, 2025~ 컴포넌트 단위 재등장 / 모바일 앱 / 터치 우선

배경과 같은 색의 요소에 밝은 그림자와 어두운 그림자를 짝지어 표면이 부드럽게 솟거나 눌린 듯 보이게 하는 스타일. 단색·저대비의 차분하고 촉각적인 인상을 준다. 2019년 말 Dribbble에서 퍼진 짧은 유행이었다.

언제 쓰나: 컨트롤이 적은 저밀도 유틸리티(스마트홈 컨트롤, 계산기, 웰니스 앱, 일부 컴포넌트 강조). 폼·표·내비게이션이 많은 화면 전체에 적용하지 않는다.

어울리는 상황: 모바일 앱, 터치 우선

맞지 않는 상황: 정보 밀도 높음, 업무 도구·SaaS

라벨 근거: when이 컨트롤이 적은 스마트홈·계산기 같은 유틸리티에 맞고 폼·표·내비게이션이 많은 화면에는 쓰지 말라고 적었다.

구현 요령:

- 배경과 요소를 같은 색(mid-light)으로: background: #e0e5ec
- 그림자 쌍: box-shadow: 9px 9px 16px rgb(163 177 198 / .6), -9px -9px 16px rgb(255 255 255 / .5) — 좌상단 광원 하나로 통일
- 눌림 상태는 inset 그림자로 전환(outer → inset)
- 라운드는 0.75~1.5rem, 요소 간격을 넓혀 그림자 쌍이 겹치지 않게
- 텍스트·아이콘·포커스 링은 표면보다 훨씬 강한 대비로

주의할 점:

- 버튼 경계 대비가 낮아 WCAG 1.4.11(비텍스트 대비 3:1) 미달이 흔함 — 저시력 사용자가 컨트롤을 인지하지 못함
- 눌림/비눌림·활성/비활성 상태 구분이 그림자뿐이라 모호

예시:

- [TATA AIG (DesignRush 선정 사례)](https://www.tataaig.com)

출처:

- [daisyUI Trends — Neumorphism](https://trends.daisyui.com/trend/neumorphism/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)
- [Figma — Web design trends](https://www.figma.com/resource-library/web-design-trends/)
- [NN/g — Skeuomorphism (neumorphism 저대비 언급)](https://www.nngroup.com/articles/skeuomorphism/)

### 글래스모피즘

Glassmorphism

분류: 2020~ (2025 Liquid Glass로 재점화) / 랜딩·마케팅 / 포트폴리오·브랜드

반투명 fill과 배경 블러로 전경 요소를 서리 낀 유리처럼 보이게 해 깊이를 만드는 스타일. 그라디언트·사진 같은 복잡한 배경 위에서 떠 있는 듯한 가볍고 현대적인 인상을 준다. iOS 7, Windows Aero, macOS 메뉴, visionOS로 이어지는 계보다.

언제 쓰나: 모달·카드·오버레이·메뉴처럼 '보조적인' 떠 있는 표면. 배경을 디자이너가 통제할 수 있을 때. 전면 레이아웃 언어나 긴 본문 컨테이너로는 피한다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 배경을 통제할 수 있는 보조 표면에 쓰고 긴 본문 컨테이너로는 피하라고 적었다.

구현 요령:

- background: rgb(255 255 255 / 0.15~0.3); backdrop-filter: blur(12px~24px) saturate(150%)
- 배경이 복잡할수록 블러를 키운다(NN/g: 사진·영상 위에선 더 많은 블러)
- 1px 반투명 테두리 border: 1px solid rgb(255 255 255 / .3)로 경계 정의, 약한 그라디언트로 빛 반사 표현
- @media (prefers-reduced-transparency: reduce)에서 불투명 배경으로 폴백
- 부모에 opacity<1·filter·mask가 있으면 backdrop root가 되어 블러가 안 먹으니 구조 확인

주의할 점:

- 배경에 따라 텍스트 대비가 들쭉날쭉 — 가장 밝은/복잡한 배경 기준으로 대비 검증
- backdrop-filter는 GPU 비용이 커서 저사양·모바일에서 스크롤 jank, 여러 겹 중첩 금지
- prefers-reduced-transparency는 아직 Baseline 아님 — 기본값을 충분히 불투명하게

예시:

- [Linear (절제된 글래스 사용, LogRocket 언급)](https://linear.app/)

출처:

- [NN/g — Glassmorphism: Definition and Best Practices](https://www.nngroup.com/articles/glassmorphism/)
- [LogRocket — What is glassmorphism?](https://blog.logrocket.com/ux-design/what-is-glassmorphism)
- [MDN — backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter)
- [MDN — prefers-reduced-transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency)

### 플루언트 아크릴·마이카 머티리얼

Fluent Acrylic / Mica Material

분류: 2017~ (Fluent), 2021~ (Windows 11 Mica) / 데스크톱 웹 / 업무 도구·SaaS

Microsoft Fluent Design의 반투명 재질. 배경 → 블러 → exclusion 블렌드 → 색조(tint) → 노이즈 순의 레시피로 만들며, 앱 내부 깊이와 위계를 표현한다. 글래스모피즘을 시스템 수준에서 정리한 예다.

언제 쓰나: 컨텍스트 메뉴·플라이아웃·라이트 디스미스 패널 같은 일시적(transient) 표면, 콘텐츠 위로 열리는 사이드 패널. 큰 배경 면·세로 고정 패널에는 불투명 배경이 권장된다.

어울리는 상황: 데스크톱 웹, 업무 도구·SaaS

맞지 않는 상황: 모바일 앱

라벨 근거: when이 데스크톱 앱의 컨텍스트 메뉴·플라이아웃 같은 일시적 표면을 들고, pitfalls가 전력·배터리 소모를 경고한다.

구현 요령:

- 레시피: backdrop blur + 은은한 tint + 2~4% 노이즈 텍스처를 겹쳐 플라스틱처럼 보이지 않게
- 아크릴 패널을 서로 맞붙이지 않는다(블러 면 사이 이음새가 생김)
- 액센트 색 텍스트·하이퍼링크를 아크릴 위에 두지 않는다(14px 기본 크기에서 대비 미달 가능)
- 투명 효과 끔·배터리 절약·저사양에서는 단색으로 자동 대체되도록 폴백 설계

주의할 점:

- GPU 집약적이라 전력 소모·배터리 수명에 영향
- 여러 겹의 배경 아크릴은 산만한 착시를 만든다

출처:

- [Microsoft Learn — Acrylic material](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic)
- [daisyUI Trends — Fluent Design](https://trends.daisyui.com/trend/fluent-design/)

### 클레이모피즘

Claymorphism

분류: 2021~ / 처음 쓰는 사용자 / 모바일 앱

점토처럼 부풀어 오른 듯한 둥근 3D 컴포넌트, 파스텔 색, 큰 라운드, 바깥 그림자+안쪽 그림자 2개로 장난감 같은 깊이를 만드는 스타일. 뉴모피즘에서 파생했고 'fluffy 3D' 일러스트 유행에서 영향을 받았다. 친근하고 귀여운 인상.

언제 쓰나: 교육·온보딩·키즈·크리에이티브 도구·캐주얼 소비자 앱, 아바타·앱 아이콘·CTA 강조. 금융·B2B 업무 화면 전체에는 유치해 보일 수 있어 피한다.

어울리는 상황: 처음 쓰는 사용자, 모바일 앱

맞지 않는 상황: 금융·공공(신뢰), 업무 도구·SaaS

라벨 근거: when이 교육·온보딩·캐주얼 소비자 앱에 맞고 금융·B2B 업무 화면에는 유치해 보인다고 적었다.

구현 요령:

- border-radius를 크게(1~2rem, 또는 요소 크기의 50%에 가깝게)
- 바깥 그림자 1개(주로 Y축) + inset 2개: 좌상단 밝게, 우하단 어둡게 — 예: box-shadow: 0 16px 32px rgb(0 0 0/.15), inset -8px -8px 16px rgb(0 0 0/.12), inset 8px 8px 16px rgb(255 255 255/.6)
- 파스텔 2~3 계열 + 선명한 액센트, 텍스트는 짙은 색으로
- 타이포는 절제(Fredoka·Nunito 같은 둥근 서체는 제목에만)
- 가장자리를 바깥으로 휘게 하는 돔 형태는 CSS로 어렵고 벡터/3D 일러스트로 처리

주의할 점:

- 파스텔-on-파스텔은 대비 부족
- 완전 검정 다크 모드에서는 inset 그림자가 보이지 않아 성립하지 않음

출처:

- [Hype4 Academy (Michał Malewicz) — Claymorphism in User Interfaces](https://hype4.academy/articles/design/claymorphism-in-user-interfaces)
- [daisyUI Trends — Claymorphism](https://trends.daisyui.com/trend/claymorphism/)
- [LogRocket — What is claymorphism?](https://blog.logrocket.com/ux-design/what-is-claymorphism-web-design/)

### 브루탈리즘 / 안티디자인

Brutalism / Antidesign

분류: 2016~ / 포트폴리오·브랜드 / 랜딩·마케팅

일부러 거칠고 꾸미지 않은 듯한 외관 — 기본 파란 링크, 모노스페이스, 초기 HTML 같은 날것의 화면. 템플릿화된 매끈한 웹에 대한 반동이다. 안티디자인은 여기서 더 나아가 위계를 무너뜨리고 혼란스럽게 만드는 별개 흐름이다.

언제 쓰나: 아티스트·디자이너 대상 포트폴리오, 엔터테인먼트, 문화·패션 캠페인. 브루탈리즘은 '시각'에만 적용하고 위계·내비게이션·인터랙션은 정상으로 유지할 때 안전하다. 과업 중심 서비스에서 안티디자인은 피한다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 포트폴리오·문화 캠페인에 맞고 과업 중심 서비스에서 안티디자인을 피하라고 적었다.

구현 요령:

- 시스템 폰트·모노스페이스, 기본 링크 스타일(파랑+밑줄) 그대로 사용
- 라운드 0, 장식 그림자 없음, 1~2px 실선 테두리
- 시각적 거칠음과 별개로 헤딩 구조·내비게이션 위치는 관례대로 유지
- 이미지 dithering·저해상도 처리로 레트로 질감

주의할 점:

- 안티디자인(위계 없음·이상한 커서·산만한 애니메이션)은 사용자를 퍼즐 풀게 만든다 — NN/g: '너무 쉬워서 불만'인 사이트는 없었다
- 가독성 낮은 색 조합·과도한 밀도

예시:

- [Adult Swim (NN/g 사례)](https://www.adultswim.com/)
- [Drudge Report (NN/g의 브루탈리즘 예)](https://www.drudgereport.com/)

출처:

- [NN/g — Brutalism and Antidesign](https://www.nngroup.com/articles/brutalism-antidesign/)
- [daisyUI Trends — Brutalism](https://trends.daisyui.com/trend/brutalism/)

### 네오브루탈리즘

Neobrutalism (Neubrutalism)

분류: 2021~ (2026 트렌드 보고서에도 상위) / 랜딩·마케팅 / 포트폴리오·브랜드 / 커머스

브루탈리즘의 날것 구조에 원색·고대비 컬러, 두꺼운 검정 테두리, 블러 없는 단색 오프셋 그림자, 개성 강한 큰 타이포를 더한 스타일. 매끈한 미니멀리즘에 대한 반동으로 90년대 그래픽·Windows 98 버튼 같은 향수를 섞는다. 대담하고 솔직하며 재밌는 인상.

언제 쓰나: 스타트업 랜딩, 크리에이터 도구, 마켓플레이스, 이벤트·해커톤, 젊은 브랜드. 신뢰·차분함이 중요한 의료·금융 핵심 플로우에는 신중하게.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드, 커머스

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 스타트업 랜딩·마켓플레이스·젊은 브랜드를 들고 금융 핵심 플로우에는 신중하라고 적었다.

구현 요령:

- border: 2~3px solid #000; border-radius: 0~8px
- 하드 섀도: box-shadow: 4px 4px 0 #000 (블러 0, 단색) — 호버 시 translate(-2px,-2px)+그림자 6px, 눌림 시 0
- 팔레트는 2~3개의 고대비 원색(예: 검정+네온 그린+일렉트릭 블루)로 제한하고 대비 검사
- 제목은 두툼한 디스플레이 서체, 본문은 Inter·Roboto 같은 중립 서체 / 제목 ≈ 본문 2배
- 요소 주변 24~32px 여백으로 굵은 선의 답답함 상쇄

주의할 점:

- 노랑+시안 같은 형광 조합은 대비 미달
- 굵은 선·도형이 빽빽하면 CTA가 묻힘
- 장식 서체를 본문에 쓰면 판독성 급락

예시:

- [Gumroad](https://gumroad.com/)
- [Figma 브랜드 리프레시](https://www.figma.com/blog/bringing-new-life-to-figmas-brand/)
- [Diesel](https://global.diesel.com/home)
- [Dodonut](https://dodonut.com/)

출처:

- [NN/g — Neobrutalism: Definition and Best Practices](https://www.nngroup.com/articles/neobrutalism/)
- [daisyUI Trends — Neubrutalism](https://trends.daisyui.com/trend/neubrutalism/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)

### 미니멀리즘

Minimalism

분류: 상시 (2010년대~) / 포트폴리오·브랜드 / 커머스 / 랜딩·마케팅

과업을 돕지 않는 요소·콘텐츠를 걷어내 핵심에 집중시키는 접근. NN/g가 112개 사이트를 분석한 결과 플랫(96%), 제한된/단색 팔레트(95%), 요소 축소(87%), 네거티브 스페이스 극대화(84%), 극적인 타이포(75%)가 정의적 특징이었다.

언제 쓰나: 브랜드·포트폴리오·프리미엄 커머스·단일 목적 도구. 콘텐츠가 많은 사이트에서 내비게이션을 숨기거나 필요한 정보를 빼는 방식의 미니멀은 피한다.

어울리는 상황: 포트폴리오·브랜드, 커머스, 랜딩·마케팅

맞지 않는 상황: 정보 밀도 높음

라벨 근거: when이 브랜드·포트폴리오·프리미엄 커머스에 맞고 콘텐츠가 많은 사이트에서 정보를 빼는 미니멀은 피하라고 적었다.

구현 요령:

- 색은 1개 액센트 중심, 나머지는 뉴트럴
- 8pt 그리드 기반의 넉넉한 여백으로 그룹을 구분(선·박스 최소화)
- 타이포 크기·굵기 대비로 위계를 표현
- 클릭 요소는 여전히 분명한 버튼 모양·밑줄 링크로

주의할 점:

- '부서질 때까지 빼기' — 필요한 콘텐츠·내비게이션 제거로 과업 실패
- 과한 여백이 중요한 내용을 스크롤 아래로 밀어 interaction cost 증가
- 고스트 버튼·연회색 텍스트 등 저대비

출처:

- [NN/g — The Characteristics of Minimalism in Web Design](https://www.nngroup.com/articles/characteristics-minimalism/)
- [daisyUI Trends — Minimalism](https://trends.daisyui.com/trend/minimalism/)

### 스위스 / 인터내셔널 타이포그래픽 스타일

Swiss Style / International Typographic Style

분류: 1950s 원류, 웹에서는 상시 / 콘텐츠·읽기 / 개발자 도구·문서 / 포트폴리오·브랜드 / 정보 밀도 높음

1950~60년대 취리히·바젤에서 나온 엄격한 모듈 그리드, 비대칭 배치, 그로테스크 산세리프, 객관적 정보 위계의 전통. 흑·백·회색에 정보용 액센트 한 색만 쓰며 정돈되고 지적인 인상을 준다.

언제 쓰나: 에디토리얼·문서·포트폴리오·웨이파인딩·정보가 많은 인터페이스. 따뜻하고 친근한 감성이 필요한 브랜드엔 차갑게 느껴질 수 있다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서, 포트폴리오·브랜드, 정보 밀도 높음

라벨 근거: when이 에디토리얼·문서·포트폴리오·정보가 많은 인터페이스를 든다.

구현 요령:

- CSS Grid로 12컬럼 모듈 그리드, 텍스트·이미지 비대칭 배치
- Inter·Archivo·IBM Plex Sans 같은 그로테스크, 좌측 정렬·래기드 라이트
- border-radius: 0~0.25rem, 선(rule)·막대·원은 기능적으로만
- 액센트(시그널 레드·코발트·옐로)는 정보 강조에만
- 모션은 선형 와이프·정확한 슬라이드, 탄성 모션 금지

주의할 점:

- 회색 계열 텍스트 남용 시 대비 부족
- 좁은 컬럼·큰 글자 대비가 모바일에서 깨지기 쉬움 — 반응형 그리드 재설계 필요

출처:

- [daisyUI Trends — Swiss Style](https://trends.daisyui.com/trend/swiss-style/)
- [Swiss National Library — The International Style 1950–1970](https://www.nb.admin.ch/en/the-international-style-1950-1970)

### 멤피스 디자인

Memphis Design

분류: 1980s 원류, 2010년대~ 리바이벌 / 랜딩·마케팅 / 포트폴리오·브랜드

1981년 밀라노 멤피스 그룹에서 유래한 원색·파스텔 기하 도형, 지그재그·도트·테라초 패턴, 굵은 검정 포인트, 의도된 불균형의 유쾌한 스타일. 에너지 넘치고 장난기 있는 인상.

언제 쓰나: 크리에이티브 에이전시·이벤트·교육·개인 브랜드·랜딩 페이지. 장시간 읽기·업무 화면에는 산만하다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기, 업무 도구·SaaS

라벨 근거: when이 크리에이티브 브랜드·랜딩에 맞고 장시간 읽기·업무 화면에는 산만하다고 적었다.

구현 요령:

- 장식 도형은 SVG로 콘텐츠 그리드 바깥 여백에 흩뿌리고, 텍스트 영역은 평탄하게 비워둔다
- 팔레트: 코발트/레드 primary + 옐로·핑크·라벤더 secondary + 웜화이트 배경
- 도형에는 두꺼운 플랫 아웃라인
- 제목은 Bungee·Fredoka 같은 두툼한 지오메트릭, 본문은 차분한 산세리프
- 모션은 튀고 돌다가 멈춘다

주의할 점:

- 패턴이 텍스트 뒤로 지나가면 판독성 저하
- 움직이는 장식 도형 — prefers-reduced-motion 대응 필요

출처:

- [daisyUI Trends — Memphis Design](https://trends.daisyui.com/trend/memphis-design/)
- [Memphis Milano — History](https://memphis.it/en/history/)

### 코퍼레이트 멤피스 (플랫 벡터 일러스트)

Corporate Memphis / Alegria

분류: 2017~2022 전성 / 업무 도구·SaaS / 처음 쓰는 사용자

과장된 팔다리와 단순화된 얼굴의 플랫 벡터 인물, 밝은 단색과 기하 배경으로 이뤄진 일러스트 스타일. Facebook의 2017년 Alegria 시스템(BUCK 제작)이 대표하며, 2010년대 후반 SaaS·핀테크 온보딩을 휩쓸었다. 친근하지만 몰개성하다는 비판도 받는다.

언제 쓰나: SaaS 온보딩·설명 일러스트·빈 상태·HR·서비스 브랜드. 차별화가 중요한 브랜드라면 이미 너무 흔해 피하거나 변주한다.

어울리는 상황: 업무 도구·SaaS, 처음 쓰는 사용자

맞지 않는 상황: 포트폴리오·브랜드

라벨 근거: when이 SaaS 온보딩·빈 상태 일러스트에 쓰이고 차별화가 중요한 브랜드는 이미 흔해 피하라고 적었다.

구현 요령:

- 일러스트 1장=1개 개념, 작은 비네트를 재사용
- 브랜드 primary + 부드러운 보조 fill, 연한 크림 배경
- 피부색·의상 색을 다양하고 분명히 구분(포용성)
- SVG로 내보내 색 토큰으로 테마 전환

주의할 점:

- 일러스트가 워크플로와 경쟁하지 않도록 저~중밀도 유지
- 장식 일러스트는 alt="" 처리, 의미 있는 경우만 대체 텍스트

예시:

- [BUCK — Facebook Alegria](https://buck.co/work/facebook-alegria)

출처:

- [daisyUI Trends — Corporate Memphis](https://trends.daisyui.com/trend/corporate-memphis/)
- [Wikipedia — Corporate Memphis](https://en.wikipedia.org/wiki/Corporate_Memphis)

### Y2K 미학

Y2K Aesthetic

분류: 1997~2001 원류, 2019~ 리바이벌 / 포트폴리오·브랜드 / 소셜·채팅 / 랜딩·마케팅

밀레니엄 전환기의 디지털 낙관주의 — 크롬 그라디언트, 반투명 플라스틱, 버블 레터링, 렌즈 플레어, 휴대 기기 모티프. 2010년대 후반부터 패션·음악·Z세대 브랜드를 중심으로 부활했다.

언제 쓰나: 패션·뷰티·음악·소셜·청소년 브랜드, 캠페인 페이지. 신뢰·전문성이 핵심인 제품에는 맞지 않는다.

어울리는 상황: 포트폴리오·브랜드, 소셜·채팅, 랜딩·마케팅

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 패션·소셜·청소년 브랜드와 캠페인 페이지에 맞고 신뢰가 핵심인 제품에는 맞지 않는다고 적었다.

구현 요령:

- 팔레트: 실버·아이스블루·핫핑크·라임 + 반투명 화이트
- 크롬 질감은 linear-gradient 다중 스톱(흰-회-흰-진회)으로 근사
- 캡슐·크롬 별·라운드 기기 셸 형태, radius 1~2rem
- 디스플레이 서체(Audiowide·Michroma·Zen Dots)는 짧은 제목에만, 본문은 깔끔한 산세리프

주의할 점:

- 메탈릭·반투명 면 위 텍스트 대비 저하
- 반짝임·플레어 애니메이션 과다 — 모션 민감 사용자 고려

출처:

- [daisyUI Trends — Y2K](https://trends.daisyui.com/trend/y2k/)
- [CARI — Y2K Aesthetic](https://cari.institute/aesthetics/y2k-aesthetic)
- [Figma — Web design trends (Y2K·채도 높은 컬러 귀환)](https://www.figma.com/resource-library/web-design-trends/)

### 프루티거 에어로

Frutiger Aero

분류: 2005~2013 원류, 2022~ 향수 붐 / 랜딩·마케팅 / 포트폴리오·브랜드

하늘·잔디·물방울·버블과 광택 젤 버튼, 유리 오브로 표현된 2005~2013년경의 밝고 낙관적인 기술 미학(Windows Vista/7, 초기 아이폰 시절). 2017년에 이름 붙은 회고적 레이블로, Z세대 향수 콘텐츠로 다시 인기를 얻었다.

언제 쓰나: 향수 마케팅, 음악·게임·이벤트, 레트로 테마 스킨. 일반 제품 UI의 기본 스타일로는 과하다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 향수 마케팅·이벤트에 맞고 일반 제품 UI의 기본 스타일로는 과하다고 적었다.

구현 요령:

- 팔레트: 스카이블루·그래스그린·아쿠아·화이트·써니옐로
- 젤 버튼: 위쪽 하이라이트 linear-gradient(rgb(255 255 255/.8), transparent 50%) 오버레이 + 부드러운 그림자
- radius 1~2rem, 소프트 베벨
- 본문은 진한 색 휴머니스트 산세리프로 대비 확보

주의할 점:

- 광택 배경 위 판독성 저하
- 고해상 자연 사진 배경 — 이미지 최적화 필요

출처:

- [daisyUI Trends — Frutiger Aero](https://trends.daisyui.com/trend/frutiger-aero/)
- [CARI — Frutiger Aero](https://cari.institute/aesthetics/frutiger-aero)

### 픽셀 아트·레트로 게임 UI

Pixel Art / Retro Pixel UI

분류: 1980s 원류, 2023~ 노스탤지어 트렌드 / 포트폴리오·브랜드 / 랜딩·마케팅

저해상도 그래픽, 제한 팔레트, 비트맵 아이콘·서체, 계단식 외곽선으로 구성한 게임풍 인터페이스. 90년대 웹 커서·픽셀 요소 같은 '노스탤직 웹 디자인'의 일부로 2026 트렌드 보고서에도 등장한다.

언제 쓰나: 게임·인디 프로젝트·개발자 개인 사이트·이벤트성 마이크로사이트. 긴 본문·데이터 밀집 화면엔 부적합.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 콘텐츠·읽기, 정보 밀도 높음

라벨 근거: when이 게임·개인 사이트·이벤트 마이크로사이트에 맞고 긴 본문·데이터 밀집 화면에는 부적합하다고 적었다.

구현 요령:

- image-rendering: pixelated 로 확대 시 보간 제거, 정수 배율(2x·3x)로만 스케일
- radius 0, 테두리는 box-shadow 계단 또는 border-image로 픽셀 테두리
- Press Start 2P·Silkscreen 같은 비트맵 서체는 짧은 레이블에만, 정수 px 크기
- 애니메이션은 steps() 타이밍 함수로 프레임 단위

주의할 점:

- 전부 대문자 아케이드 서체는 판독성 낮음 — 본문 금지
- 아이콘에 충분한 셀 수가 없으면 인식 불가

예시:

- [90s Cursor Effects (IONOS 사례)](https://cursoreffects.com/)

출처:

- [daisyUI Trends — Pixel Art](https://trends.daisyui.com/trend/pixel-art/)
- [IONOS — Web design trends 2026 (Nostalgic web design)](https://www.ionos.com/digitalguide/websites/web-design/webdesign-trends/)

### 레트로 퓨처리즘

Retro-Futurism

분류: 1980s 명명, 2024~ 재유행 / 랜딩·마케팅 / 포트폴리오·브랜드

과거가 상상한 미래 — 빈티지 기술, 스페이스 에이지 형태(포트홀·레이더 원·로켓 핀), 크롬, 시대 서체를 재조합한 스타일. 네온 액센트·크롬·픽셀 아트와 함께 Figma 트렌드 목록에도 올랐다.

언제 쓰나: 엔터테인먼트·게임·기술 캠페인·전시·실험적 제품 런칭. 일상 업무 앱에는 과하다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 캠페인·실험적 제품 런칭에 맞고 일상 업무 앱에는 과하다고 적었다.

구현 요령:

- 팔레트: 크림·오렌지·틸·아보카도·스페이스 블랙 + 발광 액센트
- 원형 다이얼·캡슐 창 형태 컴포넌트, radius 0.75~1.5rem
- 디스플레이(Orbitron·Michroma)는 제목에만, 본문은 산세리프/모노
- 아날로그 다이얼 회전·기계식 리빌 모션

주의할 점:

- 크림·회색·크롬 면 위 텍스트 대비 검증 필요
- 콘셉트가 강해 내비게이션 관례를 깨기 쉬움

출처:

- [daisyUI Trends — Retro-Futurism](https://trends.daisyui.com/trend/retro-futurism/)
- [Figma — Web design trends (Retrofuturism)](https://www.figma.com/resource-library/web-design-trends/)

### 맥시멀리즘

Maximalism

분류: 2019~ 부활, 2024~2026 지속 / 포트폴리오·브랜드 / 랜딩·마케팅

표현적 타이포, 강렬한 색, 겹친 이미지·패턴·장식을 빽빽하게 쌓되 하나의 초점 위계는 유지하는 스타일. 제한적인 미니멀리즘에 대한 반동으로 2020년대 다시 부상했다. 풍성하고 개성 강한 인상.

언제 쓰나: 패션·음악·식음료·엔터테인먼트 브랜드, 캠페인. 정보 탐색·거래 플로우(결제·폼)에는 조용한 구역을 따로 둔다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 예약·거래 흐름

라벨 근거: when이 패션·엔터테인먼트 브랜드 캠페인에 맞고 결제·폼 같은 거래 플로우에는 조용한 구역을 따로 두라고 적었다.

구현 요령:

- 레이어는 z-index·CSS Grid 겹침(grid-area 공유)으로 구성
- 반복 액센트 1개 + 대조 1개로 혼돈 속 일관성 유지
- 버튼·가격·폼 주변에는 장식 없는 여백 확보
- 애니메이션은 선택된 레이어만 묶어서, 나머지는 정지

주의할 점:

- 겹침마다 텍스트 대비 검사 필수
- 장식 서체로 필수 안내문 금지
- 이미지 다수 — LCP·용량 관리(AVIF, lazy-loading)

출처:

- [daisyUI Trends — Maximalism](https://trends.daisyui.com/trend/maximalism/)
- [Figma — Web design trends (Maximalism)](https://www.figma.com/resource-library/web-design-trends/)

### 에디토리얼 디자인

Editorial Design

분류: 상시, 2023~ 커머스·SaaS 브랜드 페이지로 확산 / 콘텐츠·읽기 / 포트폴리오·브랜드 / 커머스

잡지에서 온 강한 타이포그래피, 아트 디렉팅된 사진, 다단 컬럼, 캡션·풀쿼트, 의도된 페이싱(빽빽한 읽기와 이미지 쉼의 교차). 라운드 카드 대신 헤어라인 구분선과 이미지 프레임을 쓴다. 고급스럽고 이야기가 있는 인상.

언제 쓰나: 출판·매거진·패션·문화기관·포트폴리오·프리미엄 커머스의 스토리 페이지. 반복 작업형 대시보드에는 맞지 않는다.

어울리는 상황: 콘텐츠·읽기, 포트폴리오·브랜드, 커머스

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 매거진·포트폴리오·프리미엄 커머스 스토리 페이지에 맞고 반복 작업형 대시보드에는 맞지 않는다고 적었다.

구현 요령:

- 디스플레이 세리프(Playfair Display·Newsreader 등)+절제된 산세리프 페어링
- headline-deck-body-caption 4단 위계, 본문 줄 길이 60~75자(max-width: 65ch), line-height 1.5~1.7
- radius 0~0.25rem, 1px 헤어라인 rule
- 이미지 크롭을 그리드에 맞추고 object-fit: cover + art direction(<picture>)

주의할 점:

- 얇은 세리프를 작은 크기·저대비로 쓰면 화면 판독성 저하
- 다단 컬럼은 모바일에서 1단으로 접는다

출처:

- [daisyUI Trends — Editorial Design](https://trends.daisyui.com/trend/editorial-design/)

### 키네틱 타이포그래피

Kinetic Typography

분류: 2020~, 2026 트렌드 / 랜딩·마케팅 / 포트폴리오·브랜드

글자가 위치·크기·굵기·형태·리듬을 바꾸며 움직여 어조를 전하고 시선을 이끄는 기법. 가변 폰트 축 애니메이션과 스크롤 연동으로 웹에서 일반화됐고 2026 트렌드 목록에 반복 등장한다.

언제 쓰나: 음악·엔터테인먼트·제품 런칭·스토리텔링 히어로. 본문·내비게이션·폼 텍스트는 고정해야 한다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 런칭·스토리텔링 히어로에 쓰고 본문 텍스트는 고정하라고 적었고, pitfalls가 판독성 부담을 경고한다.

구현 요령:

- 가변 폰트(Roboto Flex·Recursive 등)의 wght/wdth 축을 font-variation-settings로 transition
- 모션 한 박자에 한 구절, 읽을 수 있는 정지(hold) 시간 확보
- 배경 이미지는 활성 텍스트를 가리지 않는 레이어로
- @media (prefers-reduced-motion: reduce)에서 완전한 정적 상태 제공

주의할 점:

- 움직이는 텍스트는 판독성·전정기관 장애 사용자에게 부담 — 정지 대안 필수
- 레이아웃 이동을 유발하는 애니메이션은 CLS·성능 저하(transform 위주로)

예시:

- [Dillinger.tv (DesignRush 사례)](https://www.dillinger.tv/directors/grant-heslov)

출처:

- [daisyUI Trends — Kinetic Typography](https://trends.daisyui.com/trend/kinetic-typography/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)

### 모노크롬·듀오톤

Monochrome / Duotone UI

분류: 상시 / 콘텐츠·읽기 / 포트폴리오·브랜드

한 가지 색상(또는 뉴트럴 계열)만으로 톤·크기·질감·대비의 차이로 위계를 만드는 제약형 스타일. 이미지도 흑백·듀오톤·단색 잉크로 통일해 강한 아트 디렉션을 준다.

언제 쓰나: 에디토리얼·럭셔리·포트폴리오·집중 도구. 상태(성공/오류) 구분이 많은 앱에서는 의미 색을 최소한 별도로 둔다.

어울리는 상황: 콘텐츠·읽기, 포트폴리오·브랜드

라벨 근거: when이 에디토리얼·럭셔리·포트폴리오·집중 도구를 든다.

구현 요령:

- 한 색상의 명도 단계 5~9개를 토큰화(OKLCH로 L만 변화시키면 균일)
- 듀오톤 이미지: filter: grayscale(1) + mix-blend-mode: multiply/screen 색 레이어, 또는 SVG feColorMatrix
- 인접 역할 간 대비 기준(텍스트 4.5:1, UI 3:1)을 명시적으로 지킨다
- 미세 노이즈로 단조로움 완화

주의할 점:

- 상태를 색으로만 구분 불가 — 아이콘·텍스트 병행
- 톤 간격이 좁으면 저시력 사용자에게 경계가 사라짐

출처:

- [daisyUI Trends — Monochrome UI](https://trends.daisyui.com/trend/monochrome-ui/)

### 다크 UI

Dark Mode / Dark UI

분류: 2019~ 표준화, 2026 소프트 다크 / 개발자 도구·문서 / 반복 사용(숙련)

어두운 배경에 밝은 전경을 두는 테마. OLED 배터리 절약과 몰입감, 야간 사용 편의 때문에 표준 옵션이 됐다. 2026년에는 순수 검정 대신 소프트 블랙·차콜과 적응형 대비가 언급된다.

언제 쓰나: 미디어·개발 도구·장시간 세션 앱, 사용자 선택 옵션으로 제공. NN/g: 정상 시력 사용자에게는 라이트 모드가 판독 성능이 더 좋으므로 일반 대상 기본값을 다크로 강제하지 않는다.

어울리는 상황: 개발자 도구·문서, 반복 사용(숙련)

라벨 근거: when이 미디어·개발 도구·장시간 세션 앱을 들고, 일반 대상 기본값으로 강제하지 말라고 적었다.

구현 요령:

- :root { color-scheme: light dark; } + color: light-dark(#111, #eee) (Baseline 2024)
- 배경은 #000 대신 #0f1115~#1c1c1e 같은 소프트 블랙, 엘리베이션이 높을수록 표면을 밝게
- 순백 텍스트 대신 약 87~92% 밝기 — 번짐(halation) 감소
- 채도 높은 브랜드색은 다크용으로 명도↑·채도↓ 변형 토큰
- OS 설정(prefers-color-scheme)을 따르고 전 화면에 일관 적용

주의할 점:

- 작은 글씨일수록 라이트 모드 대비 판독 성능 저하(NN/g)
- 다크에서 그림자가 보이지 않아 깊이 표현 실패 — 표면 명도로 대체

예시:

- [Webflow University (DesignRush 사례)](https://university.webflow.com)

출처:

- [NN/g — Dark Mode vs. Light Mode](https://www.nngroup.com/articles/dark-mode/)
- [web.dev — light-dark()](https://web.dev/articles/light-dark)
- [Tubik — UI design trends 2026 (soft dark)](https://blog.tubikstudio.com/ui-design-trends-2026)

### 홀로그래픽·이리데센트

Holographic / Iridescent UI

분류: 2018~ 명명, 2024~ 크롬·Y2K와 함께 / 랜딩·마케팅 / 포트폴리오·브랜드

각도에 따라 색이 바뀌는 무지개빛 진주 광택, 회절 하이라이트, 포일 질감을 애니메이션 그라디언트로 흉내 내는 스타일. 미래적이고 프리미엄한 인상이다.

언제 쓰나: 히어로 오브젝트·배지·멤버십 카드·NFT/크립토·뷰티·음악. 모든 컴포넌트에 바르면 싸구려처럼 보인다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 히어로 오브젝트·멤버십 카드·뷰티·음악 브랜드에 포인트로 쓰라고 적었다.

구현 요령:

- conic-gradient(시안·바이올렛·로즈·라임)를 background-clip: text 또는 배지 fill로
- 포인터 각도·스크롤 위치에 연동한 느린 hue shift(@property로 각도 변수 애니메이션)
- 다크/뉴트럴 바탕에서 포일은 히어로·디바이더 등 일부에만
- 무지개 처리는 큰 글자에만

주의할 점:

- 색이 변하는 면 위 텍스트 대비 불안정
- 상시 hue cycling은 산만·모션 민감 — 느리게, reduced-motion 대응

출처:

- [daisyUI Trends — Holographic / Iridescent UI](https://trends.daisyui.com/trend/holographic-iridescent-ui/)

### 크롬·리퀴드 메탈

Chrome / Liquid Metal

분류: 2021~ / 랜딩·마케팅 / 포트폴리오·브랜드

거울 같은 금속 표면, 녹아내리는 듯한 형태, 날카로운 스페큘러 하이라이트를 어두운 배경 위 하나의 큰 오브젝트나 워드마크에 집중시키는 시네마틱 스타일. 2020년대 3D 툴이 쓰기 쉬워지면서 부활했다.

언제 쓰나: 자동차·패션·음악·게이밍·럭셔리 테크 캠페인. 정보형 콘텐츠는 차분한 다크 패널로 분리한다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 럭셔리 테크 캠페인에 맞고 정보형 콘텐츠는 차분한 패널로 분리하라고 적었다.

구현 요령:

- 크롬 텍스트: linear-gradient(#fff 0%, #9aa 45%, #222 50%, #ddd 100%) + background-clip: text — 헤드라인 크기에서만
- 그래파이트→니어블랙→블랙 표면 3단 + 핫 액센트 1개
- 3D 오브젝트는 Spline/Three.js, 정지 폴백 이미지 제공
- 무겁고 느린 회전 모션

주의할 점:

- 다크+고대비 하이라이트 사이 본문 텍스트 대비 검증
- WebGL 3D는 저사양 기기 성능·배터리 비용

출처:

- [daisyUI Trends — Chrome / Liquid Metal](https://trends.daisyui.com/trend/chrome-liquid-metal/)

### 데이터 밀집 유틸리티 UI

Data-Dense Utilitarian UI

분류: 1970s~ 상시, 2024~ 개발자 도구 붐 / 대시보드·데이터 / 개발자 도구·문서 / 업무 도구·SaaS / 정보 밀도 높음 / 반복 사용(숙련)

관제실·금융 터미널·엔터프라이즈 도구 계보의 실용 스타일. 촘촘한 간격, 빽빽한 표, 정렬된 숫자, 보이는 그리드라인, 절제된 팔레트로 여러 변수를 한 번에 보여준다. 요소 수를 줄이는 대신 정렬·타이포·상태 표시를 다듬는다.

언제 쓰나: 개발자 도구·운영·분석·트레이딩·물류·사내 시스템. 소비자용 첫 방문 경험에는 위압적이다.

어울리는 상황: 대시보드·데이터, 개발자 도구·문서, 업무 도구·SaaS, 정보 밀도 높음, 반복 사용(숙련)

맞지 않는 상황: 처음 쓰는 사용자

라벨 근거: when이 개발자 도구·운영·분석·사내 시스템에 맞고 소비자의 첫 방문 경험에는 위압적이라고 적었다.

구현 요령:

- 간격 4/8px 단위, 행 높이 28~32px, radius 2~4px
- 숫자는 font-variant-numeric: tabular-nums 로 자릿수 정렬, 값은 모노/표 숫자 서체
- sticky 헤더·리사이즈 가능한 패널·고정 필터
- 채도 높은 색은 상태·임계값 예외에만

주의할 점:

- 지표를 색으로만 인코딩 금지
- 작은 행·sm 컨트롤은 터치 타깃(24×24px, WCAG 2.5.8) 미달 위험

출처:

- [daisyUI Trends — Data-Dense Utilitarian UI](https://trends.daisyui.com/trend/data-dense-utilitarian-ui/)

### 터미널·CLI 룩

Terminal / CLI UI

분류: 상시, 2023~ AI·개발자 도구에서 확산 / 개발자 도구·문서

모노스페이스 서체, 명령 프롬프트, 형광(phosphor) 녹색·앰버, 커서 깜빡임, 로그 스트림으로 구성한 텍스트 우선 스타일. 개발자 제품·보안 도구·기술 포트폴리오에서 정체성을 드러낸다.

언제 쓰나: 개발자 대상 제품 랜딩, CLI 도구 문서, 해커톤·게임. 비개발자 대상 서비스에선 진입 장벽.

어울리는 상황: 개발자 도구·문서

라벨 근거: when이 개발자 대상 제품 랜딩과 CLI 도구 문서에 맞고 비개발자 서비스에서는 진입 장벽이라고 적었다.

구현 요령:

- 한 가지 모노 서체(JetBrains Mono 등), 색·굵기만으로 구문 구분
- 니어블랙 배경 + phosphor 1색 + 절제된 시안, ANSI식 오류/경고 색
- radius 0, 1px 테두리·대괄호·rule
- 모션은 커서 깜빡임·타이핑 인트로 정도

주의할 점:

- 커서 깜빡임·타이핑 효과는 reduced-motion에서 정지
- 녹색-on-검정 저채도 변형은 대비 미달 가능

출처:

- [daisyUI Trends — Terminal / CLI UI](https://trends.daisyui.com/trend/terminal-cli-ui/)

### 핸드드로잉·휴먼 스크리블

Hand-Drawn UI / Human Scribble

분류: 상시, 2025~ 재부상 / 포트폴리오·브랜드

고르지 않은 선, 스케치 아이콘, 손글씨 주석, 종이 질감으로 사람의 손길을 보여주는 스타일. AI 생성물이 넘치는 2026년에 '사람이 만든' 신호로 다시 주목받는다.

언제 쓰나: 교육·저널링·크리에이티브 도구·키즈·개인 브랜드·친근한 식음료 브랜드. 정밀함·신뢰가 핵심인 화면엔 포인트로만.

어울리는 상황: 포트폴리오·브랜드

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 교육·크리에이티브 도구·개인 브랜드에 맞고 정밀함·신뢰가 핵심인 화면에는 포인트로만 쓰라고 적었다.

구현 요령:

- 밑줄·동그라미·화살표를 SVG path로 만들고 stroke-dasharray/offset으로 그려지는 애니메이션
- 손글씨 서체(Caveat·Patrick Hand)는 제목·주석에만, 본문은 깔끔한 서체
- 종이 질감은 미세 노이즈 배경
- 주석이 레이블·인터랙티브 타깃을 가로지르지 않게

주의할 점:

- 불규칙한 글자를 작은 크기로 쓰면 판독 불가
- 장식 SVG는 aria-hidden 처리

예시:

- [Oatly (DesignRush 'Human Scribble' 사례)](https://www.oatly.com/)

출처:

- [daisyUI Trends — Hand-Drawn UI](https://trends.daisyui.com/trend/hand-drawn-ui/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)

### 스크랩북·스티커·콜라주

Scrapbook / Sticker / Collage

분류: 2023~2026 / 소셜·채팅 / 포트폴리오·브랜드

스티커, 마스킹 테이프, 즉석 사진, 찢긴 메모, 도장을 콘텐츠 주변에 겹쳐 개인이 직접 꾸민 다이어리·핀보드처럼 보이게 하는 스타일. 아날로그의 촉감과 수공예 감성을 준다.

언제 쓰나: 소셜·청소년 브랜드·저널링·크리에이터 도구·이벤트·커뮤니티, 뷰티·푸드 개인 브랜드. 데이터·업무 화면엔 부적합.

어울리는 상황: 소셜·채팅, 포트폴리오·브랜드

맞지 않는 상황: 대시보드·데이터, 업무 도구·SaaS

라벨 근거: when이 소셜·커뮤니티·크리에이터 도구에 맞고 데이터·업무 화면에는 부적합하다고 적었다.

구현 요령:

- 요소마다 transform: rotate(-3deg~3deg)로 불규칙성, 단 스캔 순서는 유지
- 다이컷 스티커: filter: drop-shadow로 외곽 흰 테두리+그림자
- 테이프·종이 질감 PNG/SVG는 콘텐츠 위가 아니라 주변에
- 손글씨는 주석·이름에만, 긴 글은 산세리프/세리프

주의할 점:

- 질감·겹침 배경 위 텍스트 대비 저하
- 장식 이미지 다수로 용량 증가

예시:

- [La Palatine (Figma 'Collage' 사례)](https://www.ensemblelapalatine.com/)

출처:

- [daisyUI Trends — Scrapbook / Sticker UI](https://trends.daisyui.com/trend/scrapbook-sticker-ui/)
- [GoDaddy — Web design trends (Retro Scrapbook)](https://www.godaddy.com/resources/skills/web-design-trends)
- [Figma — Web design trends (Collage)](https://www.figma.com/resource-library/web-design-trends/)

### 오가닉·블롭 셰이프

Organic / Blob Design

분류: 2018~ / 포트폴리오·브랜드 / 처음 쓰는 사용자

딱딱한 기하 대신 유동적이고 불규칙한 블롭, 곡선 컨테이너, 느슨하게 겹친 섹션을 쓰는 스타일. 부드럽고 친근하며 자연스러운 인상을 준다.

언제 쓰나: 웰니스·라이프스타일·크리에이티브 도구·온보딩·친근한 테크 브랜드. 정보 밀도가 높은 화면은 곡선 안에 텍스트를 넣기 어렵다.

어울리는 상황: 포트폴리오·브랜드, 처음 쓰는 사용자

맞지 않는 상황: 정보 밀도 높음

라벨 근거: when이 라이프스타일 브랜드와 온보딩에 맞고 정보 밀도가 높은 화면은 곡선 안에 텍스트를 넣기 어렵다고 적었다.

구현 요령:

- 블롭: SVG path 또는 border-radius 8값(예: 60% 40% 30% 70% / 60% 30% 70% 40%)
- 섹션 경계를 SVG 웨이브 디바이더로
- 느린 모핑(border-radius transition, 10s 이상)
- 텍스트는 곡선이 아닌 평탄한 영역에, 타깃 크기는 일정하게

주의할 점:

- 블롭 끝부분 좁은 곳에 긴 텍스트 금지
- 상시 모핑 애니메이션은 reduced-motion 대응

출처:

- [daisyUI Trends — Organic / Blob Design](https://trends.daisyui.com/trend/organic-blob-design/)
- [Hostinger — Web design trends (Abstract and organic shapes)](https://www.hostinger.com/uk/tutorials/web-design-trends/)

### 콰이어트 럭셔리

Quiet Luxury

분류: 2023~ / 포트폴리오·브랜드 / 커머스

아이보리·스톤·토프·잉크의 절제된 팔레트, 세련된 세리프, 넓은 여백, 느린 페이드, 헤어라인 디테일로 고급스러움을 '말하지 않고' 드러내는 스타일. 2023년 패션에서 시작해 브랜딩·UI로 번졌다.

언제 쓰나: 럭셔리·호스피탈리티·인테리어·프리미엄 D2C. 전환율·정보량이 중요한 대량 커머스엔 지나치게 조용할 수 있다.

어울리는 상황: 포트폴리오·브랜드, 커머스

라벨 근거: when이 럭셔리·프리미엄 D2C에 맞다고 하면서 대량 커머스에는 지나치게 조용할 수 있다고 적었다.

구현 요령:

- 팔레트: 웜 아이보리 배경 + 딥브라운/네이비 primary + 무광 브라스 액센트
- radius 0~0.25rem, 1px 헤어라인 테두리
- 모듈 수 적게, 부가 스펙은 점진적 공개로
- 모션은 짧은 거리의 느린 fade(300~600ms), 바운스 금지

주의할 점:

- 뮤트 뉴트럴 위 얇은 서체는 대비 미달 위험

출처:

- [daisyUI Trends — Quiet Luxury](https://trends.daisyui.com/trend/quiet-luxury/)
- [GoDaddy — Web design trends (Floating Minimalism)](https://www.godaddy.com/resources/skills/web-design-trends)

### 일본식 미니멀리즘

Japanese Minimalism (Ma)

분류: 상시 / 포트폴리오·브랜드 / 커머스

절제된 축소, 차분한 뉴트럴(화지·먹·인디고·삼나무), 정밀한 간격, 의미 있는 빈 공간 '마(間)'로 조용한 명료함을 만드는 스타일. 한 번에 하나의 대상·행동만 보여주는 저밀도가 특징이다.

언제 쓰나: 웰니스·호스피탈리티·건축·생산성·프리미엄 커머스. (주의: 실제 일본 상업 웹은 정보 밀도가 높은 경우가 많아, 이 스타일은 외부에서 붙인 포괄적인 이름이다.)

어울리는 상황: 포트폴리오·브랜드, 커머스

맞지 않는 상황: 정보 밀도 높음

라벨 근거: when이 호스피탈리티·프리미엄 커머스를 들고, pitfalls가 과한 저밀도는 정보 탐색 비용을 늘린다고 적었다.

구현 요령:

- 비대칭 균형 + 모듈 간격, 영역 사이 명확한 경계(threshold)
- radius 0~0.25rem, 얇은 rule·정확한 사각/원
- Noto Serif JP·Zen Old Mincho 같은 명조 + 고딕 페어링
- 느린 슬라이드·정확한 fade, 분명한 멈춤

주의할 점:

- 연한 뉴트럴 배경·얇은 선은 대비 검증 필요
- 과한 저밀도는 정보 탐색 비용 증가

출처:

- [daisyUI Trends — Japanese Minimalism](https://trends.daisyui.com/trend/japanese-minimalism/)

### 로우폴리·아이소메트릭 3D

Low-Poly / Isometric 3D

분류: 2010s 리바이벌, 2024~ 3D 트렌드와 함께 / 포트폴리오·브랜드 / 랜딩·마케팅

면이 드러나는 다각형 모델, 단순화된 셰이딩, 각진 실루엣으로 가볍게 표현한 3D. 아이소메트릭 일러스트와 함께 데이터 스토리·교육·게임 화면에서 공간감을 경제적으로 준다.

언제 쓰나: 게임·데이터 스토리·교육 도구·실험적 포트폴리오·가벼운 3D. 사실적 제품 시각화가 필요하면 고품질 렌더가 낫다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

라벨 근거: when이 데이터 스토리·교육 도구·실험적 포트폴리오를 든다.

구현 요령:

- 면별 밝음/중간/그림자 3톤 플랫 셰이딩 — 부드러운 그라디언트는 면 구조를 지움
- 아이소메트릭은 30° 축(transform: rotateX(60deg) rotateZ(45deg))이나 일러스트 툴의 iso 그리드
- 3D는 glTF + 압축(Draco), 화면 밖이면 렌더 중지
- 작은 텍스트에는 각진 처리 금지

주의할 점:

- WebGL 장면의 초기 로딩·저사양 성능
- 회전 모션은 reduced-motion 대응

출처:

- [daisyUI Trends — Low-Poly UI](https://trends.daisyui.com/trend/low-poly-ui/)
- [Figma — Web design trends (3D and immersive elements)](https://www.figma.com/resource-library/web-design-trends/)

### 스페이셜 UI

Spatial UI

분류: 2023~ / 포트폴리오·브랜드 / 랜딩·마케팅

떠 있는 둥근 패널, 볼륨감 있는 버튼, 포커스 헤일로, 시선·제스처 조작을 전제로 한 깊이 인식형 인터페이스. visionOS(2023~2024) 이후 반투명 유리 패널 언어가 2D 웹·앱에도 역수입됐다.

언제 쓰나: AR/VR/MR·공간 컴퓨팅·몰입형 협업. 2D 제품에서는 '떠 있는 패널' 룩을 빌려오는 정도로.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

라벨 근거: when이 공간 컴퓨팅용이고 2D 제품에서는 떠 있는 패널 룩만 빌리라고 적어, 브랜드·캠페인 표현으로 좁혔다.

구현 요령:

- 패널은 반투명 유리 + 라운드 0.75~1.5rem, 패널당 콘텐츠는 적게
- 포커스 시 은은한 헤일로·약간의 scale(1.02~1.05)
- 시선·제스처 타깃은 크게(visionOS 기준 최소 60pt 수준)
- 텍스트 크기는 시야각 기준으로, 먼 곡면에 긴 문단 금지

주의할 점:

- 반투명 패널 위 텍스트 대비
- 카메라 기준으로 흔들리는 모션은 멀미 유발 — 월드 고정

출처:

- [daisyUI Trends — Spatial UI](https://trends.daisyui.com/trend/spatial-ui/)
- [Apple HIG — Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout/)
- [NN/g — Glassmorphism (Vision Pro 사례)](https://www.nngroup.com/articles/glassmorphism/)


## 최신 트렌드(2024~2026) (14개)

### Apple 리퀴드 글래스

Apple Liquid Glass

분류: 2025~ 최신 / 모바일 앱 / 터치 우선

WWDC25(2025)에 발표된 iOS/iPadOS/macOS 26의 새 동적 재질. 유리의 굴절·반사 같은 광학 성질과 유동적 변형을 결합해, 콘텐츠 위에 떠 있는 '기능 레이어'(탭바·툴바·사이드바·컨트롤)를 이룬다. 버튼이 메뉴로 녹아들듯 변형되고 앱 아이콘도 레이어형으로 바뀌었다.

언제 쓰나: Apple 플랫폼 네이티브 앱은 표준 컴포넌트로 자동 채택. 웹에서는 내비게이션·플로팅 컨트롤 같은 소수 요소의 '분위기'를 빌리는 정도로. 콘텐츠 영역·본문 배경으로는 쓰지 않는다.

어울리는 상황: 모바일 앱, 터치 우선

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 Apple 플랫폼 네이티브 앱의 표준 컴포넌트이고 콘텐츠 영역·본문 배경으로는 쓰지 말라고 적었다.

구현 요령:

- 네이티브: 표준 SwiftUI/UIKit 컴포넌트 사용, 커스텀은 .glassEffect(_:in:)·GlassEffectContainer로 묶어 렌더 성능 최적화
- 커스텀 바 배경을 제거하고 scroll edge effect로 아래로 스크롤되는 콘텐츠 위 가독성 확보
- 글래스는 가장 중요한 기능 요소에만, 글래스 위에 글래스 겹치지 않기
- 웹 근사: backdrop-filter: blur() saturate() + SVG feDisplacementMap 굴절 + 하이라이트/섀도 레이어(Safari 등 브라우저 지원 제한 확인)
- 투명도 줄이기·대비 높이기·동작 줄이기 설정에서 테스트(웹: prefers-reduced-transparency·prefers-contrast)

주의할 점:

- NN/g 비판: 번잡한 이미지 위 반투명 컨트롤 대비 부족, 목적 없는 모션, 좁아진 탭 타깃, 위치가 바뀌는 컨트롤로 학습성 저하
- 배경에 따라 대비가 변해 WCAG 대비 판정 자체가 어려움 — Apple도 베타에서 불투명도·프로스트를 올림
- SVG 필터 기반 웹 구현은 비용이 크고 브라우저별 결과가 다름

예시:

- [Apple — Adopting Liquid Glass (공식 사례 이미지 포함)](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)

출처:

- [Apple Developer — Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)
- [Apple Developer — Liquid Glass overview](https://developer.apple.com/documentation/technologyoverviews/liquid-glass)
- [NN/g — Liquid Glass Is Cracked, and Usability Suffers in iOS 26](https://www.nngroup.com/articles/liquid-glass/)
- [CSS-Tricks — Getting Clarity on Apple's Liquid Glass](https://css-tricks.com/getting-clarity-on-apples-liquid-glass/)

### 머티리얼 3 익스프레시브

Material 3 Expressive

분류: 2025~ 최신 / 모바일 앱 / 소셜·채팅

2025년 5월 공개된 Material Design 업데이트. 색·모양·크기·모션·컨테인먼트를 대담하게 써서 감정적 반응과 핵심 요소 발견성을 높인다. Google은 46개 연구·1.8만 명 이상을 조사해 핵심 요소를 최대 4배 빨리 찾았고 18~24세 선호가 특히 높았다고 보고했다.

언제 쓰나: 소비자 앱, Android/Wear OS 앱, 브랜드 개성이 필요한 제품. 은행처럼 확립된 패턴이 중요한 맥락이나 기본 인터랙션 관례를 깨는 방식에는 부적합 — 차분한 버전을 선호하는 소수도 존재.

어울리는 상황: 모바일 앱, 소셜·채팅

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 소비자 앱·Android 앱에 맞고 은행처럼 확립된 패턴이 중요한 맥락에는 부적합하다고 적었다.

구현 요령:

- 핵심 액션을 크게·대비 색으로(예: 메일 Send 버튼 확대+secondary 컬러+키보드 위 배치)
- M3 Expressive 모양 라이브러리(35종 내외의 둥근·물결형 셰이프)와 셰이프 모핑을 강조 요소에만
- 스프링 기반 모션 토큰으로 반응성 있는 전환
- 플로팅 툴바·더 큰 버튼·새 진행 표시기 컴포넌트 사용
- 텍스트 레이블은 유지 — 레이블을 뺀 아이콘 버튼은 사용성 하락

주의할 점:

- 표현이 기본 기능을 앞설 수는 없다 — 익숙한 리스트·캐러셀 구조를 흩뜨리면 사용성 점수 하락
- 과한 색·모양 대비는 정보 위계를 오히려 흐림

출처:

- [Google Design — Expressive Material Design: Google Research](https://design.google/library/expressive-material-design-google-research)
- [Material Design — Building with M3 Expressive](https://m3.material.io/blog/building-with-m3-expressive)
- [Android Developers — Benefits of expressive design (Wear OS)](https://developer.android.com/design/ui/wear/guides/get-started/benefits)
- [Dezeen — Google ushers in age of expressive interfaces](https://www.dezeen.com/2025/05/28/google-ushers-in-age-of-expressive-interfaces-with-material-design-update/amp/)

### Linear 스타일 SaaS 룩

"Linear-style" SaaS Aesthetic

분류: 2021~, 2024~ SaaS 표준 룩 / 업무 도구·SaaS / 개발자 도구·문서 / 반복 사용(숙련)

Linear가 대표하는 개발자·SaaS 제품의 정제된 룩 — 절제된 색, 일관된 엘리베이션, 텍스트·아이콘 고대비, 콘텐츠를 방해하지 않는 '역 L자' 프레임(사이드바+헤더), 다크 기본에 미세한 글래스·그라디언트 광. 처음엔 눈에 띄지 않고 몇 분 써야 느껴지는 품질을 목표로 한다.

언제 쓰나: 생산성·개발자 도구·B2B SaaS 마케팅 사이트와 앱. 이미 너무 많이 복제돼 차별화가 필요하면 색·일러스트로 변주.

어울리는 상황: 업무 도구·SaaS, 개발자 도구·문서, 반복 사용(숙련)

라벨 근거: when이 생산성·개발자 도구·B2B SaaS를 들고, summary가 몇 분 써야 느껴지는 품질을 목표로 한다고 적었다.

구현 요령:

- LCH/OKLCH 같은 지각 균일 색 공간으로 테마 생성 — Linear는 테마 변수 98개를 base·accent·contrast 3개로 축소
- 패널·대화상자·모달 엘리베이션은 표면 명도 단계로 체계화
- Inter Display(제목)+Inter(본문), 작은 사이즈에서 아이콘·레이블 정렬을 픽셀 단위로
- 액센트 색 사용 최소화, contrast 변수로 고대비 테마 지원
- 마케팅 페이지: 다크 배경 + 1px 반투명 테두리 + 은은한 radial-gradient 광

주의할 점:

- 저대비 회색 텍스트를 '세련됨'으로 착각하기 쉬움 — 대비 검증
- 다크 위 미세 테두리만으로는 저시력 사용자가 경계를 못 봄

예시:

- [Linear](https://linear.app/)

출처:

- [Linear — How we redesigned the Linear UI](https://linear.app/now/how-we-redesigned-the-linear-ui)
- [LogRocket — What is glassmorphism? (Linear 사례)](https://blog.logrocket.com/ux-design/what-is-glassmorphism)

### AI 제품의 시각 언어

AI Product Visual Language

분류: 2023~ 최신 / AI 제품

AI 기능을 표시하는 반짝이(sparkles) 아이콘, 보라-파랑 그라디언트·글로우, 사이드 패널/오버레이형 코파일럿, 스트리밍 텍스트 같은 관습이 굳어지는 중이다. 2026년 흐름은 'AI는 오토파일럿이 아니라 코파일럿' — 원본 콘텐츠를 건드리지 않는 사이드 패널, 에이전트 체크포인트처럼 신뢰를 보이게 하는 방향이다.

언제 쓰나: AI 기능을 기존 제품에 넣을 때 진입점·생성 결과를 구분 표시해야 할 때. 모든 버튼에 반짝이·그라디언트를 붙이는 것은 피한다.

어울리는 상황: AI 제품

라벨 근거: when이 AI 기능의 진입점과 생성 결과를 구분해 표시할 때 쓴다고 적었다.

구현 요령:

- 반짝이 아이콘은 반드시 텍스트 레이블과 함께('AI로 요약' 등) — 단독 아이콘 금지
- AI 영역은 사이드 패널·오버레이로 분리하고 사용자 콘텐츠와 시각적으로 구분(색조 배경·테두리)
- 생성 중 상태는 스켈레톤/스트리밍으로 진행을 보여주고 중단 버튼 제공
- 그라디언트 글로우는 진입점 1곳에만, reduced-motion에서 애니메이션 정지

주의할 점:

- NN/g 연구: 반짝이 아이콘을 'AI'로 연결한 참가자 0명, 즐겨찾기/별과 혼동(73%가 별=저장)
- '마법' 은유가 환각·편향 같은 AI 위험을 가린다

출처:

- [NN/g — The Sparkles Icon Problem](https://www.nngroup.com/articles/ai-sparkles-icon-problem/)
- [Tubik — UI design trends 2026 (AI as a copilot)](https://blog.tubikstudio.com/ui-design-trends-2026)

### 벤토 그리드

Bento Grid

분류: 2023~ (2026 보고서 상위) / 랜딩·마케팅 / 포트폴리오·브랜드 / 모바일 앱

일본 도시락처럼 크기가 다른 사각 타일을 비대칭 그리드에 담아 기능·혜택 여러 개를 한 화면에 정리하는 레이아웃 룩. 타일 크기로 위계를 표현하고 부드러운 모서리·은은한 깊이를 쓴다. Apple 제품 소개 이후 SaaS 기능 섹션의 표준이 됐다.

언제 쓰나: 제품 기능 요약, 포트폴리오, 대시보드형 소개, 모바일 우선 섹션. 순서·서사가 중요한 콘텐츠나 긴 텍스트에는 맞지 않다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드, 모바일 앱

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 기능 요약·포트폴리오·모바일 우선 섹션에 맞고 긴 텍스트에는 맞지 않는다고 적었다.

구현 요령:

- display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: minmax(160px, auto); gap: 16px
- 강조 타일은 grid-column: span 2 / grid-row: span 2
- 타일 radius 16~24px, 배경 1~2단계 명도 차 또는 1px 테두리
- 모바일에서는 1~2열로 접고 DOM 순서 = 읽기 순서가 되게
- 타일마다 짧은 제목+한 가지 메시지+시각물(스크린샷·아이콘·숫자)

주의할 점:

- 시각 배치와 DOM 순서가 달라지면 스크린리더·키보드 순서 혼란(grid-auto-flow: dense 주의)
- 모든 타일을 강조하면 위계가 사라짐

예시:

- [Kneads Bakeshop (DesignRush 사례)](https://kneadsbakeshop.com/)

출처:

- [DesignRush — 17 Web Design Trends for 2026 (Bento grids)](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)
- [GoDaddy — Web design trends (Bento Blocks)](https://www.godaddy.com/resources/skills/web-design-trends)

### 오로라·메시 그라디언트

Aurora / Mesh Gradient

분류: 2018~, 2024~ 지속 / 랜딩·마케팅

여러 점에서 번지는 발광 색이 구름·오로라처럼 섞이는 대기감 있는 그라디언트. Stripe의 애니메이션 WebGL 그라디언트가 상징이고, 2010년대 후반 테크 리브랜딩 사이클 이후 히어로·섹션 배경의 단골이 됐다.

언제 쓰나: 히어로·섹션 전환·제품 포커스 배경 1곳. 본문·소형 레이블 뒤에는 두지 않는다.

어울리는 상황: 랜딩·마케팅

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 히어로·섹션 배경 한 곳에 쓰고 본문 뒤에는 두지 말라고 적었다.

구현 요령:

- CSS: 여러 radial-gradient를 겹치고 filter: blur(60~120px) — 예: background: radial-gradient(at 20% 30%, #7c3aed 0, transparent 50%), radial-gradient(at 80% 20%, #06b6d4 0, transparent 50%), #0b0b12
- 움직임은 transform/background-position 애니메이션 또는 WebGL(Stripe식 minigl), 화면 밖이면 정지
- 텍스트 영역은 불투명/반투명 '조용한 구역'으로 분리
- Figma: Mesh gradient 플러그인 또는 블러 처리한 원 여러 개

주의할 점:

- 색 변화가 큰 영역 위 텍스트 대비 불안정
- 대형 blur·WebGL 상시 애니메이션은 GPU·배터리 비용, reduced-motion 시 정지

예시:

- [Stripe](https://stripe.com)

출처:

- [daisyUI Trends — Mesh Gradient / Aurora UI](https://trends.daisyui.com/trend/mesh-gradient-aurora-ui/)
- [Kevin Hufnagl — How to create the Stripe website gradient effect](https://kevinhufnagl.com/how-to-stripe-website-gradient-effect/)
- [Hostinger — Web design trends (Gradients)](https://www.hostinger.com/uk/tutorials/web-design-trends/)

### 도파민 디자인 (비비드 컬러)

Dopamine Design / Vibrant Saturated Color

분류: 2022~, 2026 상위 / 커머스 / 랜딩·마케팅

고채도 색 충돌, 대담한 패턴, 장난스러운 도형, 큰 타이포로 기분을 끌어올리는 스타일. 'dopamine dressing' 소셜 트렌드에서 왔고, Figma·DesignRush 2026 트렌드 모두 채도 높은 팔레트의 귀환을 꼽는다. (이름이 신경학적 효과를 증명하지는 않는다.)

언제 쓰나: 소비자 앱·리테일·식음료·이벤트·Z세대 브랜드, 보상 순간. 뉴트럴/다크 바탕의 액센트로 쓰면 범용성이 높다.

어울리는 상황: 커머스, 랜딩·마케팅

라벨 근거: when이 소비자 앱·리테일·식음료·이벤트를 든다.

구현 요령:

- 뉴트럴 또는 다크 바탕 + 고채도 액센트 1~2개(따뜻한 주색 vs 차가운 보조색)
- 큰 포컬 블록, 내비·주요 액션은 안정된 위치 유지
- radius 1~2rem, 컴포넌트 lg 사이즈
- 보상 순간에만 팝·바운스 모션, 읽기·폼 입력 중엔 정지

주의할 점:

- 색 충돌을 작은 텍스트에 쓰면 대비 미달
- 고채도 대면적은 눈 피로·색각 이상 사용자 혼란

예시:

- [Starface](https://starface.world)
- [Headspace (Figma 'Vibrant color' 사례)](https://www.headspace.com/)

출처:

- [daisyUI Trends — Dopamine Design](https://trends.daisyui.com/trend/dopamine-design/)
- [Figma — Web design trends (Vibrant color palettes)](https://www.figma.com/resource-library/web-design-trends/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)

### 안티 리퀴드 글래스 / 로 에스테틱

Anti-Liquid Glass / Raw Aesthetics

분류: 2025말~ 최신 / 금융·공공(신뢰) / 개발자 도구·문서 / 콘텐츠·읽기

Liquid Glass 이후 반작용으로, 가독성을 해치는 반투명·블러를 거부하고 보이는 그리드, 와이어프레임 같은 레이아웃, 모노스페이스로 구조와 명료함을 우선하는 흐름. 장식보다 정직한 구조를 보여준다.

언제 쓰나: 핀테크·개발자 도구·리서치·문서형 제품, 신뢰와 명료함이 중요한 곳. 감성·몰입이 핵심인 캠페인엔 건조할 수 있다.

어울리는 상황: 금융·공공(신뢰), 개발자 도구·문서, 콘텐츠·읽기

맞지 않는 상황: 랜딩·마케팅

라벨 근거: when이 핀테크·개발자 도구·문서형 제품에 맞고 감성이 핵심인 캠페인에는 건조할 수 있다고 적었다.

구현 요령:

- 배경은 불투명 단색, 블러 대신 1px 테두리와 명도 차로 레이어 구분
- 보이는 그리드(배경 linear-gradient 격자, 1px rule)와 좌표·레이블 같은 블루프린트 디테일
- 모노스페이스는 레이블·숫자·메타 정보에
- 탭바 등 내비는 대비 높은 솔리드 표면

주의할 점:

- 모노·소형 레이블 남용은 판독성 저하
- 격자 배경이 텍스트와 겹치면 시각적 노이즈

출처:

- [Tubik — UI design trends 2026 (Raw aesthetics, Anti-Liquid Glass)](https://blog.tubikstudio.com/ui-design-trends-2026)

### 크래프티드 / 의도된 불완전함

Crafted, Not Prompted / Intentional Imperfection

분류: 2025~ 최신 / 포트폴리오·브랜드

AI로 만든 매끈한 결과물이 넘치면서 '잘 다듬은 것이 오히려 흔한 것'이 됐다는 진단 아래, 사람의 손길·과정·관점을 드러내는 디자인으로 차별화하는 흐름. 손그림, 직접 만든 3D, 비정형 레이아웃, 아웃라인과 겹침의 '살짝 불완전한' 룩을 포함한다.

언제 쓰나: 브랜드 차별화가 중요한 에이전시·D2C·크리에이터·문화 프로젝트. 정밀·일관성이 신뢰인 금융·의료 핵심 플로우엔 포인트로만.

어울리는 상황: 포트폴리오·브랜드

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 브랜드 차별화가 중요한 에이전시·D2C에 맞고 금융·의료 핵심 플로우에는 포인트로만 쓰라고 적었다.

구현 요령:

- 손그림 주석, 스캔한 질감, 직접 촬영 사진으로 '사람이 만든' 신호
- 아웃라인 버튼·카드 + 의도된 비대칭·겹침(GoDaddy 'Outlined Play')
- 제작 과정(스케치·프로세스)을 콘텐츠로 노출
- 불완전함은 장식층에만, 그리드·상호작용 규칙은 일관 유지

주의할 점:

- 불완전함이 '버그처럼' 보이지 않게 — 인터랙션 요소는 정돈
- 커스텀 이미지·폰트 증가로 성능 비용

출처:

- [Tubik — UI design trends 2026 (Crafted, not prompted)](https://blog.tubikstudio.com/ui-design-trends-2026)
- [DesignRush — 16 Website Design Trends Proving That Polished Is the New Generic](https://www.designrush.com/trends/design-trends)
- [GoDaddy — Web design trends (Outlined Play)](https://www.godaddy.com/resources/skills/web-design-trends)

### 몰입형 3D·인터랙티브 오브젝트

Immersive 3D & Interactive Objects

분류: 2022~, 2026 상위 / 커머스 / 랜딩·마케팅

브라우저에서 돌려보는 3D 제품 모델, 스크롤 연동 3D 씬, 카메라 기반 AR 미리보기로 촉각적 깊이를 주는 흐름. Figma·IONOS·DesignRush·Hostinger 2026 트렌드에 공통으로 등장한다.

언제 쓰나: 제품 시각화가 구매 결정에 중요한 커머스(시계·가구·신발), 브랜드 캠페인. 정보 탐색형 페이지나 저사양 사용자 비중이 높을 땐 정적 이미지가 낫다.

어울리는 상황: 커머스, 랜딩·마케팅

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 시각화가 구매 결정에 중요한 커머스와 캠페인에 맞고 정보 탐색형 페이지에는 정적 이미지가 낫다고 적었다.

구현 요령:

- <model-viewer>/Three.js/Spline, glTF + Draco/meshopt 압축
- 포스터 이미지를 먼저 보여주고 상호작용 시 3D 로드(지연 로딩)
- IntersectionObserver로 화면 밖 렌더 정지
- AR은 WebXR/Quick Look으로 선택 제공

주의할 점:

- 무거운 번들·GPU 사용으로 LCP·배터리 악화
- 3D만으로 정보 전달 금지 — 텍스트·대체 이미지 제공, 회전 모션 reduced-motion 대응

예시:

- [Cartier — Watches & Wonders](https://www.cartier.com/en-fr/watchesandwonders)
- [Bloomingdale's 몰입형 쇼핑 (IONOS 사례)](https://www.bloomingdales.com/c/anniversary/immersive-shopping/)

출처:

- [Figma — Web design trends (3D and immersive elements)](https://www.figma.com/resource-library/web-design-trends/)
- [IONOS — Web design trends 2026](https://www.ionos.com/digitalguide/websites/web-design/webdesign-trends/)
- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)

### 타입 미니멀리즘 (오버사이즈 타이포 주도)

Type Minimalism / Oversized Type-First

분류: 2022~, 2026 지속 / 랜딩·마케팅 / 포트폴리오·브랜드

이미지 대신 초대형·실험적 타이포가 화면의 주인공이 되고 나머지는 최소화하는 스타일. 카피가 강할 때 가장 효과적이며 Hostinger·Figma·GoDaddy 트렌드에 반복 등장한다. (타이포 기법 세부는 타이포 담당 섹션 참고)

언제 쓰나: 음악·마케팅·아트·브랜드 선언형 랜딩. 카피가 약하거나 다국어 길이 편차가 크면 위험.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 브랜드 선언형 랜딩을 들고 카피가 약하거나 다국어 길이 편차가 크면 위험하다고 적었다.

구현 요령:

- 히어로 제목 font-size: clamp(3rem, 10vw, 9rem); line-height: 0.9~1; letter-spacing 약간 음수
- 색은 흑백 고대비 + 액센트 1개
- 가변 폰트로 굵기 대비 강조
- 줄바꿈은 text-wrap: balance

주의할 점:

- 큰 글자가 모바일에서 단어 중간 줄바꿈·넘침 — overflow-wrap·하이픈 처리
- 텍스트를 이미지로 넣지 말 것(검색·접근성)

예시:

- [Glossier (Figma 'Bold typography' 사례)](https://www.glossier.com/)
- [Alpa's Kitchenverse (IONOS 사례)](https://www.alpaskitchenverse.com/)

출처:

- [GoDaddy — Web design trends (Type Minimalism)](https://www.godaddy.com/resources/skills/web-design-trends)
- [Hostinger — Web design trends 2026](https://www.hostinger.com/uk/tutorials/web-design-trends/)
- [daisyUI Trends — Type-First Design](https://trends.daisyui.com/trend/type-first-design/)

### 리퀴드·안티 그리드 레이아웃

Liquid & Anti-Grid Layouts

분류: 2023~ / 포트폴리오·브랜드 / 랜딩·마케팅

흐르듯 변형되는 형태와 비대칭·겹침 구성으로 표준 그리드를 깨는 흐름, 그리고 방사형 메뉴·숨은 드로어·인터랙티브 지도 같은 실험적 내비게이션. 예측 불가능한 탐색의 재미를 준다.

언제 쓰나: 에이전시·포트폴리오·아트·캠페인. 과업 중심 제품, 재방문 사용자의 효율이 중요한 곳에서는 피한다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 업무 도구·SaaS, 반복 사용(숙련)

라벨 근거: when이 에이전시·포트폴리오·캠페인에 맞고 과업 중심 제품과 재방문 사용자의 효율이 중요한 곳에서는 피하라고 적었다.

구현 요령:

- CSS Grid 영역 겹침 + 음수 margin/transform으로 의도된 어긋남
- SVG 마스크·clip-path로 유동 형태
- 실험 내비를 쓰더라도 일반 링크 목록 폴백(키보드·스크린리더)
- DOM 순서는 논리적 읽기 순서 유지

주의할 점:

- 시각 순서 ≠ DOM 순서면 접근성이 크게 떨어짐
- 발견성 저하로 이탈 — 핵심 경로는 관례적으로

예시:

- [Hatom (DesignRush 사례)](https://www.hatom.com/)
- [Locomotive (Figma 'Experimental navigation' 사례)](https://locomotive.ca/en)

출처:

- [DesignRush — 17 Web Design Trends for 2026](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)
- [Figma — Web design trends (Experimental navigation)](https://www.figma.com/resource-library/web-design-trends/)

### 플로팅 미니멀리즘

Floating Minimalism

분류: 2024~ / 포트폴리오·브랜드 / 커머스

요소마다 넉넉한 네거티브 스페이스를 줘 이미지와 텍스트가 딱딱한 그리드에 맞춰 놓이지 않고 떠 있는 듯 보이게 하는 스타일. 뮤트 팔레트·에디토리얼 사진과 함께 품격·절제를 전한다.

언제 쓰나: 패션·뷰티·여행·홈데코·라이프스타일. 정보량이 많은 카탈로그·비교 화면에는 비효율적.

어울리는 상황: 포트폴리오·브랜드, 커머스

맞지 않는 상황: 정보 밀도 높음

라벨 근거: when이 패션·여행·라이프스타일에 맞고 정보량이 많은 카탈로그·비교 화면에는 비효율적이라고 적었다.

구현 요령:

- 섹션 padding-block: clamp(6rem, 15vw, 12rem)
- 이미지와 텍스트를 그리드 축에서 살짝 어긋나게 배치
- 뮤트 뉴트럴 팔레트 + 에디토리얼 사진
- 그림자 없이 여백만으로 분리

주의할 점:

- 과한 여백으로 핵심 정보가 스크롤 아래로 — 첫 화면에 핵심 메시지/CTA 유지

출처:

- [GoDaddy — Web design trends (Floating Minimalism)](https://www.godaddy.com/resources/skills/web-design-trends)

### 게이미피케이션 비주얼

Gamified Visual Design

분류: 2020~ / 모바일 앱 / 소셜·채팅

포인트·레벨·배지·스트릭·진행 막대를 기존 플로우에 시각적으로 녹여 참여를 유도하는 흐름. 밝은 색, 일러스트 캐릭터, 축하 애니메이션이 동반된다. Figma·DesignRush 2026 목록에 있다.

언제 쓰나: 학습·피트니스·습관·커뮤니티·로열티 프로그램. 진지한 업무·금융 판단에는 조작적으로 느껴질 수 있다.

어울리는 상황: 모바일 앱, 소셜·채팅

맞지 않는 상황: 금융·공공(신뢰), 업무 도구·SaaS

라벨 근거: when이 학습·피트니스·습관·커뮤니티 앱에 맞고 진지한 업무·금융 판단에는 조작적으로 느껴진다고 적었다.

구현 요령:

- 진행 막대·링 차트로 현재 위치를 상시 표시
- 배지는 일관된 아이콘 그리드(같은 외곽형·stroke)로 수집 욕구 자극
- 축하 모션(confetti 등)은 짧게, reduced-motion 시 정적 표시
- 스트릭은 색+숫자+아이콘을 함께

주의할 점:

- 과도한 보상 연출은 다크 패턴화 위험
- 색만으로 달성 상태 표현 금지

예시:

- [Duolingo](https://www.duolingo.com/)

출처:

- [Figma — Web design trends (Gamified design)](https://www.figma.com/resource-library/web-design-trends/)
- [DesignRush — 17 Web Design Trends for 2026 (Gamification)](https://www.designrush.com/agency/website-design-development/trends/web-design-trends)


## 시각 표현 기법 (13개)

### 그레인·노이즈 텍스처

Grain / Noise Texture

분류: 2021~ / 랜딩·마케팅 / 포트폴리오·브랜드

그라디언트나 단색 면 위에 미세한 노이즈를 얹어 필름 같은 질감과 아날로그 온기를 주는 기법. 그라디언트 밴딩을 줄이고 디지털 면을 덜 '플라스틱'하게 만든다. Fluent 아크릴 레시피에도 노이즈 층이 들어간다.

언제 쓰나: 오로라 그라디언트 히어로, 에디토리얼·브랜드 사이트, 글래스 패널. 데이터 밀집 화면이나 작은 텍스트 배경에는 넣지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 히어로·브랜드 사이트에 쓰고 데이터 밀집 화면에는 넣지 말라고 적었다.

구현 요령:

- SVG 노이즈: <feTurbulence type='fractalNoise' baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/>를 배경 이미지로
- 그레이니 그라디언트: 노이즈 레이어에 filter: contrast(170%) brightness(1000%), 위에 그라디언트를 mix-blend-mode: multiply, 부모에 isolation: isolate
- 가볍게: 작은 노이즈 PNG(128~256px) 타일을 opacity 0.04~0.1로 오버레이
- Figma: Effects > Noise(2024 추가) 또는 노이즈 플러그인

주의할 점:

- full-screen SVG 필터·blend는 렌더 비용이 커 스크롤 성능 저하 — 정적 타일 이미지가 안전
- Blink/WebKit의 mix-blend-mode 렌더 차이 — 브라우저별 확인
- 노이즈가 텍스트 대비를 떨어뜨림

출처:

- [CSS-Tricks — Grainy Gradients](https://css-tricks.com/grainy-gradients/)
- [Microsoft Learn — Acrylic material (noise layer)](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic)

### 레이어드 그림자·일관 광원

Layered Shadows & Consistent Light Source

분류: 상시 (2020~ 레이어드 기법 확산) / 모든 유형

그림자 하나 대신 오프셋·블러를 점점 키운 저불투명 그림자 여러 겹을 쌓아 실제 그림자의 부드러운 감쇠를 흉내 내고, 모든 그림자를 한 광원 방향으로 맞추는 기법. 사실적이고 정돈된 깊이를 준다.

언제 쓰나: 카드·팝오버·드롭다운·플로팅 버튼 등 엘리베이션이 의미를 갖는 모든 곳. 다크 모드에서는 그림자 대신 표면 명도로 대체.

어울리는 상황: 모든 유형

라벨 근거: when이 elevation이 의미를 갖는 모든 곳에 쓴다고 적었다.

구현 요령:

- 레이어드: box-shadow: 0 1px 1px hsl(220 30% 20% / .075), 0 2px 2px hsl(220 30% 20% / .075), 0 4px 4px hsl(220 30% 20% / .075), 0 8px 8px hsl(220 30% 20% / .075)
- 광원 고정: 모든 그림자의 x:y 비율을 동일하게(예: 1:2)
- 높을수록 offset·blur↑, opacity↓
- 순수 검정 대신 배경 색상의 어둡고 채도 높은 버전(hsl)으로 탁한 회색 방지
- 투명 PNG·말풍선 꼬리는 filter: drop-shadow()로 형태를 따라가게

주의할 점:

- 레이어가 많을수록 렌더 비용 — 그림자 자체 애니메이션 금지(대신 ::after의 opacity 전환)
- Safari에서 filter가 입력 필드를 감싸면 입력 지연 가능

출처:

- [Josh W. Comeau — Designing Beautiful Shadows in CSS](https://www.joshwcomeau.com/css/designing-shadows/)

### 엘리베이션 시스템 (토널·명도 기반)

Elevation System (Tonal / Surface Lightness)

분류: 2021~ (M3) / 모든 유형

표면의 '높이'를 정해진 단계로 체계화해 위계를 표현하는 기법. 그림자뿐 아니라 표면 색조(M3 토널 엘리베이션)·명도(다크 모드에서 높을수록 밝게)로 높이를 나타낸다. Linear도 흑백 투명도로 엘리베이션-위계 관계를 먼저 잡은 뒤 색을 입혔다.

언제 쓰나: 디자인 시스템을 갖춘 모든 앱. 특히 다크 모드와 겹침(메뉴·시트·대화상자)이 많은 제품.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템을 갖춘 모든 앱에 쓴다고 적었다.

구현 요령:

- 단계 토큰화: surface-0(배경)~surface-4(모달) / M3 Level 0·1·2·3·4·5 (0·1·3·6·8·12dp)
- 라이트: 그림자 강도로, 다크: 표면 명도 +2~4%씩으로 구분
- CSS 변수로 --surface-1 등을 정의하고 color-mix(in oklch, var(--bg), var(--primary) 5%)로 토널 혼합
- 같은 단계끼리는 같은 처리 — 컴포넌트별 임의 그림자 금지

주의할 점:

- 단계 차가 작으면 저시력 사용자에게 경계가 사라짐 — 1px 테두리 병행
- 고대비 모드(forced-colors)에서 배경 차이가 사라지므로 테두리 필요

출처:

- [Material Design 3 — Elevation](https://m3.material.io/styles/elevation/overview)
- [Linear — How we redesigned the Linear UI](https://linear.app/now/how-we-redesigned-the-linear-ui)

### 배경 블러·머티리얼 레이어링

Backdrop Blur & Material Layering

분류: 2013~ (iOS 7), 상시 / 모바일 앱

뒤의 콘텐츠를 흐리게 비추는 반투명 층으로 '앞에 떠 있음'을 표현하면서 맥락을 유지하는 기법. 스티키 헤더·내비 바·시트·메뉴에 널리 쓰이며, Apple은 ultraThin~ultraThick 단계 머티리얼, Microsoft는 Acrylic/Mica로 체계화했다.

언제 쓰나: 스크롤 위에 겹치는 헤더·탭바·바텀 시트·일시적 메뉴. 본문 컨테이너·긴 목록 배경에는 불투명 표면을 쓴다.

어울리는 상황: 모바일 앱

라벨 근거: when이 스크롤 위 헤더·탭 바·바텀 시트를 들고, 본문 배경에는 불투명 표면을 쓰라고 적었다.

구현 요령:

- header { position: sticky; background: rgb(255 255 255 / .72); backdrop-filter: saturate(180%) blur(20px); }
- 블러 강도 단계(예: 8/16/24px)를 머티리얼 토큰으로
- 스크롤 아래 콘텐츠와 경계는 하단 1px hairline 또는 스크롤 시에만 나타나는 그림자
- @supports not (backdrop-filter: blur(1px))와 prefers-reduced-transparency에서 불투명 폴백
- 같은 화면에서 블러 층을 겹치지 않는다

주의할 점:

- backdrop-filter는 Baseline 2024 — 구형 브라우저 폴백 필요
- 부모 opacity/filter/mask가 backdrop root가 되어 효과가 사라지는 흔한 버그
- 큰 면적 블러는 모바일 GPU·배터리 부담

출처:

- [MDN — backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter)
- [Apple HIG — Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
- [Microsoft Learn — Acrylic material](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic)

### 시각 위계 (대비·크기·그룹핑)

Visual Hierarchy (Contrast, Scale, Grouping)

분류: 상시 (원칙) / 모든 유형

요소를 중요도 순서대로 보게 만드는 배치 기술. NN/g는 세 도구 — 색·대비, 크기, 그룹핑(근접·여백·컨테이너) — 를 제시한다. '모든 것을 대비시키면 아무것도 눈에 띄지 않는다.'

언제 쓰나: 모든 화면의 기본. 특히 랜딩 히어로, 가격표, 폼, 대시보드 요약.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 화면의 기본이라고 적었다.

구현 요령:

- 대비 변화는 최대 3단계, 색은 단순 디자인 기준 주색 2+보조 2
- 크기는 3단계(본문 14~16px, 소제목 18~22px, 제목 ~32px), 큰 요소는 최대 2개
- 제목은 내용에 가깝게, 섹션 사이는 더 멀게(근접의 법칙)
- 여백으로 부족할 때만 테두리·배경 컨테이너
- 스퀸트 테스트(디자인을 흐리게 보기)로 강조점 확인 — Figma에서 Layer blur 임시 적용

주의할 점:

- 색만으로 위계 표현 금지(색각 이상)
- 실제 콘텐츠(강한 사진·색)가 템플릿의 위계를 뒤엎을 수 있음 — 실데이터로 검증

출처:

- [NN/g — Visual Hierarchy in UX: Definition](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### 여백·네거티브 스페이스

Whitespace / Negative Space

분류: 상시 (원칙) / 모든 유형

비어 있는 공간을 능동적 디자인 요소로 써서 그룹을 만들고 시선을 모으며 정보를 소화하기 쉽게 하는 기법. 더 많은 여백에 둘러싸인 요소가 더 주목받는다. 미니멀 사이트의 84%가 여백 극대화를 특징으로 가졌다.

언제 쓰나: 브랜드·랜딩·프리미엄 제품에서 크게, 업무·데이터 도구에서는 촘촘하되 리듬 있게. 첫 화면의 핵심 정보를 밀어내지 않는 범위에서.

어울리는 상황: 모든 유형

라벨 근거: when이 브랜드 화면에서는 크게, 업무 도구에서는 촘촘하게 쓴다며 모든 화면에 적용한다.

구현 요령:

- 4/8pt 간격 스케일을 토큰화(4, 8, 12, 16, 24, 32, 48, 64…)
- 관계 강도 = 간격 역비례: 레이블-입력 4~8px, 필드 간 16~24px, 섹션 간 48~96px
- 외곽 여백은 clamp()로 화면 크기에 비례
- 선·박스 대신 여백으로 먼저 구분해 시각적 노이즈 감소

주의할 점:

- 과한 여백은 interaction cost 증가(스크롤↑) — NN/g 미니멀리즘 함정
- 모바일에서 데스크톱 여백을 그대로 쓰면 콘텐츠가 사라짐

출처:

- [NN/g — Visual Hierarchy (Grouping & whitespace)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)
- [NN/g — The Characteristics of Minimalism in Web Design](https://www.nngroup.com/articles/characteristics-minimalism/)

### 아이콘 스타일 체계 (아웃라인·필드·가변 아이콘)

Icon Style System (Outlined / Filled / Variable Icons)

분류: 상시, 2022~ 가변 아이콘 / 모든 유형

아이콘의 선 굵기·채움·모서리·광학 크기를 하나의 체계로 통일하는 기법. Material Symbols처럼 가변 폰트 아이콘은 FILL·wght·GRAD·opsz 축으로 상태 전환과 크기별 보정을 한다. 흔한 관례는 비선택=아웃라인, 선택=필드.

언제 쓰나: 모든 제품. 특히 탭바·툴바(선택 상태 표현), 다크 모드(굵기 보정)가 있는 앱.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 제품에 해당한다고 적었다.

구현 요령:

- 한 세트만 사용(Material Symbols·SF Symbols·Lucide 등), stroke 1.5~2px·라운드 캡 통일
- 가변 아이콘: font-variation-settings: 'FILL' 0→1(선택 시), 'wght' 300~400, 'GRAD' -25(다크 배경), 'opsz' 20~48(크기에 맞춤)
- 24px 기준 그리드, 터치 타깃은 아이콘과 별개로 44~48px
- 레이블을 함께 표시 — 홈·인쇄·검색 정도만 범용 인식

주의할 점:

- 레이블 없는 아이콘은 의미 모호(하트·별은 사이트마다 의미 다름)
- 작은 크기의 세밀한 디테일은 식별 불가
- 장식 아이콘 aria-hidden, 단독 아이콘 버튼은 aria-label 필수

출처:

- [Google Fonts — Material Symbols guide](https://developers.google.com/fonts/docs/material_symbols)
- [NN/g — Icon Usability](https://www.nngroup.com/articles/icon-usability/)
- [Apple — Adopting Liquid Glass (accessibility label for every icon)](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)

### 레이어드 앱 아이콘 (다중 모드)

Layered App Icons (Light/Dark/Clear/Tinted)

분류: 2025~ 최신 / 모바일 앱

Liquid Glass 이후 Apple 앱 아이콘은 전경·중경·배경 레이어로 구성되고, 시스템이 반사·굴절·그림자·블러·하이라이트를 입힌다. 기본·다크·클리어·틴티드 모드 변형을 모두 고려해야 한다.

언제 쓰나: iOS/iPadOS/macOS 26 이후 앱 아이콘, 파비콘·PWA 아이콘의 다크 변형 설계 참고.

어울리는 상황: 모바일 앱

라벨 근거: when이 iOS·macOS 앱 아이콘과 PWA 아이콘의 다크 변형을 든다.

구현 요령:

- 윤곽선 대신 채워진 단순 도형을 반투명하게 겹치는 디자인
- 효과(마스킹·블러·그림자)는 그려 넣지 말고 시스템에 맡김
- 레이어를 전경/중경/배경으로 분리해 Icon Composer에서 조합·미리보기
- 시스템 마스크(iOS 둥근 사각, watchOS 원)에 잘리지 않게 중앙 배치

주의할 점:

- 클리어·틴티드 모드에서 형태 식별이 약해지는 디자인 주의
- 웹 파비콘은 prefers-color-scheme별 SVG로 다크 배경 대비 확보

출처:

- [Apple Developer — Adopting Liquid Glass (App icons)](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)

### 동심 라운드 코너

Concentric Corner Radius

분류: 상시, 2025~ Apple 강조 / 모든 유형

안쪽 요소의 모서리 반경을 바깥 컨테이너와 동심원이 되도록 맞추는 기법(내부 radius = 외부 radius − padding). Apple은 하드웨어 모서리 곡률에서 컨트롤·시트·윈도의 곡률을 파생시켜 시각적 연속성을 만든다.

언제 쓰나: 카드 안 버튼·이미지, 시트 안 컨트롤, 중첩된 라운드 컨테이너가 있는 모든 UI.

어울리는 상황: 모든 유형

라벨 근거: when이 중첩된 라운드 컨테이너가 있는 모든 UI에 쓴다고 적었다.

구현 요령:

- inner-radius = outer-radius − padding (예: 카드 24px, padding 8px → 내부 16px)
- CSS: --r-outer: 24px; --pad: 8px; .inner { border-radius: calc(var(--r-outer) - var(--pad)); }
- SwiftUI는 ConcentricRectangle, UIKit은 cornerConfiguration API
- radius 토큰을 컨테이너 단계별로 정의

주의할 점:

- padding이 radius보다 크면 내부 radius를 0 이하로 만들지 말고 최소값 고정
- 동심이 아닌 중첩 라운드는 미묘하게 '어색한' 인상

출처:

- [Apple Developer — Adopting Liquid Glass (Controls: concentric shapes)](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)

### 이미지 위 텍스트 스크림·스크롤 엣지 처리

Text-over-Image Scrims & Scroll Edge Effects

분류: 상시 / 랜딩·마케팅 / 콘텐츠·읽기

사진·영상·스크롤 콘텐츠 위에 텍스트나 컨트롤을 올릴 때 그라디언트 스크림, 블러, 점진적 흐림으로 대비를 확보하는 기법. Apple은 콘텐츠가 컨트롤 아래로 스크롤될 때 가장자리를 흐리는 scroll edge effect를 표준화했다.

언제 쓰나: 히어로 이미지 제목, 카드 썸네일 캡션, 미디어 플레이어 컨트롤, 플로팅 툴바.

어울리는 상황: 랜딩·마케팅, 콘텐츠·읽기

라벨 근거: when이 히어로 이미지 제목·썸네일 캡션·미디어 플레이어 컨트롤을 든다.

구현 요령:

- 스크림: background: linear-gradient(to top, rgb(0 0 0 / .65), transparent 60%) 위에 흰 텍스트
- 가장 밝은 이미지 영역 기준으로 대비 4.5:1 확인
- 스크롤 엣지: mask-image: linear-gradient(to bottom, transparent, #000 24px)로 콘텐츠가 바 아래에서 서서히 사라지게
- text-shadow는 보조 수단으로만(0 1px 2px rgb(0 0 0/.5))

주의할 점:

- 사용자 업로드 이미지는 밝기 예측 불가 — 스크림 강도를 보수적으로
- mask·filter 남용은 렌더 비용

출처:

- [Apple Developer — Adopting Liquid Glass (scroll edge effect)](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)
- [NN/g — Glassmorphism (contrast over backgrounds)](https://www.nngroup.com/articles/glassmorphism/)
- [Hostinger — Web design trends (Combining images with graphic elements)](https://www.hostinger.com/uk/tutorials/web-design-trends/)

### 하드 오프셋 섀도·두꺼운 아웃라인

Hard Offset Shadows & Thick Outlines

분류: 2021~ / 랜딩·마케팅 / 포트폴리오·브랜드

블러 없는 단색 그림자를 일정 거리 밀어 두고 두꺼운 외곽선을 둘러 스티커·종이 오려붙인 듯한 깊이를 주는 기법. 네오브루탈리즘·'Outlined Play'의 핵심 장치로, 상태 변화(눌림)를 그림자 거리로 직관적으로 표현한다.

언제 쓰나: 버튼·카드·배지를 장난스럽고 확실하게 보여주고 싶을 때. 차분·고급 브랜드엔 맞지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 버튼·카드를 장난스럽고 확실하게 보여줄 때 쓰고 차분·고급 브랜드에는 맞지 않는다고 적었다.

구현 요령:

- border: 2px solid #111; box-shadow: 4px 4px 0 #111;
- hover: transform: translate(-2px,-2px); box-shadow: 6px 6px 0 #111 / active: translate(4px,4px); box-shadow: none
- 그림자 색을 브랜드 원색으로 바꿔 변주(4px 4px 0 #ff5c00)
- transition은 transform·box-shadow 100~150ms

주의할 점:

- 모든 요소에 쓰면 위계가 사라짐 — 상호작용 요소 위주
- 그림자만으로 포커스 표시 대체 금지(:focus-visible 아웃라인 별도)

예시:

- [Gumroad](https://gumroad.com/)

출처:

- [NN/g — Neobrutalism (stark drop shadows, 4px offset)](https://www.nngroup.com/articles/neobrutalism/)
- [GoDaddy — Web design trends (Outlined Play)](https://www.godaddy.com/resources/skills/web-design-trends)

### 이미지·그래픽 레이어 합성

Photo + Graphic Element Compositing

분류: 상시, 2023~ 콜라주 트렌드 / 랜딩·마케팅 / 커머스 / 포트폴리오·브랜드

사진 위에 도형·텍스트·컷아웃·스티커를 겹쳐 깊이와 이야기를 만드는 연출 기법. 누끼(컷아웃) 인물·제품이 프레임 밖으로 튀어나오게 하거나 도형 뒤로 들어가게 해 평면 화면에 공간감을 준다.

언제 쓰나: 브랜드 히어로·캠페인·커머스 카테고리 배너·포트폴리오. 실사 신뢰가 중요한 뉴스·의료 사진엔 과한 합성 지양.

어울리는 상황: 랜딩·마케팅, 커머스, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 브랜드 히어로·커머스 배너·포트폴리오에 맞고 실사 신뢰가 중요한 뉴스 사진에는 과한 합성을 피하라고 적었다.

구현 요령:

- 컷아웃 PNG/WebP(알파) + 뒤쪽 도형은 z-index 낮게, 일부가 도형 밖으로 overflow
- clip-path·mask-image로 이미지를 원·블롭·아치로 크롭
- 도형·이미지 색을 브랜드 팔레트로 통일(듀오톤 처리 병행 가능)
- <picture>로 모바일용 크롭 따로(art direction)

주의할 점:

- 알파 이미지는 용량이 큼 — AVIF/WebP, 적정 해상도
- 텍스트를 이미지 안에 그려 넣지 말 것 — 실제 텍스트로 겹치기

출처:

- [Hostinger — Web design trends (Combining images with graphic elements)](https://www.hostinger.com/uk/tutorials/web-design-trends/)
- [daisyUI Trends — Collage](https://trends.daisyui.com/trend/collage/)

### 투명도·대비 사용자 설정 대응

Honoring Reduced Transparency & Contrast Preferences

분류: 2023~ / 모든 유형

글래스·블러·그라디언트 스타일을 쓸 때 사용자가 OS에서 켠 '투명도 줄이기', '대비 높이기', '고대비 모드'에 맞춰 불투명·고대비 버전으로 바꿔 주는 기법. Apple·Microsoft 시스템 머티리얼은 이를 자동 처리하며, 웹은 미디어 쿼리로 직접 구현한다.

언제 쓰나: 반투명·저대비·장식적 스타일(글래스모피즘·뉴모피즘·오로라·Liquid Glass 근사)을 쓰는 모든 경우.

어울리는 상황: 모든 유형

라벨 근거: when이 반투명·저대비 스타일을 쓰는 모든 경우에 해당한다고 적었다.

구현 요령:

- @media (prefers-reduced-transparency: reduce) { .glass { background: var(--surface-solid); backdrop-filter: none; } }
- @media (prefers-contrast: more) { 테두리 1px→2px, 회색 텍스트를 본문 색으로 }
- @media (forced-colors: active)에서 배경 의존 구분 대신 border 사용
- 기본값 자체를 충분히 불투명하게(prefers-reduced-transparency는 아직 Baseline 아님)

주의할 점:

- 미디어 쿼리 미지원 브라우저에서는 폴백이 동작하지 않음 — 기본 스타일이 접근성 하한을 만족해야
- 테스트 누락 — OS 설정을 실제로 켜고 확인

출처:

- [MDN — prefers-reduced-transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency)
- [NN/g — Glassmorphism (let users adjust transparency)](https://www.nngroup.com/articles/glassmorphism/)
- [Microsoft Learn — Acrylic material (fallbacks)](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic)


## 레이아웃 (22개)

### 12칼럼 그리드 시스템

12-column grid

분류: 인쇄 그리드에서 유래, 960.gs·Bootstrap(2011~)으로 웹 정착 — CSS Grid로 프레임워크 없이 구현 가능(2017~) / 랜딩·마케팅 / 대시보드·데이터 / 콘텐츠·읽기 / 데스크톱 웹

화면 폭을 12개의 같은 칼럼과 거터로 나누고 요소가 몇 칼럼을 차지할지로 배치하는 고전적인 그리드다. 12는 2·3·4·6으로 나누어 떨어져 반폭·1/3·1/4 배치를 모두 정수 칼럼으로 표현할 수 있다.

언제 쓰나: 마케팅 페이지·대시보드·뉴스처럼 여러 블록을 정렬해야 하는 화면에 쓴다. 단일 칼럼 글 페이지나 카드 수가 가변적인 목록은 auto-fit 그리드나 인트린식 레이아웃이 더 단순하다.

어울리는 상황: 랜딩·마케팅, 대시보드·데이터, 콘텐츠·읽기, 데스크톱 웹

라벨 근거: when이 마케팅 페이지·대시보드·뉴스처럼 여러 블록을 정렬하는 넓은 화면을 든다.

구현 요령:

- grid-template-columns: repeat(12, 1fr); gap: var(--gutter);
- 항목 배치: .span-6 { grid-column: span 6; } / 전체 폭: grid-column: 1 / -1;
- 모바일에서는 4칼럼, 태블릿 8칼럼, 데스크톱 12칼럼으로 칼럼 수 자체를 바꾸는 방식이 Material 계열에서 흔하다
- 외곽 여백(margin)과 거터(gutter)를 토큰으로 분리: --page-margin: clamp(16px, 4vw, 64px); --gutter: 24px;
- 1fr 대신 minmax(0, 1fr)을 쓰면 긴 단어·이미지가 칼럼을 밀어내는 넘침을 막는다

주의할 점:

- 모든 요소를 12칼럼 클래스로 강제하면 마크업이 프레젠테이션용 클래스로 뒤덮인다
- 1fr의 최소값은 auto(min-content)라서 긴 URL·코드가 있으면 칼럼 폭이 깨진다

예시:

- [web.dev 12-Span Grid 데모(one-line layouts)](https://web.dev/articles/one-line-layouts)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### 8pt 그리드(간격 시스템)

8-point grid

분류: 2016년 전후 모바일 앱 디자인에서 정착, Material Design이 4/8dp 그리드를 채택 / 모든 유형

크기·패딩·마진을 8의 배수로만 정하는 간격 규칙이다. 선택지를 줄여 결정 속도와 화면 간 일관성을 높이고, 대부분의 화면 해상도와 @2x/@3x 배율에 깔끔하게 맞는다.

언제 쓰나: 디자인 시스템·앱 UI 전반의 기본 간격 규칙으로 쓴다. 아이콘 내부·타이포처럼 더 촘촘한 단계가 필요한 곳은 4pt 보조 단계를 허용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템·앱 UI 전반의 기본 간격 규칙이라고 적었다.

구현 요령:

- 토큰: --space-1: 4px; --space-2: 8px; --space-3: 16px; --space-4: 24px; --space-5: 32px; --space-6: 48px; --space-7: 64px;
- 루트 16px 기준이면 0.5rem 단위가 8px 단계가 된다
- Hard grid(요소를 보이는 8pt 격자에 스냅) vs Soft grid(요소 사이 간격만 8의 배수로 측정) — 코드 구현에는 soft grid가 자연스럽다
- 버튼 높이는 텍스트 크기 + 상하 패딩으로 정해 8의 배수(예: 40px, 48px)로 맞춘다
- 타이포그래피 행간은 4pt 베이스라인 그리드와 짝지어 수직 리듬을 맞춘다

주의할 점:

- 375pt 폭처럼 8로 나누어 떨어지지 않는 화면에서는 외곽 여백은 고정하고 블록 요소가 남는 폭을 흡수하게 한다
- 텍스트 행간까지 억지로 8의 배수로 맞추면 가독성이 나빠질 수 있다

예시:

- [spec.fm — 8-Point Grid 해설](https://spec.fm/specifics/8-pt-grid)

출처:

- [Intro to the 8-Point Grid System (spec.fm)](https://spec.fm/specifics/8-pt-grid)

### 베이스라인 그리드와 수직 리듬

Baseline grid & vertical rhythm

분류: 인쇄 전통 → 웹은 근사치로만 가능했음; text-box-trim이 2026-08 Baseline 신규 지원 / 콘텐츠·읽기

모든 텍스트의 기준선과 블록 간격을 일정한 단위(보통 4px 또는 행간 값)의 배수에 맞춰 세로 방향 리듬을 만드는 기법이다. 인쇄 조판의 원리를 웹에 옮긴 것으로, 폰트마다 다른 위·아래 여백 때문에 웹에서는 정확한 정렬이 어려웠으나 text-box-trim으로 개선됐다.

언제 쓰나: 잡지형 긴 글, 에디토리얼 레이아웃, 카드 안의 텍스트·아이콘 정렬처럼 세로 정렬의 정밀도가 보이는 곳에 쓴다. 사용자 생성 콘텐츠나 이미지가 섞인 가변 레이아웃에서 완벽한 베이스라인 정렬을 고집하면 비용이 크다.

어울리는 상황: 콘텐츠·읽기

라벨 근거: when이 잡지형 긴 글과 에디토리얼 레이아웃을 들고, 사용자 생성 콘텐츠가 섞인 가변 레이아웃에서는 비용이 크다고 적었다.

구현 요령:

- 행간을 단위로: --rhythm: 1.5rem; p { line-height: var(--rhythm); margin-block: 0 var(--rhythm); }
- 제목 블록 간격도 --rhythm의 배수(0.5배·1배·2배)로만 지정
- 폰트 고유의 위아래 여백 제거: h1 { text-box: trim-both cap alphabetic; } — 위는 대문자 높이, 아래는 기준선에서 자른다
- 4pt 베이스라인: 본문 16px/24px, 소제목 20px/28px, 제목 32px/40px처럼 행간을 4의 배수로

주의할 점:

- text-box-trim은 2026년 Baseline 신규라 구형 브라우저는 무시한다 — 장식적 보정으로만 사용
- 이미지·임베드 높이가 리듬 단위의 배수가 아니면 이후 모든 줄이 어긋난다

예시:

- [spec.fm — 4pt 베이스라인 + 8pt 그리드](https://spec.fm/specifics/8-pt-grid)

출처:

- [Intro to the 8-Point Grid System (spec.fm)](https://spec.fm/specifics/8-pt-grid)
- [text-box-trim (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)

### 이름 붙인 그리드 영역(grid-template-areas)

grid-template-areas

분류: CSS Grid Level 1 — 2017년 3월 주요 브라우저 동시 지원, 현재 Widely available / 모든 유형

그리드 칸에 header·main·aside 같은 이름을 붙여 ASCII 아트처럼 배치를 선언하는 방식이다. 미디어/컨테이너 쿼리에서 영역 문자열만 바꿔 전체 배치를 재구성할 수 있어 반응형 재배치가 읽기 쉬워진다.

언제 쓰나: 페이지 셸(헤더·사이드바·본문·푸터)이나 카드 내부처럼 영역 수가 고정된 레이아웃에 좋다. 항목 수가 가변적인 목록에는 auto-placement가 맞다.

어울리는 상황: 모든 유형

라벨 근거: when이 영역 수가 고정된 페이지 셸과 카드 내부라는 어디에나 있는 구조를 든다.

구현 요령:

- .page { display: grid; grid-template-areas: 'header' 'main' 'aside' 'footer'; }
- @media (width >= 960px) { .page { grid-template-columns: 240px 1fr; grid-template-areas: 'header header' 'aside main' 'footer footer'; } }
- 자식 배치: header { grid-area: header; }
- 빈 칸은 . 으로 표기: 'header header .'

주의할 점:

- 시각 순서만 바꾸고 DOM 순서는 그대로라 키보드·스크린리더 순서와 화면 순서가 어긋날 수 있다(WCAG 1.3.2·2.4.3)
- 영역은 반드시 직사각형이어야 하며 L자형 영역은 무효

예시:

- [web.dev — Classic Holy Grail 데모](https://web.dev/articles/one-line-layouts)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### RAM 반응형 그리드(auto-fit + minmax)

RAM: Repeat, Auto, Minmax

분류: CSS Grid Level 1(2017~) — Widely available / 커머스 / 포트폴리오·브랜드

repeat(auto-fit, minmax(최소폭, 1fr)) 한 줄로 컨테이너 폭에 맞춰 칼럼 수가 자동으로 바뀌는 카드 그리드를 만든다. 미디어 쿼리 없이 '최소 폭 이상으로 들어갈 만큼' 칼럼을 채운다.

언제 쓰나: 상품·카드·갤러리처럼 동질적인 항목 목록에 가장 먼저 고려한다. 특정 폭에서 정확히 3칸·4칸을 보장해야 하는 디자인이면 명시적 칼럼 수가 낫다.

어울리는 상황: 커머스, 포트폴리오·브랜드

라벨 근거: when이 상품·카드·갤러리처럼 동질적인 항목 목록을 든다.

구현 요령:

- grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr));  — min(100%, …)로 좁은 컨테이너에서 넘침 방지
- auto-fit은 빈 트랙을 접어 항목이 늘어나고, auto-fill은 빈 트랙을 유지해 항목 폭이 유지된다
- gap: clamp(1rem, 2vw, 2rem);
- Android Compose의 GridCells.Adaptive(minSize = 180.dp)가 같은 개념이다

주의할 점:

- 항목이 1~2개뿐이면 auto-fit은 한 줄 전체로 늘어난다 — 원치 않으면 auto-fill
- 마지막 줄 항목 수가 모자라 비대칭이 생기는 것은 그리드로 해결 불가

예시:

- [web.dev — RAM 데모](https://web.dev/articles/one-line-layouts)
- [Android adaptive apps samples(feed)](https://github.com/android/adaptive-apps-samples)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)
- [Canonical layouts (Android Developers)](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts)

### 서브그리드

CSS Subgrid

분류: Firefox 71(2019) 선행, Chrome/Edge 117·Safari 16 — 2023-09 Baseline 신규, 2026-03 Widely available 도달 / 모든 유형

중첩된 그리드가 부모 그리드의 행·열 트랙을 그대로 물려받게 하는 기능이다. 나란한 카드들의 제목·본문·버튼 줄을 서로 맞추거나, 페이지 그리드의 이름 붙인 라인을 깊은 자식에서도 쓸 수 있게 한다.

언제 쓰나: 카드 내부 요소 정렬, 폼 라벨/입력 정렬, 페이지 전역 그리드를 컴포넌트 내부까지 공유할 때 쓴다. 단순히 자식 하나를 배치하는 경우에는 불필요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 카드 내부 요소와 폼 라벨 정렬처럼 어디에나 있는 정렬 문제를 든다.

구현 요령:

- .cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(16rem, 1fr)); }
- .card { display: grid; grid-row: span 3; grid-template-rows: subgrid; }  — 카드 3개 행(제목/본문/링크)을 부모 행에 맞춤
- .grid > .subgrid { grid-column: span 2; display: grid; grid-template-columns: subgrid; }
- 부모의 이름 라인 사용: .figure { grid-column: fullbleed; } (서브그리드 안에서도 동작)
- 점진적 향상: @supports (grid-template-columns: subgrid) { … }

주의할 점:

- 트랙을 넘기는 요소와 받는 요소 모두 display: grid가 필요하다
- 행 서브그리드는 각 카드가 차지할 행 수(span N)를 미리 알아야 한다

예시:

- [Bramus — subgrid 카드 정렬 데모(CodePen)](https://codepen.io/bramus/pen/OJaZVye)

출처:

- [CSS subgrid (web.dev)](https://web.dev/articles/css-subgrid)
- [CSS Subgrid (Can I use)](https://caniuse.com/css-subgrid)

### flex-wrap 반응형 배치(디컨스트럭티드 팬케이크)

Flexbox wrapping (Deconstructed pancake)

분류: Flexbox 2015년경 전 브라우저 지원, flex gap 2021 지원 / 모든 유형

flex: 1 1 <기준폭>과 flex-wrap: wrap을 조합해 공간이 충분하면 가로로, 모자라면 자동으로 줄바꿈되어 세로로 쌓이게 한다. 항목들이 콘텐츠 크기를 기반으로 늘어나고 줄어드는 1차원 레이아웃이다.

언제 쓰나: 버튼 묶음·태그·폼 필드 행처럼 항목 폭이 서로 달라도 되는 경우에 쓴다. 칼럼을 행 사이에서 정렬해야 하면 Grid가 맞다.

어울리는 상황: 모든 유형

라벨 근거: when이 버튼 묶음·태그·폼 필드 행처럼 어디에나 있는 1차원 배치를 든다.

구현 요령:

- .row { display: flex; flex-wrap: wrap; gap: 1rem; } .row > * { flex: 1 1 150px; }
- flex: 0 1 150px로 바꾸면 늘어나지 않고 기준 폭 유지
- 마지막 줄 항목은 남은 폭 전체로 늘어나므로 균일 폭이 필요하면 Grid의 auto-fill로 전환
- gap은 2021년 이후 flex에서도 지원돼 음수 마진 핵이 불필요

주의할 점:

- 줄바꿈된 마지막 항목이 혼자 전체 폭을 차지하는 문제
- flex 항목의 min-width 기본값이 auto라 긴 텍스트가 줄어들지 않음 — min-width: 0 지정

예시:

- [web.dev — Deconstructed Pancake 데모](https://web.dev/articles/one-line-layouts)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### 홀리 그레일·팬케이크 스택(고정 푸터)

Holy Grail & Pancake stack

분류: 2006년 A List Apart 'In Search of the Holy Grail'에서 이름 유래, Grid로 2017년 이후 1줄 해결 / 개발자 도구·문서 / 업무 도구·SaaS / 데스크톱 웹

헤더·푸터와 좌우 사이드바, 가운데 본문으로 이루어진 고전 레이아웃(홀리 그레일)과, 헤더-본문-푸터를 세로로 쌓고 본문이 남은 높이를 채워 푸터를 바닥에 붙이는 팬케이크 스택이다. 과거 float·테이블 핵이 필요했으나 Grid 한 줄로 해결된다.

언제 쓰나: 문서·관리 도구·앱 셸의 기본 골격에 쓴다. 모바일에서는 사이드바를 아래로 쌓거나 드로어로 숨긴다.

어울리는 상황: 개발자 도구·문서, 업무 도구·SaaS, 데스크톱 웹

라벨 근거: when이 문서·관리 도구·앱 셸의 기본 골격을 들고 모바일에서는 사이드바를 접으라고 적었다.

구현 요령:

- 팬케이크: body { min-height: 100dvh; display: grid; grid-template-rows: auto 1fr auto; }
- 홀리 그레일: .page { display: grid; grid-template: auto 1fr auto / auto 1fr auto; }
- 사이드바 폭 하한: grid-template-columns: minmax(150px, 25%) 1fr;
- 좁은 화면: @media (width < 768px) { .page { grid-template: auto auto 1fr auto auto / 1fr; } }

주의할 점:

- 100vh는 모바일 주소창 때문에 넘침 — 100dvh 또는 100svh 사용
- 사이드바를 시각적으로만 재배치하면 탭 순서가 어긋남

예시:

- [web.dev — Pancake Stack / Classic Holy Grail 데모](https://web.dev/articles/one-line-layouts)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### 벤토 그리드

Bento grid

분류: 2023년경 Apple 제품 발표 슬라이드·랜딩 페이지 계기로 대유행, CSS Grid로 구현 / 랜딩·마케팅 / 포트폴리오·브랜드 / 대시보드·데이터

도시락 칸처럼 크기가 다른 직사각형 타일을 하나의 그리드 안에 촘촘히 배치해 여러 기능·지표를 한눈에 보여주는 레이아웃이다. 큰 타일로 위계를 만들고 작은 타일로 보조 정보를 채운다.

언제 쓰나: 제품 기능 소개, 포트폴리오, 대시보드 요약에 효과적이다. 읽는 순서가 중요한 긴 설명이나 항목 수가 자주 바뀌는 목록에는 맞지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드, 대시보드·데이터

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 기능 소개·포트폴리오·대시보드 요약을 들고 읽는 순서가 중요한 긴 설명에는 맞지 않는다고 적었다.

구현 요령:

- .bento { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: minmax(160px, auto); gap: 16px; }
- 강조 타일: .tile--hero { grid-column: span 2; grid-row: span 2; }
- grid-auto-flow: dense;로 빈칸을 뒤 항목이 메우게 함(단, 시각 순서가 DOM과 달라짐)
- 좁은 화면: 2칼럼 → 1칼럼으로 칼럼 수를 줄이고 span을 1로 리셋
- 타일 내부는 컨테이너 쿼리로 타일 크기에 따라 레이아웃 전환(@container (inline-size > 400px))

주의할 점:

- dense 배치는 키보드 탐색 순서와 시각 순서를 어긋나게 한다
- 타일마다 시각 무게가 비슷하면 위계가 사라져 산만해진다

예시:

- [Bento Grids — 벤토 레이아웃 모음](https://bentogrids.com/)

출처:

- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)
- [Container size and style queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_size_and_style_queries)

### 메이슨리 / CSS Grid Lanes

Masonry layout (CSS Grid Lanes)

분류: 구 문법 Firefox Nightly 2020 → 최종 문법 display: grid-lanes 2025 확정, Safari 26.4 최초 정식 지원(Baseline 아님) / 포트폴리오·브랜드

높이가 제각각인 항목을 칼럼마다 빈틈없이 쌓는 핀터레스트식 레이아웃이다. 오랫동안 JS 라이브러리나 multi-column 핵이 필요했으나 CSS에서 display: grid-lanes로 표준화되었다.

언제 쓰나: 사진·작품 갤러리, 높이가 다른 카드 피드에 쓴다. 행 정렬이 필요한 표형 정보, 순서가 중요한 목록에는 피한다.

어울리는 상황: 포트폴리오·브랜드

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 사진·작품 갤러리와 카드 피드를 들고 행 정렬이 필요한 표형 정보에는 피하라고 적었다.

구현 요령:

- .gallery { display: grid; display: grid-lanes; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 16px; }  — grid를 먼저 선언해 미지원 브라우저 폴백
- 기능 감지: @supports (display: grid-lanes) { … } 또는 CSS.supports('display', 'grid-lanes')
- flow-tolerance 속성으로 항목을 다음 레인에 넣을지 판단하는 허용 오차를 조절
- 폴백 대안: columns: 240px; (multi-column — 단, 순서가 세로 방향으로 흐름)

주의할 점:

- 2026-11 기준 안정판 기본 지원은 Safari 26.4+뿐 — Chrome/Edge 140+·Firefox는 플래그 뒤(Firefox는 구 문법 grid-template-rows: masonry)
- 시각 순서가 좌→우로 흐르지 않아 키보드 탐색 순서가 혼란스러울 수 있다

예시:

- [WebKit Grid Lanes 데모](https://gridlanes.webkit.org/)

출처:

- [Introducing CSS Grid Lanes (WebKit)](https://webkit.org/blog/17660/introducing-css-grid-lanes/)
- [When will CSS Grid Lanes arrive? (WebKit, 2026-01)](https://webkit.org/blog/17758/when-will-css-grid-lanes-arrive-how-long-until-we-can-use-it/)
- [Grid lanes layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes)
- [CSS Grid Lanes (Can I use)](https://caniuse.com/css-grid-lanes)

### 스택(수직 간격 레이아웃 프리미티브)

The Stack (Every Layout)

분류: Every Layout(Heydon Pickering·Andy Bell, 2019~)이 정립, flex gap 2021 이후 더 단순 / 모든 유형

형제 요소 사이에만 일정한 세로 간격을 주는 레이아웃 프리미티브다. 각 컴포넌트가 바깥 마진을 갖지 않게 하고, 간격 책임을 부모 컨테이너로 옮겨 컴포넌트 재사용성을 높인다.

언제 쓰나: 글 본문, 폼 필드 묶음, 카드 내부 등 세로로 쌓이는 모든 곳의 기본값이다. 요소마다 간격이 달라야 하면 분할(split) 변형이나 개별 margin을 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 세로로 쌓이는 모든 곳의 기본값이라고 적었다.

구현 요령:

- .stack { display: flex; flex-direction: column; gap: var(--space, 1.5rem); }
- 올빼미 선택자 방식: .stack > * + * { margin-block-start: var(--space, 1.5rem); }
- 특정 항목 뒤를 밀어내기: .stack > .split-after { margin-block-end: auto; } (컨테이너 높이가 있을 때)
- 중첩 시 --space만 바꿔 리듬 단계 조절

주의할 점:

- flex column + gap 방식은 마진 상쇄(collapse)가 일어나지 않아 기존 마진 스타일과 섞으면 간격이 두 배가 된다

예시:

- [Every Layout — 레이아웃 프리미티브 목록](https://every-layout.dev/layouts)

출처:

- [Every Layout — Layouts](https://every-layout.dev/layouts)

### 사이드바(콘텐츠 기반 2단 레이아웃)

The Sidebar (Every Layout)

분류: Every Layout 2019~, flex-wrap 기반이라 모든 최신 브라우저 지원 / 모든 유형

한쪽은 고정된 이상 폭, 다른 쪽은 남은 폭을 채우다가 본문 폭이 컨테이너의 50% 이하가 되면 자동으로 세로로 쌓이는 2단 레이아웃이다. 미디어 쿼리 없이 컨테이너 폭에 반응한다.

언제 쓰나: 이미지+텍스트 미디어 오브젝트, 폼 라벨+입력, 본문+보조 패널에 쓴다. 정확한 브레이크포인트 지점을 디자이너가 통제해야 할 때는 컨테이너 쿼리가 더 명시적이다.

어울리는 상황: 모든 유형

라벨 근거: when이 미디어 오브젝트·폼 라벨처럼 어디에나 있는 2단 구조를 든다.

구현 요령:

- .with-sidebar { display: flex; flex-wrap: wrap; gap: 1rem; }
- .sidebar { flex-basis: 20rem; flex-grow: 1; }
- .not-sidebar { flex-basis: 0; flex-grow: 999; min-inline-size: 50%; }
- flex-grow: 999가 남는 공간을 사실상 독점해 사이드바를 이상 폭에 고정시키고, min-inline-size 50%가 줄바꿈 시점을 정한다

주의할 점:

- 사이드바 콘텐츠가 기준 폭보다 넓은 고정 요소(큰 이미지)면 의도보다 일찍 줄바꿈된다

예시:

- [Every Layout — The Sidebar](https://every-layout.dev/layouts/sidebar/)

출처:

- [Every Layout — The Sidebar](https://every-layout.dev/layouts/sidebar/)

### 클러스터(줄바꿈되는 가로 묶음)

The Cluster (Every Layout)

분류: Every Layout 2019~, flex gap(2021) 지원 후 마진 핵 불필요 / 모든 유형

폭이 제각각인 작은 항목(태그·버튼·내비 링크)을 가로로 늘어놓고 공간이 모자라면 자연스럽게 다음 줄로 넘기며, 항목 사이 간격을 일정하게 유지하는 레이아웃 프리미티브다.

언제 쓰나: 태그 목록, 툴바 버튼, 헤더의 로고+메뉴 묶음에 쓴다. 항목 폭을 균일하게 맞춰야 하면 Grid나 Switcher가 맞다.

어울리는 상황: 모든 유형

라벨 근거: when이 태그 목록·툴바 버튼·헤더 메뉴처럼 어디에나 있는 가로 묶음을 든다.

구현 요령:

- .cluster { display: flex; flex-wrap: wrap; gap: var(--space, 1rem); justify-content: flex-start; align-items: center; }
- 헤더 양끝 배치: justify-content: space-between;
- 행/열 간격 분리: gap: 0.5rem 1rem;

주의할 점:

- space-between은 마지막 줄 항목을 양끝으로 흩어 놓아 어색할 수 있다

예시:

- [Every Layout — 레이아웃 프리미티브 목록](https://every-layout.dev/layouts)

출처:

- [Every Layout — Layouts](https://every-layout.dev/layouts)

### 스위처(임계폭 기반 가로↔세로 전환)

The Switcher (Every Layout)

분류: Heydon Pickering의 'Flexbox Holy Albatross'(2019)에서 발전 / 랜딩·마케팅

컨테이너 폭이 임계값보다 넓으면 항목들을 같은 폭으로 가로 배치하고, 좁으면 한 번에 모두 세로로 쌓는다. 중간 상태(2+1 배치)가 생기지 않는 것이 Cluster와의 차이다.

언제 쓰나: 가격 플랜 3단, 기능 소개 3~4칸, 통계 카드 행처럼 '모두 가로 아니면 모두 세로'가 자연스러운 곳에 쓴다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 가격 플랜 3단과 기능 소개 칸을 든다.

구현 요령:

- .switcher { display: flex; flex-wrap: wrap; gap: 1rem; --threshold: 30rem; }
- .switcher > * { flex-grow: 1; flex-basis: calc((var(--threshold) - 100%) * 999); }  — 좁으면 큰 양수(세로), 넓으면 음수→무효→0(가로)
- 항목 수 제한: .switcher > :nth-last-child(n+5), .switcher > :nth-last-child(n+5) ~ * { flex-basis: 100%; }
- 자식에 max-inline-size: 100%로 긴 중첩 요소 넘침 방지

주의할 점:

- 항목이 많으면 임계폭 이상에서도 너무 좁아짐 — 수량 제한 선택자 필수

예시:

- [W3C Design System — Switcher](https://design-system.w3.org/layouts/switcher.html)
- [Every Layout — The Switcher](https://every-layout.dev/layouts/switcher/)

출처:

- [Every Layout — The Switcher](https://every-layout.dev/layouts/switcher/)

### 센터·박스·커버 레이아웃 프리미티브

Center, Box & Cover primitives

분류: Every Layout 2019~; place-items는 Grid 정착과 함께 Widely available / 모든 유형

Center는 최대 폭을 둔 가로 중앙 정렬 래퍼, Box는 패딩·테두리만 책임지는 상자, Cover는 최소 높이 안에서 주요 요소를 수직 중앙에 두고 머리·꼬리 요소를 위아래에 붙인다. 작은 프리미티브들을 조합해 페이지를 구성하는 사고방식이다.

언제 쓰나: 히어로 섹션(Cover), 본문 래퍼(Center), 카드·콜아웃(Box)처럼 반복되는 구조에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 히어로·본문 래퍼·카드처럼 반복되는 구조 전반에 쓴다고 적었다.

구현 요령:

- Center: .center { box-sizing: content-box; max-inline-size: 60ch; margin-inline: auto; padding-inline: 1rem; }
- 완전 중앙: .parent { display: grid; place-items: center; }
- Cover: .cover { display: flex; flex-direction: column; min-block-size: 100svh; } .cover > .principal { margin-block: auto; }
- Box: .box { padding: var(--space); border: 1px solid; } — 고대비 모드 대비 테두리는 transparent라도 남김

주의할 점:

- 100vh 대신 svh/dvh를 써야 모바일 주소창에 가려지지 않는다

예시:

- [Every Layout — 레이아웃 프리미티브 목록](https://every-layout.dev/layouts)
- [web.dev — Super Centered 데모](https://web.dev/articles/one-line-layouts)

출처:

- [Every Layout — Layouts](https://every-layout.dev/layouts)
- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### 풀블리드·브레이크아웃 그리드

Full-bleed & breakout layout

분류: Rachel Andrew 해설(2017) → Comeau(2020) 대중화, 서브그리드(2023)와 결합 가능 / 콘텐츠·읽기 / 개발자 도구·문서

본문은 읽기 좋은 폭의 가운데 칼럼에 두고, 특정 이미지·인용·배너만 더 넓은 칼럼이나 화면 끝까지 '튀어나가게' 하는 레이아웃이다. 이름 붙인 그리드 라인으로 음수 마진이나 100vw 핵 없이 구현한다.

언제 쓰나: 블로그·에디토리얼·문서 사이트처럼 긴 글에 큰 이미지·코드·표가 섞일 때 쓴다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서

라벨 근거: when이 블로그·에디토리얼·문서 사이트의 긴 글을 든다.

구현 요령:

- Comeau 방식: .wrapper { display: grid; grid-template-columns: 1fr min(65ch, 100%) 1fr; } .wrapper > * { grid-column: 2; } .full-bleed { grid-column: 1 / -1; }
- Mulligan 방식: grid-template-columns: [full-start] minmax(var(--gap), 1fr) [feature-start] minmax(0, 5rem) [popout-start] minmax(0, 2rem) [content-start] min(50ch, 100% - var(--gap) * 2) [content-end] minmax(0, 2rem) [popout-end] minmax(0, 5rem) [feature-end] minmax(var(--gap), 1fr) [full-end];
- 배치: .content > * { grid-column: content; } .popout { grid-column: popout; } .full { grid-column: full; } — 이름-start/-end 라인이 영역 이름을 만든다
- minmax(0, …) 트랙은 좁은 화면에서 0으로 접혀 브레이크아웃이 자연히 사라진다

주의할 점:

- ch는 '0' 글리프 폭 기준이고 요소 자신의 font-size에 따라 달라짐 — 작은 캡션에선 폭이 달라지므로 rem 고정값이 안전
- 100vw 방식은 세로 스크롤바 폭만큼 가로 스크롤을 만든다

예시:

- [Josh W. Comeau 블로그(본문이 이 기법 사용)](https://www.joshwcomeau.com/css/full-bleed/)
- [Ryan Mulligan — 브레이크아웃 데모](https://ryanmulligan.dev/blog/layout-breakouts/)

출처:

- [Full-Bleed Layout Using CSS Grid (Josh W. Comeau)](https://www.joshwcomeau.com/css/full-bleed/)
- [Layout Breakouts with CSS Grid (Ryan Mulligan)](https://ryanmulligan.dev/blog/layout-breakouts/)
- [Breaking out with CSS Grid explained (Rachel Andrew)](https://rachelandrew.co.uk/archives/2017/06/01/breaking-out-with-css-grid-explained/)
- [Fluid Breakout Layout with CSS Grid (Viget)](https://viget.com/articles/fluid-breakout-layout-css-grid)

### 비대칭·겹침 레이아웃

Asymmetric & overlapping grid layouts

분류: Jen Simmons가 2016~2018 Grid 출시 전후로 '인쇄 같은 웹 레이아웃' 실험을 대중화 / 랜딩·마케팅 / 포트폴리오·브랜드

그리드 항목을 같은 셀 범위에 배치해 이미지 위에 텍스트를 겹치거나, 칼럼 폭을 일부러 불균등하게 나눠 잡지·포스터 같은 긴장감을 만드는 기법이다. 절대 위치 없이 Grid만으로 겹침을 만들 수 있어 반응형 대응이 쉽다.

언제 쓰나: 브랜드·캠페인·포트폴리오 히어로 등 개성이 중요한 화면에 쓴다. 정보 밀도가 높은 업무 화면에서는 산만함을 키운다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 정보 밀도 높음, 업무 도구·SaaS

라벨 근거: when이 브랜드·캠페인·포트폴리오 히어로에 맞고 정보 밀도가 높은 업무 화면에서는 산만함을 키운다고 적었다.

구현 요령:

- 겹침: .hero { display: grid; } .hero > * { grid-area: 1 / 1; } — 이미지와 텍스트를 같은 셀에 쌓고 z-index로 순서
- 부분 겹침: .img { grid-column: 1 / 8; grid-row: 1 / 3; } .text { grid-column: 6 / 13; grid-row: 2 / 4; }
- 불균등 칼럼: grid-template-columns: 2fr 1fr 3fr; 또는 황금비 1fr 1.618fr
- 좁은 화면에서는 겹침을 해제하고 단일 칼럼으로 되돌린다(@media/@container)

주의할 점:

- 겹친 텍스트의 배경 대비가 이미지에 따라 달라짐 — 반투명 오버레이·text-shadow로 대비 확보
- 시각 순서와 DOM 순서 불일치

예시:

- [Jen Simmons — Experimental Layout Lab(Study of Overlap 등)](https://labs.jensimmons.com/)

출처:

- [The Experimental Layout Lab of Jen Simmons](https://labs.jensimmons.com/)

### 스티키 포지셔닝

position: sticky

분류: Safari 6.1(2013) 접두사 → 2017년경 전 브라우저, Widely available / 콘텐츠·읽기 / 개발자 도구·문서 / 커머스

스크롤 전에는 일반 흐름에 있다가 지정한 임계 위치(top 등)에 닿으면 그 자리에 고정되는 위치 지정 방식이다. 고정 헤더·목차·표 머리글·목록 섹션 제목에 JS 없이 쓴다.

언제 쓰나: 긴 문서의 목차, 표 헤더, 장바구니 요약 패널 등에 쓴다. 작은 모바일 화면에 높은 sticky 요소를 여러 개 쌓으면 읽을 영역이 사라진다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서, 커머스

라벨 근거: when이 긴 문서의 목차·표 헤더·장바구니 요약 패널을 든다.

구현 요령:

- header { position: sticky; top: 0; z-index: 10; }
- 목록 섹션 제목: dt { position: sticky; top: -1px; }
- 앵커 이동 시 가림 방지: html { scroll-padding-top: var(--header-h); }
- 고정 상태 스타일링: .header { container-type: scroll-state; } @container scroll-state(stuck: top) { .inner { box-shadow: … } } (Chrome 133+)

주의할 점:

- inset(top 등)이 auto면 relative처럼 동작한다
- 중간 조상에 overflow: hidden이 있으면 sticky가 그 상자를 기준으로 동작해 화면에 붙지 않는다 — 가장 흔한 버그
- 부모(포함 블록) 범위를 벗어나 붙어 있을 수 없다

예시:

- [MDN — sticky 목록 제목 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/position)

출처:

- [position (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/position)
- [CSS scroll-state() queries (Chrome for Developers)](https://developer.chrome.com/blog/css-scroll-state-queries)

### 스크롤 스냅

CSS Scroll Snap

분류: 현행 문법 2019년경 전 브라우저 지원, Widely available / 모바일 앱 / 터치 우선

스크롤이 끝날 때 지정한 자식 요소의 시작·가운데·끝에 정확히 멈추게 하는 기능이다. JS 없이 캐러셀·가로 카드 스크롤·풀페이지 섹션을 만들 수 있다.

언제 쓰나: 가로 스크롤 카드, 이미지 갤러리, 온보딩 슬라이드에 쓴다. 항목 높이가 화면보다 클 수 있는 세로 콘텐츠에 mandatory를 쓰면 내용을 볼 수 없게 된다.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 가로 스크롤 카드·이미지 갤러리·온보딩 슬라이드를 든다.

구현 요령:

- .scroller { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scroll-padding-inline: 1rem; }
- .scroller > * { flex: 0 0 80%; scroll-snap-align: center; }
- 한 칸씩 강제: scroll-snap-stop: always; (빠른 스크롤 방해 가능)
- 스냅 상태 스타일: @container scroll-state(snapped: x) { … } (Chrome 133+)
- 가로 스크롤 힌트: 다음 카드가 일부 보이도록 항목 폭을 100% 미만으로

주의할 점:

- mandatory + 화면보다 큰 자식 = 일부 콘텐츠에 도달 불가
- scroll-snap-align이 없는 자식은 mandatory에서 접근 불가
- proximity의 스냅 거리는 브라우저마다 다르다

예시:

- [MDN — Scroll snap 기본 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll_snap/Basic_concepts)

출처:

- [Basic concepts of scroll snap (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll_snap/Basic_concepts)
- [CSS scroll-state() queries (Chrome for Developers)](https://developer.chrome.com/blog/css-scroll-state-queries)

### 간격 스케일·간격 토큰

Spacing scale / space tokens

분류: 디자인 토큰 문화와 함께 2018년 이후 정착, Utopia 2020~ / 모든 유형

임의 px 값 대신 정해진 단계(3xs~3xl)만 쓰도록 간격을 토큰화한 체계다. 기하급수적으로 커지는 단계를 쓰면 작은 간격은 촘촘히, 큰 간격은 성기게 선택지가 배치돼 위계 표현이 쉽다. 유동 간격(clamp)과 결합하면 화면 폭에 따라 비례적으로 변한다.

언제 쓰나: 모든 디자인 시스템의 기초로 쓴다. 단계가 너무 많으면(15개 이상) 시스템의 의미가 약해진다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 디자인 시스템의 기초라고 적었다.

구현 요령:

- 고정 스케일 예: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 (px)
- Utopia 방식: Step 0(본문 크기)을 기준으로 배수 0.25·0.5·0.75·1·1.5·2·3·4·6 → --space-3xs ~ --space-3xl
- 유동 간격: --space-m: clamp(1.125rem, 1.0815rem + 0.2174vw, 1.25rem);
- 공간 쌍(pair): --space-s-l: clamp(…) — 작은 화면에선 s, 큰 화면에선 l로 보간해 더 극적인 변화
- 근접성 원칙: 관련 요소 간격 < 그룹 간 간격 < 섹션 간 간격

주의할 점:

- 컴포넌트 내부 간격과 레이아웃 간격을 같은 토큰으로 섞으면 수정 시 연쇄 영향이 커진다

예시:

- [Utopia 공간 계산기](https://utopia.fyi/space/calculator/)

출처:

- [Utopia — Fluid space calculator](https://utopia.fyi/space/calculator/)
- [Meet Utopia: Designing And Building With Fluid Type And Space Scales (Smashing Magazine)](https://www.smashingmagazine.com/2021/04/designing-developing-fluid-type-space-scales/)
- [Intro to the 8-Point Grid System (spec.fm)](https://spec.fm/specifics/8-pt-grid)

### 논리 속성(방향 독립 레이아웃)

CSS logical properties

분류: 2017~2021에 걸쳐 주요 속성 전 브라우저 지원, Widely available / 모든 유형

left/right/top/bottom·width/height 대신 inline/block·start/end 축으로 여백과 크기를 지정하는 속성들이다. 아랍어·히브리어 같은 RTL이나 세로쓰기에서 별도 스타일시트 없이 레이아웃이 뒤집힌다.

언제 쓰나: 다국어(특히 RTL) 서비스와 재사용 컴포넌트 라이브러리에서 기본으로 쓴다. 화면의 물리 방향을 따라야 하는 것(예: 화면 오른쪽 아래 고정 버튼)은 물리 속성이 맞을 수 있다.

어울리는 상황: 모든 유형

라벨 근거: when이 다국어 서비스와 재사용 컴포넌트 라이브러리에서 기본으로 쓴다고 적었다.

구현 요령:

- margin-inline: auto; (가로 중앙) / padding-block: 1rem; (상하)
- inline-size: 20rem; max-inline-size: 65ch; (= width, max-width)
- inset-inline-start: 0; (LTR에선 left, RTL에선 right)
- border-start-start-radius 등 모서리도 논리값 제공
- <html dir="rtl">만 바꾸면 전체가 뒤집히는지 점검

주의할 점:

- transform: translateX 같은 값은 논리화되지 않아 RTL에서 직접 반전 필요

예시:

- [MDN — 논리 속성 가이드](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values)

출처:

- [CSS logical properties and values (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values)

### scroll-state 컨테이너 쿼리

Container scroll-state queries

분류: Chrome 133(2025-02) 최초, 2026년에도 Baseline 아님 / 모든 유형

컨테이너가 sticky로 붙었는지(stuck), 스냅됐는지(snapped), 넘쳐서 스크롤 가능한지(scrollable)를 CSS로 질의해 스타일을 바꾸는 기능이다. 붙은 헤더에 그림자를 넣는 등 기존에 IntersectionObserver JS가 필요하던 일을 대체한다.

언제 쓰나: 붙은 헤더 강조, 스냅된 슬라이드 강조, 스크롤 가능 영역에 그림자 힌트를 줄 때 점진적 향상으로 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 붙은 헤더·스냅 슬라이드 강조를 점진적 향상으로 쓴다고 적어 특정 제품에 묶이지 않는다.

구현 요령:

- .site-header { position: sticky; top: 0; container-type: scroll-state; }
- @container scroll-state(stuck: top) { .site-header > .inner { box-shadow: 0 2px 8px rgb(0 0 0 / .15); } }
- @container scroll-state(snapped: x) { .slide > * { scale: 1.05; } }
- @container scroll-state(scrollable: right) { .fade-hint { opacity: 1; } }

주의할 점:

- 2026년 기준 Chromium 중심의 제한적 지원(Limited availability) — 핵심 기능에 의존 금지
- 쿼리 대상은 컨테이너의 자손이므로 컨테이너 자신이 아닌 내부 요소를 스타일링해야 한다

예시:

- [Chrome for Developers — scroll-state 데모 글](https://developer.chrome.com/blog/css-scroll-state-queries)

출처:

- [CSS scroll-state() queries (Chrome for Developers)](https://developer.chrome.com/blog/css-scroll-state-queries)
- [Using container scroll-state queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_conditional_rules/Container_scroll-state_queries)


## 반응형 (25개)

### 모바일 퍼스트

Mobile-first CSS

분류: Luke Wroblewski 'Mobile First'(2011) 제안 이후 업계 표준 / 모바일 앱

가장 좁은 화면용 스타일을 기본으로 작성하고, 공간이 넓어질 때 min-width(또는 width >=) 쿼리로 기능과 레이아웃을 덧붙이는 작성 순서다. 작은 화면에서 핵심 콘텐츠 우선순위를 먼저 정하게 만들고, 작은 기기가 불필요한 데스크톱 규칙을 덮어쓰는 비용을 줄인다.

언제 쓰나: 새로 만드는 반응형 사이트의 기본 전략이다. 데스크톱 전용 업무 도구처럼 주 사용 환경이 넓은 화면이면 데스크톱 퍼스트가 더 자연스러울 수 있다.

어울리는 상황: 모바일 앱

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 새 반응형 사이트의 기본 전략이고 주 사용 환경이 넓은 업무 도구는 데스크톱 퍼스트가 자연스럽다고 적었다.

구현 요령:

- 기본(쿼리 없음) = 단일 칼럼·세로 쌓기, 큰 화면에서 @media (width >= 48em) { … }로 칼럼 추가
- <meta name="viewport" content="width=device-width, initial-scale=1"> 필수
- 브레이크포인트를 em 단위로 지정하면 사용자 글꼴 크기 확대 시에도 레이아웃이 비례해 전환된다
- hover 효과·큰 이미지 등은 넓은 화면/정밀 포인터 쿼리 안에서만 추가

주의할 점:

- '모바일 = 기능 축소'로 오해해 모바일 사용자에게 핵심 기능을 숨기면 안 된다

예시:

- [MDN — media query 사용법](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

출처:

- [Using media queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

### 콘텐츠 기반 브레이크포인트

Content-driven breakpoints

분류: 2012년경부터 'device-agnostic' 원칙으로 확산 / 모든 유형

특정 기기 폭(375·768·1024) 대신, 창을 늘리고 줄이며 콘텐츠가 깨지거나 어색해지는 지점에 브레이크포인트를 둔다. 기기 종류가 끝없이 늘어나는 상황에서 유지보수가 쉬워진다.

언제 쓰나: 모든 반응형 작업의 원칙. 디자인 시스템 차원의 '공통 브레이크포인트 토큰'은 몇 개(3~5개)만 두고, 컴포넌트별 미세 조정은 컨테이너 쿼리로 처리한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 반응형 작업의 원칙이라고 적었다.

구현 요령:

- 행 길이가 75자를 넘는 지점, 카드가 너무 넓어지는 지점 등 콘텐츠 기준으로 결정
- 공통 토큰 예: --bp-sm: 36em; --bp-md: 48em; --bp-lg: 64em; --bp-xl: 80em;
- Android도 기기가 아닌 '창 크기 클래스'(600dp·840dp 등)로 분기하도록 권장
- 컴포넌트 수준 분기는 @container로 옮겨 페이지 브레이크포인트 수를 줄인다

주의할 점:

- CSS 변수는 @media 조건 안에서 쓸 수 없어 브레이크포인트 토큰은 전처리기나 문서로 관리해야 한다

예시:

- [Android — 창 크기 클래스 사용](https://developer.android.com/develop/ui/views/layout/use-window-size-classes)

출처:

- [Using media queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)
- [Use window size classes (Android Developers)](https://developer.android.com/develop/ui/views/layout/use-window-size-classes)

### 미디어 쿼리 범위 문법

Media query range syntax

분류: Firefox 63(2018)·Chrome 104(2022)·Safari 16.4(2023) — 현재 Widely available / 모든 유형

min-width/max-width 대신 비교 연산자(>=, <, <=)로 범위를 쓰는 Media Queries Level 4 문법이다. 경계값 포함/제외를 명확히 표현해, max-width: 767px처럼 1px 빼는 관행과 소수 픽셀 폭에서의 틈을 없앤다.

언제 쓰나: 새 코드에서는 기본으로 쓴다. 매우 오래된 브라우저 지원이 필요하면 min-/max- 문법.

어울리는 상황: 모든 유형

라벨 근거: when이 새 코드에서 기본으로 쓴다고 적었다.

구현 요령:

- @media (width >= 600px) { … }
- @media (400px <= width <= 700px) { … }  — 양쪽 포함
- @media (width < 48em) { … }  — 경계 제외, 'max-width: 47.99em' 같은 핵 불필요
- @container (10em <= width <= 20em) { … } — 컨테이너 쿼리에도 동일 문법

주의할 점:

- Safari 16.4 미만(2023 이전) 구형 브라우저는 범위 문법을 무시한다

예시:

- [MDN — 범위 문법 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

출처:

- [Using media queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

### 유동 타이포그래피(clamp)

Fluid typography with clamp()

분류: clamp() 2020년 전 브라우저 지원(Widely available) — 이전엔 calc()+미디어쿼리 'CSS lock' / 랜딩·마케팅

clamp(최소, rem+vw 선호값, 최대)로 글자 크기가 두 뷰포트 폭 사이에서 선형으로 보간되게 한다. 브레이크포인트마다 크기를 계단식으로 바꾸는 대신 모든 폭에서 자연스럽게 커진다.

언제 쓰나: 제목·디스플레이 텍스트에 특히 효과적이다. 본문은 변화 폭을 작게(예: 16→18px) 잡는다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 제목·디스플레이 텍스트에 특히 효과적이라고 적었다.

구현 요령:

- 공식: slope = (maxSize − minSize) / (maxWidth − minWidth); intercept = minSize − minWidth × slope; font-size: clamp(min, intercept + slope×100vw, max)
- 예: 320px에서 1rem → 1440px에서 2rem = clamp(1rem, 0.7143rem + 1.4286vw, 2rem)
- 선호값에 반드시 rem 항을 섞는다(순수 vw는 브라우저 확대에 반응하지 않음)
- 컴포넌트 단위 유동 크기: font-size: clamp(1rem, 0.8rem + 2cqi, 1.5rem); (컨테이너 기준)

주의할 점:

- 최대/최소 비율이 너무 크면 확대(줌) 200% 시 텍스트가 충분히 커지지 않아 WCAG 1.4.4를 어길 수 있다 — 최대값이 최소값의 2.5배를 넘지 않게 하는 경험칙이 흔함
- 계산값이 읽기 어려워 유지보수가 어렵다 — 변수·계산기로 관리

예시:

- [Utopia clamp 계산기](https://utopia.fyi/clamp/calculator/)

출처:

- [Utopia — Designing with fluid type scales: clamp](https://utopia.fyi/blog/clamp/)
- [Utopia — Clamp calculator](https://utopia.fyi/clamp/calculator/)

### Utopia 유동 타입·간격 스케일

Utopia fluid type & space scales

분류: James Gilyead·Trys Mudford, 2020년 공개 — npm utopia-core 등 도구화 / 모든 유형

작은 화면용 타입 스케일(최소 뷰포트·기준 크기·비율)과 큰 화면용 스케일을 각각 정하고 그 사이를 clamp로 보간하는 체계다. 같은 기준값에서 간격 스케일까지 파생해 글자와 여백이 함께 비례적으로 커진다.

언제 쓰나: 디자인 시스템 전체의 타이포·간격 토큰을 유동화할 때 쓴다. 디자이너가 두 끝 화면(예: 360px, 1240px)만 디자인하면 되는 협업 방식이다.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템 전체의 타이포·간격 토큰에 쓴다고 적었다.

구현 요령:

- 입력: 최소 뷰포트 320px·기준 18px·비율 1.2(Minor Third) / 최대 뷰포트 1240px·기준 20px·비율 1.25(Major Third)
- 출력: --step--2 ~ --step-5 CSS 변수 (각각 clamp 식)
- 간격: Step 0 크기에 배수를 곱해 --space-3xs ~ --space-3xl + 단계 쌍 --space-s-m
- 컨테이너 기준 스케일도 생성 가능(utopia-core: 뷰포트 대신 cqi 사용)
- 작은 화면은 비율을 낮게, 큰 화면은 높게 잡아 제목 크기 차이를 큰 화면에서 극적으로

주의할 점:

- 단계가 많으면 큰 화면에서 최상위 단계가 지나치게 커진다 — 최대 단계 수 제한

예시:

- [Utopia 타입 스케일 계산기](https://utopia.fyi/type/)

출처:

- [Utopia — Fluid type scale calculator](https://utopia.fyi/type/)
- [Utopia — Fluid space calculator](https://utopia.fyi/space/calculator/)
- [Meet Utopia: Designing And Building With Fluid Type And Space Scales (Smashing Magazine)](https://www.smashingmagazine.com/2021/04/designing-developing-fluid-type-space-scales/)

### 컨테이너 쿼리(크기)

Container size queries

분류: Chrome 105·Safari 16(2022), Firefox 110(2023-02) — Baseline 2023, 2026년 기준 사실상 Widely available / 모든 유형

뷰포트가 아니라 컴포넌트를 감싸는 부모 컨테이너의 폭에 따라 스타일을 바꾸는 기능이다. 같은 카드가 좁은 사이드바와 넓은 본문 어디에 놓여도 스스로 알맞은 레이아웃을 고른다.

언제 쓰나: 재사용 컴포넌트(카드·미디어 오브젝트·위젯)의 반응형은 컨테이너 쿼리, 페이지 골격 전환은 미디어 쿼리로 나눠 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 재사용 컴포넌트의 반응형 처리 전반에 쓴다고 적었다.

구현 요령:

- .card-wrap { container-type: inline-size; container-name: card; }  (축약: container: card / inline-size)
- @container card (width > 400px) { .card { display: grid; grid-template-columns: 1fr 2fr; } }
- 범위 문법 지원: @container (10em <= width <= 20em) { … }
- 카드에 .c-article--horizontal 같은 변형 클래스를 만들 필요가 사라진다

주의할 점:

- container-type이 있는 요소 자신은 쿼리할 수 없다 — 스타일링 대상은 자손
- container-type: size는 높이에도 size containment를 걸어 콘텐츠 높이가 0이 될 수 있다 — 대부분 inline-size 사용

예시:

- [Ahmad Shadeed — 컨테이너 쿼리 카드 데모](https://ishadeed.com/article/container-queries-are-finally-here/)

출처:

- [Container size and style queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_size_and_style_queries)
- [@container (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@container)
- [Container Queries Are Finally Here (Ahmad Shadeed)](https://ishadeed.com/article/container-queries-are-finally-here/)

### 컨테이너 쿼리 단위

Container query units (cqi, cqw…)

분류: 컨테이너 크기 쿼리와 함께 2023 Baseline / 모든 유형

cqw·cqh·cqi·cqb·cqmin·cqmax는 가장 가까운 쿼리 컨테이너 크기의 1%를 뜻하는 길이 단위다. 컴포넌트 내부의 글자·간격·아이콘을 컨테이너 크기에 비례시켜 '컴포넌트 단위 유동 디자인'을 가능하게 한다.

언제 쓰나: 카드 제목, 배지, 위젯 내부 패딩처럼 컴포넌트 크기에 맞춰 스케일되어야 하는 값에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 컴포넌트 크기에 맞춰 스케일되는 값 전반에 쓴다고 적었다.

구현 요령:

- h2 { font-size: max(1.5em, 1.23em + 2cqi); }
- padding: clamp(0.75rem, 4cqi, 2rem);
- 가로쓰기에서 cqi = 컨테이너 inline-size의 1% (cqw보다 쓰기 방향 독립적)
- 조상에 컨테이너가 없으면 작은 뷰포트 단위(svw 등)로 대체된다

주의할 점:

- rem 항 없이 cqi만 쓰면 사용자 글꼴 확대에 반응하지 않는다

예시:

- [MDN — 컨테이너 쿼리 단위 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries)

출처:

- [CSS container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries)

### 컨테이너 스타일 쿼리

Container style queries

분류: Chrome 111(2023) → 2026-05 Baseline 신규 지원 / 모든 유형

컨테이너의 커스텀 속성 값을 조건으로 자손 스타일을 바꾸는 기능이다. 테마·변형(variant)을 클래스 조합 대신 --variant: featured 같은 값 하나로 전달할 수 있다.

언제 쓰나: 카드 강조 변형, 섹션별 테마, 숫자 기반 조건(칼럼 수 등)에 쓴다. 일반 CSS 속성(color 등)을 조건으로 하는 것은 아직 표준화 범위 밖이다.

어울리는 상황: 모든 유형

라벨 근거: when이 카드 변형·섹션 테마처럼 컴포넌트 전반의 변형 전달에 쓴다고 적었다.

구현 요령:

- .card { --variant: featured; }
- @container style(--variant: featured) { .card__title { color: var(--accent); } }
- 범위형: @container style(--columns >= 3) { … }
- @property로 등록한 속성은 동등한 값(blue와 #0000ff)도 일치로 판정

주의할 점:

- 현재 커스텀 속성만 조건으로 쓸 수 있다
- 2026-05에야 Baseline 신규 — 구형 Firefox/Safari 사용자를 고려해 폴백 유지

예시:

- [MDN — 스타일 쿼리 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_size_and_style_queries)

출처:

- [Container size and style queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_size_and_style_queries)
- [May 2026 Baseline monthly digest (web.dev)](https://web.dev/blog/baseline-digest-may-2026)

### 인트린식 디자인

Intrinsic web design

분류: Jen Simmons 'Intrinsic Web Design'(2018) 명명, CSS Grid·min()/max()/clamp()(2020) 정착 후 실용화 / 모든 유형

고정 브레이크포인트보다 콘텐츠 고유 크기(min-content·max-content)와 fr·minmax()·min()/max()/clamp() 같은 유연한 규칙으로 레이아웃이 스스로 적응하게 하는 접근이다. Jen Simmons가 2018년 제안했으며, 반응형을 쿼리로 스타일을 갈아끼우는 방식에서 규칙이 크기를 스스로 정하게 하는 방식으로 바꾼다.

언제 쓰나: 컴포넌트·카드 목록·폼처럼 다양한 맥락에 놓이는 UI에 기본으로 쓴다. 디자인상 특정 폭에서 의도적으로 구조를 크게 바꿔야 할 때만 쿼리를 더한다.

어울리는 상황: 모든 유형

라벨 근거: when이 다양한 맥락에 놓이는 UI에 기본으로 쓴다고 적었다.

구현 요령:

- 폭 제한: width: clamp(23ch, 60%, 46ch);
- 넘침 방지 최소값: minmax(min(100%, 20rem), 1fr)
- 콘텐츠 맞춤 열: grid-template-columns: max-content 1fr;
- fit-content(300px)로 '내용만큼, 단 300px까지'
- Every Layout의 Sidebar·Switcher처럼 flex-basis 계산으로 쿼리 없는 전환

주의할 점:

- 규칙들이 맞물려 정해지는 결과를 예측하기 어려워, 극단적 콘텐츠(아주 긴 단어·빈 값)로 테스트해야 한다

예시:

- [Jen Simmons — Experimental Layout Lab](https://labs.jensimmons.com/)
- [web.dev — Clamping My Style 데모](https://web.dev/articles/one-line-layouts)

출처:

- [The Experimental Layout Lab of Jen Simmons](https://labs.jensimmons.com/)
- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)
- [Every Layout — Layouts](https://every-layout.dev/layouts)

### 새 뷰포트 단위(svh·lvh·dvh)

Small, large & dynamic viewport units

분류: Safari 15.4·Firefox 101·Chrome 108(2022) — Baseline 2022, Widely available / 모바일 앱

모바일 브라우저 주소창이 접히고 펼쳐질 때 생기는 100vh 문제를 해결하는 단위다. sv*는 툴바가 펼쳐진 작은 뷰포트, lv*는 접힌 큰 뷰포트, dv*는 현재 상태를 실시간 추적한다.

언제 쓰나: 히어로·풀스크린 섹션은 svh(항상 화면 안에 들어감), 앱 셸처럼 실제 보이는 영역에 정확히 맞춰야 하면 dvh, 배경처럼 가려져도 되는 요소는 lvh를 쓴다.

어울리는 상황: 모바일 앱

라벨 근거: summary가 모바일 브라우저 주소창 문제를 다루고 when이 히어로·앱 셸 높이를 든다.

구현 요령:

- .hero { min-height: 100svh; }
- .app-shell { height: 100dvh; }
- 폴백: height: 100vh; height: 100dvh; (두 줄 선언)
- 기존 vh는 lvh와 같다(큰 뷰포트 기준)
- 가상 키보드는 기본적으로 뷰포트 단위에 영향 없음 — 필요 시 <meta name="viewport" content="…, interactive-widget=resizes-content"> (Chromium)

주의할 점:

- dvh는 스크롤 중 크기가 바뀌어 레이아웃 이동을 유발할 수 있다 — 큰 블록에는 svh 선호
- dv* 값 갱신은 60fps가 아니라 스로틀링된다

예시:

- [Viewport units 비교 데모(flackr)](https://flackr.github.io/web-demos/viewport/units)

출처:

- [The large, small, and dynamic viewport units (web.dev)](https://web.dev/blog/viewport-units)

### 반응형 이미지(srcset·sizes)

Responsive images: srcset & sizes

분류: srcset/sizes 2014~2016 전 브라우저 지원, loading=lazy 2020~ / 커머스 / 콘텐츠·읽기 / 랜딩·마케팅

같은 이미지를 여러 해상도로 준비하고 srcset(파일+폭 w 서술자)과 sizes(표시 폭)로 브라우저가 화면 폭·픽셀 밀도에 맞는 파일을 고르게 한다. 모바일에 데스크톱용 거대한 이미지를 보내는 낭비를 막는다.

언제 쓰나: 콘텐츠 이미지(히어로·기사 사진·상품)는 거의 항상 쓴다. 고정 크기 아이콘·로고는 x 서술자나 SVG가 맞다.

어울리는 상황: 커머스, 콘텐츠·읽기, 랜딩·마케팅

라벨 근거: when이 히어로·기사 사진·상품 같은 콘텐츠 이미지를 든다.

구현 요령:

- <img srcset="a-480.jpg 480w, a-800.jpg 800w, a-1600.jpg 1600w" sizes="(width <= 600px) 100vw, 50vw" src="a-800.jpg" alt="…">
- 고정 표시 크기는 밀도 서술자: srcset="logo.png, logo@2x.png 2x"
- width/height 속성을 반드시 넣어 로딩 전 공간 예약(CLS 방지) + img { max-width: 100%; height: auto; }
- 화면 밖 이미지: loading="lazy" decoding="async", LCP 이미지는 fetchpriority="high"이고 lazy 금지
- sizes의 슬롯 폭에는 % 사용 불가(vw·px·calc는 가능), 첫 일치 조건이 쓰인다

주의할 점:

- sizes를 생략하면 100vw로 가정해 필요 이상 큰 파일을 받는다
- LCP 이미지에 lazy를 걸면 핵심 지표가 나빠진다

예시:

- [MDN — Responsive images 예제](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)

출처:

- [Responsive images (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)

### 아트 디렉션(<picture>)

Art direction with <picture>

분류: <picture> 2015~2016 전 브라우저 지원 / 랜딩·마케팅

화면 크기에 따라 단순히 해상도가 아니라 구도 자체가 다른 이미지(가로형 와이드샷 ↔ 세로형 클로즈업)를 보여주는 기법이다. <picture>의 <source media>로 조건별 이미지를 지정한다. 포맷 분기(AVIF→WebP→JPEG)에도 같은 요소를 쓴다.

언제 쓰나: 히어로 배너처럼 작은 화면에서 피사체가 너무 작아지는 경우에 쓴다. 단순히 크기만 다르면 img srcset으로 충분하다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 작은 화면에서 피사체가 너무 작아지는 히어로 배너를 든다.

구현 요령:

- <picture><source media="(width < 800px)" srcset="hero-portrait.jpg"><source media="(width >= 800px)" srcset="hero-wide.jpg"><img src="hero-wide.jpg" alt="…"></picture>
- 포맷 분기: <source type="image/avif" srcset="a.avif"><source type="image/webp" srcset="a.webp">
- 마지막 자식 <img>는 필수(폴백·alt·스타일 대상)
- 다크 모드 이미지 교체: <source srcset="dark.png" media="(prefers-color-scheme: dark)">

주의할 점:

- art direction에는 media만 쓰고, 같은 조건을 sizes에 중복으로 넣지 않는다
- <source>마다 다른 종횡비면 각 source에 width/height를 지정해야 CLS를 막는다

예시:

- [MDN — picture 아트 디렉션 예제](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)

출처:

- [Responsive images (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)

### aspect-ratio로 비율 유지

aspect-ratio

분류: 2021-09 이후 Widely available / 모든 유형

요소의 가로세로 비율을 CSS로 지정해 폭이 바뀌어도 비율을 유지한다. 과거의 padding-top: 56.25% 핵을 대체하고, 이미지·동영상·카드 썸네일의 레이아웃 이동(CLS)을 막는다.

언제 쓰나: 동영상 임베드, 썸네일 그리드, 지도·캔버스, 스켈레톤 플레이스홀더에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 동영상 임베드·썸네일·스켈레톤처럼 어디에나 있는 미디어 요소를 든다.

구현 요령:

- .video { aspect-ratio: 16 / 9; width: 100%; }
- 썸네일 크롭: img { aspect-ratio: 1; object-fit: cover; width: 100%; }
- 이미지는 자연 비율 우선, 로딩 전엔 지정 비율: aspect-ratio: auto 3 / 2;
- <img width="1600" height="900">를 쓰면 브라우저가 자동으로 aspect-ratio를 계산한다

주의할 점:

- 폭과 높이를 모두 고정하면 aspect-ratio는 무시된다 — 최소 한 축은 auto
- 내용이 넘치면 비율보다 콘텐츠가 우선돼 늘어난다(min-height: 0 / overflow로 제어)

예시:

- [web.dev — Respect for Aspect 데모](https://web.dev/articles/one-line-layouts)

출처:

- [aspect-ratio (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [Ten modern layouts in one line of CSS (web.dev)](https://web.dev/articles/one-line-layouts)

### 반응형 내비게이션 패턴

Responsive navigation patterns

분류: Brad Frost 패턴 정리 2012, NN/g 숨긴 내비 연구 2016 / 모바일 앱 / 데스크톱 웹

넓은 화면의 가로 메뉴를 좁은 화면에서 어떻게 바꿀지에 대한 패턴 모음이다. 그대로 두기, 토글(햄버거)로 펼치기, 오프캔버스 드로어, 하단 탭바, 푸터 앵커 등이 있다.

언제 쓰나: 메뉴 항목이 4~5개 이하면 감추지 말고 보이게 두거나 하단 탭바로, 많으면 핵심 항목은 노출+나머지는 '더보기'로. NN/g 연구는 숨긴 내비가 데스크톱·모바일 모두에서 발견성을 떨어뜨린다고 보고했다.

어울리는 상황: 모바일 앱, 데스크톱 웹

라벨 근거: summary가 넓은 화면의 가로 메뉴를 좁은 화면에서 바꾸는 패턴이고 when이 하단 탭바와 노출형 메뉴를 권한다.

구현 요령:

- 토글 메뉴: <button aria-expanded="false" aria-controls="nav">메뉴</button> + JS로 aria-expanded 전환
- 작은 화면 하단 탭바(앱 스타일): position: fixed; inset-inline: 0; bottom: 0; padding-bottom: env(safe-area-inset-bottom);
- Android 기준: compact=하단 내비게이션 바, medium=내비게이션 레일, expanded 이상=레일/드로어
- 오프캔버스는 <dialog>나 popover 속성으로 포커스 관리·Esc 닫기를 기본 제공받기

주의할 점:

- 햄버거만 두면 사용률이 떨어진다 — NN/g 실험에서 숨긴 내비(Bloomberg) 사용 44% vs 노출+숨김 결합(89%)
- 아이콘만 있는 토글은 라벨(텍스트 또는 aria-label) 필수

예시:

- [Brad Frost — Responsive Navigation Patterns](https://bradfrost.com/blog/post/responsive-nav-patterns/)

출처:

- [Responsive Navigation Patterns (Brad Frost, 2012)](https://bradfrost.com/blog/post/responsive-nav-patterns/)
- [Hamburger Menus and Hidden Navigation Hurt UX Metrics (NN/g)](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/)

### Priority+ 내비게이션

Priority+ navigation

분류: Michael Scharnagl 명명(2010년대 중반), 현재 ResizeObserver로 구현 / 콘텐츠·읽기 / 커머스

가로 공간에 들어가는 만큼 메뉴 항목을 보여주고, 넘치는 항목은 '더보기' 토글 뒤로 숨기는 패턴이다. 우선순위 높은 메뉴가 항상 보이므로 햄버거로 전부 숨기는 것보다 발견성이 좋다.

언제 쓰나: 메뉴 항목이 많은 미디어·커머스 사이트의 상단 내비에 쓴다. 항목 우선순위가 명확해야 한다.

어울리는 상황: 콘텐츠·읽기, 커머스

라벨 근거: when이 메뉴 항목이 많은 미디어·커머스 사이트를 든다.

구현 요령:

- JS 방식: ResizeObserver로 컨테이너 폭과 항목 폭 합을 비교해 넘치는 항목을 '더보기' 목록으로 이동
- CSS 방식: 고정 높이 + overflow: hidden + flex-wrap으로 넘친 줄을 숨기고 토글로 노출(높이를 em으로 지정)
- 가로 스크롤 변형: overflow-x: auto; scroll-snap-type: x proximity; (모바일 앱식 탭 스크롤)
- 토글 라벨은 '더보기'·'+'·말줄임표 등 텍스트 포함

주의할 점:

- 숨겨진 항목이 무엇인지 사용자가 예측하기 어렵다 — 우선순위 낮은 항목만 숨긴다

예시:

- [CSS-Tricks — The Priority+ Navigation Pattern](https://css-tricks.com/the-priority-navigation-pattern/)

출처:

- [The Priority+ Navigation Pattern (CSS-Tricks)](https://css-tricks.com/the-priority-navigation-pattern/)

### 반응형 데이터 표

Responsive data tables

분류: Chris Coyier 기법 2011 → sticky 열·role 보강이 현재 관행 / 대시보드·데이터 / 정보 밀도 높음 / 모바일 앱

열이 많은 표를 좁은 화면에서 읽을 수 있게 만드는 기법들이다. 가로 스크롤 래퍼, 첫 열 고정, 행을 카드로 쌓기(라벨을 data 속성으로 표시), 열 우선순위 숨김이 대표적이다.

언제 쓰나: 비교가 핵심인 표는 가로 스크롤+고정 첫 열로 표 구조를 유지하고, 레코드 하나씩 보는 목록형 표는 카드 쌓기로 바꾼다.

어울리는 상황: 대시보드·데이터, 정보 밀도 높음, 모바일 앱

라벨 근거: summary가 열이 많은 표를 좁은 화면에서 읽게 하는 기법이라고 적었다.

구현 요령:

- 스크롤 래퍼: <div class="table-wrap" role="region" aria-label="…" tabindex="0"> + .table-wrap { overflow-x: auto; }
- 첫 열 고정: th:first-child, td:first-child { position: sticky; inset-inline-start: 0; background: var(--surface); }
- 카드 쌓기: @media (width < 40em) { table, tr, td { display: block; } thead { position: absolute; clip-path: inset(50%); } td::before { content: attr(data-label); font-weight: 600; } }
- 숫자 열: font-variant-numeric: tabular-nums; text-align: end;

주의할 점:

- display: block으로 바꾸면 일부 브라우저가 표 의미(role)를 잃는다 — 필요 시 role="table"/"row"/"cell"을 명시
- thead를 display: none으로 숨기면 스크린리더도 헤더를 잃는다

예시:

- [CSS-Tricks — Responsive Data Tables(2011)](https://css-tricks.com/responsive-data-tables/)

출처:

- [Responsive Data Tables (CSS-Tricks)](https://css-tricks.com/responsive-data-tables/)
- [position (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/position)

### 터치 타깃 크기

Touch target sizing

분류: WCAG 2.2(2023-10) 2.5.8 AA 신설, Apple 44pt는 iPhone 초기부터 / 모든 유형

손가락으로 정확히 누를 수 있도록 탭 가능한 영역의 최소 크기를 보장하는 기준이다. WCAG 2.2 AA는 24×24 CSS px(또는 충분한 간격), AAA는 44×44, Apple HIG는 44×44pt, Material은 48×48dp를 권장한다.

언제 쓰나: 모든 버튼·링크·아이콘 버튼에 적용한다. 문단 안 인라인 텍스트 링크는 WCAG 2.5.8 예외다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 버튼·링크·아이콘 버튼에 적용한다고 적었다.

구현 요령:

- 아이콘 버튼: .icon-btn { min-inline-size: 44px; min-block-size: 44px; display: inline-grid; place-items: center; }
- 시각 크기는 작게 두고 히트 영역만 확장: .link::after { content: ''; position: absolute; inset: -10px; }
- 간격 예외: 24px 미만 타깃은 중심 기준 24px 원이 다른 타깃과 겹치지 않을 만큼 띄운다
- pointer: coarse 환경에서만 키우기: @media (pointer: coarse) { .btn { min-block-size: 48px; } }

주의할 점:

- 작은 타깃 여러 개를 붙여 두면 개별 크기가 기준을 넘어도 오탭이 잦다
- axe 등 자동 검사는 2.5.8 위반을 잡지만 44px 권장 수준은 따로 점검

예시:

- [Smashing — WCAG 최소 인터랙티브 크기 분석](https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/)

출처:

- [Understanding SC 2.5.8: Target Size (Minimum) (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Getting To The Bottom Of Minimum WCAG-Conformant Interactive Element Size (Smashing, 2024)](https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/)

### 세이프 에어리어(env())

Safe area insets

분류: iPhone X(2017)와 함께 등장, 현재 Widely available / 모바일 앱 / 터치 우선

노치·다이내믹 아일랜드·홈 인디케이터·둥근 모서리에 콘텐츠가 가리지 않도록 env(safe-area-inset-*) 값으로 여백을 확보하는 기법이다. 앱의 safeAreaLayoutGuide와 같은 개념을 웹에서 쓴다.

언제 쓰나: 화면 끝까지 그리는(edge-to-edge) 웹앱·PWA, 하단 고정 탭바·플로팅 버튼에 필수다.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 edge-to-edge 웹앱·PWA와 하단 고정 탭바를 든다.

구현 요령:

- <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"> — iOS에서 inset이 0이 아니게 되려면 cover 필요
- 하단 바: footer { position: sticky; bottom: 0; padding: 1em 1em calc(1em + env(safe-area-inset-bottom)); }
- 가로 모드 노치: padding-inline: max(1rem, env(safe-area-inset-left)) max(1rem, env(safe-area-inset-right));
- 폴백 인자: env(safe-area-inset-top, 20px)
- PWA 창 제어 오버레이: env(titlebar-area-x/y/width/height)

주의할 점:

- 변수 이름은 대소문자 구분 — 틀리면 폴백 사용
- 데스크톱에선 0이므로 기본 패딩과 max()/calc()로 합쳐야 한다

예시:

- [MDN — env() 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/env)

출처:

- [env() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/env)
- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

### 폴더블·듀얼 스크린 대응

Foldable & dual-screen layouts

분류: 2019~2020 Galaxy Fold·Surface Duo 이후, Viewport Segments API는 Chromium에서 단계적 도입(제한적 지원) / 모바일 앱 / 터치 우선

접히는 기기의 화면이 경첩으로 나뉠 때 콘텐츠가 접힌 선에 걸치지 않도록 화면 세그먼트를 감지해 배치하는 기법이다. 웹은 viewport-segment 미디어 기능과 env() 변수, 앱은 Jetpack WindowManager의 FoldingFeature를 쓴다.

언제 쓰나: 목록-상세, 지도+정보, 동영상+컨트롤처럼 두 패널로 자연스럽게 나뉘는 화면에서 고려한다. 일반 사이트는 창 크기 대응만으로 대부분 충분하다.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: summary가 접히는 기기 대응이고 when이 목록-상세 같은 두 패널 화면을 든다.

구현 요령:

- @media (horizontal-viewport-segments: 2) { .app { grid-template-columns: env(viewport-segment-width 0 0) 1fr; } }
- 경첩 폭 확보: column-gap: calc(env(viewport-segment-left 1 0) - env(viewport-segment-right 0 0));
- 앱: 반쯤 접힌 '테이블톱' 자세에서 위는 콘텐츠, 아래는 컨트롤
- Android 창 크기 클래스가 펼침 시 compact→medium/expanded로 바뀌는 것을 상태 보존과 함께 처리

주의할 점:

- viewport-segment는 Chromium 계열 일부만 지원 — 반드시 점진적 향상

예시:

- [Android adaptive apps samples](https://github.com/android/adaptive-apps-samples)

출처:

- [env() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/env)
- [Canonical layouts (Android Developers)](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts)

### iOS 사이즈 클래스

iOS size classes

분류: iOS 8(2014) 도입, iPad 멀티태스킹·Stage Manager로 중요성 증가 / 모바일 앱

iOS/iPadOS가 가로·세로 각 축을 compact 또는 regular로 분류해 앱이 기기 종류가 아닌 '가용 공간'에 따라 레이아웃을 바꾸게 하는 체계다. iPhone 세로는 compact 폭, iPad 전체 화면은 regular 폭이며, iPad 분할 화면에서는 compact로 바뀔 수 있다.

언제 쓰나: iPhone/iPad 겸용 앱에서 단일 칼럼 ↔ 사이드바+본문 분할을 결정할 때 쓴다. 정확한 기기 모델로 분기하지 않는다.

어울리는 상황: 모바일 앱

라벨 근거: summary가 iPhone·iPad 앱의 가용 공간 분류 체계라고 적었다.

구현 요령:

- SwiftUI: @Environment(\.horizontalSizeClass) var hSize; if hSize == .compact { 단일 칼럼 } else { NavigationSplitView }
- NavigationSplitView는 compact에서 자동으로 스택 내비게이션으로 접힌다
- 레이아웃 여백은 layoutMargins·readableContentGuide를 사용해 넓은 화면에서 행 길이 제한
- 웹에서의 대응: 컨테이너/미디어 쿼리 + 같은 개념의 compact/regular 토큰

주의할 점:

- 큰 iPhone 가로 모드는 regular 폭이 될 수 있어 '아이폰=compact' 가정이 깨진다
- iPad 멀티태스킹 중 클래스가 실시간으로 바뀌므로 상태 유지 필요

예시:

- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

출처:

- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

### Android 창 크기 클래스

Android window size classes

분류: 2021~2022 도입(compact/medium/expanded), large·extra-large는 2025년경 추가 / 모바일 앱

앱 창의 가용 폭을 compact(<600dp)·medium(600~840dp)·expanded(840~1200dp)·large(1200~1600dp)·extra-large(≥1600dp)로 분류하는 Android 공식 브레이크포인트다. 높이는 480dp·900dp 기준으로 따로 분류한다. 기기 종류가 아닌 창 크기에 따라 결정하며 실행 중에도 바뀐다.

언제 쓰나: Compose/View 앱에서 내비게이션 형태(바/레일/드로어)와 패널 수를 결정할 때 쓴다. 웹 디자인 시스템도 이 값을 참고 브레이크포인트로 차용할 수 있다.

어울리는 상황: 모바일 앱

라벨 근거: summary가 Android 앱 창 크기 분류이고 when이 Compose/View 앱 내비게이션 결정을 든다.

구현 요령:

- Compose: val info = currentWindowAdaptiveInfo(); info.windowSizeClass로 분기
- View: WindowSizeClass.compute()(Jetpack WindowManager)
- compact = 하단 내비게이션 바 + 단일 패널, medium = 내비게이션 레일, expanded+ = 레일/드로어 + 2패널
- 대부분 세로 스크롤 앱이라 폭 클래스를 우선 기준으로
- large·extra-large는 데스크톱·외부 디스플레이 대응을 위해 추가됨

주의할 점:

- 기기 방향·모델로 분기하면 멀티 윈도우·폴더블에서 깨진다

예시:

- [Android adaptive apps samples](https://github.com/android/adaptive-apps-samples)

출처:

- [Use window size classes (Android Developers)](https://developer.android.com/develop/ui/views/layout/use-window-size-classes)
- [Window size classes (Android Developers guide)](https://developer.android.com/guide/topics/ui/layout/window-size-classes)

### Material 표준 레이아웃(목록-상세·보조 패널·피드)

Material canonical layouts

분류: Material 3(2021~) 대화면 가이드에서 정립 / 모바일 앱 / 소셜·채팅 / 콘텐츠·읽기

Material Design이 제시하는 대화면 대응 표준 레이아웃 세 가지다. 목록-상세(list-detail), 주 콘텐츠+보조 패널(supporting pane), 적응형 카드 그리드(feed)로, 창 크기 클래스에 따라 패널 수를 바꾼다.

언제 쓰나: 메신저·메일·연락처는 목록-상세, 문서+댓글·동영상+관련 목록·편집 도구는 보조 패널, 뉴스·SNS는 피드. 웹앱에도 같은 구조가 그대로 적용된다.

어울리는 상황: 모바일 앱, 소셜·채팅, 콘텐츠·읽기

라벨 근거: when이 메신저·메일은 목록-상세, 뉴스·SNS는 피드를 쓴다고 적었다.

구현 요령:

- 목록-상세: expanded에선 두 패널 동시, compact/medium에선 하나만 보이고 뒤로가기로 목록 복귀
- 보조 패널 비율: medium은 50:50, expanded는 주 70% : 보조 30%, compact는 아래로 쌓거나 바텀시트
- 피드: LazyVerticalGrid(GridCells.Adaptive(180.dp)) — 웹의 repeat(auto-fill, minmax(180px, 1fr))와 동일
- Compose: ListDetailPaneScaffold / SupportingPaneScaffold가 패널 로직 자동 처리
- 창 크기 변화 시 선택 상태를 보존(넓어지면 목록에서 선택 항목 표시)

주의할 점:

- 좁아질 때 상세 화면이 사라지거나 선택이 초기화되면 사용자가 위치를 잃는다

예시:

- [Android adaptive apps samples(CanonicalLayouts)](https://github.com/android/adaptive-apps-samples)

출처:

- [Canonical layouts (Android Developers)](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts)

### 입력 장치 미디어 기능(pointer·hover)

Interaction media features: pointer & hover

분류: Media Queries Level 4 — 2018년경부터 전 브라우저 지원 / 터치 우선

화면 폭이 아니라 입력 방식(마우스·터치·펜)에 따라 UI를 조정한다. pointer: coarse/fine, hover: hover/none과 모든 입력 장치를 보는 any-pointer·any-hover가 있다.

언제 쓰나: hover에만 의존하는 메뉴·툴팁을 터치 기기에서 대체하거나, 터치 기기에서 타깃을 키울 때 쓴다. 화면 폭으로 '모바일=터치'를 추정하지 않는다.

어울리는 상황: 터치 우선

라벨 근거: when이 hover 의존 메뉴를 터치 기기에서 대체하거나 터치 타깃을 키울 때 쓴다고 적었다.

구현 요령:

- @media (hover: hover) and (pointer: fine) { .card:hover { transform: translateY(-2px); } }
- @media (pointer: coarse) { .btn { min-block-size: 48px; } }
- 터치 노트북처럼 혼합 장치는 any-pointer: coarse로 감지
- hover로만 드러나는 정보는 포커스(:focus-visible)·탭으로도 접근 가능해야 한다

주의할 점:

- hover/pointer는 '주' 입력 장치만 본다 — 마우스를 연결한 태블릿에서 결과가 바뀔 수 있다

예시:

- [MDN — hover 미디어 기능 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

출처:

- [Using media queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries)

### 모션 줄이기 선호(prefers-reduced-motion)

prefers-reduced-motion

분류: 2020-01 이후 Widely available / 모든 유형

OS에서 '동작 줄이기'를 켠 사용자에게 큰 움직임·패럴랙스·자동 재생 애니메이션을 줄이거나 대체한다. 전정기관 장애 사용자의 어지럼증을 막는 접근성 기능이다.

언제 쓰나: 스크롤 연동 애니메이션, 페이지 전환, 자동 캐러셀이 있는 모든 사이트에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 움직임이 있는 모든 사이트에 적용한다고 적었다.

구현 요령:

- @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; } }
- 더 나은 방식(동작 추가형): @media (prefers-reduced-motion: no-preference) { .hero { animation: slide-in .6s; } }
- 움직임을 완전히 없애기보다 페이드(opacity)로 대체
- JS: matchMedia('(prefers-reduced-motion: reduce)').matches

주의할 점:

- 모든 애니메이션 삭제는 상태 변화 피드백까지 없앤다 — 큰 이동만 줄이기

예시:

- [MDN — prefers-reduced-motion 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

출처:

- [prefers-reduced-motion (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

### 대비 선호·강제 색상 모드

prefers-contrast & forced-colors

분류: forced-colors 2022-09, prefers-contrast 2022-05 Widely available / 모든 유형

prefers-contrast는 사용자가 높은/낮은 대비를 원하는지, forced-colors는 Windows 고대비처럼 브라우저가 사용자 팔레트로 색을 강제로 바꾸는 모드인지 감지한다. 강제 색상 모드에서는 box-shadow·배경 이미지 등이 무력화되므로 경계·포커스 표시가 사라지지 않게 보완해야 한다.

언제 쓰나: 커스텀 컨트롤·아이콘 버튼·포커스 링·그림자로만 경계를 표현한 UI가 있으면 반드시 점검한다.

어울리는 상황: 모든 유형

라벨 근거: when이 커스텀 컨트롤·포커스 링이 있는 UI 전반을 점검하라고 적었다.

구현 요령:

- @media (prefers-contrast: more) { :root { --border: CanvasText; } .card { border-width: 2px; } }
- @media (forced-colors: active) { .btn { border: 2px solid ButtonText; } }  — 그림자가 none으로 강제되므로 테두리로 대체
- 포커스 링은 outline 사용(강제 색상에서도 유지) — outline: 2px solid transparent도 고대비에선 보인다
- 시스템 색 키워드: Canvas, CanvasText, ButtonText, LinkText, Highlight
- 꼭 필요한 경우만 forced-color-adjust: none (예: 색상 견본)

주의할 점:

- forced-colors용 별도 디자인을 만들지 말고 작은 보정만 한다(MDN 권고)
- role="button"인 div는 버튼 시스템 색을 받지 못한다 — 네이티브 요소 사용

예시:

- [MDN — forced-colors 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)

출처:

- [prefers-contrast (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast)
- [forced-colors (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)


## 타이포그래피 (15개)

### 모듈러 타입 스케일

Modular type scale

분류: Robert Bringhurst 등 고전 조판 이론, 웹에서는 Tim Brown의 Modular Scale(2011)로 대중화 / 모든 유형

기준 글자 크기에 일정한 비율을 거듭 곱해 제목·본문·캡션 크기를 정하는 체계다. 음악 음정에서 이름을 딴 비율(장2도 1.125, 단3도 1.2, 장3도 1.25, 완전4도 1.333, 황금비 1.618 등)을 쓰며, 크기 사이에 일관된 위계가 생긴다.

언제 쓰나: 모든 프로젝트의 글자 크기 토큰을 정할 때 쓴다. 정보 밀도 높은 앱·대시보드는 1.125~1.2 같은 낮은 비율, 에디토리얼·랜딩은 1.25~1.333 이상이 어울린다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 프로젝트의 글자 크기 토큰을 정할 때 쓴다고 적었다.

구현 요령:

- 예(16px, 1.25): 12.8 · 16 · 20 · 25 · 31.25 · 39.06 · 48.83px
- :root { --ratio: 1.25; --step-0: 1rem; --step-1: calc(var(--step-0) * var(--ratio)); --step-2: calc(var(--step-1) * var(--ratio)); }
- 작은 화면은 낮은 비율, 큰 화면은 높은 비율로 바꿔 유동 스케일과 결합(Utopia)
- 계산 결과를 4px/2px 단위로 반올림해 픽셀 정렬
- 토큰 이름은 크기 단계(step-1)나 역할(heading-lg)로 — h1~h6 태그와 분리

주의할 점:

- 비율이 크면 단계가 몇 개만 지나도 제목이 과도하게 커진다 — 큰 비율은 단계 수를 줄인다

예시:

- [Typescale 계산기](https://typescale.com/)
- [Modular Scale 계산기](https://www.modularscale.com/)

출처:

- [Modular Scale](https://www.modularscale.com/)
- [Typescale](https://typescale.com/)
- [Utopia — Fluid type scale calculator](https://utopia.fyi/type/)

### 행간(line-height) 설정

Line height (leading)

분류: 고전 원칙 — CSS 1부터 지원 / 모든 유형

줄 사이 간격은 가독성을 좌우한다. 본문은 글자 크기의 1.4~1.6배, 제목은 1.1~1.25배처럼 크기가 커질수록 행간 비율을 줄이는 것이 원칙이다. 단위 없는 숫자로 지정해야 자식 요소의 크기에 맞게 상속된다.

언제 쓰나: 모든 텍스트에 기본으로 설정한다. 한글 본문은 라틴보다 글자 면이 꽉 차 보여 1.6~1.8 정도로 약간 넉넉하게 잡는 경우가 많다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 텍스트에 기본으로 설정한다고 적었다.

구현 요령:

- body { line-height: 1.5; } — 단위 없는 숫자(1.5) 사용, 1.5em·24px는 상속 시 고정값이 되어 문제
- 제목: h1, h2 { line-height: 1.15; }
- 크기에 반비례하는 자동 행간: line-height: calc(1em + 0.5rem);
- WCAG 1.4.12: 사용자가 행간을 1.5배로 늘려도 콘텐츠가 잘리지 않아야 함 — 고정 높이 상자 금지
- 베이스라인 정렬이 필요하면 4px 배수가 되도록 계산: 16px/24px, 20px/28px

주의할 점:

- 행 길이가 길수록 행간도 넉넉해야 다음 줄 찾기가 쉽다
- 버튼·배지에 고정 height를 쓰고 행간으로 세로 정렬하면 다국어에서 잘림

예시:

- [Typescale — 행간 조정 미리보기](https://typescale.com/)

출처:

- [Readability: the Optimal Line Length (Baymard Institute)](https://baymard.com/blog/line-length-readability)
- [text-box-trim (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)

### 행 길이(measure) 제한

Line length / measure

분류: Emil Ruder 등 20세기 타이포그래피 연구, ch 단위는 전 브라우저 지원 / 콘텐츠·읽기 / 개발자 도구·문서

한 줄 글자 수를 50~75자(공백 포함)로 제한하면 줄 끝에서 다음 줄 시작을 찾기 쉬워 읽기 피로가 줄어든다. WCAG 1.4.8은 80자 이하(CJK는 40자 이하)를 권고한다.

언제 쓰나: 글 본문·설명 문단에는 항상 적용한다. 표·코드 블록·대시보드 수치에는 적용하지 않는다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서

라벨 근거: when이 글 본문·설명 문단에 항상 적용하고 표·대시보드 수치에는 적용하지 않는다고 적었다.

구현 요령:

- p, li { max-inline-size: 65ch; }
- 글 컨테이너: .prose { max-inline-size: 70ch; margin-inline: auto; } (Baymard 권장 약 70ch 또는 34em)
- 한글은 글자 폭이 넓어 ch(숫자 0 폭) 기준이 실제 글자 수와 다르다 — 한글 본문은 약 35~45자(예: 40em 이하)로 측정해 조정
- 풀블리드 그리드의 가운데 칼럼으로 행 길이 제어(min(65ch, 100%))

주의할 점:

- ch는 요소 자신의 font-size 기준이라 작은 글씨 요소에선 폭이 줄어든다

예시:

- [Baymard — 행 길이 연구 정리](https://baymard.com/blog/line-length-readability)

출처:

- [Readability: the Optimal Line Length (Baymard Institute)](https://baymard.com/blog/line-length-readability)
- [Full-Bleed Layout Using CSS Grid (Josh W. Comeau)](https://www.joshwcomeau.com/css/full-bleed/)

### 자간(letter-spacing)·트래킹 조정

Letter-spacing / tracking

분류: 고전 조판 원칙 — opsz 자동 적용은 가변 폰트(2018~)와 함께 / 모든 유형

글자 크기에 따라 자간을 달리하는 기법이다. 큰 제목은 자간을 약간 좁히고(-0.01~-0.03em), 작은 글씨·대문자 레이블은 넓혀(+0.05~0.1em) 판독성을 높인다. Apple의 SF Pro도 크기별 트래킹 값을 시스템이 자동 적용한다.

언제 쓰나: 디스플레이 제목, 전부 대문자인 라벨(OVERLINE), 작은 캡션에 쓴다. 본문은 폰트 기본값을 유지하는 것이 대개 최선이다.

어울리는 상황: 모든 유형

라벨 근거: when이 제목·라벨·캡션처럼 어디에나 있는 텍스트를 든다.

구현 요령:

- h1 { letter-spacing: -0.02em; } — em 단위로 크기에 비례
- .overline { text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.75rem; }
- 가변 폰트의 opsz(광학 크기) 축이 있으면 font-optical-sizing: auto가 크기별 형태·간격을 자동 최적화
- 숫자 정렬: font-variant-numeric: tabular-nums; (표·카운터)
- 한글 제목은 -0.01~-0.04em 정도 좁히면 단단해 보이나, 본문 자간 축소는 가독성을 해친다

주의할 점:

- px 단위 자간은 글자 크기가 바뀌면 비율이 깨진다
- WCAG 1.4.12: 사용자가 자간 0.12em으로 늘려도 깨지지 않게

예시:

- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)

출처:

- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Introduction to variable fonts on the web (web.dev)](https://web.dev/articles/variable-fonts)

### 가변 폰트

Variable fonts

분류: OpenType 1.8(2016) 발표, 2018년 주요 브라우저 지원 — Widely available / 모든 유형

하나의 폰트 파일 안에 굵기(wght)·폭(wdth)·기울기(slnt)·이탤릭(ital)·광학 크기(opsz) 같은 축을 연속값으로 담은 OpenType 폰트다. 여러 굵기를 파일 하나로 제공해 요청 수를 줄이고, 450·550 같은 중간 굵기나 애니메이션도 가능하다.

언제 쓰나: 한 서체로 3개 이상 굵기를 쓰는 경우 거의 항상 이득이다. 굵기 1~2개만 쓰면 정적 폰트가 더 가벼울 수 있다.

어울리는 상황: 모든 유형

라벨 근거: when이 한 서체로 굵기를 여럿 쓰는 경우 거의 항상 이득이라고 적었다.

구현 요령:

- @font-face { font-family: 'Inter'; src: url(inter.woff2) format('woff2') tech('variations'), url(inter.woff2) format('woff2-variations'); font-weight: 100 900; font-display: swap; }
- 표준 축은 고수준 속성 사용: font-weight: 650; font-stretch: 87.5%; font-optical-sizing: auto;
- 커스텀 축(대문자 태그, 예: GRAD): font-variation-settings: 'GRAD' 50;
- font-variation-settings는 상속 시 언급 안 한 축을 기본값으로 리셋 — CSS 변수로 모든 축을 한 곳에서 조합
- 다크 모드에서 같은 굵기가 더 두꺼워 보이면 GRAD 축이나 wght를 살짝 낮춘다

주의할 점:

- CJK 가변 폰트는 파일이 수 MB라 서브셋·unicode-range 분할이 필수
- font-weight 범위를 @font-face에 선언하지 않으면 합성 볼드가 생긴다

예시:

- [Pretendard Variable(한글 가변 폰트)](https://github.com/orioncactus/pretendard)

출처:

- [Introduction to variable fonts on the web (web.dev)](https://web.dev/articles/variable-fonts)
- [Pretendard (GitHub)](https://github.com/orioncactus/pretendard)

### 폰트 페어링

Font pairing

분류: 고전 원칙 — 웹폰트 보급(2010~) 이후 웹에서 일반화 / 포트폴리오·브랜드 / 랜딩·마케팅

제목용과 본문용 서체를 조합하는 기법이다. 성격이 뚜렷이 다른 서체(세리프+산세리프)로 대비를 주거나, 한 슈퍼패밀리 안에서 고르고, x-height 같은 비례를 맞추고, 서체 수를 2개 이내로 제한하는 것이 기본 원칙이다.

언제 쓰나: 브랜드 개성을 주고 싶은 제목/본문 구분에 쓴다. 앱 UI는 시스템 폰트 또는 단일 패밀리가 대개 낫다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 모바일 앱, 업무 도구·SaaS

라벨 근거: when이 브랜드 개성을 주는 제목·본문 구분에 쓰고 앱 UI는 시스템 폰트나 단일 패밀리가 낫다고 적었다.

구현 요령:

- 대비형: 제목 세리프(예: Noto Serif KR) + 본문 산세리프(Pretendard)
- 슈퍼패밀리형: 같은 패밀리의 Sans/Serif/Mono 버전 조합(예: IBM Plex)
- x-height 맞추기: font-size-adjust: from-font; 로 혼합 서체의 시각 크기 통일
- 한글+라틴 혼용: font-family: 'Inter', 'Pretendard', system-ui, sans-serif; — 라틴 서체를 앞에 두면 영문·숫자는 라틴 서체로 렌더링
- 역할을 토큰화: --font-display, --font-body, --font-mono

주의할 점:

- 비슷하지만 다른 두 산세리프를 섞으면 실수처럼 보인다
- 한글 서체와 라틴 서체의 기준선·x-height 차이로 혼용 문장이 들쭉날쭉해질 수 있다

예시:

- [Google Fonts Knowledge — Pairing typefaces](https://fonts.google.com/knowledge/choosing_type/pairing_typefaces)

출처:

- [Pairing typefaces (Google Fonts Knowledge)](https://fonts.google.com/knowledge/choosing_type/pairing_typefaces)
- [font-size-adjust (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)

### 제목 줄 균형(text-wrap: balance)

text-wrap: balance

분류: Chrome 114(2023)·Firefox 121·Safari 17.5 — 2024 Baseline 신규 / 모든 유형

여러 줄로 넘어가는 짧은 텍스트의 각 줄 길이를 비슷하게 맞춰, 마지막 줄에 단어 하나만 남는 들쭉날쭉한 제목을 없앤다. 브라우저가 계산하므로 수동 <br>이 필요 없다.

언제 쓰나: 제목·카드 타이틀·인용·캡션 같은 짧은 텍스트에 쓴다. 긴 본문에는 성능상 적용되지 않으며 pretty를 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 제목·카드 타이틀·캡션 같은 짧은 텍스트 전반을 든다.

구현 요령:

- h1, h2, h3, blockquote, figcaption { text-wrap: balance; }
- Chromium은 6줄 이하, Firefox는 10줄 이하 블록에만 적용 — 초과 시 일반 줄바꿈
- max-inline-size와 함께 쓰면 균형 맞춘 뒤 블록 폭이 좁아 보일 수 있음 — 의도된 동작
- 미지원 브라우저는 무시하므로 점진적 향상으로 바로 사용 가능

주의할 점:

- 균형을 맞추면 텍스트 블록의 실제 폭이 줄어 정렬 기준이 달라 보일 수 있다

예시:

- [Chrome for Developers — text-wrap: balance 데모](https://developer.chrome.com/docs/css-ui/css-text-wrap-balance)

출처:

- [text-wrap-style (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style)
- [CSS text-wrap: balance (Chrome for Developers)](https://developer.chrome.com/docs/css-ui/css-text-wrap-balance)

### 본문 줄바꿈 다듬기(text-wrap: pretty)

text-wrap: pretty

분류: Chrome 117(2023), Safari는 STP 216(2025-04) 이후 Safari 26 계열 — Firefox 지원 여부는 확인 필요(2026 Baseline 아님 가능성) / 콘텐츠·읽기

문단 전체를 고려해 마지막 줄의 외톨이 단어(orphan)를 피하고 줄 끝의 들쭉날쭉함(rag)과 하이픈을 줄이는 줄바꿈 알고리즘이다. 기본 알고리즘보다 계산이 비싸지만 일반 문단에는 문제가 없다.

언제 쓰나: 본문 문단·카드 설명에 쓴다. 엄청나게 긴 단일 문단에는 피한다.

어울리는 상황: 콘텐츠·읽기

라벨 근거: when이 본문 문단·카드 설명을 든다.

구현 요령:

- p, li, dd { text-wrap: pretty; }
- 제목은 balance, 본문은 pretty로 역할 분리
- Chromium은 주로 마지막 몇 줄의 외톨이만, Safari는 문단 전체의 rag·하이픈까지 개선 — 결과가 브라우저마다 다르다
- 미지원 브라우저는 무시(점진적 향상)

주의할 점:

- 브라우저별 결과 차이 — 픽셀 단위 일치를 기대하지 않는다

예시:

- [WebKit — text-wrap: pretty 비교 이미지](https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/)

출처:

- [Better typography with text-wrap pretty (WebKit, 2025)](https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/)
- [text-wrap-style (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style)

### 한글 어절 단위 줄바꿈(word-break: keep-all)

Korean word wrapping: word-break: keep-all

분류: word-break 2015-07 이후 Widely available, auto-phrase는 실험적 / 모든 유형

브라우저 기본값은 한글을 글자 단위로 줄바꿈해 '안녕하세/요'처럼 어절이 쪼개진다. word-break: keep-all은 CJK 글자 사이 줄바꿈을 막아 띄어쓰기(어절) 단위로만 줄을 넘기게 한다.

언제 쓰나: 한국어 제목·본문·버튼 레이블에 기본으로 쓴다. 띄어쓰기가 없는 긴 문자열(URL·긴 합성어)이 들어갈 수 있는 곳은 넘침 대비를 함께 한다. 중국어·일본어는 띄어쓰기가 없어 keep-all을 쓰면 줄바꿈이 거의 사라지므로 적용하지 않는다.

어울리는 상황: 모든 유형

라벨 근거: when이 한국어 제목·본문·버튼 레이블에 기본으로 쓴다고 적었다.

구현 요령:

- :lang(ko) { word-break: keep-all; overflow-wrap: anywhere; } — 긴 단어는 넘칠 때만 강제 줄바꿈
- 또는 overflow-wrap: break-word; (min-content 계산에는 영향 없음)
- 좁은 칸(표 셀·태그)에서는 keep-all이 칸을 밀어낼 수 있어 min-width: 0 확인
- word-break: auto-phrase는 일본어 등 언어 분석 기반 구 단위 줄바꿈(실험적, Chromium 일부)

주의할 점:

- keep-all만 쓰고 overflow-wrap을 빼면 긴 URL이 컨테이너를 뚫고 나간다
- lang 속성(<html lang="ko">)을 지정해야 :lang 선택자와 폰트 선택이 올바르게 동작

예시:

- [MDN — word-break 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/word-break)

출처:

- [word-break (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/word-break)

### CJK 줄바꿈 금칙(line-break)

CJK line-break rules (kinsoku)

분류: line-break 전 브라우저 지원(2020년경), 결과 세부는 브라우저마다 다름 / 콘텐츠·읽기

마침표·쉼표·닫는 괄호가 줄 첫머리에, 여는 괄호가 줄 끝에 오지 않게 하는 동아시아 조판 규칙(금칙 처리)의 엄격도를 line-break로 조절한다. strict는 가장 엄격, loose는 좁은 칸용으로 완화, anywhere는 모두 무시한다.

언제 쓰나: 일본어·중국어 본문, 한글과 전각 문장부호가 섞인 텍스트, 좁은 칼럼 뉴스형 레이아웃에서 쓴다.

어울리는 상황: 콘텐츠·읽기

라벨 근거: when이 일본어·중국어 본문과 좁은 칼럼 뉴스형 레이아웃을 든다.

구현 요령:

- :lang(ja) { line-break: strict; }
- 좁은 칼럼: line-break: loose;
- hanging-punctuation: allow-end; (Safari 지원) — 문장부호를 칼럼 밖으로 내어 정렬
- 텍스트 양쪽 정렬 시 text-justify와 함께 CJK 결과를 실제 렌더링으로 확인

주의할 점:

- anywhere는 word-break 금지까지 무시해 문장부호가 줄 첫머리에 올 수 있다

예시:

- [MDN — line-break 비교 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/line-break)

출처:

- [line-break (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/line-break)

### 한글 웹폰트 최적화(서브셋·unicode-range)

Korean web font optimization

분류: WOFF2(2014~) + unicode-range 보편화 이후 동적 서브셋이 한국어 웹의 표준 관행 / 모든 유형

한글 폰트는 1만 자 이상의 글리프로 수 MB에 달해, 그대로 쓰면 첫 렌더링이 크게 늦어진다. 자주 쓰는 글자만 담은 서브셋, unicode-range로 쪼갠 다수 파일(동적 서브셋), WOFF2 포맷, 시스템 폰트 폴백으로 비용을 줄인다.

언제 쓰나: 한국어 사이트에서 웹폰트를 쓸 때 항상 고려한다. 시스템 폰트(Apple SD Gothic Neo·맑은 고딕)로 충분하면 웹폰트를 생략하는 것도 선택지다.

어울리는 상황: 모든 유형

라벨 근거: when이 한국어 사이트에서 웹폰트를 쓸 때 항상 고려한다고 적었다.

구현 요령:

- 동적 서브셋 CDN 예: @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
- 동적 서브셋은 페이지에 실제 등장한 글자 구간 파일만 내려받는다(Google Fonts 한국어 방식과 유사)
- 직접 호스팅 시 KS X 1001 상용 2,350자 서브셋 + unicode-range: U+AC00-D7A3 분할
- 폴백 스택: font-family: 'Pretendard Variable', Pretendard, -apple-system, BlinkMacSystemFont, system-ui, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
- 서브셋 전 라이선스(OFL 등)가 수정·서브셋을 허용하는지 확인

주의할 점:

- preload는 unicode-range를 무시하고 지정 파일을 무조건 받는다 — 분할 폰트 전체를 preload하지 말 것
- 2,350자 서브셋은 '똠·뷁' 같은 글자가 폴백 폰트로 섞여 보일 수 있다

예시:

- [Pretendard — 동적 서브셋 제공 한글 폰트](https://github.com/orioncactus/pretendard)

출처:

- [Pretendard (GitHub)](https://github.com/orioncactus/pretendard)
- [Best practices for fonts (web.dev)](https://web.dev/articles/font-best-practices)

### 웹폰트 로딩 전략(font-display·preload)

Web font loading strategy

분류: font-display 2019년경 전 브라우저 지원 — Widely available / 모든 유형

웹폰트를 받는 동안 텍스트를 숨길지(FOIT), 폴백으로 먼저 보여줄지(FOUT), 늦으면 아예 포기할지를 font-display로 정하고, 가장 중요한 폰트만 preload로 일찍 받는다.

언제 쓰나: 모든 웹폰트에 지정한다. 성능 우선 사이트는 optional, 브랜드 서체가 중요하면 swap + 폴백 메트릭 보정.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 웹폰트에 지정한다고 적었다.

구현 요령:

- @font-face { font-display: swap; } — 텍스트 즉시 표시, 로드 후 교체(레이아웃 이동 가능)
- font-display: optional; — 짧은 대기 후 못 받으면 이번 방문에선 폴백 유지, 이동(CLS) 없음
- <link rel="preload" href="/fonts/body.woff2" as="font" type="font/woff2" crossorigin> — 본문용 1~2개만
- WOFF2만 제공(압축 우수, 지원 보편)
- @font-face를 HTML <style>에 인라인하면 외부 CSS 발견 지연을 줄인다

주의할 점:

- preload 남발은 다른 중요한 리소스 대역폭을 빼앗는다
- 아이콘 폰트는 swap 시 엉뚱한 글자가 보인다 — SVG 아이콘 권장

예시:

- [web.dev — 폰트 모범 사례](https://web.dev/articles/font-best-practices)

출처:

- [Best practices for fonts (web.dev)](https://web.dev/articles/font-best-practices)

### 폴백 폰트 메트릭 보정(size-adjust·font-size-adjust)

Fallback font metric matching

분류: size-adjust 2021~2023 지원, font-size-adjust 2024-07 Baseline 신규 / 모든 유형

웹폰트가 늦게 도착해 폴백 폰트에서 교체될 때 글자 크기·폭 차이로 생기는 레이아웃 이동을 줄이는 기법이다. @font-face의 size-adjust·ascent-override로 폴백을 웹폰트 크기에 맞추거나, font-size-adjust로 x-height를 통일한다.

언제 쓰나: font-display: swap을 쓰는 사이트, CLS 지표를 관리하는 사이트, 서체를 혼용하는 문장에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 font-display: swap을 쓰는 사이트 전반을 든다.

구현 요령:

- @font-face { font-family: 'Inter Fallback'; src: local('Arial'); size-adjust: 107%; ascent-override: 90%; descent-override: 22%; line-gap-override: 0%; }
- font-family: 'Inter', 'Inter Fallback', sans-serif;
- 혼용 서체 크기 통일: font-size-adjust: from-font; 또는 font-size-adjust: ex-height 0.53;
- Next.js next/font 같은 도구는 폴백 메트릭을 자동 계산해 준다

주의할 점:

- size-adjust로 재정의한 메트릭이 있으면 font-size-adjust는 그 값을 기준으로 계산한다(중복 보정 주의)

예시:

- [MDN — font-size-adjust 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)

출처:

- [Best practices for fonts (web.dev)](https://web.dev/articles/font-best-practices)
- [font-size-adjust (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)

### 글자 위아래 여백 잘라내기(text-box-trim)

text-box-trim / text-box

분류: Safari 18.2·Chrome 133(2024~2025) → 2026-08 Baseline 신규 / 모든 유형

폰트마다 글자 위아래에 다르게 붙어 있는 여유 공간(ascent·descent)을 잘라내, 텍스트 상자의 위 끝을 대문자 높이에, 아래 끝을 기준선에 맞춘다. 버튼 안 텍스트의 광학적 수직 중앙, 아이콘과 텍스트의 정렬, 디자인 툴과 같은 간격 재현이 쉬워진다.

언제 쓰나: 버튼·배지·카드 제목처럼 패딩으로 정밀한 간격을 맞춰야 하는 곳에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 버튼·배지·카드 제목처럼 어디에나 있는 정밀 간격을 든다.

구현 요령:

- h1, .btn { text-box: trim-both cap alphabetic; }
- = text-box-trim: trim-both; text-box-edge: cap alphabetic;
- 한글·CJK 텍스트에는 ideographic 계열 edge 값을 검토(cap 높이 개념이 다름)
- 미지원 브라우저는 무시하므로 장식 보정으로만

주의할 점:

- 2026-08 Baseline 신규 — 이전 브라우저와 간격이 조금 다를 수 있다

예시:

- [MDN — text-box-trim 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)

출처:

- [text-box-trim (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)

### 사용자 글자 크기 존중(rem·Dynamic Type)

Respecting user text size (rem, Dynamic Type)

분류: rem 2012년경 보편화, Dynamic Type iOS 7(2013) / 모든 유형

사용자가 OS·브라우저에서 키운 글자 크기를 레이아웃이 따라가게 하는 원칙이다. 웹은 rem/em 단위와 em 기반 브레이크포인트, iOS는 Dynamic Type(기본 본문 17pt) 텍스트 스타일, Android는 sp 단위를 쓴다.

언제 쓰나: 모든 텍스트에 적용한다. 고정 px 글자 크기와 고정 높이 컨테이너는 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 텍스트에 적용한다고 적었다.

구현 요령:

- html { font-size: 100%; } — 루트에 px 지정 금지(브라우저 기본 글자 크기 설정 무력화)
- font-size: 1.125rem; 미디어 쿼리도 @media (width >= 48em)
- iOS: .font(.body) 등 텍스트 스타일 사용, 커스텀 폰트는 .custom("…", size: 17, relativeTo: .body)
- env(preferred-text-scale) 또는 <meta name="text-scale" content="scale">로 OS 글자 배율 반영(신규 제안, 지원 제한적)
- 200% 확대(WCAG 1.4.4)·최대 접근성 크기에서 텍스트 잘림 점검

주의할 점:

- 유동 타이포의 vw 비중이 크면 확대가 무력화된다

예시:

- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)

출처:

- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [env() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/env)


## 컬러 (12개)

### 60-30-10 색 배분 법칙

60-30-10 color rule

분류: 인테리어 디자인에서 유래한 경험칙 — UI 디자인 교육에서 널리 인용(확정적 1차 출처 없음) / 랜딩·마케팅 / 포트폴리오·브랜드

화면 면적의 약 60%를 주조색(대개 중립 배경), 30%를 보조색(표면·섹션), 10%를 강조색(CTA·링크·상태)에 배분하는 경험칙이다. 강조색이 희소해야 시선을 끈다는 원리를 단순한 비율로 표현한 것이다.

언제 쓰나: 새 브랜드 팔레트를 화면에 처음 적용하거나 '색이 너무 많아 산만하다'는 문제를 진단할 때 출발점으로 쓴다. 데이터 시각화·일러스트처럼 색이 정보를 전달하는 영역에는 그대로 적용하지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 새 브랜드 팔레트를 처음 적용할 때 쓰고 데이터 시각화처럼 색이 정보를 나르는 영역에는 그대로 적용하지 않는다고 적었다.

구현 요령:

- 60%: --color-bg(중립 배경·본문 영역)
- 30%: --color-surface / --color-secondary(카드·사이드바·헤더)
- 10%: --color-accent(주요 버튼·활성 탭·링크) — 한 화면의 주요 CTA는 하나
- 다크 모드에서도 비율 유지, 강조색은 채도를 약간 낮춰 눈부심 방지
- 시맨틱 컬러(성공·경고·오류)은 10% 강조색과 별도 체계로 관리

주의할 점:

- 정확한 수치가 아니라 경험칙 — 면적 비율을 기계적으로 측정할 필요는 없다
- 강조색을 여러 곳에 남발하면 10%가 의미를 잃는다

예시:

- [Primer(GitHub) — 중립 중심 + 소수 강조색 사례](https://primer.style/foundations/color/overview)

### OKLCH 기반 팔레트 구성

OKLCH color palettes

분류: CSS Color 4 — 2023년 전 브라우저 지원(Widely available) / 모든 유형

OKLCH는 명도(L)·채도(C)·색상(H)로 색을 표현하는 지각 균일 색공간이다. HSL과 달리 같은 L 값이면 색상이 달라도 눈에 보이는 밝기가 같아, 색상만 바꿔 일관된 팔레트와 예측 가능한 대비를 만들 수 있다. P3 같은 넓은 색역도 같은 문법으로 표현한다.

언제 쓰나: 디자인 시스템의 색 단계(50~950)를 만들거나, 브랜드 색에서 상태 색·차트 색을 파생할 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템의 색 단계와 상태·차트 색 파생 전반을 든다.

구현 요령:

- --accent: oklch(0.57 0.18 286); --danger: oklch(0.59 0.23 7);
- 단계 생성: 색상(H)과 채도(C)는 고정하고 L만 0.97 → 0.25로 바꿔 50~950 단계
- 같은 L의 다른 색상은 같은 대비를 가진다 — L ≥ 0.87 배경이면 검정 텍스트가 안전하다는 경험칙(Evil Martians)
- 채도 상한은 색상·명도에 따라 다름 — sRGB/P3 모두 약 0.37 미만, 노랑은 높은 L에서만 높은 C 가능
- 도구: oklch.com에서 sRGB/P3 범위와 폴백 확인

주의할 점:

- 색역 밖 값은 Chrome·Safari가 RGB 클리핑으로 처리해 색상이 틀어질 수 있다 — sRGB 값 + @media (color-gamut: p3) 재정의 권장
- Figma 기본 미지원 — 플러그인 필요

예시:

- [OKLCH Color Picker & Converter(Evil Martians)](https://oklch.com/)

출처:

- [OKLCH in CSS: why we moved from RGB and HSL (Evil Martians)](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### color-mix()로 색 혼합

color-mix()

분류: 2023-05 이후 Widely available / 모든 유형

두 개 이상의 색을 지정한 색공간에서 비율대로 섞는 CSS 함수다. 기준 색 하나에서 틴트·셰이드·반투명 변형을 런타임에 만들어 팔레트 변수 수를 줄인다.

언제 쓰나: 호버·눌림 상태, 배경 틴트, 테두리처럼 기준 색에서 파생되는 색에 쓴다. 정밀한 단계 팔레트는 미리 계산한 토큰이 더 예측 가능하다.

어울리는 상황: 모든 유형

라벨 근거: when이 호버·배경 틴트·테두리처럼 어디에나 있는 파생 색을 든다.

구현 요령:

- 호버: background: color-mix(in oklch, var(--accent), black 15%);
- 틴트 배경: background: color-mix(in oklab, var(--accent) 12%, white);
- 반투명: color-mix(in srgb, var(--accent) 50%, transparent);
- 보간 공간 기본값은 oklab — 그라디언트·틴트는 oklab, 채도 유지가 필요하면 oklch, srgb는 탁해지기 쉬움
- 세 색 이상 혼합 가능: color-mix(in oklab, teal 20%, olive 30%, blue 50%)

주의할 점:

- 반투명 색을 다시 불투명하게 만들 수는 없다 — 상대 색 문법 사용
- 다크 모드에서 white/black 혼합 방향을 바꿔야 한다

예시:

- [MDN — color-mix 틴트 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix)

출처:

- [color-mix() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix)

### 상대 색 문법

Relative color syntax

분류: Safari 16.4(구 문법) → Chrome 119·Firefox 128·Safari 18(2024) 현행 문법 — Baseline 2024 / 모든 유형

from 키워드로 기존 색의 채널(l c h, r g b 등)을 꺼내 일부만 바꾸거나 계산해 새 색을 만드는 문법이다. 명도만 올리기, 알파만 바꾸기, 보색(색상+180) 만들기를 한 줄로 처리한다.

언제 쓰나: 브랜드 색 변수 하나에서 호버·비활성·반투명·보색 등 파생 색을 만들 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 브랜드 색 하나에서 파생 색을 만드는 일 전반을 든다.

구현 요령:

- 밝게: background: oklch(from var(--accent) calc(l + 0.1) c h);
- 반투명: rgb(from var(--accent) r g b / 0.3);
- 보색: lch(from var(--base) l c calc(h + 180));
- 채도 낮춘 다크 모드 버전: oklch(from var(--accent) l calc(c * 0.8) h);
- 기능 감지: @supports (color: oklch(from red l c h)) { … }

주의할 점:

- 채널 값은 숫자라 calc(l + 10%)는 무효 — calc(l + 0.1)
- Safari 16.4~17 초기 구현은 구 문법(hue에 deg 필요) — 폴백 필요

예시:

- [MDN — 상대 색 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_colors/Relative_colors)

출처:

- [Using relative colors (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_colors/Relative_colors)
- [OKLCH in CSS: why we moved from RGB and HSL (Evil Martians)](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### 시맨틱 컬러 토큰

Semantic color tokens

분류: Salesforce Lightning(2014)에서 디자인 토큰 개념 확산, DTCG 포맷 2025.10 첫 안정판 / 모든 유형

원색 값(blue-500)을 직접 쓰지 않고 '본문 글자색(fg-default)', '강조 배경(bg-accent)', '위험(danger)'처럼 역할 이름의 토큰을 거치게 하는 3계층 구조(기본 팔레트 → 기능/시맨틱 토큰 → 컴포넌트 토큰)다. 다크 모드·테마 교체 시 시맨틱 토큰의 매핑만 바꾸면 된다.

언제 쓰나: 다크 모드나 다중 브랜드 테마를 지원하는 모든 디자인 시스템에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 다크 모드나 테마를 지원하는 모든 디자인 시스템에 쓴다고 적었다.

구현 요령:

- 기본: --blue-5: oklch(0.55 0.18 255); (모드와 무관한 원료)
- 기능: --fgColor-default, --bgColor-default, --borderColor-default, --fgColor-accent (모드마다 다른 기본값 참조)
- 상태: accent / success / attention / danger / done 역할에 fg·muted·emphasis 변형
- 컴포넌트 토큰(--button-primary-bg)은 기능 토큰으로 부족할 때만
- 도구 간 교환은 DTCG JSON 포맷(2025.10 안정판) 사용

주의할 점:

- 컴포넌트 코드에서 기본 팔레트를 직접 참조하면 다크 모드에서 깨진다 — 린트로 금지
- 의미를 색상만으로 전달하지 말 것(아이콘·텍스트 병행, WCAG 1.4.1)

예시:

- [Primer(GitHub) 색 토큰](https://primer.style/foundations/color/overview)

출처:

- [Primer — Color overview (GitHub)](https://primer.style/foundations/color/overview)
- [Design Tokens Community Group](https://www.designtokens.org/)

### 다크 모드 설계

Dark mode design

분류: macOS Mojave(2018)·iOS 13(2019) 시스템 다크 모드 이후 표준화, prefers-color-scheme 2019~2020 지원 / 모든 유형

어두운 배경에서는 단순 반전이 아니라 별도 설계가 필요하다. 순수 검정 대신 짙은 회색 표면을 쓰고, 높이(elevation)는 그림자 대신 표면을 밝게 해 표현하며, 채도 높은 색은 낮추고, 사진·이미지는 살짝 어둡게 한다. color-scheme 선언으로 폼 컨트롤·스크롤바도 함께 바꾼다.

언제 쓰나: OS 다크 모드를 따르는 모든 서비스. 사용자 선택(시스템/라이트/다크) 토글을 함께 제공하면 좋다.

어울리는 상황: 모든 유형

라벨 근거: when이 OS 다크 모드를 따르는 모든 서비스를 든다.

구현 요령:

- :root { color-scheme: light dark; } — 네이티브 컨트롤·스크롤바도 다크로
- @media (prefers-color-scheme: dark) { :root { --bg: oklch(0.18 0.01 260); --fg: oklch(0.93 0.01 260); } }
- 높은 표면일수록 밝게: --surface-1: oklch(0.21 …); --surface-2: oklch(0.25 …);
- 이미지 톤 다운: img:not([src*='.svg']) { filter: brightness(.9) contrast(1.05); }
- 사진 교체: <picture><source srcset="dark.png" media="(prefers-color-scheme: dark)">…
- <meta name="color-scheme" content="light dark">로 CSS 로드 전 흰 화면 깜박임 방지

주의할 점:

- 순수 흰 글씨(#fff) + 순수 검정 배경은 번짐(halation)과 눈부심 — 약간 낮춘 흰색 사용
- 라이트 모드의 브랜드 색을 그대로 쓰면 어두운 배경에서 대비가 부족하거나 형광처럼 보인다

예시:

- [web.dev — prefers-color-scheme 데모 글](https://web.dev/articles/prefers-color-scheme)

출처:

- [prefers-color-scheme: Hello darkness, my old friend (web.dev)](https://web.dev/articles/prefers-color-scheme)
- [light-dark() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark)

### light-dark() 함수

light-dark()

분류: 2024-05 Baseline(2026-11 기준 Widely available), 이미지 인자 지원은 최신 브라우저 위주 / 모든 유형

라이트 값과 다크 값을 한 선언에 나란히 적어, 요소의 사용 중인 color-scheme에 따라 하나를 고르는 CSS 함수다. 미디어 쿼리 블록을 따로 두지 않아도 되고, 특정 섹션만 다크로 강제하기도 쉽다.

언제 쓰나: 토큰 정의부에서 라이트/다크 쌍을 한곳에 관리할 때 쓴다. 이미지 값 지원은 브라우저별 차이가 있어 확인 필요.

어울리는 상황: 모든 유형

라벨 근거: when이 토큰 정의부의 라이트·다크 쌍 관리 전반을 든다.

구현 요령:

- :root { color-scheme: light dark; --bg: light-dark(#fafafa, #121417); --fg: light-dark(#1b1f24, #e6e8eb); }
- 섹션 강제: .promo { color-scheme: dark; } — 내부의 light-dark()가 모두 다크 값
- 사용자 토글: :root[data-theme='light'] { color-scheme: light; } :root[data-theme='dark'] { color-scheme: dark; }
- 이미지(확장): background-image: light-dark(url(light.png), url(dark.png)); — @supports로 감지 후 사용

주의할 점:

- color-scheme을 light dark로 선언하지 않으면 항상 첫 번째 값만 쓰인다
- 색 이외 값(간격·그림자 크기)에는 쓸 수 없다(이미지 확장 제외)

예시:

- [MDN — light-dark() 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark)

출처:

- [light-dark() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark)

### WCAG 2.x 명도 대비

WCAG 2.x contrast ratio

분류: WCAG 2.0(2008) 도입, 2.1(2018)에 1.4.11 비텍스트 대비 추가, 2.2(2023) 현행 / 모든 유형

WCAG 2.x는 텍스트와 배경의 상대 휘도 대비를 AA 기준 일반 텍스트 4.5:1, 큰 텍스트(18pt≈24px 이상 또는 14pt≈18.5px 이상 굵게) 3:1, 아이콘·입력 테두리 등 비텍스트 UI 3:1(1.4.11)로 요구한다. AAA는 7:1·4.5:1이다. 대부분 국가의 접근성 법규가 참조하는 현행 기준이다.

언제 쓰나: 모든 텍스트·아이콘·포커스 표시·폼 테두리 색 결정 시 검증한다. 장식용·비활성 컨트롤 텍스트는 예외.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 텍스트·아이콘·폼 테두리 색 결정에 검증한다고 적었다.

구현 요령:

- 토큰 설계 단계에서 fg/bg 쌍마다 대비를 계산해 문서화
- 검사 도구: WebAIM Contrast Checker, 브라우저 DevTools 색 선택기의 대비 표시
- 플레이스홀더·보조 텍스트(muted)도 4.5:1 대상
- 포커스 링은 인접 색과 3:1 이상(WCAG 2.2의 2.4.13 Focus Appearance는 AAA)
- 그라디언트·이미지 위 텍스트는 가장 밝은/어두운 지점 기준으로 검사

주의할 점:

- WCAG 2 공식은 어두운 색 조합에서 실제 가독성을 과대평가하고, 주황 배경 흰 글씨 등을 과소평가하는 알려진 한계가 있다
- 투명도가 있는 색은 합성 후 색으로 계산해야 한다

예시:

- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)

출처:

- [Understanding SC 1.4.3: Contrast (Minimum) (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### APCA 대비 모델

APCA (Accessible Perceptual Contrast Algorithm)

분류: 2019년경 Andrew Somers 개발 시작, 2026년 현재 WCAG 3 후보(미확정) / 모든 유형

APCA는 글자 크기·굵기와 극성(밝은 배경의 어두운 글자 vs 그 반대)을 반영해 지각 명도 대비를 Lc 값(최대 약 106)으로 계산하는 새 모델이다. WCAG 3 후보로 개발 중이며, 다크 모드에서 WCAG 2 비율보다 실제 가독성을 더 잘 예측한다는 평가를 받는다.

언제 쓰나: 다크 모드 팔레트 튜닝, 큰 디스플레이 타이포, 디자인 시스템 내부 품질 기준으로 보조 활용한다. 법적 준수 판단은 여전히 WCAG 2.x 비율로 한다.

어울리는 상황: 모든 유형

라벨 근거: when이 다크 모드 팔레트와 디자인 시스템 품질 기준의 보조 도구로 쓴다고 적었다.

구현 요령:

- Lc 90: 본문 텍스트 선호값(14px 이상, 400)
- Lc 75: 본문 칼럼 최소(18px 이상, 400)
- Lc 60: 본문 외 콘텐츠 텍스트(24px/400 또는 16px 굵게)
- Lc 45: 큰 제목(36px/400 또는 24px 굵게)·세밀한 아이콘
- Lc 30: 플레이스홀더·비활성 텍스트 최소, Lc 15: 구분 가능한 비텍스트 최소

주의할 점:

- WCAG 3 채택이 확정되지 않은 초안 단계 — 'APCA 통과 = 법적 준수'가 아니다
- Lc는 부호가 있다(극성에 따라 음수) — 절대값으로 비교

예시:

- [APCA 문서·계산기](https://git.apcacontrast.com/documentation/APCAeasyIntro)

출처:

- [APCA in a Nutshell (APCA documentation)](https://git.apcacontrast.com/documentation/APCAeasyIntro)

### 자동 대비 텍스트색(contrast-color())

contrast-color()

분류: Safari 26 선행 → 2026-04 Baseline 신규 / 업무 도구·SaaS

배경색을 넣으면 흰색과 검정 중 대비가 더 큰 쪽을 돌려주는 CSS 함수다. 사용자가 고르는 태그 색·라벨 색처럼 배경을 미리 알 수 없는 경우 텍스트색 쌍을 수작업으로 관리할 필요를 줄인다.

언제 쓰나: 사용자 지정 색 칩, 동적 테마 버튼에 쓴다. 중간 명도 배경에서는 결과가 충분히 읽기 좋지 않을 수 있어 브랜드 핵심 버튼은 수동 검증한 토큰이 낫다.

어울리는 상황: 업무 도구·SaaS

라벨 근거: when이 사용자가 색을 고르는 태그·라벨 칩을 들고 브랜드 핵심 버튼은 수동 토큰이 낫다고 적었다.

구현 요령:

- button { background: var(--chip); color: contrast-color(var(--chip)); }
- 폴백: color: #000; color: contrast-color(var(--chip));
- @supports not (color: contrast-color(red)) { … } 로 대체 스타일

주의할 점:

- 결과는 흰색/검정 둘뿐이며, 동점이면 흰색
- #2277d3 같은 중간 톤 배경에선 작은 글씨가 읽기 어려운 결과가 나올 수 있다 — 밝거나 어두운 배경과 쓰기
- 브라우저마다 알고리즘이 다를 수 있다

예시:

- [MDN — contrast-color 예제](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/contrast-color)

출처:

- [contrast-color() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/contrast-color)

### 그라디언트 보간 색공간

Gradient color interpolation

분류: 보간 색공간 지정: Chrome 111·Safari 16.2(2023) 등 — 2025년 말 전역 지원 약 91%(Comeau 인용) / 랜딩·마케팅

기본 sRGB 보간은 보색 사이(노랑→파랑)에 탁한 회색 '데드 존'을 만든다. linear-gradient(in oklch, …)처럼 보간 색공간을 지정하거나 중간 색 정지점을 추가하고, 이징으로 정지점을 분포시켜 선명하고 자연스러운 그라디언트를 만든다.

언제 쓰나: 히어로 배경, 버튼, 메시 느낌의 장식 배경에 쓴다. 텍스트 뒤 배경이면 대비를 가장 낮은 지점 기준으로 확인한다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 히어로 배경과 장식 배경을 든다.

구현 요령:

- background: linear-gradient(to right, yellow, blue); background: linear-gradient(to right in oklch, yellow, blue); — 폴백을 위에 먼저 선언
- 색상 회전 방향 지정: linear-gradient(in oklch longer hue, red, red) (무지개)
- 범용 대안: chroma.js 등으로 중간 색 5~10개를 계산해 정지점으로 나열
- 부드러운 페이드: 투명으로 갈 때 transparent 대신 같은 색의 알파 0(rgb(from var(--c) r g b / 0)) 사용
- conic-gradient·radial-gradient에도 동일한 in <colorspace> 문법

주의할 점:

- 큰 단색 그라디언트는 8비트 디스플레이에서 밴딩이 생긴다 — 미세한 노이즈 텍스처로 완화

예시:

- [Josh W. Comeau — Gradient Generator](https://www.joshwcomeau.com/gradient-generator/)

출처:

- [Make Beautiful Gradients in CSS (Josh W. Comeau)](https://www.joshwcomeau.com/css/make-beautiful-gradients/)
- [color-mix() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix)

### 넓은 색역(Display P3)

Wide gamut color (Display P3)

분류: Safari 10(2016) color-gamut, color(display-p3) Safari 10.1 → 2023년 Chrome·Firefox 포함 전 브라우저 / 랜딩·마케팅 / 포트폴리오·브랜드

최신 휴대폰·노트북 디스플레이는 sRGB보다 약 25% 넓은 P3 색역을 표시할 수 있다. color(display-p3 …)나 oklch()로 sRGB 밖의 더 선명한 색을 지정하고, 지원하지 않는 화면에는 sRGB 폴백을 준다.

언제 쓰나: 브랜드 강조색·CTA·일러스트처럼 선명함이 가치인 곳에 쓴다. 본문·배경 같은 중립색에는 이득이 거의 없다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 브랜드 강조색·CTA·일러스트처럼 선명함이 가치인 곳을 든다.

구현 요령:

- .cta { background: #00b050; background: color(display-p3 0 0.75 0.3); } — 두 줄 폴백
- @media (color-gamut: p3) { .cta { background: oklch(0.62 0.26 145); } }
- 변수 정의는 @supports (color: color(display-p3 1 1 1)) { :root { --brand: … } }
- JS 감지: matchMedia('(color-gamut: p3)').matches
- P3 이미지는 ICC 프로필을 포함해 내보내야 함

주의할 점:

- sRGB 화면에서는 클리핑으로 색상이 틀어질 수 있어 반드시 sRGB 값도 검수
- 디자인 툴 문서 색 프로필이 sRGB면 P3 색을 확인할 수 없다

예시:

- [OKLCH Picker — P3/Rec2020 색역 시각화](https://oklch.com/)

출처:

- [Wide Gamut Color in CSS with Display-P3 (WebKit, 2020)](https://webkit.org/blog/10042/wide-gamut-color-in-css-with-display-p3/)
- [OKLCH in CSS: why we moved from RGB and HSL (Evil Martians)](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)


## 모션 원칙 (9개)

### 이징 곡선 선택(ease-out 기본)

Easing selection (ease-out by default)

분류: CSS cubic-bezier는 오래전부터 전 브라우저 지원; Material 3 이징 토큰(Android MDC 1.x) 정착 / 모든 유형

움직임의 가속·감속 곡선을 고르는 일로, 같은 지속시간이라도 체감 속도와 성격을 결정한다. 화면에 들어오고 나가는 UI는 빠르게 시작해 부드럽게 멈추는 ease-out이 반응성 있게 느껴진다.

언제 쓰나: 진입·퇴장·피드백 등 대부분의 UI 전환에 ease-out 계열을 기본으로 쓴다. 화면 안에서 이동하는 요소는 ease-in-out(표준), 마퀴·프로그레스처럼 일정한 움직임은 linear. 사용자 행동 직후 반응에 ease-in(느린 출발)은 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 진입·퇴장·피드백 등 대부분의 UI 전환에 기본으로 쓴다고 적었다.

구현 요령:

- Material 3 표준 곡선: standard = cubic-bezier(0.2, 0, 0, 1), emphasized-decelerate = cubic-bezier(0.05, 0.7, 0.1, 1), emphasized-accelerate = cubic-bezier(0.3, 0, 0.8, 0.15)
- 진입은 decelerate(감속), 화면 밖 퇴장은 accelerate(가속) 곡선 — M3·M1 공통 규칙
- CSS 기본 ease-out은 약하므로 커스텀 곡선 사용 권장: transition: transform 200ms cubic-bezier(0.23, 1, 0.32, 1);
- 곡선 모음 사이트(easings.co 등)에서 고르고 디자인 토큰(--ease-out 등)으로 등록해 재사용
- 반복·루프 애니메이션은 ease-in-out, 일정 속도 운동(마퀴·무한 회전)은 linear

주의할 점:

- ease-in을 사용자 반응에 쓰면 출발이 늦어 UI가 굼떠 보인다
- 곡선을 컴포넌트마다 즉흥적으로 쓰면 제품 전체의 모션 성격이 흐트러진다 — 토큰화

예시:

- [easings.co (Emil 추천 커스텀 이징 모음)](https://easings.co)

출처:

- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)
- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)
- [Material Design (v1) — Duration & easing](https://m1.material.io/motion/duration-easing.html)
- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)

### 지속시간 기준

Duration guidelines

분류: 범용 원칙(플랫폼 무관); M3 duration 토큰은 Android/Flutter/웹 컴포넌트에 반영 / 모든 유형

애니메이션 길이는 짧을수록 반응적이고, 이동 거리·면적·중요도에 비례해 늘린다. 대부분의 UI 모션은 100~400ms 사이에 둔다.

언제 쓰나: 작은 피드백(체크박스·토글)은 ~100ms, 모달처럼 화면이 크게 바뀌면 200~300ms, 큰 화면을 가로지르는 이동은 최대 ~400ms. 500ms 이상은 '끌린다'는 인상을 주므로 장식적 연출 외에는 피한다.

어울리는 상황: 모든 유형

라벨 근거: summary가 대부분의 UI 모션에 적용하는 지속시간 기준이라고 적었다.

구현 요령:

- NN/g: 대부분 100~400ms, 간단한 피드백 ~100ms, 모달 등장 200~300ms, 대형 이동 ≤400ms
- Emil Kowalski: UI 애니메이션은 300ms 미만 — 180ms 셀렉트가 400ms보다 반응적으로 느껴짐, 버튼 프레스 피드백 100~160ms
- 등장은 조금 길게, 퇴장은 짧게: 팝업 등장 ~300ms / 사라짐 200~250ms
- Material 3 duration 토큰: short1 50ms ~ short4 200ms, medium1 250ms ~ medium4 400ms, long1 450ms ~ long4 600ms, extraLong1~4 700~1000ms
- 자주 보는 애니메이션일수록 더 짧고 미묘하게 — 하루 수백 번 보는 키보드 동작은 아예 애니메이션 생략

주의할 점:

- 너무 긴 것이 너무 짧은 것보다 훨씬 흔한 실수(NN/g)
- 250ms와 300ms도 체감이 다르다 — 실제 기기에서 조정

출처:

- [NN/g — Executing UX Animations: Duration and Motion Characteristics](https://www.nngroup.com/articles/animation-duration/)
- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)
- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)

### 디즈니 12원칙의 UI 적용

Disney's 12 principles applied to UI

분류: 원전 1981년(The Illusion of Life); UI 적용 논의는 2010년대 중반 모바일 모션 디자인과 함께 정착 / 포트폴리오·브랜드 / 처음 쓰는 사용자

1981년 디즈니 애니메이터들이 정리한 12원칙(찌그러짐과 늘어남, 예비동작, 연출, 슬로인·슬로아웃, 호, 후속동작·겹침, 타이밍, 과장 등)을 UI 모션에 번역해 쓰는 방법이다. 물리적 그럴듯함과 시선 유도를 주는 공통 언어가 된다.

언제 쓰나: 브랜드 성격이 드러나는 일러스트·마스코트·온보딩·성공 피드백에 적극 적용하고, 업무용 고빈도 UI에는 슬로인·슬로아웃·타이밍·연출 정도만 절제해 쓴다.

어울리는 상황: 포트폴리오·브랜드, 처음 쓰는 사용자

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 마스코트·온보딩·성공 피드백에 적극 쓰고, pitfalls가 업무 UI에 과장을 남발하면 느려 보인다고 적었다.

구현 요령:

- 슬로인·슬로아웃 → 이징 곡선(ease-out/ease-in-out)
- 예비동작(anticipation) → 버튼 누를 때 살짝 작아졌다가(scale 0.97) 실행, 드래그 전 미세한 들림
- 후속동작·겹침(follow-through/overlap) → 리스트 항목 스태거(30~50ms 간격), 스프링 오버슈트
- 찌그러짐·늘어남 → 좋아요 하트·토글 노브의 scaleX/scaleY 변형(부피 보존)
- 호(arc) → offset-path나 x/y에 다른 이징을 적용해 곡선 궤적 만들기
- 연출(staging) → 한 번에 한 가지에만 주목시키기, 배경은 dim 처리

주의할 점:

- 과장·찌그러짐을 업무 UI에 남발하면 장난스럽고 느려 보인다
- 원칙은 은유이지 수치 규칙이 아니다 — 지속시간 기준과 함께 쓸 것

출처:

- [Wikipedia — Twelve basic principles of animation](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation)
- [NN/g — The Role of Animation and Motion in UX](https://www.nngroup.com/articles/animation-usability/)

### 스프링 애니메이션

Spring animation

분류: Apple은 iOS 7 무렵부터 UI 전반에 스프링 사용; M3 스프링 토큰은 MDC Android 1.13+ (M3 Expressive, 2025) / 모바일 앱 / 터치 우선

고정 지속시간 대신 강성(stiffness)·감쇠(damping)·질량(mass)으로 움직임을 정의하는 물리 기반 모션이다. 자연스럽게 멈추고, 도중에 목표가 바뀌어도 속도를 이어받아 끊김 없이 방향을 튼다.

언제 쓰나: 드래그 후 놓기, 시트·카드 스냅, 제스처 연동처럼 사용자 손의 속도를 이어받아야 하는 곳에 최적. 색·투명도 변화에는 굳이 쓰지 않는다(Josh Comeau). 바운스는 대부분의 UI에서 0~0.3 수준으로 약하게.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 드래그 후 놓기·시트 스냅처럼 손의 속도를 이어받는 제스처 연동을 든다.

구현 요령:

- Motion: animate(el, { x: 100 }, { type: 'spring', bounce: 0.3 })  /  React: <motion.div animate={{x}} transition={{type:'spring', bounce:0.2}} />
- Material 3 스프링 토큰(감쇠비/강성): fastSpatial 0.9/1400, defaultSpatial 0.9/700, slowSpatial 0.9/300, effects 계열은 감쇠 1(바운스 없음)
- SwiftUI: withAnimation(.spring(duration: 0.5)) { ... } — iOS 18부터 UIKit에서도 UIView.animate(.spring)
- CSS만으로는 linear() 이징으로 스프링 곡선을 샘플링해 근사(재지정 시 속도 승계는 불가)
- 공간 이동(position·size)엔 약간의 바운스 스프링, 효과(opacity·color)엔 감쇠 1의 무바운스 스프링으로 분리(M3 spatial/effects 구분)

주의할 점:

- JS 스프링은 메인 스레드에서 돌아 바쁜 페이지에서 끊길 수 있다
- 바운스 과다는 멀미·유치함을 유발 — 지속적 진동(약 0.2Hz)은 특히 불편(Apple visionOS 가이드)

출처:

- [Josh W. Comeau — A Friendly Introduction to Spring Physics](https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/)
- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)
- [Motion Docs](https://motion.dev/docs)
- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### 모션 토큰 시스템

Motion design tokens

분류: Material 3(2021~) 토큰 체계, 2025 M3 Expressive에서 스프링 토큰 추가 / 업무 도구·SaaS / 모바일 앱

지속시간·이징·스프링 값을 이름 붙은 토큰(--duration-short, --ease-emphasized 등)으로 정의해 디자인 시스템 전체가 같은 리듬으로 움직이게 하는 방법이다. 디자이너·개발자 간 수치 소통 비용을 줄인다.

언제 쓰나: 컴포넌트가 10개 이상인 제품·디자인 시스템에는 필수에 가깝다. 단발성 랜딩 페이지에는 과할 수 있다.

어울리는 상황: 업무 도구·SaaS, 모바일 앱

맞지 않는 상황: 랜딩·마케팅

라벨 근거: when이 컴포넌트가 많은 제품·디자인 시스템에 필수에 가깝고 단발성 랜딩 페이지에는 과하다고 적었다.

구현 요령:

- Material 3 웹 토큰은 --md-sys-motion-* CSS 커스텀 속성 접두사 사용
- 토큰 3축: duration(short/medium/long), easing(standard/emphasized × decelerate/accelerate), spring(fast/default/slow × spatial/effects)
- :root { --dur-fast: 150ms; --dur-base: 250ms; --ease-out: cubic-bezier(0.2,0,0,1); }
- prefers-reduced-motion에서 토큰 값만 바꿔 전체 모션을 한 번에 축소: @media (prefers-reduced-motion: reduce){ :root{ --dur-base: 0ms; } }
- Atlassian·Material 등 공개 시스템의 '언제 어떤 토큰' 표를 참고해 사용 규칙까지 문서화

주의할 점:

- 토큰을 만들고 사용 규칙을 안 적으면 아무 토큰이나 섞어 쓴다
- 지속시간 0ms로 줄이면 transitionend 이벤트에 의존한 로직이 깨질 수 있다 — 0.01ms 등으로 처리하거나 로직 분리

출처:

- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)
- [Atlassian Design — Applying motion](https://atlassian.design/foundations/motion/applying-motion)

### 의도 있는 모션·빈도 원칙

Purposeful motion & frequency rule

분류: 범용 원칙; Apple HIG Motion은 2025-09 Liquid Glass 지침 추가 / 반복 사용(숙련) / 업무 도구·SaaS

모션은 상태 변화 설명·관계 표현·연속성 제공 같은 목적이 있을 때만 넣고, 사용자가 자주 보는 동작일수록 줄인다는 원칙이다. Apple HIG·NN/g·Emil Kowalski가 공통으로 강조한다.

언제 쓰나: 새 모션을 넣기 전에 '목적·빈도·트리거(직접/간접)'를 먼저 정한다. 커맨드 메뉴·키보드 단축키·자주 여는 패널은 모션 없이 즉시 표시가 낫다.

어울리는 상황: 반복 사용(숙련), 업무 도구·SaaS

라벨 근거: when이 자주 여는 패널·커맨드 메뉴·키보드 단축키는 모션 없이 즉시 보여 주라고 적었다.

구현 요령:

- Apple HIG: 자주 일어나는 상호작용에는 모션을 추가하지 말 것, 모션을 유일한 정보 전달 수단으로 쓰지 말 것(햅틱·오디오 병행)
- NN/g: 직접 행동의 결과는 0.1초 안에 반응 시작, 간접·비필수 요소는 위치 이동 없이 느리고 은은하게(페이드)
- Emil: 하루 수백 번 쓰는 키보드 동작(예: Raycast 열기)은 애니메이션 제거
- 반복 노출되는 애니메이션은 '콘텐츠 앞의 장애물' — 첫 방문에만 재생(once)하거나 세션당 1회로 제한

주의할 점:

- 시선 주변부에서 미끄러져 들어오는 요소는 읽던 내용을 방해한다
- 기술 과시용 모션은 기다림만 늘린다

출처:

- [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- [NN/g — The Role of Animation and Motion in UX](https://www.nngroup.com/articles/animation-usability/)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)
- [Rauno Freiberg — Invisible Details of Interaction Design](https://rauno.me/craft/interaction-design)

### 인터럽트 가능한 모션

Interruptible motion

분류: WWDC18 'Designing Fluid Interfaces'로 대중화; iOS 18 zoom 전환은 전환 중 드래그 가능 / 모든 유형

애니메이션이 끝나기 전에 사용자가 다시 조작하면 현재 위치·속도에서 자연스럽게 방향을 바꾸도록 만드는 원칙이다. 기다리게 하지 않는 UI의 핵심이다.

언제 쓰나: 토글·아코디언·드로어·제스처 기반 화면 전환 등 사용자가 빠르게 왕복할 수 있는 모든 곳. 일회성 장식 애니메이션에는 덜 중요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 사용자가 빠르게 왕복할 수 있는 모든 곳에 쓴다고 적었다.

구현 요령:

- CSS @keyframes 대신 transition을 쓰면 중간 상태에서 역방향으로 자연스럽게 되돌아간다(Emil)
- 스프링은 재지정 시 현재 속도를 승계 — SwiftUI 애니메이션은 속도를 자동 보존
- UIKit 제스처: .changed마다 UIView.animate(.interactiveSpring), .ended에서 .spring으로 마무리(WWDC24)
- WAAPI: anim.reverse() / anim.updatePlaybackRate()로 진행 중 애니메이션 제어
- Apple HIG: 사람들이 애니메이션 완료를 기다리지 않고 바로 다음 행동을 할 수 있게(Let people cancel motion)

주의할 점:

- keyframes 애니메이션은 중간에 클래스를 바꾸면 처음 위치로 '점프'한다
- 전환 중 입력을 막는 오버레이는 답답함을 만든다

출처:

- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)
- [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- [Rauno Freiberg — Invisible Details of Interaction Design](https://rauno.me/craft/interaction-design)
- [WWDC18 — Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/)

### 트리거 기준 원점 애니메이션

Origin-aware animation

분류: CSS transform-origin 전 브라우저 지원; Radix/Base UI가 변수 제공 / 데스크톱 웹 / 업무 도구·SaaS

팝오버·드롭다운·메뉴가 화면 중앙이 아니라 자신을 연 트리거 쪽에서 커지며 나타나게 하는 기법이다. 요소의 출처를 시각적으로 연결해 공간 감각을 준다.

언제 쓰나: 드롭다운·컨텍스트 메뉴·툴팁·팝오버·FAB 확장 등 트리거가 명확한 오버레이. 화면 중앙 모달은 중앙 원점이 맞다.

어울리는 상황: 데스크톱 웹, 업무 도구·SaaS

라벨 근거: when이 드롭다운·컨텍스트 메뉴·툴팁처럼 트리거가 명확한 오버레이를 든다.

구현 요령:

- transform-origin을 트리거 위치로: [data-side='bottom'] { transform-origin: top center; }
- Radix·Base UI는 트리거 위치 CSS 변수를 노출 — transform-origin: var(--radix-popover-content-transform-origin);
- scale(0)이 아니라 0.9~0.97에서 시작해 opacity와 함께: from { transform: scale(0.95); opacity: 0 }
- 등장 125~200ms ease-out, 연속 툴팁은 두 번째부터 지연·애니메이션 생략(transition-duration: 0ms)

주의할 점:

- scale(0)에서 시작하면 허공에서 튀어나오는 느낌
- 원점이 트리거와 어긋나면 오히려 방향 감각을 해친다

출처:

- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### 모션 줄이기(prefers-reduced-motion)

Reduced motion support

분류: Baseline Widely available (2020-01부터 전 브라우저) / 모든 유형

OS의 '동작 줄이기' 설정을 감지해 큰 이동·확대·패럴랙스를 페이드 같은 부드러운 대체 효과로 바꾸는 접근성 기법이다. 전정기관 장애가 있는 사용자의 어지러움·메스꺼움을 예방한다.

언제 쓰나: 모든 사이트에 적용한다. 특히 패럴랙스·스크롤 연동·자동 재생·대형 전환이 있으면 필수. '모션 0'이 아니라 '덜 어지러운 모션'으로 대체하는 것이 목표.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 사이트에 적용한다고 적었다.

구현 요령:

- @media (prefers-reduced-motion: reduce) { .hero { animation: fade 300ms; } } — 기본은 풀 모션, reduce 블록에서 축소
- JS: matchMedia('(prefers-reduced-motion: reduce)').matches / Motion: useReducedMotion() / Lenis는 기본 respectReducedMotion: true
- 이동·스케일·패럴랙스 → opacity 페이드나 즉시 전환으로 대체, 자동재생 비디오·마퀴는 정지
- 사이트 내 모션 토글도 제공하면 WCAG 2.3.3(AAA) 충족에 유리
- OS 설정: iOS/macOS '동작 줄이기', Windows '애니메이션 효과', Android '애니메이션 삭제'가 reduce로 매핑

주의할 점:

- no-preference 쿼리로 감싸는 방식은 의도와 달리 동작할 수 있으니 reduce를 기준으로
- 모든 애니메이션을 끄면 상태 변화 단서까지 사라진다 — 의미 있는 페이드는 유지

출처:

- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- [W3C WCAG 2.2 Understanding — 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [Lenis (darkroom.engineering) — GitHub README](https://github.com/darkroomengineering/lenis)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)


## 마이크로인터랙션 (12개)

### 호버 상태

Hover states

분류: 범용; (hover)/(pointer) 미디어 쿼리 전 브라우저 지원 / 데스크톱 웹

포인터가 올라갔을 때 색·그림자·이동으로 '클릭 가능함'을 알리는 기본 피드백이다. 들어갈 때는 빠르게, 나올 때는 천천히 같은 비대칭 타이밍으로 품질이 크게 달라진다.

언제 쓰나: 데스크톱 포인터 환경의 링크·카드·버튼. 터치 기기에는 hover가 없으므로 정보를 hover에만 숨기지 않는다.

어울리는 상황: 데스크톱 웹

맞지 않는 상황: 터치 우선

라벨 근거: when이 데스크톱 포인터 환경을 들고 터치 기기에는 hover가 없다고 적었다.

구현 요령:

- 비대칭 전환: .btn:hover { transform: translateY(-2px); transition: transform 125ms; } .btn { transition: transform 450ms; }
- @media (hover: hover) and (pointer: fine) { ... }로 터치 기기에서 sticky hover 방지
- 'doom flicker' 방지: 움직이는 자식이 아니라 고정된 부모 래퍼에 :hover를 걸고 자식을 움직임
- 드롭다운 닫힘에 transition-delay 300ms를 두면 커서가 틈을 지나는 동안 닫히지 않음

주의할 점:

- hover로만 드러나는 핵심 기능은 터치·키보드 사용자에게 보이지 않는다
- 박스 그림자·blur 애니메이션은 페인트 비용이 크다 — 그림자 레이어 opacity로 대체

출처:

- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)
- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)

### 프레스(누름) 피드백

Press / active feedback

분류: 범용; CSS :active 전 브라우저 / 모든 유형

버튼을 누르는 순간 살짝 작아지거나 어두워져 '눌렸다'는 촉각적 인상을 즉시 주는 기법이다. 네트워크 응답과 무관하게 입력이 접수되었음을 알린다.

언제 쓰나: 모든 탭/클릭 가능한 컨트롤. 특히 모바일 웹·앱의 카드·버튼. 결과가 느린 동작일수록 즉시 피드백이 중요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 탭·클릭 가능한 컨트롤에 쓴다고 적었다.

구현 요령:

- button:active { transform: scale(0.97); } — 전환 100~160ms ease-out
- Android Material은 리플(ripple), iOS는 하이라이트(어두워짐) + 스프링 복귀가 관례
- 모바일 웹: -webkit-tap-highlight-color: transparent로 기본 회색 하이라이트를 없애고 직접 :active 스타일 제공
- 앱: 누름 시 가벼운 impact 햅틱을 동반(남용 금지)

주의할 점:

- scale을 너무 크게(0.9 이하) 주면 장난감처럼 보인다
- 누름 피드백이 실제 처리 지연(INP)을 가리지는 못한다 — 메인 스레드 작업도 줄일 것

출처:

- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)
- [Android Developers — Haptics design principles](https://developer.android.com/develop/ui/views/haptics/haptics-principles)
- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)

### 포커스 표시(:focus-visible)

Focus-visible indicator

분류: Baseline Widely available (2022-03부터) / 모든 유형

키보드로 이동할 때만 뚜렷한 포커스 링을 보여주고, 마우스 클릭 때는 숨기는 기법이다. 접근성을 지키면서 시각적 소음을 줄인다.

언제 쓰나: 모든 인터랙티브 요소. 포커스 링을 outline: none으로 지우는 대신 :focus-visible로 디자인한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 인터랙티브 요소에 쓴다고 적었다.

구현 요령:

- :focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
- 포커스 링 등장에 짧은 outline-offset 트랜지션(100ms)으로 부드럽게
- 어두운/밝은 배경 모두에서 대비 확보(2색 링: box-shadow 이중)
- 커스텀 컴포넌트(드롭다운 항목 등)는 :focus-visible과 aria-activedescendant 상태를 함께 스타일링

주의할 점:

- :focus { outline: none }만 지우고 대체 스타일이 없으면 키보드 사용자가 길을 잃는다

출처:

- [MDN — :focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible)

### 토글·스위치 애니메이션

Toggle / switch animation

분류: 범용 패턴 / 모든 유형

스위치 노브가 미끄러지고 트랙 색이 바뀌는 짧은 모션으로 on/off 상태 전환을 명확히 보여준다. 상태 변화의 방향을 시각적으로 설명한다.

언제 쓰나: 즉시 적용되는 설정(알림 켜기 등). 저장 버튼이 필요한 폼 값에는 체크박스가 더 적합하다.

어울리는 상황: 모든 유형

라벨 근거: when이 즉시 적용되는 설정 토글이라는 어디에나 있는 컨트롤을 든다.

구현 요령:

- 노브는 transform: translateX()로, 트랙은 background-color로 — ~100~150ms
- 누르는 동안 노브를 가로로 살짝 늘리는(scaleX 1.15) iOS식 squash 연출
- <button role='switch' aria-checked='true'> 또는 <input type='checkbox' switch>(Safari 지원) 사용
- 앱: 토글 시 selection/light impact 햅틱 — iOS 표준 스위치는 기본 제공

주의할 점:

- 색만으로 상태를 구분하지 말 것(노브 위치·아이콘 병행)
- 애니메이션 중 연타 시 상태 역전 — transition 기반으로 인터럽트 가능하게

출처:

- [NN/g — Executing UX Animations: Duration and Motion Characteristics](https://www.nngroup.com/articles/animation-duration/)
- [Apple HIG — Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)

### 좋아요·리액션 버스트

Like / reaction burst

분류: Twitter(2015) 하트 애니메이션 이후 일반화된 패턴 / 소셜·채팅 / 콘텐츠·읽기

하트를 누르면 커졌다 작아지고 주변에 작은 입자가 터지는 축하성 마이크로인터랙션이다. 감정적 보상을 주고 상태 변화를 확실히 인지시킨다.

언제 쓰나: SNS·콘텐츠 앱의 좋아요, 즐겨찾기, 완료 체크처럼 긍정적이고 가벼운 행동. 고빈도 업무 화면이나 되돌리기 어려운 동작에는 과하다.

어울리는 상황: 소셜·채팅, 콘텐츠·읽기

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 SNS·콘텐츠 앱의 좋아요에 맞고 고빈도 업무 화면에는 과하다고 적었다.

구현 요령:

- 하트 스케일 키프레임: 1 → 1.25 → 0.95 → 1 (스프링 bounce ~0.3)
- 입자: 6~10개 점을 rotate(n*36deg) translateY()로 방사형 이동 + opacity 0 — transform/opacity만
- 상태는 낙관적으로 즉시 반영(useOptimistic) 후 서버 실패 시 롤백
- Lottie/Rive로 디자이너가 만든 버스트를 재생하는 방식도 일반적
- 앱: success notification 또는 light impact 햅틱 동반

주의할 점:

- 취소(언라이크) 때도 같은 축하 연출을 하면 어색하다 — 역방향은 조용히
- 입자 DOM을 매번 만들면 GC·레이아웃 비용 — 재사용 또는 canvas

출처:

- [React Docs — useOptimistic](https://react.dev/reference/react/useOptimistic)
- [Wikipedia — Twelve basic principles of animation](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation)
- [Apple HIG — Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)

### 스켈레톤 스크린·시머

Skeleton screen & shimmer

분류: 2010년대 중반 Facebook·LinkedIn 등에서 정착한 패턴 / 모든 유형

데이터가 오기 전에 실제 레이아웃 모양의 회색 블록을 먼저 보여주고 은은한 펄스/시머를 흘려 '로딩 중'임을 알리는 기법이다. 체감 대기 시간과 인지 부하를 줄인다.

언제 쓰나: 약 1~10초 걸리는 전체 페이지·리스트 로딩. 1초 미만이면 깜빡임만 생기므로 아무것도 보여주지 않고, 10초 초과면 진행률 표시가 필요하다(NN/g).

어울리는 상황: 모든 유형

라벨 근거: when이 1~10초 걸리는 페이지·리스트 로딩 전반을 든다.

구현 요령:

- 실제 콘텐츠와 같은 크기·간격의 블록을 그려 레이아웃 이동(CLS)을 없앤다
- 시머: background: linear-gradient(90deg, #eee 0%, #f5f5f5 50%, #eee 100%); background-size: 200% 100%; animation: shimmer 1.5s linear infinite;
- 더 가벼운 대안: opacity 펄스(1 ↔ 0.6) — 배경 위치 애니메이션보다 합성 비용이 적음
- 로딩 지연 200~300ms 후에만 스켈레톤 표시(빠른 응답 시 깜빡임 방지)
- 스크린리더에는 aria-busy='true'를 컨테이너에 두고 시각 블록은 aria-hidden

주의할 점:

- 헤더·푸터만 있는 '프레임 스켈레톤'은 오래 기다리면 고장난 것처럼 보인다
- 강한 시머는 산만하고 접근성 장벽 — reduced motion에서는 정지

출처:

- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)
- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

### 로딩 인디케이터 선택(스피너·프로그레스)

Loading indicator selection

분류: <progress> 요소 전 브라우저 지원 / 모든 유형

대기 시간 길이와 범위에 따라 스피너, 확정형/불확정형 프로그레스 바, 스켈레톤을 골라 쓰는 기준이다. 사용자가 '얼마나 기다려야 하는지'를 예측하게 한다.

언제 쓰나: 단일 모듈 2~10초 → 스피너, 전체 페이지 → 스켈레톤, 10초 초과·업로드·변환 → 진행률과 남은 시간이 있는 프로그레스 바.

어울리는 상황: 모든 유형

라벨 근거: when이 대기 시간에 따라 지표를 고르는 기준으로 어디에나 적용된다.

구현 요령:

- 확정형: <progress value='42' max='100'> — 시각 바는 transform: scaleX(var(--p))로 애니메이션
- 불확정형 바·스피너는 linear 반복, 확정형 바는 값 갱신마다 짧은 ease-out
- 버튼 내부 스피너: 버튼 폭 고정(레이아웃 점프 방지) + aria-busy, 중복 제출 방지 disabled
- 긴 작업은 단계 텍스트('업로드 중 3/5')로 진행 상황을 서술

주의할 점:

- 1초 미만 작업에 스피너를 띄우면 깜빡임만 남는다
- 프로그레스 바를 가짜로 등속 증가시키면 마지막 99%에서 신뢰를 잃는다

출처:

- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)

### 낙관적 UI

Optimistic UI

분류: React 19(2024-12) useOptimistic 정식; 패턴 자체는 오래됨 / 소셜·채팅 / 업무 도구·SaaS

서버 응답을 기다리지 않고 성공을 가정해 UI를 즉시 갱신하고, 실패하면 되돌리며 알리는 기법이다. 네트워크 지연을 체감상 0으로 만든다.

언제 쓰나: 성공률이 매우 높고 되돌리기 쉬운 동작(좋아요, 메시지 전송, 순서 변경, 체크). 결제·삭제처럼 실패 비용이 큰 작업에는 쓰지 않는다.

어울리는 상황: 소셜·채팅, 업무 도구·SaaS

맞지 않는 상황: 예약·거래 흐름, 금융·공공(신뢰)

라벨 근거: when이 좋아요·메시지 전송·순서 변경에 맞고 결제·삭제처럼 실패 비용이 큰 작업에는 쓰지 않는다고 적었다.

구현 요령:

- React 19: const [optimistic, setOptimistic] = useOptimistic(value, reducer); — startTransition 안에서 호출
- 실패 시 원래 값으로 자동 복귀 → try/catch로 오류 토스트 표시
- 전송 중 항목은 흐릿하게(opacity 0.6) + '보내는 중' 라벨로 확정 전 상태를 구분
- TanStack Query 등은 onMutate에서 캐시를 먼저 갱신하고 onError에서 롤백하는 패턴 제공

주의할 점:

- 실패 롤백을 조용히 하면 사용자가 성공한 줄 안다 — 반드시 실패를 드러낼 것
- 동시 수정 시 reducer로 최신 데이터 위에 적용하지 않으면 값이 꼬인다

출처:

- [React Docs — useOptimistic](https://react.dev/reference/react/useOptimistic)

### 토스트·스낵바

Toast / snackbar

분류: Material Snackbar·iOS 배너에서 웹 토스트 라이브러리(Sonner 2023~)로 정착 / 모든 유형

화면 가장자리에서 잠깐 나타나 작업 결과를 알리고 저절로 사라지는 비차단 알림이다. 스택·스와이프 닫기·실행 취소 버튼 같은 모션 디테일이 품질을 좌우한다.

언제 쓰나: 저장 완료·복사됨·실행 취소 가능 알림 등 가벼운 결과 피드백. 사용자가 반드시 읽고 결정해야 하는 오류·확인에는 다이얼로그나 인라인 메시지가 맞다.

어울리는 상황: 모든 유형

라벨 근거: when이 저장 완료·복사됨 같은 어디에나 있는 가벼운 결과 피드백을 든다.

구현 요령:

- Sonner(React): <Toaster position='bottom-right' richColors /> + toast.promise(fetch(...), {loading, success, error})
- 등장은 아래/위에서 translateY + opacity 200~300ms, 여러 개면 뒤쪽을 축소·겹쳐 스택(hover 시 펼침)
- 스와이프 닫기 방향은 토스트 위치에 맞춤, 일정 거리·속도 넘으면 dismiss
- 스크린리더: 컨테이너를 미리 DOM에 두고 aria-live='polite', 긴급한 것만 role='alert'
- 자동 닫힘 4~6초, hover·포커스 중에는 타이머 일시정지, 실행 취소 버튼 포함

주의할 점:

- 자동으로 사라지는 토스트에 중요한 행동 버튼만 두면 놓치기 쉽다
- 여러 토스트가 동시에 쏟아지면 시선 분산 — 최대 표시 개수 제한

예시:

- [Sonner 데모 페이지](https://sonner.emilkowal.ski/)

출처:

- [Sonner (Emil Kowalski)](https://sonner.emilkowal.ski/)
- [MDN — aria-live](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-live)
- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)

### 폼 검증 피드백

Form validation feedback

분류: :user-invalid Baseline Widely available (2023-11부터) / 예약·거래 흐름 / 처음 쓰는 사용자

입력값 오류·성공을 사용자가 상호작용한 뒤에만 색·아이콘·흔들림으로 알려주는 기법이다. 페이지를 열자마자 빨간 오류가 뜨는 불쾌감을 막는다.

언제 쓰나: 회원가입·결제 등 다단 입력 폼. 필드를 떠날 때(blur) 또는 제출 시 검증하고, 수정 중에는 오류가 해소되는 즉시 성공으로 바꿔준다.

어울리는 상황: 예약·거래 흐름, 처음 쓰는 사용자

라벨 근거: when이 회원가입·결제 같은 다단 입력 폼을 든다.

구현 요령:

- input:user-invalid { border-color: var(--danger); } — 사용자가 건드린 뒤에만 매칭
- 오류 시 짧은 좌우 흔들림(translateX ±4px, 300ms 내 3~4회)으로 주목 — reduced motion에선 생략
- 오류 메시지 영역 높이를 미리 확보하거나 interpolate-size/grid-template-rows 트릭으로 부드럽게 펼침
- aria-invalid='true' + aria-describedby로 메시지 연결, 제출 실패 시 첫 오류 필드로 포커스 이동
- 성공 체크 아이콘은 SVG stroke-dashoffset 드로잉으로 150~250ms

주의할 점:

- 색만으로 오류 표시 금지 — 아이콘·텍스트 병행
- 입력 중 매 키마다 오류를 띄우면 공격적으로 느껴진다

출처:

- [MDN — :user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
- [CSS-Tricks — How SVG Line Animation Works](https://css-tricks.com/svg-line-animation-works/)

### 숫자 카운트업

Number count-up / ticker

분류: @property Baseline 2024 (2024-07 newly available) / 랜딩·마케팅 / 대시보드·데이터

통계·가격·점수 숫자가 0이나 이전 값에서 목표 값까지 굴러 올라가며 변화를 강조하는 기법이다. 수치의 크기와 변화 방향을 체감시킨다.

언제 쓰나: 랜딩 페이지 지표, 대시보드 KPI 변화, 게임 점수. 사용자가 정확한 값을 바로 읽어야 하는 표·금융 거래 화면에서는 즉시 표시가 낫다.

어울리는 상황: 랜딩·마케팅, 대시보드·데이터

맞지 않는 상황: 금융·공공(신뢰)

라벨 근거: when이 랜딩 지표·대시보드 KPI에 맞고 정확한 값을 바로 읽어야 하는 금융 거래 화면에는 즉시 표시가 낫다고 적었다.

구현 요령:

- CSS만: @property --num { syntax: '<integer>'; inherits: false; initial-value: 0; } + counter-reset: n var(--num); content: counter(n); 애니메이션
- JS: Motion animate(0, 1234, { onUpdate: v => el.textContent = Math.round(v) }) / GSAP 숫자 트윈
- 숫자 폭 흔들림 방지: font-variant-numeric: tabular-nums;
- 포맷은 Intl.NumberFormat으로 매 프레임 적용(천 단위 구분자)
- 뷰포트 진입 시 1회만(IntersectionObserver / whileInView once) 0.8~1.5s ease-out

주의할 점:

- 스크린리더가 중간값을 계속 읽지 않도록 최종값을 aria-label로 제공하고 애니메이션 텍스트는 aria-hidden
- reduced motion에서는 최종값 즉시 표시

출처:

- [MDN — @property](https://developer.mozilla.org/en-US/docs/Web/CSS/@property)
- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Motion Docs](https://motion.dev/docs)

### 툴팁 지연과 연속 표시

Tooltip delay & instant follow-up

분류: 범용 패턴 / 업무 도구·SaaS / 데스크톱 웹

툴팁은 처음엔 약간의 지연 후 나타나되, 한 번 열린 뒤 이웃 요소로 이동하면 지연·애니메이션 없이 즉시 바꿔 보여주는 기법이다. 툴바 탐색을 빠르게 만든다.

언제 쓰나: 아이콘 툴바, 에디터 버튼 모음처럼 툴팁이 연달아 필요한 UI.

어울리는 상황: 업무 도구·SaaS, 데스크톱 웹

맞지 않는 상황: 터치 우선

라벨 근거: when이 아이콘 툴바·에디터 버튼 모음을 들고, pitfalls가 터치 사용자는 툴팁을 볼 수 없다고 적었다.

구현 요령:

- 첫 표시 지연 ~300~700ms, 등장 125ms ease-out + scale(0.97)→1
- 연속 표시 시 data-instant 속성으로 transition-duration: 0ms
- Radix Tooltip의 delayDuration·skipDelayDuration 옵션으로 구현 가능
- Popover API(popover='hint')와 @starting-style로 CSS만의 진입 애니메이션

주의할 점:

- 키보드 포커스로도 표시되어야 한다
- 툴팁에 핵심 정보만 넣으면 터치 사용자는 볼 수 없다

출처:

- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)
- [MDN — @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style)


## 스크롤 연출 (13개)

### CSS 스크롤 진행 타임라인

CSS scroll progress timeline (scroll())

분류: MDN 기준 Baseline 2026 newly available(2026-10부터 최신 주요 브라우저), Chrome 115 최초 출시 / 콘텐츠·읽기 / 랜딩·마케팅

animation-timeline: scroll()로 키프레임 애니메이션의 진행을 시간 대신 스크롤 위치에 연동하는 CSS 네이티브 기법이다. JS 없이 메인 스레드 밖에서 매끄럽게 돈다.

언제 쓰나: 읽기 프로그레스 바, 헤더 축소, 스크롤에 따른 배경 변화처럼 스크롤 양과 1:1로 연동되는 효과. 구형 브라우저 대응이 중요하면 @supports로 점진적 향상.

어울리는 상황: 콘텐츠·읽기, 랜딩·마케팅

라벨 근거: when이 읽기 진행 바·헤더 축소처럼 스크롤 양과 연동되는 효과를 든다.

구현 요령:

- .progress { animation: grow linear; animation-timeline: scroll(root block); } @keyframes grow { from { transform: scaleX(0) } }
- 이름 있는 타임라인: .scroller { scroll-timeline: --list inline; } .item { animation-timeline: --list; }
- 조상 아닌 요소가 쓰려면 공통 조상에 timeline-scope: --list;
- JS 대응: new ScrollTimeline({ source: document.documentElement }) + el.animate(keyframes, { timeline })
- @supports (animation-timeline: scroll()) { ... }로 미지원 브라우저는 정적 상태 유지

주의할 점:

- width 등 레이아웃 속성을 애니메이션하면 합성 스레드 이점이 사라진다 — transform/opacity만
- animation-duration을 지정하지 않으면 일부 구현에서 무시될 수 있어 auto/1ms 관례 확인

예시:

- [scroll-driven-animations.style (Bramus 데모 모음)](https://scroll-driven-animations.style/)
- [Reading Progress Indicator 데모](https://scroll-driven-animations.style/demos/progress-bar/css/)
- [Shrinking Header + Shadow 데모](https://scroll-driven-animations.style/demos/shrinking-header-shadow/css/)
- [Scroll Shadows 데모](https://scroll-driven-animations.style/demos/scroll-shadows/css/)

출처:

- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [MDN — animation-timeline](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline)

### 뷰 타임라인 등장 애니메이션

View timeline reveal (view())

분류: scroll()과 동일 — Baseline 2026 newly available / 랜딩·마케팅 / 포트폴리오·브랜드

animation-timeline: view()로 요소가 뷰포트에 들어오고 나가는 구간에 맞춰 애니메이션을 재생하는 기법이다. 스크롤 위치에 따라 되감기도 되는 '스크럽형' 등장 효과를 CSS만으로 만든다.

언제 쓰나: 이미지 리빌, 카드 페이드인, 리스트 플라이인처럼 요소별 진입 연출. 한 번만 재생되고 멈춰야 하는 등장은 IntersectionObserver 방식이 더 맞다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 이미지 리빌·카드 페이드인 같은 요소별 진입 연출을 든다.

구현 요령:

- .card { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% entry 100%; }
- 구간 키워드: cover(전체), entry(들어오는 중), exit(나가는 중), contain(완전히 안에 있을 때)
- 범위는 변형 전 박스 기준이라 scale/translate가 계산에 영향을 주지 않음
- 범위 시각화 도구(View Timeline Ranges visualizer)로 entry/exit 값 조정

주의할 점:

- 모든 요소에 거창한 등장 효과를 넣으면 스크롤이 피곤해진다
- reduced motion에서는 animation: none으로 콘텐츠를 즉시 보이게

예시:

- [Image Reveal Effects 데모](https://scroll-driven-animations.style/demos/image-reveal/css/)
- [Fly-in Fly-out Contact List 데모](https://scroll-driven-animations.style/demos/contact-list/css/)
- [Cover Flow 데모](https://scroll-driven-animations.style/demos/cover-flow/css/)

출처:

- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [MDN — animation-timeline](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline)

### 스크롤 프로그레스 바

Reading progress indicator

분류: CSS 방식은 Baseline 2026, JS 방식은 전 브라우저 / 콘텐츠·읽기 / 개발자 도구·문서

페이지 상단에 얇은 바가 스크롤 비율만큼 채워져 글을 얼마나 읽었는지 보여주는 기법이다. 긴 글의 남은 분량을 직관적으로 알려준다.

언제 쓰나: 긴 아티클·문서·튜토리얼. 짧은 페이지나 무한 스크롤 피드에는 의미가 없다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서

맞지 않는 상황: 소셜·채팅

라벨 근거: when이 긴 아티클·문서·튜토리얼에 맞고 무한 스크롤 피드에는 의미가 없다고 적었다.

구현 요령:

- CSS: #bar { transform-origin: 0 50%; animation: grow auto linear; animation-timeline: scroll(); } @keyframes grow { from { transform: scaleX(0) } to { transform: scaleX(1) } }
- Motion: const { scrollYProgress } = useScroll(); <motion.div style={{ scaleX: scrollYProgress }} />
- 미지원 브라우저 폴백: scroll 이벤트 + requestAnimationFrame에서 scaleX 갱신(passive 리스너)

주의할 점:

- width로 애니메이션하면 매 프레임 레이아웃 발생
- 장식이므로 aria-hidden 처리

예시:

- [Reading Progress Indicator 데모](https://scroll-driven-animations.style/demos/progress-bar/css/)

출처:

- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [Motion for React — Scroll animations](https://motion.dev/docs/react-scroll-animations)

### 패럴랙스

Parallax scrolling

분류: 2011년 무렵 대유행 후 절제된 형태로 정착; CSS 스크롤 타임라인으로 JS 없이 구현 가능(2026) / 랜딩·마케팅 / 포트폴리오·브랜드

배경·전경 레이어를 서로 다른 속도로 움직여 깊이감을 만드는 스크롤 연출이다. 히어로·스토리 섹션에 입체감과 몰입감을 준다.

언제 쓰나: 브랜드·캠페인·포트폴리오의 히어로 영역에 절제해서. 정보 탐색 중심 페이지·긴 폼에는 피하고, 전정 장애 사용자를 위해 반드시 끌 수 있어야 한다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 예약·거래 흐름

라벨 근거: when이 브랜드·캠페인·포트폴리오 히어로에 맞고 정보 탐색 중심 페이지·긴 폼에는 피하라고 적었다.

구현 요령:

- CSS: .layer { animation: shift linear; animation-timeline: scroll(); } @keyframes shift { to { transform: translateY(-30%) } }
- Motion: const y = useTransform(scrollYProgress, [0, 1], ['0%', '-30%'])
- GSAP: gsap.to('.bg', { yPercent: -30, ease: 'none', scrollTrigger: { scrub: true } })
- 이동량은 작게(10~30%), 텍스트 레이어는 움직이지 않게
- @media (prefers-reduced-motion: reduce) { .layer { animation: none } }

주의할 점:

- WCAG 2.3.3은 비필수 패럴랙스를 끌 수 있게 하라고 예시로 든다
- background-attachment: fixed 방식은 모바일에서 끊기거나 미지원 — transform 사용

예시:

- [Window Carousel(패럴랙스 캐러셀) 데모](https://scroll-driven-animations.style/demos/parallax-carousel/css/)
- [Reverse-Scrolling Columns 데모](https://scroll-driven-animations.style/demos/reverse-scroll/css/)

출처:

- [W3C WCAG 2.2 Understanding — 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [Motion for React — Scroll animations](https://motion.dev/docs/react-scroll-animations)
- [GSAP Docs — ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)

### 스크롤텔링

Scrollytelling

분류: 2012년 NYT 'Snow Fall' 이후 저널리즘 표준 포맷으로 정착 / 랜딩·마케팅 / 콘텐츠·읽기

스크롤을 내레이션의 진행 장치로 삼아 텍스트 단계마다 고정된 그래픽·지도·차트·제품 영상을 바꿔가며 이야기를 전달하는 기법이다. 데이터 저널리즘과 제품 런칭 페이지에서 널리 쓰인다.

언제 쓰나: 복잡한 데이터·제품 기능을 단계적으로 설명할 때. 사용자가 원하는 정보로 바로 점프해야 하는 페이지에는 맞지 않는다.

어울리는 상황: 랜딩·마케팅, 콘텐츠·읽기

라벨 근거: summary가 데이터 저널리즘과 제품 런칭 페이지를 들고, when이 정보로 바로 이동해야 하는 페이지에는 맞지 않는다고 적었다.

구현 요령:

- 레이아웃: 그래픽 컨테이너 position: sticky; top: 0; height: 100vh + 옆에 스텝 텍스트 블록들
- 스텝 감지: IntersectionObserver(threshold 0.5)로 현재 스텝을 잡아 그래픽 상태 전환
- 연속 연동: GSAP ScrollTrigger scrub / CSS view() 타임라인
- 제품 페이지식 이미지 시퀀스: canvas에 프레임 이미지를 스크롤 비율로 그리기(사전 로드 필수)
- 모바일에서는 그래픽 위에 텍스트 카드를 겹치는 1단 구조로 전환

주의할 점:

- 스크롤 하이재킹(속도·방향 강제)은 통제감을 빼앗는다
- 이미지 시퀀스는 용량이 커 LCP 악화 — 저해상도 우선 로딩

예시:

- [The Pudding (데이터 스크롤텔링 매체)](https://pudding.cool/)
- [The Pudding — mowing experiment](https://pudding.cool/2026/06/mow)
- [Apple AirPods Pro 제품 페이지](https://www.apple.com/airpods-pro/)

출처:

- [GSAP Docs — ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [MDN — position (sticky)](https://developer.mozilla.org/en-US/docs/Web/CSS/position)

### 핀·스티키 섹션

Pinned / sticky sections

분류: position: sticky 전 브라우저; GSAP ScrollTrigger(2020~) 업계 표준 / 랜딩·마케팅

특정 섹션을 화면에 고정해 둔 채 스크롤을 계속 받아 내부 애니메이션을 진행시키는 기법이다. 스크롤 거리를 '타임라인'으로 바꿔준다.

언제 쓰나: 기능 소개 단계, 비포/애프터 비교, 가로 스크롤, 스태킹 카드. 고정 구간이 너무 길면 사용자는 페이지가 멈췄다고 느낀다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 기능 소개 단계·비포/애프터 비교 같은 런칭 페이지 구간을 든다.

구현 요령:

- CSS: .stage { height: 300vh } .stage > .pin { position: sticky; top: 0; height: 100vh } — 부모 높이가 고정 구간 길이
- GSAP: ScrollTrigger.create({ trigger: '.stage', pin: true, start: 'top top', end: '+=2000', scrub: 1 })
- pinSpacing 기본 true로 뒤 콘텐츠가 밀려나며 따라옴, markers: true로 디버깅
- sticky는 조상의 overflow: hidden/auto가 있으면 그 요소 기준으로 붙어 작동이 깨지는 경우가 많음
- 고정 상태 스타일링: container-type: scroll-state + @container scroll-state(stuck: top) (Chrome 133+)

주의할 점:

- 고정 구간 중 스크롤 진행 단서(프로그레스 바·스텝 표시)가 없으면 갇힌 느낌
- 모바일 주소창 높이 변화로 100vh 값이 바뀐다 — 100svh/100dvh 사용

예시:

- [Stacking Cards 데모](https://scroll-driven-animations.style/demos/stacking-cards/css/)
- [Autopilot 런칭 사이트 (GSAP 쇼케이스)](https://launch.joinautopilot.com/)
- [OFF+BRAND. (GSAP 쇼케이스)](https://itsoffbrand.com)

출처:

- [GSAP Docs — ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [MDN — position (sticky)](https://developer.mozilla.org/en-US/docs/Web/CSS/position)
- [Chrome for Developers — CSS scroll-state() queries](https://developer.chrome.com/blog/css-scroll-state-queries)

### 가로 스크롤 섹션

Horizontal scroll section

분류: 2018년 무렵 어워드 사이트에서 유행, 현재는 쇼케이스 구간 한정으로 정착 / 포트폴리오·브랜드 / 랜딩·마케팅

세로 스크롤 입력을 받아 고정된 섹션 안의 콘텐츠를 가로로 이동시키는 연출이다. 갤러리·타임라인·제품 라인업을 영화 필름처럼 보여준다.

언제 쓰나: 포트폴리오·캠페인 페이지의 쇼케이스 구간. 텍스트가 많은 콘텐츠나 모바일 주 사용 페이지에서는 피하고, 모바일에선 네이티브 가로 스와이프+스냅으로 대체.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 모바일 앱

라벨 근거: when이 포트폴리오·캠페인 쇼케이스에 맞고 모바일 주 사용 페이지에서는 피하라고 적었다.

구현 요령:

- GSAP: gsap.to(track, { x: () => -(track.scrollWidth - innerWidth), ease: 'none', scrollTrigger: { pin: true, scrub: 1, end: () => '+=' + track.scrollWidth } })
- 트랙 내부 요소 트리거는 containerAnimation 옵션(컨테이너 트윈은 ease: 'none' 필수)
- CSS: 섹션 height를 가로 길이만큼 늘리고 sticky + view()/scroll() 타임라인으로 translateX
- gsap.matchMedia()로 모바일에선 일반 가로 스크롤 컨테이너로 전환

주의할 점:

- 키보드·스크린리더 사용자는 가로 위치를 예측하기 어렵다 — 모든 항목이 탭 순서로 도달 가능해야
- 트랙패드 가로 스와이프와 충돌

예시:

- [Horizontal Scroll Section 데모](https://scroll-driven-animations.style/demos/horizontal-section/css/)
- [ToyFight (GSAP 쇼케이스)](https://toyfight.co/)

출처:

- [GSAP Docs — ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)

### 스무스 스크롤(Lenis)

Smooth scrolling with Lenis

분류: Lenis(2022~) — Locomotive Scroll 이후 사실상 표준 스무스 스크롤 라이브러리 / 포트폴리오·브랜드 / 랜딩·마케팅

마우스 휠 스크롤을 보간(lerp)해 관성 있게 미끄러지는 스크롤로 바꾸는 기법이다. 스크롤 연동 애니메이션이 많은 사이트에서 끊김 없는 연출을 만든다.

언제 쓰나: GSAP·WebGL 연출이 많은 브랜드·포트폴리오 사이트. 문서·커머스·대시보드처럼 정확한 스크롤 제어가 중요한 곳에는 기본 스크롤이 낫다.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

맞지 않는 상황: 개발자 도구·문서, 커머스, 대시보드·데이터

라벨 근거: when이 브랜드·포트폴리오 사이트에 맞고 문서·커머스·대시보드에는 기본 스크롤이 낫다고 적었다.

구현 요령:

- const lenis = new Lenis({ autoRaf: true }); — lerp 기본 0.1(낮을수록 부드럽고 느림), duration 1.2s
- GSAP 연동: lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
- 네이티브 스크롤을 감싸는 방식이라 position: sticky·앵커 링크 유지
- reduced motion 사용자에게는 기본으로 스무딩 비활성(respectReducedMotion: true)
- CSS scroll-snap과는 호환되지 않음 — 별도 snap 패키지 사용

주의할 점:

- 스크롤 속도·감각을 바꾸는 것 자체가 일부 사용자에게 불쾌감 — 과한 lerp 금지
- iframe 위에서는 스무딩이 멈추고 Safari는 60fps 상한

예시:

- [Lenis Showcase](https://lenis.dev/showcase)

출처:

- [Lenis (darkroom.engineering) — GitHub README](https://github.com/darkroomengineering/lenis)

### 등장(리빌) 애니메이션

Scroll-triggered reveal

분류: IntersectionObserver Baseline Widely available(2019-03부터) / 랜딩·마케팅

요소가 뷰포트에 들어오는 순간 한 번 페이드·슬라이드업하며 나타나는 가장 흔한 스크롤 연출이다. 콘텐츠의 등장 순서와 리듬을 만든다.

언제 쓰나: 랜딩·마케팅 페이지 섹션 등장. 핵심 콘텐츠가 애니메이션 때문에 늦게 보이면 안 되며, 데이터 화면에는 쓰지 않는다.

어울리는 상황: 랜딩·마케팅

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 랜딩·마케팅 페이지 섹션 등장에 쓰고 데이터 화면에는 쓰지 않는다고 적었다.

구현 요령:

- IntersectionObserver({ rootMargin: '0px 0px -10% 0px', threshold: 0.1 }) → 클래스 추가 후 unobserve(1회)
- Motion: <motion.div initial={{ opacity: 0, y: 16 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} />
- 이동 거리 8~24px, 300~600ms ease-out, 형제 요소는 50~80ms 스태거
- JS가 꺼지거나 실패해도 콘텐츠가 보이도록 숨김 상태를 JS가 붙인 클래스 아래에서만 적용

주의할 점:

- 초기 opacity: 0을 CSS에 고정하면 JS 실패 시 콘텐츠가 영영 안 보인다
- 스크롤을 빨리 내리면 빈 화면이 이어짐 — 지속시간 짧게

예시:

- [Max Milkin 포트폴리오 (GSAP 쇼케이스)](https://maxmilkin.com/)
- [Yevgeniya Grab 포트폴리오 (GSAP 쇼케이스)](https://www.eugeniagrab.com/)

출처:

- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Motion for React — Scroll animations](https://motion.dev/docs/react-scroll-animations)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)

### 스크롤 스냅·CSS 캐러셀

Scroll snap & CSS carousel

분류: scroll-snap Baseline Widely available(2022-04); ::scroll-button/marker는 Chrome 135+(2025) / 모바일 앱 / 터치 우선

스크롤이 멈출 때 항목 경계에 딱 맞게 정렬되도록 하는 CSS 기능으로, 네이티브 관성 스크롤을 유지한 채 캐러셀·풀페이지 섹션을 만든다. 최신 Chrome은 버튼·점 표시까지 CSS로 생성한다.

언제 쓰나: 이미지 캐러셀, 모바일 카드 리스트, 온보딩 스와이프. 세로 풀페이지 mandatory 스냅은 긴 섹션에서 콘텐츠를 가릴 수 있어 주의.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 이미지 캐러셀·모바일 카드 리스트·온보딩 스와이프를 든다.

구현 요령:

- .track { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; } .slide { scroll-snap-align: start; }
- proximity(기본)는 가까울 때만, mandatory는 항상 스냅
- Chrome 135+: .track::scroll-button(right) { content: '→' } / .slide::scroll-marker { content: '' } + scroll-marker-group: after;
- 현재 슬라이드 스타일: container-type: scroll-state + @container scroll-state(snapped: x)
- scrollsnapchange / scrollsnapchanging 이벤트로 인디케이터 동기화(Chromium)

주의할 점:

- mandatory + 화면보다 긴 항목이면 일부 내용에 도달 못 할 수 있다
- 스크롤 버튼·마커는 Chromium 전용 — 폴백 버튼 필요

예시:

- [Carousel with markers 데모](https://scroll-driven-animations.style/demos/carousel-with-markers/css/)

출처:

- [MDN — scroll-snap-type](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-snap-type)
- [Chrome for Developers — Carousels with CSS](https://developer.chrome.com/blog/carousels-with-css)
- [Chrome for Developers — CSS scroll-state() queries](https://developer.chrome.com/blog/css-scroll-state-queries)

### 무한 마퀴

Infinite marquee

분류: HTML <marquee>는 폐기, CSS transform 기반으로 재정착(2020년대 랜딩 페이지 단골) / 랜딩·마케팅 / 포트폴리오·브랜드

로고·키워드·문구가 끝없이 가로로 흘러가는 띠 연출이다. 브랜드 에너지와 리듬감을 주며 고객 로고 나열에 자주 쓰인다.

언제 쓰나: 고객사 로고, 캠페인 문구, 장식적 타이포. 읽어야 할 정보(공지·가격)를 마퀴에 넣지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 고객사 로고·캠페인 문구·장식적 타이포를 든다.

구현 요령:

- 콘텐츠를 2벌 복제해 나란히 놓고 .track { animation: scroll 30s linear infinite; } @keyframes scroll { to { transform: translateX(-50%) } }
- 양끝 페이드: mask-image: linear-gradient(to right, transparent, #000 10%, #000 90%, transparent);
- 복제본은 aria-hidden='true', hover/focus 시 animation-play-state: paused
- 스크롤 방향·속도에 반응하는 마퀴는 GSAP 등으로 timeScale 조절
- reduced motion: 애니메이션 정지 후 정적 줄 또는 가로 스크롤로

주의할 점:

- WCAG 2.2.2(Level A): 5초 넘게 자동으로 움직이는 콘텐츠는 일시정지·정지·숨김 수단이 필요
- linear 이외 이징은 이음새에서 속도가 튄다

출처:

- [W3C WCAG 2.2 Understanding — 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- [MDN — mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image)
- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### 스크롤에 반응하는 헤더

Scroll-state aware header

분류: scroll-state() 쿼리 Chrome 133+(2025), 타 브라우저 미확인 / 콘텐츠·읽기 / 대시보드·데이터

스크롤을 내리면 헤더가 작아지거나 그림자가 생기고, 고정(stuck)되었을 때만 스타일이 바뀌는 기법이다. 콘텐츠 영역을 넓히고 현재 상태를 알려준다.

언제 쓰나: 긴 페이지의 상단 내비게이션, 표의 고정 헤더. 헤더 자동 숨김(스크롤 다운 시 숨김)은 내비게이션 의존도가 높은 앱에서 신중히.

어울리는 상황: 콘텐츠·읽기, 대시보드·데이터

라벨 근거: when이 긴 페이지의 상단 내비게이션과 표의 고정 헤더를 든다.

구현 요령:

- CSS 스크롤 타임라인: header { animation: shrink linear both; animation-timeline: scroll(); animation-range: 0 150px; }
- stuck 감지: header { position: sticky; top: 0; container-type: scroll-state; } @container scroll-state(stuck: top) { .inner { box-shadow: ... } }
- 폴백: 헤더 위에 1px 센티널을 두고 IntersectionObserver로 고정 여부 판정
- height 대신 transform: scale/translate와 그림자 레이어 opacity로 애니메이션

주의할 점:

- 헤더 높이 변화가 레이아웃을 밀면 스크롤 위치가 튄다
- scroll-state 쿼리는 Chromium 중심 — @supports로 감쌀 것

예시:

- [Shrinking Header + Shadow 데모](https://scroll-driven-animations.style/demos/shrinking-header-shadow/css/)
- [Scroll Shadows 데모](https://scroll-driven-animations.style/demos/scroll-shadows/css/)

출처:

- [Chrome for Developers — CSS scroll-state() queries](https://developer.chrome.com/blog/css-scroll-state-queries)
- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)

### 스태킹 카드

Stacking cards

분류: 2023년 무렵부터 SaaS 랜딩에서 유행 / 랜딩·마케팅

스크롤할수록 카드가 위로 올라와 앞 카드 위에 겹쳐 쌓이고, 뒤 카드는 살짝 작아지거나 어두워지는 연출이다. 단계·기능 목록을 리듬감 있게 보여준다.

언제 쓰나: 3~6개의 기능·단계 소개. 항목이 많으면 지루해지고, 각 카드 내용이 길면 가려진다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 3~6개의 기능·단계 소개를 든다.

구현 요령:

- .card { position: sticky; top: calc(10vh + var(--i) * 1.5rem); }로 계단식 고정
- 뒤 카드 축소: animation: scale-down linear both; animation-timeline: view(); animation-range: exit-crossing 0% exit-crossing 100%;
- GSAP: 각 카드 ScrollTrigger scrub으로 scale 0.9, filter: brightness(0.8)
- 카드 내부 텍스트는 고정 후 즉시 읽을 수 있는 분량으로

주의할 점:

- filter 애니메이션은 비용이 큼 — 어두운 오버레이 opacity로 대체 가능

예시:

- [Stacking Cards 데모](https://scroll-driven-animations.style/demos/stacking-cards/css/)

출처:

- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
- [MDN — position (sticky)](https://developer.mozilla.org/en-US/docs/Web/CSS/position)


## 전환 (8개)

### 같은 문서 View Transition

Same-document View Transitions

분류: startViewTransition Baseline 2025(2025-10 newly available): Chrome 111+, Safari 18+, Firefox 144+ / 모든 유형

document.startViewTransition()으로 DOM 변경 전후를 스냅샷 찍어 브라우저가 크로스페이드·모핑 전환을 자동 생성하는 API다. SPA의 화면 전환·필터링·정렬을 몇 줄로 애니메이션한다.

언제 쓰나: 탭 전환, 리스트↔상세, 테마 전환, 정렬 결과 갱신. 매우 잦은 업데이트(타이핑마다)에는 쓰지 않는다.

어울리는 상황: 모든 유형

라벨 근거: when이 탭 전환·리스트↔상세·정렬 결과 갱신처럼 어디에나 있는 화면 전환을 든다.

구현 요령:

- document.startViewTransition(() => updateDOM()); — 미지원 시 if (!document.startViewTransition) updateDOM();
- ::view-transition-old(root), ::view-transition-new(root) { animation-duration: 250ms; }로 기본 크로스페이드 조정
- 방향별 연출: t.types.add('slide-forward') + :root:active-view-transition-type(slide-forward) { ... }
- 여러 요소 공통 스타일: view-transition-class: card; ::view-transition-group(.card) { ... }
- transition.finished / ready 프로미스로 후속 작업, skipTransition()으로 중단

주의할 점:

- 전환 중에는 스냅샷이라 상호작용이 잠깐 막힌다 — 짧게(200~300ms)
- reduced motion 시 ::view-transition-group(*) { animation: none }

예시:

- [View Transitions 데모 모음 (Chrome)](https://view-transitions.chrome.dev/)
- [Pagination SPA + Types 데모](https://view-transitions.chrome.dev/pagination/spa-types/)
- [Cards SPA with view-transition-class 데모](https://view-transitions.chrome.dev/cards/spa/)

출처:

- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [MDN — Document.startViewTransition()](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition)
- [Chrome for Developers — Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions)

### 문서 간(MPA) 페이지 전환

Cross-document view transitions

분류: Chrome/Edge 126+, Safari 18.2+, Firefox 미지원(Chrome 문서 표 기준) — Baseline 아님 / 콘텐츠·읽기 / 커머스

일반 링크 이동(멀티 페이지)에서도 @view-transition { navigation: auto; } 한 줄로 페이지 간 전환 애니메이션을 주는 기능이다. 프레임워크 없이 앱 같은 내비게이션 감각을 준다.

언제 쓰나: 정적 사이트·블로그·커머스 등 MPA 전반. 미지원 브라우저는 그냥 즉시 이동하므로 점진적 향상으로 안전하게 쓸 수 있다.

어울리는 상황: 콘텐츠·읽기, 커머스

라벨 근거: when이 정적 사이트·블로그·커머스 등 MPA 전반을 든다.

구현 요령:

- 양쪽 페이지 CSS에 모두: @view-transition { navigation: auto; }
- pageswap(나가는 문서) / pagereveal(들어오는 문서) 이벤트에서 e.viewTransition.types.add('back') 등으로 방향 지정
- 같은 view-transition-name을 양 페이지 요소에 주면 공유 요소 모핑
- Speculation Rules 프리렌더와 결합하면 전환이 즉시 시작
- renderBlocking 지연이 길면 전환이 늦어지므로 전환 대상 요소를 빨리 렌더

주의할 점:

- Firefox 미지원(Chrome 문서 기준) — MDN상 'Limited availability'
- 느린 페이지에서는 전환이 대기 시간을 더 도드라지게 할 수 있음

예시:

- [Pagination MPA 데모](https://view-transitions.chrome.dev/pagination/mpa/)
- [Stack Navigator MPA 데모](https://view-transitions.chrome.dev/stack-navigator/mpa/)
- [Profiles MPA 데모](https://view-transitions.chrome.dev/profiles/mpa/)
- [Video Zoom MPA 데모](https://view-transitions.chrome.dev/video/mpa/)

출처:

- [MDN — @view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/@view-transition)
- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [Chrome for Developers — Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions)

### 공유 요소 전환

Shared element transition

분류: 웹은 View Transitions(2023~), Android Compose 공유요소 API(2024~), iOS 18 zoom 전환 / 커머스 / 소셜·채팅 / 포트폴리오·브랜드

목록의 썸네일이 상세 화면의 큰 이미지로 위치·크기를 이어 받으며 변형되는 전환이다. 두 화면이 같은 객체를 보여준다는 연속성을 시각적으로 보여준다.

언제 쓰나: 갤러리→상세, 카드→페이지, 아바타→프로필. 두 화면에서 같은 콘텐츠가 명확히 존재할 때만 쓴다.

어울리는 상황: 커머스, 소셜·채팅, 포트폴리오·브랜드

라벨 근거: when이 갤러리→상세·카드→페이지·아바타→프로필을 든다.

구현 요령:

- View Transitions: 양쪽 요소에 같은 view-transition-name: hero-42; (페이지 안에서 이름은 유일해야)
- 다수 요소 자동 이름: view-transition-name: match-element; (최신 Chromium·Safari)
- Motion(React): 두 컴포넌트에 같은 layoutId='card-42' + AnimatePresence로 되돌아가기
- 네이티브: SwiftUI matchedGeometryEffect / .navigationTransition(.zoom), Compose Modifier.sharedElement()
- 이미지 비율이 다르면 object-fit 차이로 일그러짐 — ::view-transition-old/new에 object-fit 지정

주의할 점:

- 이름 중복 시 전환 전체가 스킵된다
- 이동 거리가 크면 300~400ms로 — 너무 짧으면 연결이 안 보임

예시:

- [Cards SPA + match-element 데모](https://view-transitions.chrome.dev/cards/spa-auto/)
- [Profiles MPA 데모](https://view-transitions.chrome.dev/profiles/mpa/)

출처:

- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [Motion for React — Layout animations](https://motion.dev/docs/react-layout-animations)
- [Android Developers — Shared element transitions in Compose](https://developer.android.com/develop/ui/compose/animation/shared-elements)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)

### FLIP 레이아웃 애니메이션

FLIP layout animation

분류: 기법은 2015년 Paul Lewis 명명; GSAP Flip·Motion layout로 정착 / 커머스 / 업무 도구·SaaS

First-Last-Invert-Play: 변경 전 위치를 기록하고, DOM을 바꾼 뒤, transform으로 원래 자리처럼 되돌렸다가 0으로 풀어주는 기법이다. 레이아웃 변화를 합성 속성만으로 부드럽게 보여준다.

언제 쓰나: 필터링·정렬되는 그리드, 리스트 재배치, 아코디언으로 밀려나는 형제 요소, 그리드↔리스트 보기 전환.

어울리는 상황: 커머스, 업무 도구·SaaS

라벨 근거: when이 필터링·정렬되는 그리드와 그리드↔리스트 보기 전환을 든다.

구현 요령:

- GSAP: const state = Flip.getState('.item'); /* DOM 변경 */ Flip.from(state, { duration: 0.5, ease: 'power2.inOut', absolute: true });
- Flip 옵션: nested(부모·자식 동시 변화), scale: true(width/height 대신 scale)
- Motion: <motion.li layout /> — 렌더로 바뀐 크기·위치를 자동 FLIP, LayoutGroup으로 형제까지
- 직접 구현: getBoundingClientRect() 전후 비교 → el.animate([{ transform: `translate(${dx}px,${dy}px) scale(${sx})` }, { transform: 'none' }], 300)
- scale 왜곡 보정: 자식에도 layout, borderRadius·boxShadow는 style로 지정(Motion)

주의할 점:

- display: inline 요소는 Motion layout 애니메이션이 안 된다
- 스크롤 컨테이너 안에서는 layoutScroll 지정 필요

출처:

- [GSAP Docs — Flip](https://gsap.com/docs/v3/Plugins/Flip/)
- [Motion for React — Layout animations](https://motion.dev/docs/react-layout-animations)

### @starting-style·discrete 전환

@starting-style & discrete transitions

분류: @starting-style Baseline 2024(2024-08 newly available) / 모든 유형

display: none에서 나타나는 요소의 '시작 상태'를 @starting-style로 정의하고, display·overlay 같은 이산 속성도 allow-discrete로 전환에 참여시켜 JS 없이 진입·퇴장 애니메이션을 만드는 기법이다.

언제 쓰나: <dialog>, popover, 토스트, 드롭다운처럼 DOM에 들어오고 나가는 요소. 복잡한 시퀀스는 WAAPI/라이브러리가 낫다.

어울리는 상황: 모든 유형

라벨 근거: when이 dialog·popover·토스트·드롭다운처럼 어디에나 있는 요소를 든다.

구현 요령:

- [popover] { opacity: 0; transform: translateY(8px); transition: opacity .2s, transform .2s, overlay .2s allow-discrete, display .2s allow-discrete; }
- [popover]:popover-open { opacity: 1; transform: none; }
- @starting-style { [popover]:popover-open { opacity: 0; transform: translateY(8px); } } — 열림 규칙보다 뒤에 둘 것
- dialog 배경: dialog::backdrop에도 같은 패턴으로 페이드
- transition-behavior: allow-discrete가 display를 퇴장 애니메이션 끝까지 유지

주의할 점:

- @starting-style을 열림 규칙보다 앞에 두면 같은 명시도로 덮여 효과가 사라진다
- overlay를 빠뜨리면 퇴장 중 top layer에서 먼저 빠져 겹침 순서가 깨진다

출처:

- [MDN — @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style)

### height: auto 애니메이션

Animating to height: auto

분류: interpolate-size·calc-size(): 실험적, Baseline 아님(Chromium 계열 중심) / 모든 유형

아코디언·디스클로저가 내용 높이(auto)까지 부드럽게 펼쳐지도록 하는 기법이다. 오랫동안 JS 측정이 필요했지만 interpolate-size로 CSS만으로 가능해지고 있다.

언제 쓰나: FAQ 아코디언, <details>, 더보기 영역, 폼 오류 메시지 펼침.

어울리는 상황: 모든 유형

라벨 근거: when이 FAQ 아코디언·더보기 영역·폼 오류 메시지 펼침을 든다.

구현 요령:

- :root { interpolate-size: allow-keywords; } .panel { height: 0; overflow: hidden; transition: height .3s; } .open .panel { height: auto; }
- 계산이 필요하면 height: calc-size(auto, size + 1rem)
- <details>: details::details-content { transition: height .3s, content-visibility .3s allow-discrete; }
- 범용 폴백: display: grid; grid-template-rows: 0fr → 1fr 전환 + 자식 overflow: hidden
- JS 대안: Motion layout / WAAPI로 측정값까지 애니메이션

주의할 점:

- height 애니메이션은 레이아웃을 매 프레임 유발 — 짧은 패널·짧은 지속시간에만
- interpolate-size는 실험적·Baseline 아님(Chromium 중심) — 폴백 필수

출처:

- [MDN — interpolate-size](https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size)

### Material 전환 패턴

Material transition patterns

분류: Material Motion System(2020) 도입, M3에서도 유지 / 모바일 앱

Material 모션 시스템이 정의한 네 가지 화면 전환 패턴 — 컨테이너 변형, 공유 축(X/Y/Z), 페이드 스루, 페이드 — 이다. 화면 간 관계 유형에 따라 전환을 고르는 의사결정 틀을 준다.

언제 쓰나: 앱·웹앱의 내비게이션 전체 설계. 관계가 있는 화면은 공유 축, 카드가 페이지가 되면 컨테이너 변형, 관계 없는 탭 전환은 페이드 스루, 화면 안에 뜨는 다이얼로그·메뉴는 페이드.

어울리는 상황: 모바일 앱

라벨 근거: when이 앱·웹앱의 내비게이션 전환 설계를 들고 summary가 Material 모션 시스템이라고 적었다.

구현 요령:

- 컨테이너 변형: 카드·리스트 항목·FAB·검색바가 상세 화면으로 확장 (Compose sharedBounds, 웹 View Transitions)
- 공유 축 X=온보딩 같은 선형 흐름, Y=스텝퍼, Z=부모-자식 계층
- 페이드 스루: 하단 탭 전환·새로고침·계정 전환처럼 관계 약한 목적지
- 페이드: 다이얼로그·메뉴·스낵바·FAB처럼 화면 경계 안에서 나타나고 사라지는 요소
- Android: MaterialContainerTransform, MaterialSharedAxis, MaterialFadeThrough 클래스 제공

주의할 점:

- 모든 전환에 컨테이너 변형을 쓰면 과하고 느려진다

출처:

- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)
- [Android Developers — Shared element transitions in Compose](https://developer.android.com/develop/ui/compose/animation/shared-elements)

### 모달·시트·드로어 전환(웹)

Modal, sheet & drawer transitions (web)

분류: <dialog> 전 브라우저 지원; 시트 패턴은 iOS 15(2021) detent 이후 웹으로 확산 / 모바일 앱 / 데스크톱 웹

다이얼로그는 살짝 확대+페이드로, 시트·드로어는 화면 가장자리에서 미끄러져 들어오게 하는 전환이다. 출처 방향과 닫는 제스처 방향을 일치시켜 공간 모델을 만든다.

언제 쓰나: 모바일 웹의 바텀시트(필터·공유), 데스크톱 사이드 드로어(내비·상세), 확인 모달.

어울리는 상황: 모바일 앱, 데스크톱 웹

라벨 근거: when이 모바일 웹 하단 시트와 데스크톱 사이드 드로어를 함께 든다.

구현 요령:

- 모달: from { opacity: 0; transform: scale(0.96) } 200ms ease-out, 배경 ::backdrop 페이드
- 드로어/시트: transform: translateY(100%) → 0, Emil은 드로어에 ~500ms 커스텀 ease-out 사용
- 드래그 닫기: pointer 이벤트로 손가락 따라 이동 → 속도·거리 임계 넘으면 닫기, 아니면 스프링 복귀
- React: Vaul(드로어) — 단 저장소에 unmaintained 표기, Radix Dialog + Motion 조합도 일반적
- <dialog>+showModal()로 포커스 트랩·Esc 닫기 기본 제공, @starting-style로 진입 애니메이션

주의할 점:

- 배경 스크롤 잠금 누락 시 시트 뒤 페이지가 같이 스크롤 — overscroll-behavior: contain
- 닫기 방향이 열린 방향과 다르면 혼란(Apple HIG)

출처:

- [Emil Kowalski — 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)
- [Vaul — GitHub (unmaintained 표기)](https://github.com/emilkowalski/vaul)
- [MDN — @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style)
- [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- [MDN — overscroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/overscroll-behavior)


## 표현 기법(3D·WebGL·SVG) (14개)

### 커스텀 커서·커서 팔로워

Custom cursor / cursor follower

분류: 2018년 무렵부터 어워드 사이트 단골 — 확신 낮음(공식 가이드 없음, 커뮤니티 관례) / 포트폴리오·브랜드 / 데스크톱 웹

기본 커서 옆에 지연되어 따라오는 원·블롭을 두거나, 요소 위에서 커서가 '보기'·'드래그' 라벨로 변형되는 기법이다. 포트폴리오 사이트에 촉각적 개성을 준다.

언제 쓰나: 데스크톱 포인터 환경의 크리에이티브·포트폴리오 사이트. 터치 기기·업무용 UI에서는 끈다.

어울리는 상황: 포트폴리오·브랜드, 데스크톱 웹

맞지 않는 상황: 터치 우선, 업무 도구·SaaS

라벨 근거: when이 데스크톱 포인터 환경의 포트폴리오 사이트에 맞고 터치 기기·업무용 UI에서는 끄라고 적었다.

구현 요령:

- GSAP: const xTo = gsap.quickTo(el, 'x', { duration: 0.6, ease: 'power3' }); window.addEventListener('pointermove', e => { xTo(e.clientX); yTo(e.clientY); });
- 직접 구현: rAF 루프에서 pos += (target - pos) * 0.15 (lerp)로 지연 추적, transform: translate3d만 갱신
- @media (pointer: fine)에서만 활성, 링크 hover 시 scale·mix-blend-mode: difference로 반전
- 실제 커서는 숨기지 말고(cursor: none 지양) 보조 요소로 추가

주의할 점:

- cursor: none으로 실제 커서를 없애면 저사양·지연 환경에서 조작하기 어려워진다
- pointermove마다 레이아웃 읽기 금지

예시:

- [Yevgeniya Grab 포트폴리오 (GSAP 쇼케이스)](https://www.eugeniagrab.com/)
- [Max Milkin 포트폴리오 (GSAP 쇼케이스)](https://maxmilkin.com/)

출처:

- [GSAP Docs — gsap.quickTo()](https://gsap.com/docs/v3/GSAP/gsap.quickTo())
- [MDN — Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)

### 마그네틱 버튼

Magnetic button

분류: 크리에이티브 웹 관례 — 확신 낮음(공식 문서 기반이 아닌 커뮤니티 기법) / 랜딩·마케팅 / 포트폴리오·브랜드 / 데스크톱 웹

커서가 버튼 근처에 오면 버튼(과 내부 라벨)이 커서 쪽으로 살짝 끌려오고, 벗어나면 스프링처럼 제자리로 돌아오는 효과다. 클릭 유도와 놀이감을 준다.

언제 쓰나: 히어로 CTA, 내비게이션 아이콘 등 소수의 핵심 버튼. 폼 버튼·밀집된 툴바에는 쓰지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드, 데스크톱 웹

맞지 않는 상황: 업무 도구·SaaS

라벨 근거: when이 히어로 CTA 같은 소수 버튼에 쓰고 폼 버튼·밀집된 툴바에는 쓰지 않는다고 적었다.

구현 요령:

- pointermove에서 버튼 중심 대비 거리 dx, dy 계산 → gsap.quickTo(btn, 'x')(dx * 0.3)
- 라벨은 더 큰 계수(0.5)로 움직여 패럴랙스 레이어감
- pointerleave 시 gsap.to(btn, { x: 0, y: 0, ease: 'elastic.out(1, 0.3)' })
- @media (hover: hover) and (pointer: fine)에서만, reduced motion에선 비활성

주의할 점:

- 버튼이 움직여 클릭 타깃이 어긋나지 않도록 이동 폭 제한(≤ 버튼 크기의 30%)
- 히트 영역(실제 요소)은 고정하고 시각 레이어만 움직이는 구조 권장(doom flicker 방지)

예시:

- [OFF+BRAND. (GSAP 쇼케이스)](https://itsoffbrand.com)

출처:

- [GSAP Docs — gsap.quickTo()](https://gsap.com/docs/v3/GSAP/gsap.quickTo())
- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)

### 텍스트 분할·키네틱 타이포

Split text & kinetic typography

분류: SplitText는 GSAP 3.13(2025)부터 무료·재작성(mask·autoSplit 추가) / 랜딩·마케팅 / 포트폴리오·브랜드

제목을 글자·단어·줄 단위로 쪼개 각각을 시차를 두고 올리거나 회전시키는 기법이다. 마스크 안에서 줄이 솟아오르는 '라인 리빌'이 대표적이다.

언제 쓰나: 히어로 헤드라인, 섹션 타이틀, 인트로. 본문·긴 문장에는 가독성을 해치므로 쓰지 않는다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 히어로 헤드라인·인트로에 쓰고 본문·긴 문장에는 쓰지 않는다고 적었다.

구현 요령:

- GSAP SplitText: SplitText.create('.title', { type: 'lines,words', mask: 'lines', autoSplit: true, onSplit: s => gsap.from(s.lines, { yPercent: 100, stagger: 0.08 }) })
- aria 옵션(기본 auto)이 부모에 aria-label을 붙이고 조각을 스크린리더에서 숨김
- autoSplit은 폰트 로드·폭 변경 시 재분할해 줄바꿈 깨짐 방지
- CSS만: 각 span에 --i 인덱스 + animation-delay: calc(var(--i) * 30ms)
- 필요한 단위만 분할(chars는 DOM이 많아짐)

주의할 점:

- 직접 분할하면 스크린리더가 글자를 하나씩 읽는다 — aria 처리 필수
- 한글은 글자 단위 분할 시 조합·자간이 어색할 수 있어 단어/줄 단위 권장

예시:

- [Nocturnal Dream (GSAP 쇼케이스)](https://www.nocturnaldream.com/)
- [Butter (GSAP 쇼케이스)](https://www.butter.video/)

출처:

- [GSAP Docs — SplitText](https://gsap.com/docs/v3/Plugins/SplitText/)
- [GSAP — Pricing (100% free)](https://gsap.com/pricing/)

### SVG 라인 드로잉

SVG line drawing

분류: 2014년 무렵 대중화, 전 브라우저 지원 / 랜딩·마케팅 / 포트폴리오·브랜드

SVG 경로의 stroke-dasharray와 stroke-dashoffset을 조절해 선이 스스로 그려지는 것처럼 보이게 하는 기법이다. 로고 인트로·아이콘·체크 표시·일러스트에 생동감을 준다.

언제 쓰나: 로고 리빌, 성공 체크마크, 다이어그램·지도 경로 강조. 채워진(fill) 도형에는 직접 적용이 안 된다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 로고 리빌·성공 체크마크·다이어그램 경로 강조를 든다.

구현 요령:

- path { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 1s ease-out forwards; } + <path pathLength='1'> — 길이 정규화
- 길이 측정: path.getTotalLength()
- 스크롤 연동: animation-timeline: view()로 경로가 스크롤에 맞춰 그려지게
- GSAP DrawSVG 플러그인(무료화)으로 부분 구간 드로잉

주의할 점:

- 브라우저마다 경로 길이 추정이 달라 pathLength 지정이 안전
- stroke 애니메이션은 페인트 작업 — 대형·다수 경로에서는 비용 확인

출처:

- [CSS-Tricks — How SVG Line Animation Works](https://css-tricks.com/svg-line-animation-works/)
- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)

### SVG 모핑

SVG shape morphing

분류: MorphSVG 2015~, 2025년부터 GSAP 전체 무료 / 랜딩·마케팅 / 포트폴리오·브랜드

한 SVG 도형이 다른 도형으로 부드럽게 변형되는 기법이다. 재생↔일시정지, 메뉴↔닫기 아이콘, 블롭 배경처럼 상태 변화를 형태로 설명한다.

언제 쓰나: 아이콘 상태 전환, 유기적 배경 블롭, 로고 변형.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 아이콘 상태 전환·유기적 배경 블롭·로고 변형을 든다.

구현 요령:

- GSAP MorphSVG: gsap.to('#play', { morphSVG: '#pause', duration: 0.4 }) — 점 개수가 달라도 자동 보간
- 꼬임 방지: shapeIndex 지정(findShapeIndex()로 탐색), type: 'rotational'로 자연스러운 보간
- CSS: path의 d 속성 전환 d: path('...')는 명령 구조·점 개수가 같을 때만(Chromium·Firefox 지원)
- Lottie/Rive로 디자이너 툴에서 제작한 모핑 재생도 대안

주의할 점:

- 점 개수가 다른 경로를 CSS로 보간하면 즉시 전환(점프)된다

출처:

- [GSAP Docs — MorphSVGPlugin](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/)
- [GSAP — Pricing (100% free)](https://gsap.com/pricing/)

### Lottie 애니메이션

Lottie animation

분류: Airbnb 2017 공개, dotLottie 포맷으로 진화 — 세부 포맷 장점은 확신 낮음 / 처음 쓰는 사용자 / 모바일 앱

After Effects 등에서 만든 벡터 애니메이션을 JSON(또는 압축 포맷 dotLottie)으로 내보내 웹·앱에서 재생하는 방식이다. 디자이너 의도를 코드 재구현 없이 그대로 옮긴다.

언제 쓰나: 온보딩 일러스트, 빈 상태, 성공·로딩 애니메이션, 아이콘 모션. 사용자 입력에 복잡하게 반응해야 하면 Rive가 더 적합.

어울리는 상황: 처음 쓰는 사용자, 모바일 앱

라벨 근거: when이 온보딩 일러스트·빈 상태·성공 애니메이션을 든다.

구현 요령:

- dotLottie 플레이어(웹·React·Vue·iOS·Android)로 재생 — 포맷은 Lottie JSON과 dotLottie 두 가지
- 스크롤·hover에 프레임 연동: player.setFrame(progress * totalFrames)
- 뷰포트 밖에서는 일시정지(IntersectionObserver)
- reduced motion에선 정지 프레임 표시

주의할 점:

- 복잡한 AE 효과(일부 마스크·이펙트)는 미지원이거나 무거움
- 대형 JSON은 파싱 비용 — dotLottie·지연 로딩

출처:

- [LottieFiles Developer Docs](https://docs.lottiefiles.com/)

### Rive 인터랙티브 애니메이션

Rive interactive animation

분류: 2020년대 초부터 확산, Duolingo·Spotify Wrapped 등 채택 / 처음 쓰는 사용자 / 포트폴리오·브랜드

상태 머신과 데이터 바인딩을 내장한 2D/3D 인터랙티브 그래픽 엔진·포맷이다. 애니메이션과 로직을 한 파일에 담아 hover·클릭·값 변화에 반응하는 UI 그래픽을 만든다.

언제 쓰나: 캐릭터 마스코트, 인터랙티브 버튼·토글, 게임형 온보딩, 데이터에 반응하는 일러스트. 단순 재생만 필요하면 Lottie·CSS로 충분.

어울리는 상황: 처음 쓰는 사용자, 포트폴리오·브랜드

라벨 근거: when이 캐릭터 마스코트와 게임형 온보딩을 든다.

구현 요령:

- 상태 머신 입력(boolean·number·trigger)을 코드에서 설정해 상태 전환
- 데이터 바인딩으로 앱의 실시간 값과 속성 연결(현지화 문자열 교체 포함)
- 런타임: Web(JS), iOS, Android, Flutter, React, React Native, Unity, Unreal — MIT 라이선스
- 사례: CARS24는 Rive 전환으로 파일 크기 최대 90% 감소(150KB→15KB) 보고

주의할 점:

- 캔버스 렌더링이라 텍스트 접근성은 별도 대체 텍스트 필요
- WASM 런타임 초기 로드 비용 고려

예시:

- [Rive 홈 (Duolingo·Spotify Wrapped 등 사례 소개)](https://rive.app/)

출처:

- [Rive](https://rive.app/)

### Three.js·R3F 3D 장면

3D scenes with Three.js / React Three Fiber

분류: Three.js 2010~, R3F 2019~; WebGPU 렌더러 확산 중 / 커머스 / 랜딩·마케팅 / 포트폴리오·브랜드

WebGL(및 WebGPU) 기반 3D 라이브러리 Three.js와 그 React 렌더러 R3F로 제품 3D 뷰어, 인터랙티브 히어로, 몰입형 브랜드 경험을 만드는 기법이다.

언제 쓰나: 제품 컨피규레이터, 브랜드 캠페인, 데이터 3D 시각화, 게임형 랜딩. 정보 전달이 목적인 페이지에서 3D가 핵심을 가리면 역효과.

어울리는 상황: 커머스, 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 컨피규레이터·브랜드 캠페인에 맞고 정보 전달이 목적인 페이지에서는 역효과라고 적었다.

구현 요령:

- R3F: <Canvas><mesh><boxGeometry /><meshStandardMaterial /></mesh></Canvas> — JSX가 THREE 객체로 매핑
- 헬퍼 @react-three/drei(OrbitControls·Environment 등), 효과 @react-three/postprocessing
- 모델은 glTF/GLB + Draco/Meshopt 압축, 텍스처 KTX2
- 스크롤 연동: ScrollTrigger로 카메라 경로 트윈, 화면 밖에서는 렌더 루프 정지(frameloop='demand')
- devicePixelRatio 상한(dpr={[1, 2]})으로 모바일 GPU 보호

주의할 점:

- 저사양 모바일 발열·배터리 — 정적 이미지 폴백
- 3D 캔버스 내부 정보는 스크린리더에 보이지 않음 — DOM 대체 콘텐츠

예시:

- [Hublot × darkroom.engineering (three.js 쇼케이스)](https://hublot.darkroom.engineering/)
- [Slop New York (mrdoob, three.js)](https://mrdoob.github.io/slop-newyork/)
- [Ride Tales (three.js 쇼케이스)](https://ridetales.lumaris.works)

출처:

- [three.js](https://threejs.org/)
- [React Three Fiber — Introduction](https://r3f.docs.pmnd.rs/getting-started/introduction)

### Spline 3D 임베드

Spline 3D embeds

분류: 2020년대 초 등장, 랜딩 페이지 3D의 대중화 도구 — 성능 수치는 확신 낮음 / 랜딩·마케팅

브라우저 기반 3D 디자인 도구 Spline에서 모델·재질·조명·상태·이벤트를 설계해 웹에 임베드하거나 React 코드로 내보내는 방식이다. 코드 없이 인터랙티브 3D 히어로를 만든다.

언제 쓰나: 스타트업 랜딩의 3D 히어로, 프로토타입, 디자이너 주도 3D 연출. 정밀한 성능 제어가 필요하면 Three.js 직접 구현.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 스타트업 랜딩의 3D 히어로를 든다.

구현 요령:

- 퍼블리시 링크 / 뷰어 임베드 / React 등 코드 내보내기 후 셀프 호스팅
- 에디터의 states·events(hover, click, scroll)로 상호작용 설계
- 로딩 중 포스터 이미지 표시 후 지연 로드(뷰포트 진입 시)
- 같은 파일을 iOS·Android 네이티브에서도 실행 가능

주의할 점:

- 런타임·씬 용량이 커서 LCP에 불리 — 히어로라도 지연 로드
- 씬 복잡도를 모바일 기준으로 최적화

예시:

- [Spline 홈](https://spline.design/)

출처:

- [Spline](https://spline.design/)

### WebGL 셰이더·디스토션

WebGL shaders & image distortion

분류: WebGL 1(2011) 이후 꾸준, WebGPU 확산 중 / 포트폴리오·브랜드 / 랜딩·마케팅

프래그먼트 셰이더로 이미지에 물결·노이즈·RGB 분리·액체 같은 왜곡을 주거나, hover·스크롤 속도에 반응하는 그래픽을 만드는 기법이다. 크리에이티브 사이트의 시그니처 연출이다.

언제 쓰나: 갤러리 hover, 페이지 전환 디졸브, 그라디언트 메시 배경, 스크롤 속도 기반 휘어짐. 콘텐츠 이미지를 읽어야 하는 곳에는 왜곡을 짧게.

어울리는 상황: 포트폴리오·브랜드, 랜딩·마케팅

라벨 근거: when이 갤러리 hover·페이지 전환 디졸브를 들고 summary가 크리에이티브 사이트의 시그니처 연출이라고 적었다.

구현 요령:

- DOM 이미지 위치를 WebGL 평면에 동기화(getBoundingClientRect → 메시 위치)하고 원본 <img>는 접근성용으로 유지
- 유니폼: uTime, uMouse, uVelocity(스크롤 속도)를 매 프레임 전달
- 노이즈·패턴 기초는 The Book of Shaders의 Shapes·Patterns·Noise 장
- Three.js ShaderMaterial / OGL 같은 경량 라이브러리 사용
- 애니메이션 그라디언트 배경은 셰이더 1개로 — 영상보다 가볍고 해상도 독립적

주의할 점:

- GPU 미지원·컨텍스트 손실 시 폴백 필요
- 강한 RGB 분리·흔들림은 광과민·멀미 유발 가능 — reduced motion에서 정지

예시:

- [The Book of Shaders (인터랙티브 예제)](https://thebookofshaders.com/)
- [Hublot × darkroom.engineering (three.js 쇼케이스)](https://hublot.darkroom.engineering/)

출처:

- [The Book of Shaders](https://thebookofshaders.com/)
- [three.js](https://threejs.org/)

### 캔버스 파티클

Canvas particles

분류: Canvas는 전 브라우저; OffscreenCanvas Baseline Widely available(2023-03) — 사례 URL 미확보 / 랜딩·마케팅 / 포트폴리오·브랜드

Canvas 2D나 WebGL로 수백~수천 개 점을 그려 별·눈·불꽃·커서 반응 입자·텍스트 분해 같은 효과를 만드는 기법이다. 축하 연출(컨페티)부터 히어로 배경까지 쓰인다.

언제 쓰나: 성공·축하 순간(컨페티), 배경 분위기, 데이터 흐름 은유. 상시 배경 파티클은 배터리를 먹으므로 절제.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 축하 순간과 배경 분위기를 들고 상시 배경 파티클은 절제하라고 적었다.

구현 요령:

- requestAnimationFrame 루프에서 위치·속도 배열(Float32Array)을 갱신하고 한 번에 그리기
- 무거우면 OffscreenCanvas를 워커로 넘겨 메인 스레드 밖에서 렌더: canvas.transferControlToOffscreen()
- devicePixelRatio 반영해 선명도 확보, 화면 밖·탭 비활성 시 루프 정지
- 수천 개 이상은 WebGL 포인트/인스턴싱(Three.js Points)

주의할 점:

- 상시 루프는 저사양 기기 발열 — 가시성·reduced motion에 따라 정지
- 메인 스레드 점유 시 INP 악화

출처:

- [MDN — OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)
- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)

### 비디오 배경

Background video

분류: HTML5 video 전 브라우저; muted autoplay 정책은 2017~2018년 정착 / 랜딩·마케팅 / 포트폴리오·브랜드

히어로 영역에 음소거 자동재생 루프 영상을 깔아 분위기와 제품 사용 장면을 즉시 전달하는 기법이다.

언제 쓰나: 브랜드·여행·제품 시연 랜딩. 데이터 요금 민감 사용자·저사양 기기, 그리고 텍스트 가독성이 중요한 곳은 주의.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 브랜드·여행·제품 시연 랜딩에 맞고 텍스트 가독성이 중요한 곳은 주의하라고 적었다.

구현 요령:

- <video autoplay muted loop playsinline poster='hero.jpg'> — muted 없으면 자동재생 차단, iOS는 playsinline 필수
- 짧은 루프(6~15초), 1~3MB 목표, AV1/WebM + MP4 폴백
- 텍스트 위에는 그라디언트 오버레이로 대비 확보
- 일시정지 버튼 제공 + reduced motion·Save-Data 시 포스터 이미지로 대체
- 뷰포트 밖에서는 video.pause()

주의할 점:

- WCAG 2.2.2: 5초 넘게 자동 재생되는 움직임은 정지 수단 필요
- LCP 요소가 될 수 있어 poster를 최적화

출처:

- [MDN — Autoplay guide for media and Web Audio APIs](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay)
- [W3C WCAG 2.2 Understanding — 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

### 마스크·클립 리빌

Mask & clip-path reveal

분류: clip-path Baseline Widely available(2020-01), mask-image(2023-12) / 랜딩·마케팅 / 포트폴리오·브랜드

clip-path나 mask-image로 요소를 원·사각·대각선 모양으로 열어젖히며 드러내는 기법이다. 이미지 리빌, 페이지 전환 와이프, 원형 확장 테마 전환에 쓰인다.

언제 쓰나: 섹션 이미지 등장, 페이지 전환 커튼, 다크 모드 원형 확산 전환, 텍스트 하이라이트 와이프.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: when이 섹션 이미지 등장·페이지 전환 커튼 같은 연출을 든다.

구현 요령:

- 원형 확장: clip-path: circle(0% at var(--x) var(--y)) → circle(150% at ...) 0.5s ease-out
- 와이프: clip-path: inset(0 100% 0 0) → inset(0) — 같은 도형 함수끼리만 보간
- View Transitions와 결합: ::view-transition-new(root) { animation: reveal 0.6s; } 키프레임에서 clip-path 확장
- 그라디언트 마스크: mask-image: linear-gradient(...)의 mask-position 애니메이션
- 스크롤 연동: animation-timeline: view()로 inset 비율 연동

주의할 점:

- clip-path 애니메이션은 페인트가 발생할 수 있어 대형 영역 저사양 기기에서 확인
- polygon은 꼭짓점 개수가 같아야 부드럽게 보간

예시:

- [Image Reveal Effects 데모](https://scroll-driven-animations.style/demos/image-reveal/css/)

출처:

- [MDN — clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/clip-path)
- [MDN — mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image)
- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

### 애니메이션 그라디언트·회전 테두리

Animated gradients & conic borders

분류: @property Baseline 2024(2024-07) / AI 제품 / 랜딩·마케팅 / 업무 도구·SaaS

@property로 각도·색 위치를 타입 등록해 그라디언트가 흐르거나 테두리 빛이 회전하는 효과를 CSS만으로 만드는 기법이다. AI·SaaS 제품의 '빛나는 카드'에 많이 쓰인다.

언제 쓰나: 강조 카드·CTA·로딩 상태의 은은한 하이라이트. 페이지 전체에 여러 개 두면 산만하다.

어울리는 상황: AI 제품, 랜딩·마케팅, 업무 도구·SaaS

라벨 근거: summary가 AI·SaaS 제품의 빛나는 카드에 많이 쓰인다고 적었다.

구현 요령:

- @property --angle { syntax: '<angle>'; inherits: false; initial-value: 0deg; }
- .card { background: conic-gradient(from var(--angle), #f0f, #0ff, #f0f); animation: spin 4s linear infinite; } @keyframes spin { to { --angle: 360deg } }
- 테두리만: border-image 또는 마스크로 안쪽을 가리는 2겹 구조
- 커서 위치 하이라이트: --x/--y 변수를 pointermove로 갱신해 radial-gradient 중심 이동

주의할 점:

- 커스텀 속성 애니메이션은 페인트를 유발 — 작은 영역에만
- 등록 안 한 변수는 보간되지 않고 끝에서 점프

출처:

- [MDN — @property](https://developer.mozilla.org/en-US/docs/Web/CSS/@property)


## 모바일 제스처·앱 모션 (10개)

### 직접 조작 제스처 피드백

Direct-manipulation gesture feedback

분류: iPhone(2007) 이후 기본; WWDC18 'Fluid Interfaces'로 원칙 정리 / 모바일 앱 / 터치 우선

스와이프·드래그 중에는 정해진 애니메이션을 재생하지 않고 손가락 움직임을 즉시 1:1로 반영하며, 손을 놓을 때의 속도를 이어받아 마무리하는 원칙이다. 앱이 '손에 붙어 있다'는 감각의 핵심이다.

언제 쓰나: 스와이프 삭제, 카드 넘기기, 시트 드래그, 사진 닫기 등 모든 제스처 기반 UI.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 스와이프 삭제·시트 드래그 등 모든 제스처 기반 UI를 든다.

구현 요령:

- 임계값 이후 고정 애니메이션이 아니라 이동량을 즉시 반영, 놓을 때 속도(velocity)로 목적지 결정
- 가벼운 동작(오버레이 표시)은 제스처 도중 실행, 파괴적 동작(앱 닫기·삭제)은 제스처 종료 후 확정
- UIKit: .changed → UIView.animate(.interactiveSpring), .ended → .spring으로 속도 연속
- 웹: pointerdown에서 setPointerCapture, touch-action: pan-y로 세로 스크롤만 브라우저에 맡김
- 제스처가 불가능한 상태면 저항감(러버밴드)으로 알림

주의할 점:

- 제스처만이 유일한 수단이면 안 된다 — 버튼 대안 제공(HIG)
- 시스템 제스처(가장자리 스와이프 등)와 충돌 금지

출처:

- [Rauno Freiberg — Invisible Details of Interaction Design](https://rauno.me/craft/interaction-design)
- [WWDC18 — Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)
- [Apple HIG — Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- [MDN — Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)

### 스와이프 액션

Swipe actions

분류: iOS Mail 등에서 2010년대 초 정착 / 모바일 앱 / 터치 우선 / 소셜·채팅 / 반복 사용(숙련)

리스트 항목을 좌우로 밀어 삭제·보관·고정 같은 숨은 액션을 드러내거나 끝까지 밀어 즉시 실행하는 제스처다. 메일·메신저 앱의 표준 패턴이다.

언제 쓰나: 반복적인 항목 관리(메일 보관, 알림 지우기). 발견성이 낮으므로 같은 기능을 메뉴·버튼으로도 제공.

어울리는 상황: 모바일 앱, 터치 우선, 소셜·채팅, 반복 사용(숙련)

라벨 근거: when이 메일 보관·알림 지우기 같은 반복 항목 관리를 들고 summary가 메일·메신저 앱의 표준이라고 적었다.

구현 요령:

- iOS: SwiftUI .swipeActions(edge: .trailing) { Button(role: .destructive) ... }
- Android Compose: SwipeToDismissBox
- 웹: pointer 이벤트 + translateX, 임계(폭의 40% 또는 속도) 넘으면 실행, 아니면 스프링 복귀
- 실행 임계 통과 시점에 selection/impact 햅틱 + 아이콘 확대로 '실행될 것' 예고
- 파괴적 액션은 토스트의 실행 취소 제공

주의할 점:

- 숨은 제스처만으로 핵심 기능 제공 금지
- 가로 스와이프가 내비게이션 뒤로가기 제스처와 겹치지 않게

출처:

- [Apple HIG — Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- [Android Developers — Haptics design principles](https://developer.android.com/develop/ui/views/haptics/haptics-principles)

### 풀투리프레시

Pull to refresh

분류: Tweetie(2008) 고안, iOS 6/Android에서 표준 컴포넌트화 / 모바일 앱 / 터치 우선 / 소셜·채팅

리스트 맨 위에서 아래로 당기면 인디케이터가 당긴 거리만큼 커지다가 임계를 넘겨 놓으면 새로고침되는 제스처다. 피드 앱의 표준이다.

언제 쓰나: 시간순 피드·메일함·알림처럼 최신 데이터가 위에 쌓이는 리스트. 자동 실시간 갱신되는 화면에는 불필요.

어울리는 상황: 모바일 앱, 터치 우선, 소셜·채팅

라벨 근거: when이 시간순 피드·메일함·알림 리스트를 들고 summary가 피드 앱의 표준이라고 적었다.

구현 요령:

- Compose: PullToRefreshBox(isRefreshing, onRefresh) { LazyColumn { ... } } — indicator로 커스텀
- state.distanceFraction(0~1)로 아이콘 scale·alpha를 당김 정도에 연동
- iOS: SwiftUI .refreshable { await load() }
- 웹앱에서 브라우저 기본 당겨서 새로고침을 막고 직접 구현할 땐 overscroll-behavior-y: contain(바운스까지 막으려면 none)
- 임계 도달 시 가벼운 햅틱, 완료 후 새 항목 개수 토스트

주의할 점:

- 웹에서 커스텀 구현 시 브라우저 기본 동작과 이중으로 발생
- 새로고침 중 리스트 점프 방지 — 새 항목 위치 유지

출처:

- [Android Developers — Pull to refresh (Compose)](https://developer.android.com/develop/ui/compose/components/pull-to-refresh)
- [MDN — overscroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/overscroll-behavior)

### 드래그 앤 드롭 재정렬

Drag-and-drop reordering

분류: 범용 패턴; Pointer Events Baseline Widely available(2020-07) / 업무 도구·SaaS / 대시보드·데이터

길게 눌러 항목을 들어 올리고(확대·그림자), 끌면 주변 항목이 자리를 비켜주며, 놓으면 스냅되는 상호작용이다.

언제 쓰나: 할 일 목록·플레이리스트·대시보드 위젯 재배치. 키보드 대안(위/아래 이동 버튼)을 함께 제공.

어울리는 상황: 업무 도구·SaaS, 대시보드·데이터

라벨 근거: when이 할 일 목록·대시보드 위젯 재배치를 든다.

구현 요령:

- 들어 올림: scale(1.03) + 그림자 강화 + 가벼운 impact 햅틱
- 주변 항목 이동은 FLIP(Motion layout / Flip.from)으로 부드럽게
- 웹: pointerdown → setPointerCapture(e.pointerId), 드래그 핸들에 touch-action: none
- 롱프레스 지연 ~300~500ms로 스크롤 제스처와 구분
- 라이브러리: dnd-kit·Pragmatic drag and drop(웹), Compose/SwiftUI 내장 드래그

주의할 점:

- 키보드·스크린리더 사용자 대안 필수(aria-live로 '3번째로 이동됨' 안내)
- 가장자리 자동 스크롤이 없으면 긴 리스트에서 쓸 수 없다

출처:

- [MDN — Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)
- [Apple HIG — Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- [GSAP Docs — Flip](https://gsap.com/docs/v3/Plugins/Flip/)

### 핀치 줌·회전

Pinch to zoom & rotate

분류: iPhone(2007) 이후 표준 / 모바일 앱 / 터치 우선

두 손가락 간 거리·각도 변화로 사진·지도·캔버스를 확대·회전하는 제스처다. 손가락 사이 중심점을 기준으로 확대해야 자연스럽다.

언제 쓰나: 사진 뷰어, 지도, 디자인 캔버스. 일반 웹 페이지의 브라우저 기본 확대를 막는 것은 접근성 위반 소지.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: summary가 두 손가락 제스처이고 when이 사진 뷰어·지도·캔버스를 든다.

구현 요령:

- 웹: 두 pointer 이벤트의 거리 비율로 scale, 중점을 transform-origin으로 — 대상에 touch-action: none
- 확대 한계에서 러버밴드 저항 후 스프링 복귀
- 더블 탭 확대/축소를 보조 수단으로(HIG 표준 제스처)
- iOS: MagnifyGesture/RotateGesture(SwiftUI), Android: detectTransformGestures(Compose)

주의할 점:

- viewport의 user-scalable=no로 페이지 확대를 막지 말 것
- 저해상도 이미지 확대 시 고해상도 타일 지연 로드

출처:

- [Apple HIG — Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- [MDN — Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)

### 바텀시트(네이티브)

Bottom sheet (native)

분류: iOS 15(2021) detent API, Material 바텀시트는 2014~ / 모바일 앱 / 터치 우선

화면 아래에서 올라와 일정 높이(detent)에 머무는 패널로, 맥락을 유지한 채 보조 작업을 하게 한다. 드래그로 높이를 바꾸고 아래로 밀어 닫는다.

언제 쓰나: 공유·필터·지도 위 장소 상세처럼 현재 화면과 밀접한 짧은 작업. 길고 복잡한 다단계 작업은 전체 화면 모달이 낫다(HIG).

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 공유·필터·지도 위 장소 상세 같은 짧은 보조 작업을 든다.

구현 요령:

- iOS: 시스템 detent는 large(완전 확장)와 medium(약 절반) + 커스텀 높이, 그래버 표시(VoiceOver로도 크기 조절 가능)
- iOS: 아래로 스와이프해 닫기 지원, 미저장 변경이 있으면 확인 액션 시트
- Android: standard(뒤 UI와 동시 조작) vs modal(스크림) — 상태 expanded/half-expanded/collapsed/hidden, peekHeight
- Android: BottomSheetDragHandleView 최소 48dp, modal은 예측형 뒤로가기 자동 지원
- 웹 구현은 translateY + 드래그 속도 기반 스냅 + 배경 overscroll-behavior: contain

주의할 점:

- 시트 위에 시트를 또 띄우지 말 것(HIG: 한 번에 하나)
- 내부 스크롤과 시트 드래그의 제스처 충돌 처리

출처:

- [Apple HIG — Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)
- [Material Components Android — Bottom sheets](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md)

### 햅틱 피드백

Haptic feedback

분류: iPhone 7(2016) Taptic Engine 이후 정착; Web Vibration API는 Limited availability(iOS Safari 미지원으로 알려짐 — 확신 중간) / 모바일 앱 / 터치 우선

탭·스냅·성공·오류 같은 이산 이벤트에 짧은 진동을 곁들여 시각 피드백을 몸으로 확인시키는 기법이다. 잘 만든 햅틱은 의식하지 못하지만 꺼지면 아쉬운 것이다(Apple).

언제 쓰나: 토글·피커·스냅 지점 도달·결제 성공·오류. 스크롤 같은 고빈도 이벤트는 매우 약하게, 중요 이벤트일수록 강하게.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 토글·피커·결제 성공 같은 기기 진동 피드백을 든다.

구현 요령:

- iOS: 알림(success·warning·error), 임팩트(light·medium·heavy·rigid·soft), 선택(selection) 패턴을 문서화된 의미대로 사용
- iOS 커스텀: Core Haptics의 transient/continuous 이벤트 + intensity·sharpness
- Android: HapticFeedbackConstants(CONFIRM, REJECT 등 행동 지향 상수) 우선, 레거시 one-shot 진동 지양 — 키클릭 신호는 10~20ms
- Android: '버지(buzzy)' 햅틱과 무햅틱 중이라면 무햅틱 선택
- 웹: navigator.vibrate(10) — 지원 제한(Baseline 아님), 기능 감지 후 사용

주의할 점:

- 남용하면 피로하고 의미가 희석 — 사용자 끄기 옵션 제공
- 시각·소리와 강도·타이밍을 맞추지 않으면 고장처럼 느껴진다

출처:

- [Apple HIG — Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
- [Android Developers — Haptics design principles](https://developer.android.com/develop/ui/views/haptics/haptics-principles)
- [MDN — Vibration API](https://developer.mozilla.org/en-US/docs/Web/API/Vibration_API)

### 내비게이션 전환 관례(iOS·Android)

Navigation transitions: iOS vs Android

분류: iOS 18(2024) zoom 전환, Android 15+ 예측형 뒤로가기 기본 — 비교 정리 일부 확신 중간 / 모바일 앱

같은 '화면 이동'도 플랫폼마다 관례가 다르다. iOS는 오른쪽에서 밀려 들어오는 push와 왼쪽 가장자리 스와이프 뒤로가기, Android는 Material 공유 축·페이드 스루와 시스템 뒤로 제스처를 쓴다.

언제 쓰나: 크로스플랫폼 앱(React Native·Flutter)에서 플랫폼별 기본 전환을 따를지 결정할 때. 브랜드 일관성보다 손에 익은 관례가 우선인 경우가 많다.

어울리는 상황: 모바일 앱

라벨 근거: when이 크로스플랫폼 앱의 플랫폼별 기본 전환 결정을 든다.

구현 요령:

- iOS: 계층 이동은 push(가로 슬라이드)+상단 Back 버튼 유지, 가장자리 스와이프는 보조 단축(HIG)
- iOS 18+: .navigationTransition(.zoom(sourceID:in:)) + .matchedTransitionSource — 셀이 상세 화면으로 확대, 전환 중 드래그 가능
- Android: 부모-자식 이동은 공유 축 Z/X, 탭 전환은 페이드 스루, 카드→상세는 컨테이너 변형
- 모달 표현: iOS는 시트(카드형, 아래로 스와이프 닫기), Android는 전체 화면 다이얼로그·바텀시트
- Flutter는 플랫폼별 PageTransitionsTheme, React Native는 네이티브 스택 사용으로 관례 자동 적용

주의할 점:

- iOS 앱에서 가장자리 스와이프 뒤로가기를 막는 커스텀 전환은 큰 불만 요인
- 플랫폼 관례 차이는 일부 일반 지식 기반 — 각 가이드 확인 필요

출처:

- [Apple HIG — Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)
- [Material Components Android — Motion (M3 easing·duration·spring 토큰)](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)
- [Android Developers — Add support for the predictive back gesture](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)

### 예측형 뒤로가기

Predictive back gesture

분류: Android 13 도입(개발자 옵션), Android 15부터 기본 활성 / 모바일 앱

Android에서 뒤로 스와이프하는 도중 돌아갈 화면(홈·이전 액티비티)을 미리 보여주고, 손을 놓기 전 취소할 수 있게 하는 시스템 제스처 애니메이션이다.

언제 쓰나: Android 앱 전반 — 지원하지 않으면 향후 버전에서 예기치 않은 동작이 생길 수 있다고 Google이 강력 권고. 인앱 커스텀 뒤로 애니메이션도 진행도에 연동 가능.

어울리는 상황: 모바일 앱

라벨 근거: when이 Android 앱 전반에 적용한다고 적었다.

구현 요령:

- AndroidX Activity 1.6.0+의 OnBackPressedCallback 사용, KEYCODE_BACK·onBackPressed 가로채기 중단
- Compose: PredictiveBackHandler(enabled) { progress: Flow<BackEventCompat> -> progress.collect { /* backEvent.progress로 UI 축소 */ } }
- Android 15부터 back-to-home·cross-task·cross-activity 시스템 애니메이션이 개발자 옵션 없이 기본 표시
- 옵트아웃: AndroidManifest <application android:enableOnBackInvokedCallback='false'> (액티비티 단위도 가능)
- 로깅만 필요하면 Android 16+ PRIORITY_SYSTEM_NAVIGATION_OBSERVER 콜백(이벤트 소비 안 함)

주의할 점:

- PRIORITY_DEFAULT 콜백을 로깅용으로 켜 두면 시스템 예측 애니메이션이 재생되지 않는다
- 취소(CancellationException) 시 UI 원상복구 필수

출처:

- [Android Developers — Add support for the predictive back gesture](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)
- [Material Components Android — Bottom sheets](https://github.com/material-components/material-components-android/blob/master/docs/components/BottomSheet.md)

### 네이티브 공유 요소·히어로 전환

Native shared element / hero transitions

분류: Compose shared element API(2024~), SwiftUI matchedGeometryEffect(iOS 14), Flutter Hero(초기부터) / 모바일 앱 / 커머스

목록 셀의 이미지·제목이 상세 화면의 같은 요소로 이어지며 변형되는 앱 전환이다. Compose·SwiftUI·Flutter 모두 전용 API를 제공한다.

언제 쓰나: 사진·상품·연락처 등 목록→상세 흐름. 두 화면 간 동일 콘텐츠가 있을 때만.

어울리는 상황: 모바일 앱, 커머스

라벨 근거: when이 사진·상품·연락처의 목록→상세 앱 흐름을 든다.

구현 요령:

- Compose: SharedTransitionLayout { AnimatedContent { ... Modifier.sharedElement(rememberSharedContentState(key), animatedVisibilityScope) } }
- Compose: 모양·내용이 다르면 sharedBounds()(컨테이너 변형용), 텍스트 폰트 변화도 sharedBounds 권장
- SwiftUI: matchedGeometryEffect(id:in:) + @Namespace, iOS 18 navigationTransition(.zoom)
- Flutter: Hero(tag: id, child: ...)
- 키는 문자열보다 data class(아이디+출처+타입)로 충돌 방지 — 리스트에서는 항목 고유값 포함

주의할 점:

- Compose: 수정자 순서가 다르면 전환 중 튐 — 크기 수정자는 sharedElement 뒤에
- Compose는 Dialog·ModalBottomSheet(View 래핑)와 상호운용 불가

출처:

- [Android Developers — Shared element transitions in Compose](https://developer.android.com/develop/ui/compose/animation/shared-elements)
- [WWDC24 — Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/)


## 구현 도구·성능 (9개)

### GSAP

GSAP (GreenSock Animation Platform)

분류: GSAP 3(2019~), 2024 Webflow 인수 후 2025년 전 플러그인 무료화 / 랜딩·마케팅 / 포트폴리오·브랜드

타임라인·이징·스크롤(ScrollTrigger)·텍스트 분할(SplitText)·모핑(MorphSVG)·FLIP 등 플러그인을 갖춘 프레임워크 무관 JS 애니메이션 라이브러리다. 어워드급 크리에이티브 사이트의 사실상 표준이다.

언제 쓰나: 여러 요소가 순서대로 맞물리는 시퀀스, 스크롤 연출, SVG·캔버스·WebGL 값 트윈. 단순 hover·토글은 CSS로 충분.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드

라벨 근거: summary가 어워드급 크리에이티브 사이트의 사실상 표준이고 when이 스크롤 연출 시퀀스를 든다.

구현 요령:

- const tl = gsap.timeline({ defaults: { ease: 'power3.out', duration: 0.6 } }); tl.from('.a', { y: 40, opacity: 0 }).from('.b', { y: 40, opacity: 0 }, '-=0.4');
- 반응형: const mm = gsap.matchMedia(); mm.add('(min-width: 800px)', () => { ... }) — ScrollTrigger.matchMedia는 deprecated
- React: @gsap/react의 useGSAP()으로 정리(cleanup) 자동화
- Webflow 지원으로 전체 라이브러리(플러그인 포함) 100% 무료
- 모션 줄이기: mm.add('(prefers-reduced-motion: no-preference)', ...)로 풀 모션만 조건부 등록

주의할 점:

- SPA 라우트 이동 시 ScrollTrigger kill/revert 안 하면 메모리 누수·트리거 오작동
- x/y 외에 width/top 같은 레이아웃 속성 트윈은 성능 저하

예시:

- [Autopilot 런칭 사이트 (GSAP 쇼케이스)](https://launch.joinautopilot.com/)
- [Butter (GSAP 쇼케이스)](https://www.butter.video/)
- [OFF+BRAND. (GSAP 쇼케이스)](https://itsoffbrand.com)
- [ToyFight (GSAP 쇼케이스)](https://toyfight.co/)

출처:

- [GSAP Docs — ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [GSAP — Pricing (100% free)](https://gsap.com/pricing/)
- [GSAP Docs — Flip](https://gsap.com/docs/v3/Plugins/Flip/)
- [GSAP Docs — SplitText](https://gsap.com/docs/v3/Plugins/SplitText/)

### Motion(구 Framer Motion)

Motion (formerly Framer Motion)

분류: Framer Motion(2019~)이 2024년 독립 프로젝트 Motion으로 개명, npm i motion / 업무 도구·SaaS

React·Vue·순수 JS에서 쓰는 선언형 애니메이션 라이브러리로, 스프링·제스처·레이아웃(FLIP)·공유 요소(layoutId)·퇴장(AnimatePresence)·스크롤 애니메이션을 제공한다.

언제 쓰나: React 앱의 컴포넌트 상태 기반 모션, 마운트/언마운트 애니메이션, 레이아웃 전환. 대형 스크롤 타임라인 연출은 GSAP이 더 강할 수 있다.

어울리는 상황: 업무 도구·SaaS

라벨 근거: when이 React 앱의 컴포넌트 상태 기반 모션과 레이아웃 전환을 든다.

구현 요령:

- <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ type: 'spring', bounce: 0.2 }} />
- 퇴장 애니메이션: <AnimatePresence>{open && <motion.div key='m' exit={{ opacity: 0 }} />}</AnimatePresence>
- 레이아웃: <motion.div layout /> / 공유 요소: layoutId='hero'
- 스크롤: useScroll() + useTransform() — 가능하면 네이티브 ScrollTimeline으로 하드웨어 가속, whileInView는 풀링된 IntersectionObserver
- 제스처: whileHover, whileTap={{ scale: 0.97 }}, drag='x' dragConstraints

주의할 점:

- rAF 기반 JS 애니메이션은 메인 스레드가 바쁘면 끊김 — 단순 효과는 CSS/WAAPI
- layout 애니메이션은 scale 왜곡 보정(자식 layout, style로 borderRadius) 필요

출처:

- [Motion Docs](https://motion.dev/docs)
- [Motion for React — Layout animations](https://motion.dev/docs/react-layout-animations)
- [Motion for React — Scroll animations](https://motion.dev/docs/react-scroll-animations)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)

### CSS 네이티브 트랜지션·키프레임

Native CSS transitions & keyframes

분류: CSS Transitions/Animations는 2010년대 초부터 전 브라우저 / 모든 유형

transition과 @keyframes만으로 대부분의 마이크로인터랙션을 구현하는 기본기다. 라이브러리 비용이 없고, 합성 속성은 브라우저가 메인 스레드 밖에서 처리한다.

언제 쓰나: hover·active·focus·토글·등장 같은 상태 전환의 1순위 선택지. 복잡한 시퀀스·물리·동적 값은 WAAPI/라이브러리로.

어울리는 상황: 모든 유형

라벨 근거: when이 hover·focus·토글 같은 상태 전환의 1순위 선택지라고 적었다.

구현 요령:

- 상태 전환은 transition(인터럽트 가능), 반복·자동 재생은 @keyframes
- transition: transform 200ms var(--ease-out), opacity 200ms; — transition: all 지양
- 진입: @starting-style, 이산 속성: transition-behavior: allow-discrete
- 스프링 근사: transition-timing-function: linear(0, 1.2 40%, 0.9 70%, 1) (Baseline Widely available)
- 스크롤 연동: animation-timeline: scroll()/view()

주의할 점:

- transition: all은 의도치 않은 속성(색·레이아웃)까지 애니메이션
- keyframes는 중간 인터럽트 시 점프

출처:

- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)
- [MDN — @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style)
- [MDN — linear() easing function](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function/linear)

### Web Animations API

Web Animations API (WAAPI)

분류: Element.animate 전 주요 브라우저 지원(2020년 무렵 완비) / 모든 유형

element.animate()로 CSS 애니메이션과 같은 엔진을 JS에서 직접 제어하는 표준 API다. 재생·일시정지·역재생·속도 변경·완료 프로미스를 제공하며 라이브러리 없이 동적 애니메이션을 만든다.

언제 쓰나: 값이 런타임에 결정되는 애니메이션(FLIP, 클릭 위치 기반), 시퀀스 제어, 스크롤 타임라인의 JS 연결.

어울리는 상황: 모든 유형

라벨 근거: when이 런타임에 값이 정해지는 애니메이션 전반을 든다.

구현 요령:

- const a = el.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 250, easing: 'cubic-bezier(0.2,0,0,1)', fill: 'forwards' });
- 제어: a.pause(); a.reverse(); a.updatePlaybackRate(0.5); a.currentTime = 100;
- 완료: await a.finished; 이후 a.commitStyles(); a.cancel();
- 전체 감속(reduced motion 등): document.getAnimations().forEach(x => x.updatePlaybackRate(...))
- 스크롤 연동: el.animate(kf, { timeline: new ViewTimeline({ subject: el }) })

주의할 점:

- fill: 'forwards' 애니메이션이 계속 쌓이면 메모리·스타일 계산 부담 — commitStyles 후 cancel
- WAAPI 기본 easing은 linear(CSS 기본 ease와 다름)

출처:

- [MDN — Using the Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Using_the_Web_Animations_API)
- [Chrome for Developers — Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)

### linear() 이징 함수

CSS linear() easing

분류: Baseline Widely available(2023-12부터) / 모든 유형

여러 점을 직선으로 이어 임의의 곡선(스프링·바운스·탄성)을 CSS 이징으로 근사하는 함수다. cubic-bezier로 표현할 수 없는 오버슈트·다중 진동을 JS 없이 쓴다.

언제 쓰나: CSS만으로 스프링 느낌을 내고 싶은 버튼·토스트·모달 진입. 속도 승계가 필요한 제스처 연동에는 JS 스프링이 필요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 버튼·토스트·모달 진입처럼 어디에나 있는 요소를 든다.

구현 요령:

- transition-timing-function: linear(0, 1.2 40%, 0.9 70%, 1); — 1을 넘는 값으로 오버슈트
- 실제 스프링은 수십 개 점이 필요 → linear() easing generator로 JS 스프링을 샘플링해 생성
- 토큰화: --ease-spring: linear(...); 로 등록해 재사용
- @supports (transition-timing-function: linear(0, 1))로 폴백 cubic-bezier 제공

주의할 점:

- 점이 적으면 각진 움직임 — 생성기 사용
- 지속시간은 여전히 고정 — 스프링의 '자연 정지 시간'과 다를 수 있음

예시:

- [linear() easing generator (Jake Archibald)](https://linear-easing-generator.netlify.app/)

출처:

- [MDN — linear() easing function](https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function/linear)

### 합성 속성만 애니메이션

Animate composited properties only

분류: 범용 원칙 / 모든 유형

transform과 opacity만 애니메이션하면 레이아웃·페인트를 건너뛰고 합성 단계에서 처리돼 60fps를 지키기 쉽다. 성능 모션의 제1원칙이다.

언제 쓰나: 모든 애니메이션 설계의 기본값. 크기·위치 변화도 가능하면 scale/translate(FLIP)로 바꾼다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 애니메이션 설계의 기본값이라고 적었다.

구현 요령:

- top/left 대신 transform: translate — web.dev 실험에서 top/left는 프레임 50% 드롭, transform은 ~1%
- width/height 대신 scale(필요 시 역스케일로 자식 보정) 또는 FLIP
- box-shadow 대신 그림자 가진 의사요소의 opacity 전환
- DevTools Performance의 Rendering 시간, Paint flashing으로 페인트 영역 확인
- 60fps 프레임 예산은 약 16.6ms — 최저 사양 대상 기기에서 테스트

주의할 점:

- filter·clip-path·커스텀 속성 애니메이션은 페인트가 발생할 수 있어 큰 영역에서는 측정 필요
- margin 애니메이션은 서브픽셀 렌더링이 안 돼 계단처럼 보인다

출처:

- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)
- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)

### will-change와 레이어 관리

will-change & layer management

분류: will-change 전 주요 브라우저 지원 / 모든 유형

will-change로 브라우저에 곧 바뀔 속성을 미리 알려 별도 합성 레이어를 만들게 하는 힌트다. 잘 쓰면 시작 시 끊김을 줄이지만 남용하면 메모리 낭비로 오히려 느려진다.

언제 쓰나: 실제로 성능 문제가 관측된 요소에만 최후 수단으로. 예방 차원에서 전역 적용은 금지.

어울리는 상황: 모든 유형

라벨 근거: when이 성능 문제가 관측된 요소에 쓰는 최후 수단이라 특정 제품에 묶이지 않는다.

구현 요령:

- 자주 바뀌는 요소만 CSS에: .drawer { will-change: transform; }
- 가끔 바뀌면 JS로 직전에 켜고 끝나면 해제: el.style.willChange = 'transform, opacity'; ... el.style.willChange = 'auto';
- body 같은 큰 컨테이너에 적용 금지 — 하위 트리 전체가 영향
- 레이어 수는 DevTools Layers 패널로 확인

주의할 점:

- 레이어 남발은 GPU 메모리 증가·텍스트 흐림(서브픽셀 AA 손실)을 부른다

출처:

- [MDN — will-change](https://developer.mozilla.org/en-US/docs/Web/CSS/will-change)
- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)
- [Josh W. Comeau — An Interactive Guide to CSS Transitions](https://www.joshwcomeau.com/animation/css-transitions/)

### INP와 메인 스레드 예산

INP & main-thread budget

분류: INP는 2024-03 FID를 대체해 Core Web Vitals 편입 / 업무 도구·SaaS / 데스크톱 웹

Interaction to Next Paint(INP)는 클릭·탭·키 입력 후 다음 화면이 그려지기까지의 지연을 재는 Core Web Vital이다. 무거운 JS 애니메이션·핸들러가 메인 스레드를 막으면 피드백이 늦어져 점수가 나빠진다.

언제 쓰나: 인터랙션 많은 모든 웹앱. 특히 클릭 시 큰 리렌더·애니메이션 초기화가 일어나는 화면.

어울리는 상황: 업무 도구·SaaS, 데스크톱 웹

라벨 근거: when이 인터랙션이 많은 모든 웹앱을 든다.

구현 요령:

- 기준(75퍼센타일): 좋음 ≤200ms, 개선 필요 200~500ms, 나쁨 >500ms
- 구성: 입력 지연(긴 작업 대기) + 처리 시간(핸들러) + 표시 지연(다음 프레임)
- 클릭 즉시 가벼운 시각 피드백(:active, 클래스 토글)을 먼저 그리고 무거운 작업은 다음 프레임/scheduler.yield()로 분할
- 애니메이션은 CSS/WAAPI 합성 속성으로 — 메인 스레드가 바빠도 계속 돈다
- 캔버스·파티클 렌더는 OffscreenCanvas + 워커로 이동

주의할 점:

- 애니메이션 라이브러리 초기화(SplitText·대형 타임라인)를 클릭 핸들러 안에서 하지 말 것

출처:

- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)
- [Emil Kowalski — Great Animations](https://emilkowal.ski/ui/great-animations)
- [MDN — OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)

### 모션 성능·접근성 체크리스트

Motion QA checklist

분류: 범용 절차 / 모든 유형

출시 전 모션을 성능(프레임 드롭)·접근성(모션 줄이기, 정지 수단, 포커스)·체감(지속시간·이징) 관점에서 점검하는 절차다. 개별 기법이 시스템 전체에서 조화를 이루는지 확인한다.

언제 쓰나: 디자인 시스템 릴리스, 랜딩 페이지 런칭 전. 모든 신규 모션 PR 리뷰 시.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템 릴리스와 모든 신규 모션 리뷰를 든다.

구현 요령:

- 저사양 Android 실기기 + DevTools CPU 4~6x 스로틀링으로 프레임 확인
- OS '동작 줄이기' 켜고 전 페이지 순회 — 패럴랙스·자동재생·대형 전환이 대체되는지
- 5초 넘는 자동 움직임(마퀴·비디오·캐러셀)에 정지 버튼(WCAG 2.2.2)
- 애니메이션 중에도 키보드 포커스·스크린리더 순서가 유지되는지
- 지속시간 100~400ms 범위·토큰 사용 여부, ease-in 오용 여부 점검

주의할 점:

- 데스크톱 고사양 기기에서만 확인하면 실제 사용자 체감과 크게 다르다

출처:

- [W3C WCAG 2.2 Understanding — 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- [W3C WCAG 2.2 Understanding — 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- [NN/g — Executing UX Animations: Duration and Motion Characteristics](https://www.nngroup.com/articles/animation-duration/)
- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)


## 디자인 원칙·심리 법칙 (21개)

### 게슈탈트 근접성

Gestalt: Law of Proximity

분류: 게슈탈트 심리학(1920년대) / 모든 유형

가까이 놓인 요소는 서로 관련된 하나의 그룹으로 지각된다는 게슈탈트 원리다. 선이나 박스 없이도 간격만으로 정보 묶음을 만들어 화면의 시각적 노이즈를 줄인다.

언제 쓰나: 폼의 레이블-입력, 카드 내부 정보, 설정 그룹 등 관계를 보여줘야 할 모든 곳에 기본으로 쓴다. 관련 없는 요소를 우연히 붙여 놓으면 잘못된 관계를 암시하므로 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 관계를 보여 줘야 하는 모든 곳에 기본으로 쓴다고 적었다.

구현 요령:

- 그룹 내부 간격 < 그룹 사이 간격 규칙을 지킨다(예: 내부 8px, 그룹 간 24~32px처럼 최소 2배 이상 차이)
- 레이블은 자신이 설명하는 입력에 더 가깝게, 이전 필드와는 멀게 배치한다
- 간격 값은 4/8pt 그리드 같은 스페이싱 스케일 토큰으로 일관되게 관리한다
- 구분선·박스보다 여백으로 먼저 그룹을 만들고, 부족할 때만 공통 영역(배경·테두리)을 더한다

주의할 점:

- 간격이 균일하면 그룹 경계가 사라져 정보 덩어리가 읽히지 않는다
- 반응형 축소 시 간격이 일괄 줄어 그룹 대비가 무너지지 않게 비율을 유지한다

예시:

- [Apple](https://www.apple.com)
- [Linear](https://linear.app)

출처:

- [Laws of UX — Law of Proximity](https://lawsofux.com/law-of-proximity/)
- [NN/g — Visual Hierarchy in UX](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### 게슈탈트 유사성·공통 영역·연결성

Gestalt: Similarity, Common Region, Uniform Connectedness

분류: 게슈탈트 심리학 / 모든 유형

모양·색·크기가 비슷한 요소는 같은 종류로, 같은 경계(배경·테두리) 안에 있는 요소는 한 그룹으로, 선으로 이어진 요소는 더 강하게 관련된 것으로 지각된다. 근접성만으로 부족할 때 그룹핑을 보강하는 도구다.

언제 쓰나: 링크·버튼처럼 같은 기능은 같은 모양으로 통일할 때, 카드·패널로 영역을 나눌 때, 스테퍼·타임라인처럼 순서를 보여줄 때 쓴다. 기능이 다른 요소를 비슷하게 꾸미면 혼동되므로 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 같은 기능 통일·카드 영역 구분처럼 어디에나 있는 그룹핑을 든다.

구현 요령:

- 클릭 가능한 요소는 하나의 일관된 시각 언어(색·밑줄·형태)를 갖게 한다
- 카드/패널 배경으로 공통 영역을 만들어 관련 정보를 묶는다
- 단계·관계는 선(커넥터)으로 이어 연결성을 표현한다
- 강조할 요소만 유사성을 깨뜨려 눈에 띄게 한다(폰 레스토프 효과와 연계)

주의할 점:

- 중첩 카드(카드 안의 카드)를 남발하면 영역 위계가 흐려진다
- 장식용 요소를 버튼과 같은 모양으로 만들면 거짓 시그니파이어가 된다

예시:

- [GitHub](https://github.com)

출처:

- [Laws of UX — Law of Similarity](https://lawsofux.com/law-of-similarity/)
- [Laws of UX — Law of Common Region](https://lawsofux.com/law-of-common-region/)
- [Laws of UX — Law of Uniform Connectedness](https://lawsofux.com/law-of-uniform-connectedness/)

### 프래그난츠(단순성의 법칙)

Law of Prägnanz

분류: 게슈탈트 심리학 / 모든 유형

사람은 모호하거나 복잡한 이미지를 가능한 가장 단순한 형태로 해석한다. 아이콘·로고·일러스트가 한눈에 읽히도록 형태를 단순화하는 근거가 된다.

언제 쓰나: 아이콘 세트, 데이터 시각화, 빈 상태 일러스트를 설계할 때 쓴다. 정보 손실이 생길 만큼 과도하게 추상화하는 것은 피한다.

어울리는 상황: 모든 유형

라벨 근거: when이 아이콘 세트·데이터 시각화·빈 상태 일러스트 전반을 든다.

구현 요령:

- 아이콘은 기본 도형 조합으로 구성하고 디테일을 최소화한다
- 작은 크기(16~24px)에서 실루엣만으로 식별되는지 확인한다
- 복잡한 개념은 하나의 아이콘에 담지 말고 레이블을 함께 쓴다

주의할 점:

- 단순화한 아이콘이 다른 의미로 오인될 수 있으니 사용자 테스트로 인지도를 확인한다

출처:

- [Laws of UX — Law of Prägnanz](https://lawsofux.com/law-of-pr%C3%A4gnanz/)

### 시각 위계

Visual Hierarchy

분류: 모든 유형

크기·색·대비·위치·여백으로 요소의 중요도 순서를 시각적으로 표현해, 사용자가 무엇을 먼저 봐야 하는지 알게 하는 원칙이다. 위계가 없으면 모든 것이 같은 무게로 경쟁해 스캔과 판단이 느려진다.

언제 쓰나: 모든 화면 설계의 출발점이다. 특히 랜딩 히어로, 대시보드 KPI, 가격표처럼 핵심 메시지가 있는 화면에서 중요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 화면 설계의 출발점이라고 적었다.

구현 요령:

- NN/g 권고: 글자 크기는 3단계 이하로, 크게 키우는 요소는 2개 정도로 제한한다
- 주요 CTA 하나만 채도 높은 색을 쓰고, 보조 액션은 아웃라인/텍스트 버튼으로 낮춘다
- 스퀸트(블러) 테스트: 5~10px 블러를 걸어 의도한 초점이 남는지 확인한다
- 여백을 넉넉히 둔 요소는 더 중요해 보인다 — 강조할 것 주위에 공간을 준다
- 색에만 의존하지 말고 크기·굵기·위치를 함께 쓴다(색각 이상 대응)

주의할 점:

- 강조를 여러 곳에 주면 아무것도 강조되지 않는다
- 강한 색의 장식 요소가 의도치 않은 초점이 될 수 있다(블러 20px로 점검)

예시:

- [Stripe](https://stripe.com)
- [Spotify](https://www.spotify.com)

출처:

- [NN/g — Visual Hierarchy in UX: Definition](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### F 패턴·텍스트 스캔 패턴

F-Shaped Scanning Pattern

분류: NN/g 아이트래킹 2006 · 2017 재검증 / 콘텐츠·읽기 / 개발자 도구·문서 / 대시보드·데이터

서식 없는 텍스트를 볼 때 사용자는 상단을 가로로 한 번, 그 아래를 짧게 한 번 읽고 왼쪽을 세로로 훑는 F자형으로 스캔한다(NN/g 2006, 이후 재검증). 이는 사용자가 콘텐츠의 큰 부분을 건너뛴다는 뜻이라 설계로 막아야 할 패턴이다.

언제 쓰나: 본문·검색 결과·문서·블로그처럼 텍스트 중심 화면 설계에 적용한다. F 패턴을 '따라 배치'하기보다 소제목·불릿으로 레이어케이크 스캔을 유도하는 것이 목표다.

어울리는 상황: 콘텐츠·읽기, 개발자 도구·문서, 대시보드·데이터

라벨 근거: when이 본문·검색 결과·문서·블로그를 들고, 앱 유형 파일에서 뉴스·블로그·분석 대시보드가 이 패턴을 쓴다.

구현 요령:

- 소제목·문단·불릿의 첫 단어를 정보를 담은 낱말로 시작한다(front-loading)
- 소제목을 자주 넣어 레이어케이크(제목만 훑기) 스캔을 지원한다
- 핵심 정보는 처음 두 문단에 둔다
- 굵게·목록·표로 긴 텍스트 덩어리를 쪼갠다
- 아랍어 등 RTL 언어에서는 좌우가 반전된 F가 된다

주의할 점:

- F 패턴을 근거로 오른쪽에 중요한 정보를 두지 않는 식의 과잉 일반화 금지 — 서식이 좋으면 패턴 자체가 바뀐다

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [NN/g — F-Shaped Pattern of Reading on the Web](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)
- [NN/g — Text Scanning Patterns: Eyetracking Evidence](https://nngroup.com/articles/text-scanning-patterns-eyetracking/)

### Z 패턴 레이아웃

Z-Pattern Layout

분류: 디자인 경험칙 / 랜딩·마케팅

텍스트가 적고 시각 요소가 큰 화면에서 시선이 좌상→우상→좌하→우하로 지그재그 이동한다는 경험칙에 맞춰 로고·내비·히어로 메시지·CTA를 배치하는 레이아웃 기법이다.

언제 쓰나: 랜딩 페이지 첫 화면, 광고 배너, 단순한 마케팅 섹션에 쓴다. 텍스트가 많은 화면에는 F 패턴·소제목 설계가 더 맞다.

어울리는 상황: 랜딩·마케팅

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 랜딩 첫 화면·광고 배너에 맞고 텍스트가 많은 화면에는 F 패턴 설계가 맞다고 적었다.

구현 요령:

- 좌상단에 로고/브랜드, 우상단에 주 내비 또는 로그인을 둔다
- 대각선 경로 중간에 히어로 이미지·핵심 가치 제안을 둔다
- Z의 끝점(우하단)에 주요 CTA를 둔다
- 섹션이 반복되면 좌우 교차(지그재그) 배치로 리듬을 만든다

주의할 점:

- Z 패턴은 NN/g 아이트래킹으로 검증된 법칙이라기보다 디자인 경험칙이다 — 실제 사용자 데이터로 확인할 것

출처:

- [NN/g — Text Scanning Patterns: Eyetracking Evidence](https://nngroup.com/articles/text-scanning-patterns-eyetracking/)

### 피츠의 법칙

Fitts's Law

분류: Paul Fitts, 1954 / 모든 유형

목표에 도달하는 시간은 목표까지의 거리와 목표의 크기에 따라 결정된다. 자주 쓰거나 중요한 타깃은 크게, 가까이 두어야 한다는 인터랙션 설계의 기본 근거다.

언제 쓰나: 버튼 크기·배치, 모바일 엄지 영역, 메뉴 위치, 드래그 핸들 설계에 쓴다. 파괴적 액션(삭제)은 일부러 멀리/작게 두어 실수를 줄이는 역적용도 가능하다.

어울리는 상황: 모든 유형

라벨 근거: when이 버튼 크기·배치·메뉴 위치처럼 모든 화면의 타깃 설계를 든다.

구현 요령:

- 주요 CTA는 크고 손·커서가 이미 있는 위치 근처에 둔다
- 터치 타깃은 iOS 44×44pt, Android 48×48dp, 웹 WCAG AA 최소 24×24 CSS px를 지킨다
- 화면 모서리·가장자리는 데스크톱에서 무한대 크기 타깃처럼 작동한다(메뉴바·Dock)
- 레이블 클릭으로 체크박스·라디오가 토글되게 해 클릭 영역을 넓힌다
- 관련 액션은 서로 가까이 두어 이동 거리를 줄인다

주의할 점:

- 너무 가까이 붙은 작은 타깃은 오탭을 부른다 — 타깃 간 간격(Material 권장 8dp)을 둔다

출처:

- [Laws of UX — Fitts's Law](https://lawsofux.com/fittss-law/)
- [Smashing — Minimum WCAG-Conformant Interactive Element Size](https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/)

### 힉의 법칙

Hick's Law

분류: Hick & Hyman, 1952 / 모든 유형

결정에 걸리는 시간은 선택지의 수와 복잡도에 따라 늘어난다. 선택지를 줄이고 나누면 결정이 빨라지고 이탈이 줄어든다.

언제 쓰나: 내비게이션 항목, 가격 플랜 수, 온보딩 질문, 설정 화면에 적용한다. 전문가가 쓰는 도구에서 모든 옵션을 숨기면 오히려 효율이 떨어지므로 점진적 공개와 함께 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 내비게이션·가격 플랜·온보딩·설정 등 선택지가 있는 화면 전반을 든다.

구현 요령:

- 핵심 선택지만 앞에 두고 나머지는 '더보기'·고급 설정으로 미룬다
- 선택지가 많으면 카테고리로 묶고 검색·필터를 제공한다
- 추천/기본값을 표시해 결정 부담을 줄인다(가격표의 '가장 인기')
- 복잡한 결정은 단계로 쪼갠다(위저드·한 페이지 한 질문)

주의할 점:

- 항목을 줄이려고 의미가 다른 것을 억지로 합치면 오히려 찾기 어려워진다

출처:

- [Laws of UX — Hick's Law](https://lawsofux.com/hicks-law/)
- [Laws of UX — Choice Overload](https://lawsofux.com/choice-overload/)

### 제이콥의 법칙

Jakob's Law

분류: Jakob Nielsen, 2000 / 모든 유형

사용자는 대부분의 시간을 다른 사이트에서 보내므로, 우리 사이트도 이미 아는 다른 사이트처럼 작동하길 기대한다. 관례를 따르면 학습 비용이 사라진다.

언제 쓰나: 로고=홈 링크, 우상단 장바구니, 하단 탭바 같은 관례적 배치·아이콘·제스처를 정할 때 쓴다. 차별화를 위해 관례를 깰 때는 그만한 이득이 있는지 검증한다.

어울리는 상황: 모든 유형

라벨 근거: when이 관례적 배치·아이콘·제스처를 정하는 모든 경우를 든다.

구현 요령:

- 로고 클릭→홈, 검색은 상단, 장바구니·계정은 우상단 같은 웹 관례를 따른다
- 플랫폼 관례(iOS 뒤로 스와이프, Android 시스템 백)를 덮어쓰지 않는다
- 새 디자인으로 전환할 때는 기존 버전을 일정 기간 함께 제공해 멘탈 모델 이전을 돕는다
- 닐슨 휴리스틱 4번 '일관성과 표준'과 같은 맥락이다

주의할 점:

- 관례를 따르다 모든 사이트가 똑같아진다는 우려 — 구조는 관례, 표현(브랜드)은 차별화로 나눈다

예시:

- [Amazon](https://www.amazon.com)

출처:

- [Laws of UX — Jakob's Law](https://lawsofux.com/jakobs-law/)

### 밀러의 법칙과 청킹

Miller's Law & Chunking

분류: George Miller, 1956 / 모든 유형

작업 기억은 대략 7±2개의 항목만 유지할 수 있다는 관찰에서, 정보를 의미 있는 덩어리(청크)로 묶어 제시하라는 원칙이 나온다. 숫자 '7'을 메뉴 개수 규칙으로 쓰는 것이 아니라 묶음의 중요성이 핵심이다.

언제 쓰나: 전화번호·카드번호 입력 포맷, 긴 콘텐츠 섹션화, 단계형 폼에 쓴다. 메뉴 항목을 7개로 제한하는 근거로 쓰는 것은 오용이다(메뉴는 기억이 아니라 인식 대상).

어울리는 상황: 모든 유형

라벨 근거: when이 입력 포맷·콘텐츠 섹션화·단계형 폼처럼 어디에나 있는 묶음을 든다.

구현 요령:

- 카드번호는 4자리씩, 전화번호는 지역 관례대로 자동 공백을 넣어 표시한다
- 긴 페이지는 소제목·카드로 청크화한다
- 사용자가 화면 간에 기억해야 할 정보를 줄이고 필요한 정보는 화면에 계속 보여준다(기억보다 인식)

주의할 점:

- '7개 제한'을 기계적으로 적용하지 않는다

출처:

- [Laws of UX — Miller's Law](https://lawsofux.com/millers-law/)
- [Laws of UX — Chunking](https://lawsofux.com/chunking/)
- [Baymard — Checkout Form Optimization](https://baymard.com/blog/checkout-form-optimization)

### 테슬러의 법칙(복잡성 보존)

Tesler's Law

분류: Larry Tesler, 1980년대 / 모든 유형

모든 시스템에는 제거할 수 없는 고유한 복잡성이 있으며, 그것은 사용자 또는 시스템 중 누군가가 떠안아야 한다. 좋은 설계는 복잡성을 사용자에서 시스템(개발·디자인) 쪽으로 옮긴다.

언제 쓰나: 주소 자동완성, 스마트 기본값, 자동 포맷팅처럼 시스템이 대신 처리할 수 있는 곳을 찾을 때 쓴다. 단순화가 사용자의 통제력을 빼앗는 지점에서는 균형을 본다.

어울리는 상황: 모든 유형

라벨 근거: when이 주소 자동완성·스마트 기본값처럼 시스템이 대신 처리할 곳을 찾는 일 전반을 든다.

구현 요령:

- 주소·우편번호로 도시/주를 자동 채운다
- 사용자 입력은 다양한 형식을 허용하고 시스템이 정규화한다(포스텔의 법칙)
- 합리적인 기본값을 미리 선택해 둔다
- 복잡한 설정은 프리셋으로 감싸고 고급 옵션은 따로 둔다

주의할 점:

- 지나친 자동화는 사용자가 결과를 이해·수정하지 못하게 만든다

출처:

- [Laws of UX — Tesler's Law](https://lawsofux.com/teslers-law/)
- [Laws of UX — Postel's Law](https://lawsofux.com/postels-law/)

### 도허티 임계값

Doherty Threshold

분류: Doherty & Thadani, IBM 1982 / 모든 유형

시스템과 사용자가 400ms 이내로 서로 응답하면 누구도 상대를 기다리지 않아 생산성이 높아진다. 체감 반응 속도를 설계 목표로 삼게 하는 원칙이다.

언제 쓰나: 버튼 피드백, 검색 자동완성, 필터 적용, 저장 동작에 쓴다. 실제 처리가 길면 즉시 피드백 + 진행 표시로 체감 시간을 관리한다.

어울리는 상황: 모든 유형

라벨 근거: when이 버튼 피드백·자동완성·필터·저장 동작 전반을 든다.

구현 요령:

- 사용자 입력에 대한 시각 피드백은 100ms 이내에 준다(즉시 반응 한계 0.1초)
- 400ms를 넘기면 스켈레톤·스피너 등 진행 표시를 고려한다
- 낙관적 UI로 결과를 먼저 보여주고 서버 응답을 나중에 반영한다
- INP 200ms 이하(Core Web Vitals)를 함께 목표로 삼는다

주의할 점:

- 인위적 지연(가짜 로딩)은 신뢰를 해칠 수 있다 — 꼭 필요한 경우(보안 확인감 연출 등)만

출처:

- [Laws of UX — Doherty Threshold](https://lawsofux.com/doherty-threshold/)
- [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

### 심미적 사용성 효과

Aesthetic-Usability Effect

분류: Kurosu & Kashimura, 1995 / 랜딩·마케팅 / 포트폴리오·브랜드 / 처음 쓰는 사용자

사람들은 보기 좋은 디자인을 더 사용하기 쉽다고 평가한다. 시각 완성도가 사소한 사용성 문제를 가려 주지만, 반대로 사용성 테스트에서 문제를 숨기는 부작용도 있다.

언제 쓰나: 첫인상이 중요한 랜딩·온보딩·브랜드 화면에서 의도적으로 활용한다. 사용성 테스트 결과를 해석할 때는 '예뻐서 괜찮다고 말한' 응답을 걸러낸다.

어울리는 상황: 랜딩·마케팅, 포트폴리오·브랜드, 처음 쓰는 사용자

라벨 근거: when이 첫인상이 중요한 랜딩·온보딩·브랜드 화면을 들고, 앱 유형 파일의 포트폴리오가 이 패턴을 쓴다.

구현 요령:

- 일관된 간격·정렬·타이포로 기본 완성도를 확보한다
- 테스트에서는 만족도 응답보다 과업 성공률·시간 같은 행동 지표를 본다
- 시각 개선과 사용성 개선을 별개의 작업으로 관리한다

주의할 점:

- 아름다움으로 기능 결함을 덮으면 장기 사용자 이탈로 이어진다

출처:

- [Laws of UX — Aesthetic-Usability Effect](https://lawsofux.com/aesthetic-usability-effect/)

### 폰 레스토프 효과(고립 효과)

Von Restorff Effect

분류: Hedwig von Restorff, 1933 / 랜딩·마케팅

비슷한 것들 중 눈에 띄게 다른 하나가 가장 잘 기억된다. 주요 CTA, 추천 플랜, 중요한 경고를 돋보이게 하는 근거다.

언제 쓰나: 가격표의 추천 플랜, 주요 버튼, 신규 배지에 쓴다. 강조 대상이 여러 개면 효과가 사라지므로 화면당 1~2개로 제한한다.

어울리는 상황: 랜딩·마케팅

라벨 근거: when이 가격표의 추천 플랜·주요 버튼·신규 배지를 든다.

구현 요령:

- 강조는 색·크기·형태 중 하나 이상으로 확실한 대비를 준다
- 색만으로 구분하지 말고 레이블·아이콘을 병행한다(접근성)
- 모션으로 강조할 때는 prefers-reduced-motion을 존중한다

주의할 점:

- 광고처럼 보이는 과한 강조는 배너 블라인드니스로 오히려 무시된다

출처:

- [Laws of UX — Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)

### 목표 경사 효과·자이가르닉 효과

Goal-Gradient & Zeigarnik Effect

분류: Clark Hull 1932 · Bluma Zeigarnik 1927 / 처음 쓰는 사용자 / 예약·거래 흐름

목표에 가까워질수록 동기가 커지고(목표 경사), 끝내지 않은 일은 더 잘 기억된다(자이가르닉). 진행률 표시·체크리스트로 완료를 유도하는 근거다.

언제 쓰나: 온보딩 체크리스트, 프로필 완성도, 다단계 폼의 진행 표시, 스탬프 적립에 쓴다. 사용자를 조종하는 '끝없는 진행 바'처럼 중독적 설계로 쓰면 다크 패턴이 된다.

어울리는 상황: 처음 쓰는 사용자, 예약·거래 흐름

라벨 근거: when이 온보딩 체크리스트·프로필 완성도·다단계 폼 진행 표시를 든다.

구현 요령:

- 진행 표시는 이미 일부 진행된 상태(예: 계정 생성으로 1단계 완료)에서 시작하면 효과가 크다
- 남은 단계 수를 명확히 보여준다(예: 3단계 중 2단계)
- 미완료 항목을 체크리스트로 보여 다시 돌아올 이유를 준다
- 완료 시 보상(피크-엔드)을 준다

주의할 점:

- 실제보다 진행이 많은 것처럼 보이게 조작하지 않는다

예시:

- [Duolingo](https://www.duolingo.com)

출처:

- [Laws of UX — Goal-Gradient Effect](https://lawsofux.com/goal-gradient-effect/)
- [Laws of UX — Zeigarnik Effect](https://lawsofux.com/zeigarnik-effect/)

### 피크-엔드 규칙

Peak-End Rule

분류: Kahneman 외, 1993 / 예약·거래 흐름 / 커머스

사람은 경험 전체의 평균이 아니라 가장 강렬한 순간(피크)과 마지막 순간(엔드)으로 경험을 평가한다. 완료 화면·에러 순간 같은 핵심 지점에 설계 공을 들이라는 원칙이다.

언제 쓰나: 결제 완료, 가입 완료, 작업 성공 화면, 그리고 장애·에러 화면에 쓴다.

어울리는 상황: 예약·거래 흐름, 커머스

라벨 근거: when이 결제 완료·가입 완료·작업 성공 화면을 든다.

구현 요령:

- 완료 화면에 축하·다음 행동을 명확히 준다(예: 주문 확인 + 배송 추적)
- 부정적 피크(에러)는 사과 + 해결 경로로 완화한다
- 치명적 장애 화면에는 기억에 남을 만한 신선한 요소를 넣는 것도 방법이다(NN/g)

주의할 점:

- 완료 화면에서 업셀을 과하게 넣으면 '엔드'가 나빠진다

출처:

- [Laws of UX — Peak-End Rule](https://lawsofux.com/peak-end-rule/)
- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)

### 계열 위치 효과

Serial Position Effect

분류: Ebbinghaus / 모바일 앱 / 랜딩·마케팅

목록에서 처음과 마지막 항목이 가장 잘 기억된다. 내비게이션·탭바에서 중요한 항목을 양 끝에 두는 근거다.

언제 쓰나: 탭바·내비 순서, 기능 소개 목록, 온보딩 카드 순서를 정할 때 쓴다.

어울리는 상황: 모바일 앱, 랜딩·마케팅

라벨 근거: when이 탭바 순서·기능 소개 목록·온보딩 카드 순서를 든다.

구현 요령:

- 가장 중요한 항목을 첫 번째, 그 다음 중요한 것을 마지막에 둔다
- 중간에는 덜 중요한 항목을 둔다
- 모바일 탭바는 홈을 왼쪽 끝, 프로필/MY를 오른쪽 끝에 두는 관례와 맞물린다

주의할 점:

- 순서를 자주 바꾸면 위치 기억이 깨진다

출처:

- [Laws of UX — Serial Position Effect](https://lawsofux.com/serial-position-effect/)

### 닐슨 10 휴리스틱

Nielsen's 10 Usability Heuristics

분류: 1990(Nielsen & Molich) · 1994 정리 · 2020 문구 개정 / 모든 유형

제이콥 닐슨이 정리한 10가지 사용성 경험칙(시스템 상태 가시성, 실제 세계와의 일치, 사용자 통제와 자유, 일관성과 표준, 오류 예방, 기억보다 인식, 유연성과 효율, 미니멀한 디자인, 오류 인식·진단·복구, 도움말)이다. 휴리스틱 평가의 체크리스트로 널리 쓰인다.

언제 쓰나: 디자인 리뷰·QA 단계에서 3~5명 평가자가 독립적으로 화면을 점검하는 휴리스틱 평가에 쓴다. 사용자 테스트를 대체하지는 못한다.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 리뷰·QA 단계의 휴리스틱 평가 전반을 든다.

구현 요령:

- 1 시스템 상태: 저장 중·완료·오류를 즉시 보여준다
- 3 통제와 자유: 실행 취소·뒤로가기·닫기를 항상 제공한다
- 5 오류 예방: 파괴적 작업은 확인 또는 undo, 입력 제약으로 실수를 막는다
- 6 기억보다 인식: 옵션·최근 항목을 보이게 한다
- 7 유연성: 전문가용 단축키(⌘K 등)를 초보자에게 방해되지 않게 숨겨 둔다
- 평가 시 발견 문제를 심각도(0~4)로 등급화한다

주의할 점:

- 휴리스틱 체크만 통과했다고 사용성이 보장되지 않는다 — 맥락 의존적

출처:

- [NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)

### 점진적 공개

Progressive Disclosure

분류: Jakob Nielsen 2006 정리 / 업무 도구·SaaS / 대시보드·데이터 / 처음 쓰는 사용자

고급·드문 기능은 2차 화면으로 미루고 처음에는 핵심 기능만 보여줘, 학습을 쉽게 하고 오류를 줄이는 기법이다. 처음 보이는 것은 '중요하다'는 신호가 된다.

언제 쓰나: 설정의 '고급' 섹션, 필터 더보기, 폼의 선택 항목, 툴팁·확장 패널에 쓴다. 대부분의 사용자가 필요로 하는 기능을 숨기면 발견 실패가 생기므로 피한다.

어울리는 상황: 업무 도구·SaaS, 대시보드·데이터, 처음 쓰는 사용자

라벨 근거: summary가 학습을 쉽게 한다고 적고, 앱 유형 파일에서 CRM·분석 대시보드·문서 편집기·스프레드시트가 이 패턴을 쓴다.

구현 요령:

- 사용 빈도 데이터로 1차/2차 기능을 나눈다
- 2차로 가는 진입점(더보기·고급 옵션)은 명확한 레이블로 보이게 한다
- 공개 단계는 2단계 이내로 유지한다(3단계 이상은 길을 잃게 함)
- 단계형 공개(staged disclosure)는 위저드처럼 순서대로 보여줄 때 쓴다

주의할 점:

- 무엇을 숨길지 잘못 고르면 핵심 기능이 묻힌다
- 깊은 중첩 아코디언은 탐색을 어렵게 한다

예시:

- [Notion](https://www.notion.so)

출처:

- [NN/g — Progressive Disclosure](https://nngroup.com/articles/progressive-disclosure/)
- [NN/g — Training Wheels User Interface](https://www.nngroup.com/articles/training-wheels-user-interface/)

### 어포던스와 시그니파이어

Affordances & Signifiers

분류: Norman, ACM Interactions 2008 / 모든 유형

어포던스는 사물과 사람 사이에 가능한 행동의 관계이고, 시그니파이어는 그 행동이 가능하다는 것을 알려주는 지각 가능한 단서다. 돈 노먼은 디자이너가 실제로 설계하는 것은 시그니파이어라고 강조한다.

언제 쓰나: 버튼·링크·드래그 핸들·스와이프 가능한 카드 등 '이걸 누를 수 있나?'가 불분명한 모든 곳에 쓴다. 플랫 디자인에서 단서가 사라질 때 특히 중요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 누를 수 있는지 불분명한 모든 곳에 쓴다고 적었다.

구현 요령:

- 클릭 가능한 텍스트는 색+밑줄 등 일관된 단서를 준다
- 버튼은 배경/테두리로 경계를 명확히 한다(고스트 버튼 남용 금지)
- 드래그 가능 항목에는 그립 아이콘, 스크롤 가능 영역에는 잘린 항목(peek)을 보인다
- hover에만 의존하는 단서는 터치 기기에서 사라지므로 기본 상태에서 보이게 한다

주의할 점:

- 장식 요소가 버튼처럼 보이면 거짓 시그니파이어가 된다

출처:

- [Don Norman — Signifiers, Not Affordances](https://jnd.org/signifiers-not-affordances/)

### 인지 부하 줄이기

Reducing Cognitive Load

분류: 모든 유형

인터페이스를 이해하고 쓰는 데 필요한 정신적 노력(인지 부하)을 줄이는 원칙이다. 과업과 무관한 시각적 노이즈·결정·기억 요구가 내재적 부하를 넘어선 '외재적 부하'를 만든다.

언제 쓰나: 모든 화면, 특히 폼·결제·설정처럼 집중이 필요한 흐름에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 화면, 특히 폼·결제·설정 흐름을 든다.

구현 요령:

- 한 화면에 한 가지 주요 과업만 둔다
- 익숙한 패턴을 재사용한다(제이콥의 법칙)
- 기억해야 할 정보를 화면에 계속 보여준다
- 불필요한 장식·애니메이션·선택지를 제거한다
- 기본값·자동완성으로 결정 수를 줄인다

주의할 점:

- 정보를 지나치게 숨기면 탐색 부하가 늘어난다 — 숨김과 노출의 균형

출처:

- [Laws of UX — Cognitive Load](https://lawsofux.com/cognitive-load/)
- [NN/g — 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)


## 내비게이션·정보구조 (10개)

### 탭바 vs 햄버거 메뉴

Visible Navigation vs Hamburger Menu

분류: NN/g 연구 2015~2016, 후속 재평가 / 모바일 앱 / 데스크톱 웹

주 내비게이션을 화면에 항상 보이게 할지(탭바·상단 내비), 햄버거 아이콘 뒤에 숨길지의 선택이다. NN/g 정량 연구에서 데스크톱의 숨겨진 내비는 사용률 27%로, 보이는 내비(48%)·콤보(50%)의 절반 수준이었다.

언제 쓰나: 핵심 목적지가 3~5개면 보이는 내비(모바일 탭바·데스크톱 상단 바)를 쓴다. 항목이 많고 사용 빈도가 낮은 2차 메뉴는 햄버거에 둔다. 데스크톱에서 주 내비를 햄버거로 숨기는 것은 피한다.

어울리는 상황: 모바일 앱, 데스크톱 웹

라벨 근거: when이 모바일 탭바와 데스크톱 상단 바를 함께 다루고 데스크톱에서 주 내비를 햄버거로 숨기지 말라고 적었다.

구현 요령:

- 주요 목적지는 노출하고 나머지만 '더보기/메뉴'로 묶는 콤보 내비를 쓴다
- 햄버거를 쓸 때는 아이콘 옆에 'Menu' 레이블을 붙이는 것을 고려한다
- 모바일에서 아이콘만 쓰지 말고 텍스트 레이블을 함께 쓴다
- 사용 데이터로 상위 항목을 정해 정기 재검토한다

주의할 점:

- 숨기면 발견 가능성이 거의 절반으로 떨어진다
- 햄버거 아이콘 인지도는 높아졌지만 '보이는 것'을 대체하지 못한다

예시:

- [Instagram](https://www.instagram.com)
- [GOV.UK](https://www.gov.uk)

출처:

- [NN/g — Hamburger Menus and Hidden Navigation Hurt UX Metrics](https://www.nngroup.com/articles/hamburger-menus/)
- [NN/g — Hamburger Menu Icon Recognizability](https://www.nngroup.com/articles/hamburger-menu-icon-recognizability/)
- [NN/g — Find Navigation on Mobile Even with a Hamburger](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/)

### 바텀 내비게이션(탭 바)

Bottom Navigation / Tab Bar

분류: iOS 26 Liquid Glass(2025), M3 / 모바일 앱 / 터치 우선 / 반복 사용(숙련)

모바일 앱 하단에 최상위 목적지 3~5개를 아이콘+레이블로 상시 노출하는 내비게이션이다. 엄지가 닿기 쉬운 위치에서 섹션 간 즉시 전환을 지원한다.

언제 쓰나: 최상위 목적지가 3~5개이고 자주 오가는 앱에 쓴다. 목적지가 2개 이하면 탭(segmented), 6개 이상이면 내비 드로어/레일을 검토한다. 탭바에 일회성 '액션'을 넣지 않는다.

어울리는 상황: 모바일 앱, 터치 우선, 반복 사용(숙련)

라벨 근거: summary가 모바일 앱 하단의 엄지 위치 내비이고 when이 자주 오가는 앱에 쓴다고 적었다.

구현 요령:

- 목적지 3~5개, 각 항목은 아이콘+짧은 레이블
- 현재 탭은 색·채움 아이콘 등으로 명확히 표시한다
- 탭 전환 시 각 탭의 내비 스택·스크롤 위치를 보존한다
- 현재 탭을 다시 누르면 맨 위로 스크롤/루트로 이동하는 관례를 따른다
- iOS 26 Liquid Glass에서는 탭바가 콘텐츠 위에 떠 있고 스크롤 시 최소화될 수 있다

주의할 점:

- 탭바를 화면마다 숨겼다 보였다 하면 방향 감각을 잃는다
- 가운데 '+' 같은 액션 버튼을 탭처럼 섞으면 일관성이 깨진다

예시:

- [Instagram](https://www.instagram.com)

출처:

- [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- [Material Design 3 — Navigation bar guidelines](https://m3.material.io/components/navigation-bar/guidelines)

### 내비게이션 레일·사이드바(적응형 내비)

Navigation Rail & Sidebar (Adaptive Navigation)

분류: M3 적응형 레이아웃 · Large/XL 클래스 추가 / 업무 도구·SaaS / 대시보드·데이터 / 개발자 도구·문서 / 데스크톱 웹

창 너비에 따라 내비게이션 형태를 바꾸는 기법이다. Android 창 크기 클래스 기준 Compact(<600dp)는 하단 내비 바, Medium(600~839dp)은 내비 레일, Expanded(840dp 이상)는 레일 또는 영구 드로어/사이드바가 일반적이다.

언제 쓰나: 태블릿·폴더블·데스크톱까지 지원하는 앱과 반응형 웹 대시보드에 쓴다. 기기 종류(isTablet)가 아니라 가용 창 크기로 판단한다.

어울리는 상황: 업무 도구·SaaS, 대시보드·데이터, 개발자 도구·문서, 데스크톱 웹

라벨 근거: when이 태블릿·데스크톱 앱과 반응형 웹 대시보드를 들고, 앱 유형 파일에서 관리자·프로젝트 관리·API 문서가 이 패턴을 쓴다.

구현 요령:

- 창 크기 클래스: Compact <600dp, Medium 600~840dp, Expanded 840~1200dp, Large 1200~1600dp, Extra-large ≥1600dp
- 같은 목적지 집합을 바·레일·드로어로 형태만 바꿔 유지한다
- 사이드바는 접기(아이콘만) 상태를 지원하고 상태를 기억한다
- 가로 모드 폰은 너비 Medium이지만 높이 Compact일 수 있어 높이 클래스도 본다

주의할 점:

- 화면마다 다른 내비 구조를 쓰면 크로스디바이스 학습이 깨진다

예시:

- [Gmail](https://mail.google.com)

출처:

- [Android Developers — Use window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)

### 메가 메뉴

Mega Menu

분류: 커머스 / 데스크톱 웹

상단 내비 항목에서 펼쳐지는 큰 2차원 드롭다운으로, 여러 카테고리의 하위 항목을 스크롤 없이 한 번에 보여준다. 대형 쇼핑몰·기업 사이트에서 깊은 정보구조를 한눈에 탐색하게 한다.

언제 쓰나: 하위 카테고리가 많은 이커머스·대학·기업 사이트 데스크톱 내비에 쓴다. 항목이 적으면 일반 드롭다운이면 충분하다. 모바일에서는 아코디언·단계형 드릴다운으로 바꾼다.

어울리는 상황: 커머스, 데스크톱 웹

맞지 않는 상황: 모바일 앱

라벨 근거: when이 하위 카테고리가 많은 이커머스·기업 사이트의 데스크톱 내비에 쓰고 모바일에서는 드릴다운으로 바꾸라고 적었다.

구현 요령:

- 모든 항목이 스크롤 없이 보이게 한다
- 관련 항목을 중간 크기 그룹으로 묶고 중요도/작업 순으로 정렬한다
- hover 열기는 약 0.5초 지연 후 0.1초 안에 표시, 닫기도 이탈 후 0.5초 지연
- 대각선으로 커서를 움직일 때 메뉴가 닫히지 않게 처리한다
- 검색창은 메뉴 안이 아니라 페이지에 항상 보이게 둔다

주의할 점:

- hover 전용 동작은 키보드·터치 사용자를 배제한다 — 클릭/Enter로도 열리게
- 메뉴 안에 복잡한 위젯을 넣지 않는다

예시:

- [IKEA](https://www.ikea.com)

출처:

- [NN/g — Mega Menus Work Well for Site Navigation](https://www.nngroup.com/articles/mega-menus-work-well/)

### 브레드크럼

Breadcrumbs

분류: 커머스 / 개발자 도구·문서 / 업무 도구·SaaS

현재 페이지가 사이트 계층의 어디에 있는지 보여주고 상위 단계로 바로 이동하게 하는 보조 내비게이션이다. 검색으로 깊은 페이지에 바로 들어온 사용자의 방향 감각을 돕는다.

언제 쓰나: 3단계 이상 계층이 있는 이커머스·문서·관리자 화면에 쓴다. 계층이 얕은(1~2단계) 사이트나 단계형 프로세스(체크아웃)에는 쓰지 않는다 — 그건 스테퍼다.

어울리는 상황: 커머스, 개발자 도구·문서, 업무 도구·SaaS

맞지 않는 상황: 예약·거래 흐름

라벨 근거: when이 이커머스·문서·관리자 화면에 쓰고 체크아웃 같은 단계형 프로세스에는 쓰지 않는다고 적었다.

구현 요령:

- 주 내비를 대체하지 않는 보조 수단으로 쓴다
- 홈 링크로 시작하고 현재 페이지는 링크가 아닌 텍스트로 끝낸다
- 방문 기록(history)이 아닌 사이트 계층을 보여준다
- 모바일에서는 여러 줄로 줄바꿈되지 않게 하고, 상위 한 단계(‹ 상위)만 보여주는 축약을 고려한다
- nav 요소 + aria-label="Breadcrumb", 현재 항목에 aria-current="page"

주의할 점:

- 너무 작게 만들면 터치 타깃 기준을 어긴다

예시:

- [Amazon](https://www.amazon.com)

출처:

- [NN/g — Breadcrumbs: 11 Design Guidelines](https://www.nngroup.com/articles/breadcrumbs/)
- [Smashing — Designing Effective Breadcrumbs Navigation](https://smashingmagazine.com/2022/04/breadcrumbs-ux-design)

### 커맨드 팔레트(⌘K)

Command Palette (Cmd/Ctrl+K)

분류: 2020년대 SaaS에서 확산 / 업무 도구·SaaS / 개발자 도구·문서 / 반복 사용(숙련) / 데스크톱 웹

단축키(⌘K/Ctrl+K)로 여는 검색형 명령 입력창으로, 메뉴를 뒤지지 않고 이름을 입력해 페이지 이동·기능 실행을 한다. 닐슨 휴리스틱의 '유연성과 효율'(전문가용 가속기)을 구현하는 대표 패턴이다.

언제 쓰나: 기능이 많은 생산성 도구·개발자 도구·관리자 콘솔에 쓴다. 유일한 진입점으로 두면 초보자가 기능을 못 찾으므로 일반 내비와 병행한다.

어울리는 상황: 업무 도구·SaaS, 개발자 도구·문서, 반복 사용(숙련), 데스크톱 웹

라벨 근거: summary가 전문가용 가속기이고 when이 생산성 도구·개발자 도구·관리자 콘솔을 든다.

구현 요령:

- ⌘K(Mac)/Ctrl+K(Win)를 관례 단축키로 쓰고, UI에도 단축키 힌트를 노출한다
- 퍼지 검색 + 최근/추천 명령을 빈 입력 상태에서 보여준다
- 결과에 각 명령의 단축키를 함께 표시해 학습을 돕는다
- 방향키 탐색, Enter 실행, Esc 닫기, 포커스 트랩을 지원한다
- 명령·페이지·데이터를 섹션으로 그룹핑한다

주의할 점:

- 브라우저/OS 단축키와 충돌하지 않는지 확인한다
- 발견성이 낮으므로 온보딩·툴팁으로 존재를 알린다

예시:

- [Linear](https://linear.app)
- [Raycast](https://www.raycast.com)
- [Vercel](https://vercel.com)

출처:

- [NN/g — 10 Usability Heuristics (#7 Flexibility and Efficiency of Use)](https://www.nngroup.com/articles/ten-usability-heuristics/)

### 사이트 검색과 자동완성

Site Search & Autocomplete

분류: 커머스 / 개발자 도구·문서 / 콘텐츠·읽기

사용자가 원하는 것을 이름으로 바로 찾게 하는 검색창과, 입력 중 추천어·결과를 미리 보여주는 자동완성이다. 내비게이션으로 찾기 어려운 대규모 콘텐츠의 핵심 진입로다.

언제 쓰나: 상품·문서·콘텐츠가 수백 개 이상인 사이트에 쓴다. 검색창은 숨기지 말고 화면에 보이는 입력 필드로 둔다.

어울리는 상황: 커머스, 개발자 도구·문서, 콘텐츠·읽기

라벨 근거: when이 상품·문서·콘텐츠가 수백 개 이상인 사이트를 든다.

구현 요령:

- 검색 필드는 아이콘만이 아니라 열린 입력창으로 상단에 노출한다
- 자동완성 추천은 8~10개 이내로, 입력어와 일치하는 부분을 구분해 표시한다
- 오타 허용·동의어 처리로 '결과 없음'을 줄인다
- 결과 없음 화면에 철자 제안·인기 카테고리·필터 해제를 제공한다
- 검색어는 결과 페이지 입력창에 유지해 수정하기 쉽게 한다

주의할 점:

- 메가 메뉴 안에 검색창을 숨기지 않는다(NN/g)

예시:

- [Amazon](https://www.amazon.com)

출처:

- [NN/g — Mega Menus Work Well (search box visibility)](https://www.nngroup.com/articles/mega-menus-work-well/)
- [Carbon Design System — Empty states pattern](https://carbondesignsystem.com/patterns/empty-states-pattern/)

### 패싯 필터와 정렬

Faceted Filtering & Sorting

분류: 커머스 / 대시보드·데이터 / 예약·거래 흐름

속성(가격·브랜드·색 등)별로 결과를 좁히는 다중 필터와 정렬 옵션이다. Baymard 벤치마크에서 약 15%의 사이트가 한 필터 유형 안에서 다중 선택을 허용하지 않아 필터 사용이 크게 줄었다.

언제 쓰나: 상품 목록, 검색 결과, 데이터 테이블에 쓴다. 결과가 수십 개 이하면 필터보다 정렬만으로 충분할 수 있다.

어울리는 상황: 커머스, 대시보드·데이터, 예약·거래 흐름

라벨 근거: when이 상품 목록·검색 결과·데이터 테이블을 들고, 앱 유형 파일의 숙박 예약·분석 대시보드가 이 패턴을 쓴다.

구현 요령:

- 같은 필터 유형 안에서는 OR, 유형 간에는 AND 논리를 쓴다
- 다중 선택 가능한 값은 체크박스로 보여준다
- 적용된 필터를 상단에 칩으로 모아 개별/전체 해제를 쉽게 한다
- 모바일에서는 시트에서 여러 필터를 한 번에 고르고 '결과 N개 보기'로 적용한다
- 각 옵션 옆에 결과 수를 보여 0건 조합을 미리 피하게 한다

주의할 점:

- 선택 후 필터 유형 자체가 사라지면 추가 선택이 막힌다
- 카테고리 분류가 나쁘면 필터로 해결되지 않는다

예시:

- [Amazon](https://www.amazon.com)

출처:

- [Baymard — Allow Applying of Multiple Filter Values](https://baymard.com/blog/allow-applying-of-multiple-filter-values)

### 무한 스크롤 vs 페이지네이션 vs 더보기

Infinite Scroll vs Pagination vs Load More

분류: 소셜·채팅 / 콘텐츠·읽기 / 커머스

긴 목록을 보여주는 세 가지 방식이다. 무한 스크롤은 탐색량을 늘리지만 위치 상실·푸터 접근 불가·접근성 문제가 있고, Baymard는 이커머스 목록에서 지연 로딩 + '더보기' 버튼 조합이 대체로 가장 좋다고 권한다.

언제 쓰나: 무한 스크롤은 목적 없이 훑는 동질적 피드(SNS·뉴스)에, 페이지네이션은 특정 항목 찾기·비교·검색 결과에, 더보기는 상품 목록의 절충안으로 쓴다.

어울리는 상황: 소셜·채팅, 콘텐츠·읽기, 커머스

라벨 근거: when이 무한 스크롤은 SNS·뉴스 피드에, 더보기는 상품 목록에 쓴다고 적었다.

구현 요령:

- 더보기 전까지 데스크톱 약 50~100개 항목을 먼저 로드한다(모바일은 더 적게)
- 상세 페이지에서 뒤로 오면 이전 스크롤 위치와 로드된 항목을 복원한다
- 무한 스크롤에서도 푸터 정보에 접근할 수 있게 한다
- 새로 로드된 항목에 키보드 포커스·스크린리더 안내를 제공한다
- 페이지네이션은 URL에 페이지 번호를 반영해 공유·SEO를 지원한다

주의할 점:

- 무한 스크롤은 '다 봤다'는 착각(완결의 환상)과 비교 어려움을 만든다
- 저대역폭 사용자에게 부담이 된다

예시:

- [Pinterest](https://www.pinterest.com)

출처:

- [NN/g — Infinite Scrolling: When to Use It, When to Avoid It](https://nngroup.com/articles/infinite-scrolling-tips)
- [Smashing — Infinite Scrolling, Pagination Or Load More Buttons?](https://smashingmagazine.com/2016/03/pagination-infinite-scrolling-load-more-buttons)
- [Baymard — Number of items loaded by default](https://baymard.com/research-articles/number-of-items-loaded-by-default)

### 정보구조 설계(카드 소팅·트리 테스트)

Information Architecture: Card Sorting & Tree Testing

분류: 모든 유형

콘텐츠를 사용자의 멘탈 모델에 맞게 분류·명명하는 과정이다. 카드 소팅으로 사용자가 어떻게 묶는지 발견하고, 트리 테스트로 만든 메뉴 구조에서 항목을 찾을 수 있는지 검증한다.

언제 쓰나: 내비게이션을 새로 만들거나 개편할 때, 메뉴 레이블이 내부 조직 용어로 되어 있다는 의심이 들 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 내비게이션을 새로 만들거나 개편하는 모든 경우를 든다.

구현 요령:

- 오픈 카드 소팅으로 그룹과 이름을 발견하고, 클로즈드 소팅으로 검증한다
- 트리 테스트는 시각 디자인 없이 텍스트 계층만으로 과업 성공률을 측정한다
- 조직도가 아닌 사용자 과업 기준으로 분류한다
- 레이블은 첫 단어에 정보를 담고 모호한 단어(솔루션·리소스)를 피한다

주의할 점:

- 깊이와 너비의 균형: 너무 깊으면 클릭이 늘고, 너무 넓으면 힉의 법칙 비용이 커진다

출처:

- [Laws of UX — Mental Model](https://lawsofux.com/mental-model/)
- [NN/g — Mega Menus (label guidance)](https://www.nngroup.com/articles/mega-menus-work-well/)


## 화면·컴포넌트 패턴 (20개)

### 온보딩

Onboarding

분류: 처음 쓰는 사용자 / 모바일 앱

첫 사용자에게 앱의 가치와 사용법을 알려주는 흐름이다. NN/g 연구에서 카드형 튜토리얼(deck-of-cards)은 과업 수행을 개선하지 못했고, 가능하면 온보딩 없이도 쓰는 법을 알 수 있는 UI를 만들라고 권한다.

언제 쓰나: 앱이 시작에 사용자 정보가 꼭 필요할 때(계좌 개설), 기능이 사용자 맥락에 크게 의존할 때(식단 앱), 기능이 낯설 때만 쓴다. 기능 홍보용 첫 실행 슬라이드는 피한다.

어울리는 상황: 처음 쓰는 사용자, 모바일 앱

라벨 근거: summary가 첫 사용자 흐름이고 when이 계좌 개설·식단 앱 같은 앱 시작 시점을 든다.

구현 요령:

- 바로 핵심 UI로 들여보내고, 필요한 순간에 맥락형 팁을 보여준다
- 튜토리얼을 쓴다면 잘 보이는 '건너뛰기', 카드 최소화, 카드당 한 개념
- 복잡한 워크플로는 직접 해보는 인터랙티브 워크스루로 가르친다
- 개인화 질문은 왜 필요한지 설명하고 건너뛸 수 있게 한다
- 테마 같은 시각 설정은 온보딩이 아닌 설정에 둔다

주의할 점:

- 나쁜 디자인을 설명서로 보상하려 하지 않는다
- 권한 요청을 첫 화면에 몰아넣지 않는다 — 필요 시점에 요청

예시:

- [Duolingo](https://www.duolingo.com)

출처:

- [NN/g — Mobile-App Onboarding: An Analysis of Components and Techniques](https://www.nngroup.com/articles/mobile-app-onboarding/)

### 빈 상태

Empty States

분류: 모든 유형

데이터가 아직 없거나(첫 사용), 검색·필터 결과가 없거나, 사용자가 모두 처리한(받은편지함 0) 상태의 화면이다. 잘 설계된 빈 상태는 시스템 상태를 알리고 학습을 돕고 핵심 과업으로 바로 안내한다.

언제 쓰나: 목록·대시보드·검색 결과 등 데이터가 비어 있을 수 있는 모든 화면에 설계해야 한다. 빈 상태를 그냥 비워 두면 오류로 오인된다.

어울리는 상황: 모든 유형

라벨 근거: when이 데이터가 비어 있을 수 있는 모든 화면에 설계하라고 적었다.

구현 요령:

- 유형을 구분한다: 첫 사용 / 결과 없음 / 완료(축하) / 오류·권한 없음
- 무엇이 비었는지 + 왜 + 다음 행동(주요 버튼 1개)을 제시한다
- 결과 없음은 필터 해제·검색어 수정 제안을 준다
- 샘플 데이터나 템플릿으로 시작을 돕는다
- 일러스트는 보조이며 텍스트만으로도 의미가 통해야 한다

주의할 점:

- 빈 상태와 로딩 상태를 혼동시키지 않는다(로딩 중에 '데이터 없음'이 깜빡이지 않게)

예시:

- [Slack](https://slack.com)

출처:

- [NN/g — Designing Empty States in Complex Applications: 3 Guidelines](https://nngroup.com/articles/empty-state-interface-design)
- [Carbon Design System — Empty states pattern](https://carbondesignsystem.com/patterns/empty-states-pattern/)

### 에러 메시지와 에러 상태

Error Messages & Error States

분류: 모든 유형

문제가 생겼을 때 무엇이 잘못됐고 어떻게 고치는지 알려주는 메시지다. 가시성(원인 근처·고대비), 소통(평이한 언어·구체적·비난 없음), 효율(입력 보존·수정 제안)의 3축으로 설계한다.

언제 쓰나: 폼 검증, 네트워크 실패, 권한 없음, 404·500 페이지 등 모든 실패 경로에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 실패 경로에 쓴다고 적었다.

구현 요령:

- 에러는 발생 위치 가까이, 굵게·고대비·아이콘으로 표시한다(색만 의존 금지)
- 심각도에 맞는 형식: 치명적이면 모달, 경미하면 인라인·토스트·배너
- '잘못된 입력' 대신 '이메일 주소에 @를 넣어 주세요'처럼 고치는 법을 쓴다
- 사용자 입력은 지우지 말고 보존한다
- 에러 코드는 진단용으로만 덧붙이고 기술 용어를 숨긴다

주의할 점:

- 같은 에러를 반복해 볼 수 있으므로 유머는 피한다
- 필드를 지나치기만 했는데 미리 에러를 띄우지 않는다

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)
- [GOV.UK Design System — Error message](https://design-system.service.gov.uk/components/error-message)

### 폼 레이블과 입력 필드

Form Labels & Input Fields

분류: WCAG 2.2 1.3.5 / 모든 유형

모든 입력에 보이는 레이블을 입력 위에 두고, 힌트는 짧게, 플레이스홀더는 레이블 대용으로 쓰지 않는 폼 기본 규칙이다. 플레이스홀더는 입력 시 사라져 기억 부담·건너뛰기·대비 문제를 만든다.

언제 쓰나: 모든 폼에 적용한다. 로그인·검색처럼 아주 단순한 폼만 예외적으로 플레이스홀더 레이블이 허용 범위다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 폼에 적용한다고 적었다.

구현 요령:

- 레이블은 입력 위, 짧고 직접적으로, 문장형 대소문자, 끝에 콜론 없이
- 힌트는 대부분 사용자에게 필요한 도움만 한 문장으로, 링크 넣지 않기
- 필드 너비는 예상 입력 길이에 맞춘다(우편번호·전화번호는 고정 폭)
- autocomplete 속성으로 입력 목적을 명시한다(WCAG 1.3.5)
- maxlength로 조용히 자르지 말고, 붙여넣기를 막지 않는다
- 필수/선택 표시는 적은 쪽에 표시한다(대부분 필수면 '(선택)'만)

주의할 점:

- 플로팅 레이블은 작은 글씨·대비 문제가 생기기 쉽다
- 기본 플레이스홀더 스타일은 WCAG 대비 기준을 못 맞추는 경우가 많다

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [GOV.UK Design System — Text input](https://design-system.service.gov.uk/components/text-input/)
- [NN/g — Placeholders in Form Fields Are Harmful](https://www.nngroup.com/videos/placeholders-form-fields/)

### 인라인 검증

Inline (Live) Validation

분류: 예약·거래 흐름 / 금융·공공(신뢰) / 처음 쓰는 사용자

입력 중 또는 필드를 떠날 때 즉시 오류·성공을 알려주는 검증이다. 너무 이른 검증은 방해가 되므로, 대체로 blur(필드 이탈) 시 검증을 기본으로 하고 '빨리 보상하고 늦게 벌하라' 규칙을 쓴다.

언제 쓰나: 형식이 정해진 필드(이메일·카드번호), 실시간 피드백이 필요한 필드(비밀번호 강도·아이디 중복·글자 수)에 쓴다. 짧은 폼은 제출 시 검증만으로도 충분하다.

어울리는 상황: 예약·거래 흐름, 금융·공공(신뢰), 처음 쓰는 사용자

라벨 근거: when이 카드번호·비밀번호·아이디 중복 같은 필드를 들고, 앱 유형 파일의 은행·온보딩 가입 흐름이 이 패턴을 쓴다.

구현 요령:

- 비어 있는 필수 필드는 blur가 아니라 제출 시에만 오류로 표시한다
- 고쳐 쓰는 중인 오류 필드는 올바르게 되는 즉시 오류를 지운다(reward early)
- 이미 유효했던 필드를 수정할 때는 떠날 때까지 새 오류를 띄우지 않는다(punish late)
- 어떤 값이 와도 틀릴 입력(숫자 필드에 문자)은 즉시 알린다
- 검증기가 틀릴 수 있으니 확신하는 사용자가 진행할 우회 경로를 둔다
- 인라인 검증이 있어도 제출 시 에러 요약은 여전히 필요하다

주의할 점:

- 입력하자마자 빨간 에러가 뜨면 사용자를 꾸짖는 느낌을 준다
- Baymard 벤치마크 32% 사이트는 필드 검증이 전혀 없다

예시:

- [Stripe Checkout](https://stripe.com)

출처:

- [Smashing — A Complete Guide To Live Validation UX](https://smashingmagazine.com/2022/09/inline-validation-web-forms-ux/)
- [Baymard — Inline Form Validation](https://baymard.com/blog/inline-form-validation)

### 에러 요약(폼 제출 실패)

Error Summary

분류: 금융·공공(신뢰) / 예약·거래 흐름

폼 제출 시 오류를 페이지 상단에 목록으로 모아 보여주고, 각 항목을 해당 필드로 연결하는 패턴이다. 각 필드 옆 인라인 메시지와 반드시 함께 쓴다.

언제 쓰나: 제출 검증이 있는 모든 폼, 특히 긴 폼과 공공 서비스에 쓴다. 오류가 1개라도 표시한다(NHS).

어울리는 상황: 금융·공공(신뢰), 예약·거래 흐름

라벨 근거: when이 긴 폼과 공공 서비스를 들고, 앱 유형 파일의 정부·공공 민원과 병원 예약이 이 패턴을 쓴다.

구현 요령:

- 상단 요약 + 각 필드 옆 인라인 에러 둘 다 표시한다
- 요약의 각 항목은 해당 입력으로 포커스를 이동시키는 링크로 만든다
- 제출 후 포커스를 요약으로 옮기고, 페이지 title 앞에 'Error:'(오류:)를 붙인다
- 브라우저 기본 HTML5 검증은 novalidate로 끄고 일관된 디자인 메시지를 쓴다
- '유효하지 않음' 같은 단어 대신 고치는 방법을 쓴다

주의할 점:

- 요약만 있고 필드 표시가 없으면 어느 필드인지 다시 찾아야 한다

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [GOV.UK Design System — Error summary](https://design-system.service.gov.uk/components/error-summary)
- [GOV.UK Design System — Validation pattern](https://design-system.service.gov.uk/patterns/validation)

### 단계형 폼(한 페이지 한 질문)

Multi-Step Form / One Thing per Page

분류: GDS 2015~ / 금융·공공(신뢰) / 예약·거래 흐름 / 처음 쓰는 사용자

긴 폼을 여러 페이지로 나눠 페이지마다 한 가지 질문(또는 관련 질문 소수)만 묻는 패턴이다. GOV.UK 연구에서 한 페이지에 여러 질문이 있으면 답하기 더 어려웠다.

언제 쓰나: 공공 서비스 신청, 보험 견적, 가입처럼 질문이 많거나 분기가 있는 폼에 쓴다. 3~5개 필드의 짧은 폼은 한 페이지가 낫다.

어울리는 상황: 금융·공공(신뢰), 예약·거래 흐름, 처음 쓰는 사용자

라벨 근거: when이 공공 서비스 신청·보험 견적·가입처럼 질문이 많은 폼을 든다.

구현 요령:

- 페이지 구성: 뒤로 링크, 질문 자체를 페이지 제목으로, 계속 버튼
- 진행 표시는 연구로 도움이 확인될 때 넣는다(선택)
- 왜 묻는지 설명하고 '모르겠음' 같은 유효한 답을 허용한다
- 답에 따라 다음 질문을 분기해 불필요한 질문을 건너뛴다
- 마지막에 '답변 확인(Check answers)' 페이지에서 수정 링크를 제공한다

주의할 점:

- 단계를 나누며 이전 답을 다시 묻지 않는다(WCAG 2.2 3.3.7 중복 입력)

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [GOV.UK Design System — Question pages](https://design-system.service.gov.uk/patterns/question-pages)
- [GDS Design Notes — One thing per page](https://designnotes.blog.gov.uk/2015/07/03/one-thing-per-page/)

### 로그인·회원가입

Sign-in & Sign-up

분류: WCAG 2.2(2023) / 처음 쓰는 사용자 / 커머스

인증 흐름을 최소 마찰로 설계하는 패턴이다. 소셜/패스키 로그인, 비밀번호 표시 토글, 붙여넣기 허용, 비밀번호 관리자 호환, 가입 강요 회피가 핵심이다.

언제 쓰나: 계정이 필요한 모든 서비스에 쓴다. 구매 같은 1회성 과업에서는 가입을 강요하지 말고 게스트 경로를 준다.

어울리는 상황: 처음 쓰는 사용자, 커머스

라벨 근거: when이 계정이 필요한 서비스에 쓰고 구매 같은 1회성 과업에는 게스트 경로를 주라고 적었다.

구현 요령:

- autocomplete="username"/"current-password"/"new-password"/"one-time-code"로 자동완성을 지원한다
- 비밀번호 붙여넣기를 막지 않는다(WCAG 2.2 3.3.8 접근 가능한 인증)
- 인지 기능 테스트(퍼즐·기억)만 요구하지 않고 대안(패스키·매직 링크·OTP)을 제공한다
- 비밀번호 보기 토글과 실시간 요구사항 체크를 제공한다
- 로그인/가입 전환 링크를 같은 화면에 둔다

주의할 점:

- 가입을 강요하면 이탈한다 — Baymard 조사에서 약 19%가 계정 생성이 싫어 주문을 포기

예시:

- [GitHub](https://github.com)

출처:

- [W3C — What's New in WCAG 2.2 (3.3.8 Accessible Authentication)](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [Baymard — E-commerce Checkout Usability](https://baymard.com/blog/ecommerce-checkout-usability)

### 체크아웃·결제 흐름

Checkout Flow

분류: Baymard 2024~2026 벤치마크 / 커머스 / 예약·거래 흐름

장바구니에서 결제 완료까지의 흐름이다. Baymard 기준 평균 장바구니 이탈률은 약 70%, 평균 체크아웃 폼 필드는 11.3개이며 대부분 사이트는 8개면 충분하다. 단계 수보다 필드 수가 사용성에 훨씬 큰 영향을 준다.

언제 쓰나: 모든 이커머스·구독 결제에 쓴다.

어울리는 상황: 커머스, 예약·거래 흐름

라벨 근거: when이 모든 이커머스·구독 결제를 들고, 앱 유형 파일의 숙박·항공·티켓 예매가 이 패턴을 쓴다.

구현 요령:

- 게스트 체크아웃을 가장 눈에 띄는 선택지로 두고, 계정 생성은 완료 단계에서 제안한다
- 필드를 줄인다: 이름 한 칸, 주소 자동완성, 배송지=청구지 기본 체크
- 카드번호 4자리 자동 공백, 만료일은 카드 표기(MM/YY) 그대로
- 전화번호를 필수로 받을 때는 이유를 설명한다(필수만으로 14% 이탈)
- 총액·배송비·세금을 초반에 투명하게 보여준다(숨은 비용 금지)
- Apple Pay·Google Pay 등 익스프레스 결제를 상단에 둔다

주의할 점:

- 결제 중 모달·업셀로 방해하지 않는다(NN/g)
- 카드 거절 시 입력을 지우지 말고 구체적 사유와 재시도 경로를 준다

예시:

- [Shopify Checkout](https://www.shopify.com)

출처:

- [Baymard — Checkout Form Optimization](https://baymard.com/blog/checkout-form-optimization)
- [Baymard — The Checkout UX Guide](https://baymard.com/learn/checkout-flow-ux-optimization)

### 모달 vs 시트 vs 페이지

Modal vs Sheet vs Full Page

분류: 모든 유형

추가 정보·과업을 어떤 그릇에 담을지의 결정이다. 모달은 흐름을 강제로 끊는 비용이 있으므로 그 중단이 정당할 때만 쓰고, 짧은 보조 작업은 시트·팝오버, 길고 독립적인 과업은 별도 페이지가 맞다.

언제 쓰나: 모달: 되돌릴 수 없는 손실 경고, 진행에 꼭 필요한 정보(저장하려면 로그인), 짧은 위저드. 피할 것: 뉴스레터 팝업, 체크아웃 중 방해, 필드 옆에서 고칠 수 있는 폼 에러, 긴 다단계 과업.

어울리는 상황: 모든 유형

라벨 근거: when이 추가 정보를 담을 그릇을 고르는 일 전반을 든다.

구현 요령:

- 모달 열면 포커스를 모달 안으로 옮기고 트랩, 닫으면 트리거 요소로 포커스를 되돌린다
- Esc·닫기(X)·바깥 클릭(파괴적 입력 없을 때) 닫기를 제공한다
- 모달 위에 모달을 쌓지 않는다
- 웹에서는 <dialog> 요소의 showModal()을 우선 검토한다
- 공유 가능해야 하거나 길면 URL이 있는 페이지로 만든다

주의할 점:

- 비본질적 모달은 신뢰를 깎는다
- 모바일에서 큰 모달은 사실상 전체 화면 — 시트나 페이지가 낫다

출처:

- [NN/g — Modal & Nonmodal Dialogs: When (& When Not) to Use Them](https://www.nngroup.com/articles/modal-nonmodal-dialog/)
- [NN/g — Bottom Sheets: Definition and UX Guidelines](https://www.nngroup.com/articles/bottom-sheet/)

### 가격표

Pricing Table

분류: 업무 도구·SaaS / 랜딩·마케팅

플랜별 가격·기능을 비교해 선택하게 하는 섹션이다. 힉의 법칙(선택지 3~4개), 폰 레스토프 효과(추천 플랜 강조), 앵커링을 적용하며, 숨은 비용이나 비교 방해는 다크 패턴이 된다.

언제 쓰나: SaaS·구독 서비스의 가격 페이지에 쓴다.

어울리는 상황: 업무 도구·SaaS, 랜딩·마케팅

라벨 근거: when이 SaaS·구독 서비스의 가격 페이지를 든다.

구현 요령:

- 플랜은 3~4개로 제한하고 대상 사용자를 한 줄로 설명한다(개인·팀·기업)
- 추천 플랜 1개만 '가장 인기' 배지·색으로 강조한다
- 월/연 토글을 두고 연간 할인율을 명시하되, 표시 가격이 어느 주기인지 분명히 한다
- 기능 비교표는 차이가 나는 항목 중심으로, 상세는 펼침으로 둔다
- 세금·좌석당 과금 등 총비용을 숨기지 않는다
- FAQ와 '영업팀 문의' 경로를 함께 둔다

주의할 점:

- 연간 가격을 월 환산으로 크게 보여주며 연 결제를 숨기면 '통화 혼동'·숨은 비용 다크 패턴
- 플랜 간 비교를 어렵게 만드는 것은 비교 방해 다크 패턴

예시:

- [Linear Pricing](https://linear.app/pricing)
- [Figma Pricing](https://www.figma.com/pricing/)

출처:

- [Laws of UX — Hick's Law](https://lawsofux.com/hicks-law/)
- [Laws of UX — Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)
- [Deceptive Patterns — Comparison prevention](https://www.deceptive.design/types/comparison-prevention/)

### 랜딩 페이지 구조

Landing Page Structure (Hero, Social Proof, CTA)

분류: 랜딩·마케팅

방문자를 하나의 전환 목표로 이끄는 페이지 구성이다. 히어로(가치 제안 + 주 CTA) → 소셜 프루프(로고·후기·수치) → 기능/혜택 → 반론 처리(FAQ·가격) → 반복 CTA 순서가 일반적이다.

언제 쓰나: 제품 소개·캠페인·가입 유도 페이지에 쓴다. 정보 탐색형 콘텐츠 사이트에는 맞지 않는다.

어울리는 상황: 랜딩·마케팅

맞지 않는 상황: 콘텐츠·읽기

라벨 근거: when이 제품 소개·캠페인·가입 유도 페이지에 맞고 정보 탐색형 콘텐츠 사이트에는 맞지 않는다고 적었다.

구현 요령:

- 히어로: 무엇을·누구를 위해·왜 좋은지를 한 문장 헤드라인 + 보조 문장으로
- 주 CTA는 하나, 첫 화면(above the fold)에 둔다. 보조 CTA는 시각적으로 낮춘다
- 소셜 프루프는 구체적일수록 신뢰가 높다(실명 후기·고객 로고·검증 가능한 수치)
- 섹션은 기능 나열보다 사용자 혜택 중심으로 쓴다
- 긴 페이지는 섹션 끝마다 CTA를 반복한다
- 히어로 이미지는 LCP 요소가 되므로 최적화한다(LCP ≤2.5초)

주의할 점:

- 가짜 후기·가짜 사용자 수는 '가짜 소셜 프루프' 다크 패턴
- 히어로 슬라이더(캐러셀)는 주목도가 낮다

예시:

- [Stripe](https://stripe.com)
- [Linear](https://linear.app)

출처:

- [Deceptive Patterns — Fake social proof](https://www.deceptive.design/types/fake-social-proof/)
- [web.dev — Web Vitals](https://web.dev/articles/vitals)

### 대시보드 설계

Dashboard Design

분류: 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

핵심 지표를 한눈에 파악하고 이상을 발견해 행동으로 이어지게 하는 화면이다. 위계(가장 중요한 KPI 상단 좌측), 비교 맥락(전기 대비·목표 대비), 드릴다운이 핵심이다.

언제 쓰나: 운영 모니터링·분석·관리자 화면에 쓴다. 모든 데이터를 한 화면에 몰아넣는 '데이터 벽'은 피한다.

어울리는 상황: 대시보드·데이터, 업무 도구·SaaS, 정보 밀도 높음

라벨 근거: when이 운영 모니터링·분석·관리자 화면을 든다.

구현 요령:

- 상단에 KPI 타일 3~5개, 각 타일에 값 + 변화량 + 비교 기준을 표시한다
- F/Z 스캔을 고려해 가장 중요한 정보를 좌상단에 둔다
- 카드별 로딩은 스피너, 전체 초기 로딩은 스켈레톤을 쓴다(NN/g)
- 필터(기간·세그먼트)는 전역으로 한 곳에 두고 현재 적용값을 표시한다
- 빈 데이터·오류 상태를 카드 단위로 설계한다
- 색은 상태 의미(경고·정상)에 일관되게 쓰고 색 외 단서를 병행한다

주의할 점:

- 장식용 차트(3D·도넛 남발)는 정확한 비교를 방해한다

예시:

- [Vercel](https://vercel.com)

출처:

- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)
- [NN/g — Visual Hierarchy in UX](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### 데이터 시각화 기본

Data Visualization Basics

분류: 대시보드·데이터 / 금융·공공(신뢰)

데이터의 비교·추세·구성·분포를 정확하게 전달하도록 차트 유형과 인코딩을 고르는 기법이다. 길이·위치 인코딩(막대·선)이 면적·각도(파이)보다 정확히 읽힌다.

언제 쓰나: 대시보드·리포트·분석 화면에 쓴다.

어울리는 상황: 대시보드·데이터, 금융·공공(신뢰)

라벨 근거: when이 대시보드·리포트·분석 화면을 들고, 앱 유형 파일의 증권·가계부가 이 패턴을 쓴다.

구현 요령:

- 비교는 막대, 추세는 선, 구성은 누적 막대(파이는 5조각 이하로만), 분포는 히스토그램
- 막대 차트 y축은 0에서 시작한다
- 범례 대신 선 끝에 직접 레이블을 다는 것을 우선 고려한다
- 범주 색은 색각 이상에도 구분되게 고르고 패턴·레이블을 병행한다
- 툴팁에만 정보를 두지 말고 핵심 값은 화면에 보이게 한다
- 차트에 텍스트 대안(요약·데이터 테이블)을 제공한다

주의할 점:

- 색만으로 계열을 구분하면 WCAG 1.4.1 위반 위험

출처:

- [NN/g — Visual Hierarchy in UX](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### 데이터 테이블

Data Tables

분류: 대시보드·데이터 / 업무 도구·SaaS / 정보 밀도 높음

여러 속성을 가진 레코드를 행·열로 비교·스캔·조작하게 하는 컴포넌트다. 정렬·필터·고정 헤더·일괄 선택·밀도 조절이 핵심 기능이다.

언제 쓰나: 관리자 화면, 주문·사용자 목록, 비교가 필요한 데이터에 쓴다. 모바일에서는 카드 목록이나 핵심 열만 남기는 변형을 쓴다.

어울리는 상황: 대시보드·데이터, 업무 도구·SaaS, 정보 밀도 높음

라벨 근거: when이 관리자 화면·주문 목록·비교가 필요한 데이터를 든다.

구현 요령:

- 숫자는 오른쪽 정렬 + 고정폭 숫자(tabular-nums), 텍스트는 왼쪽 정렬
- 헤더 클릭 정렬과 현재 정렬 방향 표시, aria-sort 적용
- 긴 테이블은 헤더·첫 열을 고정(sticky)한다
- 행 밀도(조밀/기본/여유) 옵션을 제공한다
- 일괄 선택 시 선택 개수와 일괄 액션 바를 보여준다
- 의미 있는 table/th/scope 마크업을 쓴다(div 테이블 금지)

주의할 점:

- 열이 너무 많으면 가로 스크롤 — 열 표시/숨김 설정을 제공한다

예시:

- [GitHub](https://github.com)

출처:

- [Baymard — Allow Applying of Multiple Filter Values](https://baymard.com/blog/allow-applying-of-multiple-filter-values)

### 카드 UI

Cards

분류: 커머스 / 콘텐츠·읽기

이미지·제목·요약·액션을 하나의 경계 안에 묶어 이질적인 콘텐츠를 모듈로 보여주는 컴포넌트다. 공통 영역 원리로 그룹을 만들고 반응형 그리드에서 재배치가 쉽다.

언제 쓰나: 상품·기사·프로젝트처럼 이질적이고 훑어보는 콘텐츠에 쓴다. 정밀 비교가 필요한 동질적 데이터에는 테이블·리스트가 낫다.

어울리는 상황: 커머스, 콘텐츠·읽기

맞지 않는 상황: 대시보드·데이터

라벨 근거: when이 상품·기사처럼 훑어보는 콘텐츠에 맞고 정밀 비교가 필요한 동질적 데이터에는 테이블이 낫다고 적었다.

구현 요령:

- 카드 전체를 하나의 링크로 만들되 내부 보조 액션과 충돌하지 않게 처리한다
- 카드 높이·이미지 비율을 통일해 그리드 리듬을 만든다
- 제목을 가장 강하게, 메타 정보를 약하게 위계화한다
- 카드 안의 카드(중첩)는 피한다
- CSS Grid auto-fill/minmax로 열 수를 자동 조절한다

주의할 점:

- 카드에 정보를 과하게 넣으면 훑어보기 어려워진다

예시:

- [Airbnb](https://www.airbnb.com)

출처:

- [Laws of UX — Law of Common Region](https://lawsofux.com/law-of-common-region/)

### 알림: 토스트·배너·인라인

Notifications: Toast, Banner, Inline

분류: WCAG 2.1 4.1.3 Status Messages / 모든 유형

시스템 메시지의 중요도와 지속성에 맞춰 표시 형식을 고르는 패턴이다. 짧은 확인은 토스트(스낵바), 지속적 상태·경고는 배너, 특정 요소 관련은 인라인, 치명적 결정은 모달을 쓴다.

언제 쓰나: 저장 완료·실행 취소 제공은 토스트, 서비스 장애·구독 만료는 배너, 필드 오류는 인라인에 쓴다. 중요한 정보를 자동으로 사라지는 토스트에만 두지 않는다.

어울리는 상황: 모든 유형

라벨 근거: when이 저장 완료·서비스 장애·필드 오류 등 모든 시스템 메시지를 든다.

구현 요령:

- 토스트는 짧은 문장 + 최대 1개 액션(실행 취소), 자동 닫힘 시간은 읽기에 충분하게
- 토스트·상태 메시지는 role="status"(aria-live=polite)로 스크린리더에 전달한다(WCAG 4.1.3)
- 에러 성격 토스트는 자동으로 사라지지 않게 하거나 다른 곳에 기록을 남긴다
- 배너는 닫을 수 있게 하되 해결 전까지 중요한 경고는 유지한다
- 푸시 알림은 사용자가 가치를 이해한 시점에 권한을 요청한다

주의할 점:

- 알림 남발은 잔소리(nagging) 다크 패턴이며 알림 피로로 전부 꺼버리게 만든다

예시:

- [Gmail(실행 취소 토스트)](https://mail.google.com)

출처:

- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)
- [Deceptive Patterns — Nagging](https://www.deceptive.design/types/nagging/)

### 설정 화면

Settings Screen

분류: 모든 유형

사용자가 앱 동작·계정·개인정보·알림을 조정하는 화면이다. 그룹핑·검색·즉시 적용 여부의 일관성이 핵심이다.

언제 쓰나: 옵션이 5개 이상인 모든 앱에 쓴다. 자주 바꾸는 설정은 설정 화면이 아니라 사용 맥락에 둔다.

어울리는 상황: 모든 유형

라벨 근거: when이 옵션이 5개 이상인 모든 앱에 쓴다고 적었다.

구현 요령:

- 설정을 카테고리(계정·알림·개인정보·표시)로 묶고, 많으면 설정 내 검색을 제공한다
- 토글은 즉시 적용, 폼형 설정은 저장 버튼 — 한 화면에서 섞지 않는다
- 각 설정에 결과를 설명하는 한 줄 보조 문구를 붙인다
- 위험한 설정(계정 삭제)은 별도 '위험 구역'에 확인 절차와 함께 둔다
- 기본값이 무엇인지 알 수 있게 하고 '기본값으로 복원'을 제공한다

주의할 점:

- 개인정보 보호 옵션을 깊이 숨기는 것은 방해(obstruction) 다크 패턴

예시:

- [GitHub Settings](https://github.com/settings)

출처:

- [Deceptive Patterns — Obstruction](https://www.deceptive.design/types/obstruction/)
- [NN/g — Mobile-App Onboarding (customization belongs in settings)](https://www.nngroup.com/articles/mobile-app-onboarding/)

### 로딩 상태: 스켈레톤·스피너·진행률

Loading States: Skeleton, Spinner, Progress Bar

분류: 모든 유형

대기 시간에 맞는 로딩 표시를 고르는 패턴이다. NN/g 기준 1초 미만은 표시하지 않고, 10초 미만은 스켈레톤(전체 페이지)·스피너(단일 모듈), 10초 이상은 진행률 막대와 예상 시간을 쓴다.

언제 쓰나: 데이터를 불러오는 모든 화면에 쓴다. 업로드·변환 같은 프로세스에는 스켈레톤이 아니라 진행률을 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 데이터를 불러오는 모든 화면에 쓴다고 적었다.

구현 요령:

- <1초: 로딩 표시 생략(깜빡임 방지)
- 전체 페이지 로딩: 실제 레이아웃을 닮은 스켈레톤
- 카드·비디오 등 단일 모듈: 스피너
- >10초: 진행률 막대 + 남은 시간 추정
- 헤더·푸터만 보이는 '프레임' 스켈레톤은 고장으로 오인되므로 피한다
- 스켈레톤과 실제 콘텐츠 크기를 맞춰 CLS를 막는다

주의할 점:

- 스켈레톤은 성능 최적화를 대신하지 않는다

예시:

- [YouTube](https://www.youtube.com)

출처:

- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)
- [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

### 실행 취소(Undo) 우선 설계

Undo over Confirmation

분류: 업무 도구·SaaS / 반복 사용(숙련)

파괴적이지만 되돌릴 수 있는 작업에는 '정말 삭제할까요?' 확인 대화상자 대신 즉시 실행 후 실행 취소를 제공하는 패턴이다. 습관적으로 '확인'을 누르는 확인 피로를 피하고 흐름을 끊지 않는다.

언제 쓰나: 메일 삭제·보관, 항목 이동, 일괄 편집처럼 복구 가능한 작업에 쓴다. 되돌릴 수 없는 작업(계정 삭제·결제)은 확인 단계 + 이름 입력 같은 강한 확인을 쓴다.

어울리는 상황: 업무 도구·SaaS, 반복 사용(숙련)

라벨 근거: when이 메일 보관·항목 이동·일괄 편집처럼 반복되는 복구 가능한 작업을 들고, 앱 유형 파일의 관리자·문서 편집기·이메일이 이 패턴을 쓴다.

구현 요령:

- 토스트에 '실행 취소' 액션을 5~10초 노출한다
- 실제 삭제는 지연 처리하거나 휴지통에 보관한다
- 되돌릴 수 없는 작업은 결과를 구체적으로 적은 확인(무엇이 몇 개 사라지는지)을 쓴다
- 단축키(⌘Z/Ctrl+Z) 실행 취소를 지원한다

주의할 점:

- 실행 취소 토스트가 너무 빨리 사라지면 키보드·스크린리더 사용자가 놓친다

예시:

- [Gmail](https://mail.google.com)

출처:

- [NN/g — 10 Usability Heuristics (#3 User Control and Freedom, #5 Error Prevention)](https://www.nngroup.com/articles/ten-usability-heuristics/)


## 모바일 앱 설계 (8개)

### 엄지 영역 설계

Thumb Zone Design

분류: 모바일 앱 / 터치 우선

한 손으로 폰을 쥘 때 엄지가 편하게 닿는 화면 하단·중앙 영역에 주요 조작을 배치하는 기법이다. 대화면 폰에서 상단 모서리는 닿기 어려워 피츠의 법칙 비용이 커진다.

언제 쓰나: 모바일 앱·모바일 웹의 주요 액션·내비 배치에 쓴다. 실수로 누르면 안 되는 파괴적 액션은 일부러 덜 닿는 곳에 둘 수 있다.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 모바일 앱·모바일 웹의 주요 액션 배치를 든다.

구현 요령:

- 주 내비는 하단 탭바, 주 액션은 하단 고정 버튼·FAB로 둔다
- 검색·필터·작성 같은 빈번한 조작을 하단으로 내리는 것을 검토한다(예: 하단 주소창 브라우저)
- 상단에는 읽기 위주 정보와 드문 조작(설정)을 둔다
- 하단 고정 요소는 홈 인디케이터·제스처 영역(safe area)을 침범하지 않게 env(safe-area-inset-bottom)을 반영한다

주의할 점:

- 하단에 모든 것을 몰면 오탭이 늘어난다 — 간격 유지
- 왼손잡이·양손 사용도 고려한다

예시:

- [Safari on iOS (하단 주소창)](https://www.apple.com/safari/)

출처:

- [Laws of UX — Fitts's Law](https://lawsofux.com/fittss-law/)
- [NN/g — Bottom Sheets](https://www.nngroup.com/articles/bottom-sheet/)

### 터치 타깃 크기

Touch Target Size

분류: WCAG 2.2 SC 2.5.8(AA, 2023) / 터치 우선 / 모바일 앱

손가락으로 정확히 누를 수 있는 최소 크기와 간격 기준이다. Apple은 44×44pt, Google/Material은 48×48dp(간격 8dp), WCAG 2.2 AA는 24×24 CSS px(또는 충분한 간격), AAA는 44×44 CSS px를 요구한다.

언제 쓰나: 모든 터치 인터페이스의 버튼·아이콘·링크·체크박스에 적용한다. 문장 안 인라인 링크는 WCAG 예외다.

어울리는 상황: 터치 우선, 모바일 앱

라벨 근거: when이 모든 터치 인터페이스에 적용한다고 적었다.

구현 요령:

- 시각 아이콘이 24dp여도 패딩을 포함한 터치 영역은 48dp로 만든다
- 작은 타깃끼리는 24px 원이 겹치지 않을 만큼 간격을 둔다(WCAG 2.5.8 간격 예외)
- 웹은 최소 24×24, 가능하면 44×44 CSS px를 목표로 한다
- axe·Lighthouse로 target-size 위반을 자동 점검한다

주의할 점:

- pt/dp/CSS px는 서로 다른 단위다 — 플랫폼별로 환산하지 말고 각 기준을 따른다

출처:

- [Apple Developer — UI Design Dos and Don'ts](https://developer.apple.com/design/tips)
- [Google — Touch target size (Android Accessibility Help)](https://support.google.com/accessibility/android/answer/7101858)
- [W3C — Understanding SC 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [Material Design — Applying density](https://material.io/design/layout/applying-density.html)

### iOS HIG vs Material 3 플랫폼 관례

Platform Conventions: Apple HIG vs Material Design 3

분류: iOS 26 Liquid Glass(2025) · M3 Expressive(2025) / 모바일 앱

같은 앱이라도 플랫폼마다 사용자가 기대하는 내비·제스처·컴포넌트가 다르다. iOS는 하단 탭바·좌상단 뒤로·엣지 스와이프 뒤로·시트가 기본이고, Android(M3)는 시스템 백 제스처·내비 바/레일·FAB·Top app bar가 기본이다.

언제 쓰나: 네이티브 또는 크로스플랫폼 앱을 설계할 때 처음부터 고려한다. 브랜드 일관성을 이유로 플랫폼 기본 동작을 덮어쓰지 않는다.

어울리는 상황: 모바일 앱

라벨 근거: when이 네이티브·크로스플랫폼 앱 설계를 든다.

구현 요령:

- 뒤로: iOS는 내비 바 좌상단 뒤로 버튼 + 좌측 엣지 스와이프, Android는 시스템 백(예측형 뒤로 애니메이션)을 지원한다
- 주 액션: Android는 FAB가 관례, iOS는 내비 바/툴바 버튼이 관례
- 타이포·아이콘: iOS는 SF Pro/SF Symbols, Android는 Roboto/Material Symbols 계열을 기본으로 고려한다
- 날짜 선택기·스위치·알림 권한 같은 시스템 컨트롤은 네이티브를 쓴다
- iOS 26은 Liquid Glass(반투명 떠 있는 바), M3는 Expressive(2025) 업데이트로 표현이 바뀌었다 — 최신 가이드를 확인한다

주의할 점:

- 한 플랫폼 디자인을 다른 플랫폼에 그대로 이식하면 낯설게 느껴진다(Android에 iOS식 뒤로 버튼 등)

출처:

- [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- [Material Design 3 — Navigation bar](https://m3.material.io/components/navigation-bar/guidelines)
- [Laws of UX — Jakob's Law](https://lawsofux.com/jakobs-law/)

### 바텀 시트

Bottom Sheet

분류: 모바일 앱 / 터치 우선

화면 하단에서 올라오는 표면으로 보조 콘텐츠·옵션·짧은 과업을 현재 맥락을 유지한 채 보여준다. 배경을 막는 모달 시트와 배경과 함께 조작 가능한 비모달 시트가 있다.

언제 쓰나: 공유 시트, 필터, 지도 위 장소 상세, 짧은 선택에 쓴다. 상품 상세처럼 원래 페이지여야 할 흐름을 시트로 대체하지 않는다. 길고 복잡한 콘텐츠도 피한다.

어울리는 상황: 모바일 앱, 터치 우선

라벨 근거: when이 공유 시트·필터·지도 위 장소 상세를 든다.

구현 요령:

- 그랩 핸들만 믿지 말고 상단에 보이는 닫기(X) 버튼을 둔다
- 확장된 시트는 페이지처럼 보이므로 뒤로 버튼/제스처로 닫히게 한다
- 시트를 여러 겹 쌓지 않는다
- 중간/최대 높이 같은 디텐트(detent)를 두고 키보드가 올라와도 입력이 가려지지 않게 한다
- 모달 시트는 스크림으로 배경을 어둡게 하고 포커스를 시트 안에 가둔다

주의할 점:

- 아래로 스와이프 닫기는 시스템 알림 센터 제스처와 충돌할 수 있다

예시:

- [Google Maps](https://www.google.com/maps)

출처:

- [NN/g — Bottom Sheets: Definition and UX Guidelines](https://www.nngroup.com/articles/bottom-sheet/)

### OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드

OS Surfaces: Widgets, Live Activities, Dynamic Island

분류: iOS 16.1+ Live Activities · iPhone 14 Pro+ Dynamic Island / 모바일 앱 / 예약·거래 흐름

앱을 열지 않고도 홈 화면·잠금 화면·다이내믹 아일랜드·알림에서 핵심 정보를 보거나 간단히 조작하게 하는 시스템 표면이다. 배달 진행·스포츠 점수·타이머처럼 시간에 민감한 정보에 적합하다.

언제 쓰나: 진행 상황이 몇 분~몇 시간 이어지는 작업(배달·승차·경기·운동), 자주 확인하는 정보(날씨·일정)에 쓴다. 광고·일반 홍보용으로 쓰지 않는다.

어울리는 상황: 모바일 앱, 예약·거래 흐름

라벨 근거: when이 배달·승차·경기 같은 진행 상황 추적을 든다.

구현 요령:

- 한눈에(glanceable) 읽히게 가장 중요한 1~2개 값만 크게 보여준다
- 라이브 액티비티는 시작·진행·종료 상태를 모두 설계하고 끝나면 정리한다
- 다이내믹 아일랜드는 축소(compact)/최소(minimal)/확장(expanded) 표현을 각각 설계한다
- 위젯 탭은 관련 앱 화면으로 딥링크한다
- Android는 홈 화면 위젯(Glance)·진행 중 알림으로 유사 경험을 만든다

주의할 점:

- 불필요한 업데이트는 배터리와 주의를 소모한다

예시:

- [Uber (실시간 승차 현황)](https://www.uber.com)

출처:

- [Apple HIG — Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities)

### 푸시 알림과 권한 요청 타이밍

Push Notifications & Permission Priming

분류: 모바일 앱 / 처음 쓰는 사용자

알림·위치·카메라 권한을 앱 첫 실행에 몰아서 묻지 않고, 사용자가 그 기능의 가치를 이해한 순간에 맥락과 함께 요청하는 기법이다. 시스템 권한 대화상자는 거절하면 다시 띄우기 어렵다.

언제 쓰나: 권한이 필요한 모든 모바일 앱·PWA에 쓴다.

어울리는 상황: 모바일 앱, 처음 쓰는 사용자

라벨 근거: when이 권한이 필요한 모바일 앱·PWA를 들고 summary가 첫 실행에 몰아 묻지 말라고 적었다.

구현 요령:

- 기능을 쓰려는 순간에 요청한다(사진 첨부 누를 때 카메라 권한)
- 시스템 대화상자 전에 왜 필요한지 설명하는 사전 화면(프라이밍)을 보여줄 수 있다
- 거절 시에도 앱의 핵심 기능은 동작하게 하고, 설정에서 다시 켜는 방법을 안내한다
- 알림은 유형별로 사용자가 끄고 켤 수 있게 한다
- 마케팅성 알림을 남발하지 않는다

주의할 점:

- 프라이밍 화면에서 '나중에'를 눌러도 반복 요청하면 잔소리(nagging) 다크 패턴

출처:

- [NN/g — Mobile-App Onboarding](https://www.nngroup.com/articles/mobile-app-onboarding/)
- [Deceptive Patterns — Nagging](https://www.deceptive.design/types/nagging/)

### 제스처 설계와 대체 조작

Gesture Design & Alternatives

분류: WCAG 2.2 SC 2.5.7 Dragging Movements(AA) / 터치 우선 / 모바일 앱

스와이프·길게 누르기·핀치 같은 제스처는 빠르지만 보이지 않아 발견성이 낮다. 제스처에는 항상 보이는 대체 조작을 함께 제공해야 하며, WCAG 2.2는 드래그 기능에 단일 포인터 대안을 요구한다.

언제 쓰나: 목록 항목 스와이프 액션, 카드 드래그 정렬, 지도 조작 등에 쓴다. 핵심 기능을 제스처로만 제공하는 것은 피한다.

어울리는 상황: 터치 우선, 모바일 앱

라벨 근거: summary가 스와이프·핀치 같은 터치 제스처의 대체 조작을 다룬다.

구현 요령:

- 스와이프 삭제에는 편집 모드나 메뉴의 삭제 버튼을 함께 둔다
- 드래그 정렬에는 위/아래 이동 버튼 대안을 둔다(WCAG 2.5.7)
- 다중 손가락·경로 기반 제스처는 단일 탭 대안을 둔다(WCAG 2.5.1)
- OS 시스템 제스처(엣지 스와이프 뒤로, 하단 홈 스와이프)와 충돌하지 않게 한다
- 부분 노출(peek)·힌트 애니메이션으로 제스처를 발견하게 한다

주의할 점:

- 사용자는 제스처 튜토리얼을 잊는다 — 보이는 대안이 우선

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [NN/g — Bottom Sheets (gesture conflicts)](https://www.nngroup.com/articles/bottom-sheet/)

### 크로스플랫폼 일관성

Cross-Platform Consistency

분류: 모바일 앱

웹·iOS·Android에서 같은 제품으로 인식되게 하면서도 각 플랫폼 관례를 존중하는 균형 전략이다. 브랜드·정보구조·용어·핵심 흐름은 통일하고, 내비·컨트롤·제스처는 플랫폼에 맞춘다.

언제 쓰나: 여러 플랫폼에 출시하는 제품, React Native·Flutter 같은 크로스플랫폼 프레임워크를 쓰는 팀에 쓴다.

어울리는 상황: 모바일 앱

라벨 근거: when이 여러 플랫폼에 출시하는 제품과 크로스플랫폼 프레임워크를 든다.

구현 요령:

- 공통: 브랜드 컬러·타이포 스케일 토큰·아이콘 의미·용어·IA
- 플랫폼별: 뒤로 동작, 시스템 컨트롤, 알림·공유 시트, 기본 폰트
- 디자인 토큰을 단일 소스로 두고 플랫폼별 포맷(CSS 변수·Swift·Kotlin)으로 변환한다
- 창 크기 클래스로 폰·태블릿·데스크톱 레이아웃을 같은 규칙으로 적응시킨다

주의할 점:

- '어디서나 똑같이'는 모든 플랫폼에서 조금씩 어색한 결과가 된다

출처:

- [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/)
- [Android Developers — Use window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)


## 접근성 (8개)

### WCAG 2.2 핵심(POUR)

WCAG 2.2 Essentials

분류: WCAG 2.2 W3C 권고 2023-10 / 모든 유형

WCAG는 인식·운용·이해·견고성(POUR) 4원칙의 웹 접근성 국제 표준이다. 2.2(2023)는 9개 성공기준을 추가하고 4.1.1 Parsing을 삭제했으며, 법적 요구 수준은 대개 AA다.

언제 쓰나: 모든 웹·앱 제품의 기본 기준으로 쓴다. 유럽 접근성법(EAA, 2025 시행)·미국 ADA 소송 대응에도 AA가 사실상 기준이다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 웹·앱 제품의 기준선이라고 적었다.

구현 요령:

- 2.2 신규 AA: 2.4.11 포커스 가려지지 않음(최소), 2.5.7 드래그 동작 대안, 2.5.8 타깃 크기 24×24
- 2.2 신규 A: 3.2.6 일관된 도움말 위치, 3.3.7 중복 입력 방지
- 2.2 신규 AA: 3.3.8 접근 가능한 인증(인지 테스트만 요구 금지)
- 자동 검사(axe·Lighthouse)는 일부만 잡으므로 키보드·스크린리더 수동 점검을 병행한다

주의할 점:

- 자동 검사 점수 100이 적합성을 의미하지 않는다

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### 색 대비

Color Contrast

분류: WCAG 2.x SC 1.4.3 / 1.4.11 / 모든 유형

텍스트와 배경의 명도 대비 기준이다. WCAG AA는 일반 텍스트 4.5:1, 큰 텍스트(18pt≈24px 이상 또는 14pt≈18.5px 굵게) 3:1, UI 컴포넌트·그래픽 3:1(1.4.11)을 요구한다.

언제 쓰나: 모든 텍스트·아이콘·입력 테두리·포커스 표시·차트에 적용한다. 브랜드 색이 기준에 못 미치면 텍스트용 어두운 변형 토큰을 만든다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 텍스트·아이콘·차트에 적용한다고 적었다.

구현 요령:

- 본문 4.5:1, 큰 텍스트 3:1, 비텍스트 UI 3:1
- 비율은 반올림하지 않는다(4.499:1은 실패)
- 다크 모드·호버·비활성 상태 등 모든 상태 조합을 검사한다
- 이미지 위 텍스트는 오버레이로 대비를 확보한다
- 색만으로 정보를 전달하지 않는다(1.4.1) — 아이콘·텍스트 병행

주의할 점:

- 플레이스홀더 기본 회색은 대비 미달인 경우가 많다
- APCA는 WCAG 3 후보 방식으로 아직 표준이 아니다

출처:

- [W3C — Understanding SC 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

### 포커스 관리와 포커스 표시

Focus Management & Visible Focus

분류: WCAG 2.2 SC 2.4.11(AA) · 2.4.13(AAA) / 모든 유형

키보드 사용자가 현재 위치를 항상 볼 수 있게 포커스 표시를 보장하고, 모달·페이지 전환·동적 콘텐츠에서 포커스를 논리적으로 이동시키는 기법이다. WCAG 2.2는 포커스된 요소가 고정 헤더 등에 완전히 가려지지 않을 것을 요구한다.

언제 쓰나: 모든 인터랙티브 UI, 특히 SPA 라우팅·모달·드롭다운·토스트·무한 스크롤에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 인터랙티브 UI에 적용한다고 적었다.

구현 요령:

- outline을 제거하지 말고 :focus-visible로 키보드 포커스만 강조한다
- 포커스 표시는 3:1 대비, 2px 이상 테두리를 목표로 한다(2.4.13 AAA 기준 참고)
- 모달 열기: 포커스를 내부로 이동·트랩, 닫기: 트리거로 복귀
- SPA 페이지 전환 시 새 페이지 제목(h1)으로 포커스를 옮긴다
- sticky 헤더/푸터가 포커스 요소를 가리지 않게 scroll-padding을 설정한다(2.4.11)

주의할 점:

- tabindex 양수 값으로 순서를 강제하지 않는다

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### 키보드 접근성

Keyboard Accessibility

분류: WCAG 2.1.1 / 모든 유형

마우스 없이 키보드만으로 모든 기능을 쓸 수 있게 하는 기본 요구사항이다(WCAG 2.1.1). 스크린리더·스위치 기기·파워 유저 모두에게 필요하다.

언제 쓰나: 모든 인터랙티브 요소에 적용한다. 커스텀 위젯(탭·콤보박스·메뉴)은 WAI-ARIA APG의 키 조작 관례를 따른다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 인터랙티브 요소에 적용한다고 적었다.

구현 요령:

- 버튼은 <button>, 링크는 <a href> 네이티브 요소를 쓴다(div 클릭 금지)
- Tab 순서는 시각 순서와 일치시킨다
- '본문으로 건너뛰기' 링크를 제공한다
- 탭/메뉴/리스트박스는 화살표 키 이동, Enter/Space 실행, Esc 닫기를 지원한다
- 키보드 트랩이 없게 한다(모달은 의도된 트랩 + Esc 탈출)

주의할 점:

- hover로만 열리는 메뉴는 키보드 사용자를 배제한다

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [NN/g — Mega Menus (accessibility notes)](https://www.nngroup.com/articles/mega-menus-work-well/)

### 스크린리더 대응과 시맨틱 마크업

Screen Reader Support & Semantic HTML

분류: 모든 유형

스크린리더가 구조와 상태를 정확히 읽도록 시맨틱 HTML, 랜드마크, 레이블, 대체 텍스트, 라이브 리전을 쓰는 기법이다. 'ARIA를 쓰지 않는 것이 가장 좋은 ARIA'라는 원칙대로 네이티브 요소를 우선한다.

언제 쓰나: 모든 화면에 적용한다. 특히 폼·에러·동적 업데이트·아이콘 버튼에서 중요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 화면에 적용한다고 적었다.

구현 요령:

- header/nav/main/footer 랜드마크와 h1~h6 순서를 지킨다
- 아이콘 전용 버튼에 aria-label, 장식 이미지는 alt=""
- 폼 입력은 <label for>로 연결하고 오류는 aria-describedby로 연결한다
- 비동기 결과·토스트는 aria-live 영역으로 알린다
- VoiceOver(iOS/macOS)·TalkBack(Android)·NVDA로 실제 낭독을 들어본다

주의할 점:

- 플레이스홀더는 모든 스크린리더가 읽지 않는다

출처:

- [GOV.UK Design System — Text input (placeholder & screen readers)](https://design-system.service.gov.uk/components/text-input/)
- [GOV.UK Design System — Error summary](https://design-system.service.gov.uk/components/error-summary)

### 모션 감소 대응

Reduced Motion

분류: CSS Media Queries Level 5 · Baseline 2020 / 모든 유형

OS의 '동작 줄이기' 설정을 prefers-reduced-motion 미디어 쿼리로 감지해 패럴랙스 스크롤·확대·회전 같은 비본질적 모션을 제거하거나 페이드로 대체하는 기법이다. 전정기관 장애 사용자의 어지럼·메스꺼움을 막는다.

언제 쓰나: 페이지 전환, 패럴랙스, 자동 재생 애니메이션, 큰 스케일 변화가 있는 모든 UI에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 큰 모션이 있는 모든 UI에 적용한다고 적었다.

구현 요령:

- @media (prefers-reduced-motion: reduce)에서 이동·확대 애니메이션을 페이드/즉시 전환으로 바꾼다
- 5초 이상 자동 재생 움직임에는 일시정지 컨트롤을 준다(WCAG 2.2.2)
- 초당 3회 이상 번쩍임을 피한다(2.3.1)
- 모션을 '끄는' 것이 아니라 의미 전달에 필요한 최소 피드백은 남긴다
- iOS·Android 네이티브도 각각 Reduce Motion·애니메이션 제거 설정을 존중한다

주의할 점:

- 인터랙션으로 촉발되는 모션도 끌 수 있어야 한다(2.3.3 AAA)

출처:

- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

### 접근 가능한 폼과 인증

Accessible Forms & Authentication

분류: WCAG 2.2 SC 3.3.7·3.3.8 / 예약·거래 흐름 / 금융·공공(신뢰)

레이블 연결, 오류 식별, 자동완성 목적, 중복 입력 방지, 인지 테스트 없는 인증을 갖춘 폼이다. WCAG 2.2의 3.3.7·3.3.8이 다단계 흐름과 로그인을 직접 겨냥한다.

언제 쓰나: 가입·로그인·결제·신청 폼 전부에 적용한다.

어울리는 상황: 예약·거래 흐름, 금융·공공(신뢰)

라벨 근거: when이 가입·로그인·결제·신청 폼을 들고, 앱 유형 파일의 은행·정부 민원이 이 패턴을 쓴다.

구현 요령:

- autocomplete 토큰으로 입력 목적을 명시한다(1.3.5)
- 같은 과정에서 이미 입력한 정보는 자동 채우거나 선택하게 한다(3.3.7)
- 비밀번호 붙여넣기·비밀번호 관리자 허용, CAPTCHA 대안 제공(3.3.8)
- 오류는 텍스트로 식별하고 수정 제안을 준다(3.3.1·3.3.3)
- 도움말·문의 링크는 페이지마다 같은 위치에 둔다(3.2.6)

주의할 점:

- 시간 제한이 있으면 연장 옵션을 준다(2.2.1)

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [GOV.UK Design System — Text input](https://design-system.service.gov.uk/components/text-input/)

### 텍스트 크기 조절과 반응형 리플로

Text Resize & Reflow

분류: WCAG 2.1 SC 1.4.10 Reflow / 모든 유형

사용자가 글자를 200%까지 키우거나 320 CSS px 폭(400% 확대 상당)에서 봐도 가로 스크롤 없이 콘텐츠가 재배치되게 하는 요구사항이다(WCAG 1.4.4·1.4.10). 네이티브 앱의 Dynamic Type·글꼴 크기 설정도 같은 맥락이다.

언제 쓰나: 모든 반응형 웹과 앱에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 반응형 웹과 앱에 적용한다고 적었다.

구현 요령:

- 글자 크기를 rem 단위로 지정하고 고정 높이 컨테이너를 피한다
- 320px 폭에서 가로 스크롤 없이 한 열로 리플로되는지 확인한다
- 줄 간격 1.5배·문단 간격 2배 등 사용자 텍스트 간격 변경에도 잘리지 않게 한다(1.4.12)
- iOS Dynamic Type·Android 글꼴 크기 최대값에서 레이아웃을 테스트한다

주의할 점:

- viewport에 user-scalable=no를 넣어 확대를 막지 않는다

출처:

- [W3C WAI — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)


## 디자인 시스템·토큰 (8개)

### 디자인 토큰(W3C DTCG)

Design Tokens (W3C DTCG Format)

분류: DTCG Format 2025.10 (2025-10-28) / 모든 유형

색·간격·타이포·그림자 같은 디자인 결정을 이름 붙은 플랫폼 독립 데이터로 저장하는 방식이다. W3C 디자인 토큰 커뮤니티 그룹이 2025-10-28 첫 안정판 포맷(2025.10)을 발표해 도구 간 교환 표준이 생겼다.

언제 쓰나: 디자인 시스템이 있거나 웹·iOS·Android 등 여러 플랫폼에 같은 스타일을 배포할 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 디자인 시스템이나 여러 플랫폼 배포 전반을 든다.

구현 요령:

- JSON 파일에 $value·$type·$description으로 토큰을 정의한다
- 참조(alias)로 3계층을 만든다: 원시(primitive: blue-600) → 의미(semantic: color-action-primary) → 컴포넌트(button-bg)
- 컴포넌트는 의미 토큰만 참조하게 해 테마 교체를 쉽게 한다
- 라이트/다크·브랜드 같은 맥락은 Resolver 모듈(2025.10)로 다룬다
- Style Dictionary 등 변환 도구로 CSS 변수·Swift·Kotlin 코드를 생성한다

주의할 점:

- DTCG는 W3C 커뮤니티 그룹 보고서로 W3C 표준 트랙(권고안)은 아니다
- 원시 토큰을 컴포넌트에서 직접 쓰면 테마 전환이 깨진다

출처:

- [W3C DTCG — Design Tokens specification reaches first stable version](https://w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)
- [Design Tokens Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/)
- [Design Tokens Resolver Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/)

### 아토믹 디자인

Atomic Design

분류: Brad Frost, 2013/2016 / 모든 유형

브래드 프로스트가 화학에서 빌려온 방법론으로, UI를 원자(버튼·입력) → 분자(검색 폼) → 유기체(헤더) → 템플릿(페이지 골격) → 페이지(실제 콘텐츠)의 5단계로 사고한다. 선형 절차가 아니라 전체와 부분을 오가는 멘탈 모델이다.

언제 쓰나: 컴포넌트 라이브러리를 구조화하거나 디자인-개발 간 공통 어휘가 필요할 때 쓴다. 분류 자체에 집착하면 '이건 분자냐 유기체냐' 논쟁으로 시간을 낭비한다.

어울리는 상황: 모든 유형

라벨 근거: when이 컴포넌트 라이브러리 구조화 전반을 든다.

구현 요령:

- 원자는 더 쪼개면 기능을 잃는 최소 단위로 정의한다
- 분자는 한 가지 일을 하는 단순 조합으로 재사용·테스트하기 쉽게
- 템플릿 단계에서 콘텐츠 구조를, 페이지 단계에서 실제 콘텐츠 변형(긴 이름·빈 값)을 검증한다
- 팀 사정에 맞게 단계 이름을 바꿔도 된다(예: primitives/components/patterns)

주의할 점:

- 분류 체계가 목표가 되면 안 된다 — 재사용성이 목표

출처:

- [Brad Frost — Atomic Design, Chapter 2](https://atomicdesign.bradfrost.com/chapter-2/)

### 컴포넌트 변형과 상태

Component Variants & States

분류: 모든 유형

하나의 컴포넌트를 크기·강조도(primary/secondary/tertiary)·의도(위험·성공) 변형과 기본·호버·포커스·누름·비활성·로딩·오류 상태의 조합으로 체계화하는 기법이다. 빠진 상태는 구현 단계에서 제각각 만들어진다.

언제 쓰나: 버튼·입력·체크박스·탭 등 모든 재사용 컴포넌트를 정의할 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 재사용 컴포넌트를 정의할 때 쓴다고 적었다.

구현 요령:

- 상태 매트릭스를 만든다: default / hover / focus-visible / active / disabled / loading / error / selected
- 변형 축을 직교적으로 정의한다(size × variant × state) — 축이 늘수록 조합이 폭발하므로 필요한 것만
- 비활성 버튼 대신 활성 상태 + 클릭 시 이유 설명을 우선 검토한다
- 로딩 상태는 너비가 변하지 않게 설계한다
- Figma 컴포넌트 속성(variant·boolean·instance swap)과 코드 props 이름을 일치시킨다

주의할 점:

- disabled 상태는 대비 기준 예외지만 왜 비활성인지 알 수 없게 만든다

출처:

- [Brad Frost — Atomic Design, Chapter 2](https://atomicdesign.bradfrost.com/chapter-2/)
- [NN/g — 10 Usability Heuristics (#1 Visibility of System Status)](https://www.nngroup.com/articles/ten-usability-heuristics/)

### Figma 변수와 모드

Figma Variables & Modes

분류: Figma Variables 2023~ / 모든 유형

Figma 변수는 색·숫자·문자열·불리언 값을 저장해 디자인 속성에 연결하는 기능이고, 모드는 한 변수에 맥락별(라이트/다크, 브랜드, 밀도) 값을 두어 한 번에 전환하게 한다. 디자인 파일에서 토큰 체계를 구현하는 표준 수단이 됐다.

언제 쓰나: 테마·다국어·반응형 값을 디자인에서 미리 검증하거나, 코드의 디자인 토큰과 동기화할 때 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 테마·반응형 값 검증과 토큰 동기화 전반을 든다.

구현 요령:

- 컬렉션을 원시(Primitives)와 의미(Semantic)로 나누고 의미 변수가 원시 변수를 참조하게 한다
- 라이트/다크를 같은 컬렉션의 모드로 정의해 프레임 단위로 전환한다
- 멀티 브랜드는 컬렉션 확장(extend)으로 관리한다
- 변수 이름을 코드 토큰 이름과 1:1로 맞추고, DTCG JSON으로 내보내는 파이프라인을 만든다
- 프로토타입에서 변수·표현식으로 상태 로직을 흉내 낸다

주의할 점:

- 변수와 스타일을 혼용하면 소스가 둘이 된다 — 역할을 정한다

예시:

- [Figma](https://www.figma.com)

출처:

- [Figma Help — Guide to variables in Figma](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)

### 오토 레이아웃(코드와 같은 레이아웃 모델)

Auto Layout (Flexbox-like Layout in Design Tools)

분류: 모든 유형

Figma 오토 레이아웃처럼 방향·간격·패딩·정렬·크기 규칙(고정/내용 맞춤/채우기)으로 프레임을 구성해, CSS Flexbox·Grid와 같은 사고방식으로 디자인하는 기법이다. 콘텐츠가 바뀌어도 레이아웃이 스스로 재배치되어 핸드오프 오차가 줄어든다.

언제 쓰나: 모든 컴포넌트와 반응형 화면 설계에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 컴포넌트와 반응형 화면 설계에 쓴다고 적었다.

구현 요령:

- 간격·패딩 값을 스페이싱 토큰/변수에 연결한다
- Hug(내용 맞춤)/Fill(채우기)/Fixed를 CSS의 fit-content/flex:1/고정 폭에 대응시킨다
- 긴 텍스트·다국어·빈 값으로 컴포넌트를 스트레스 테스트한다
- 최소/최대 너비를 지정해 반응형 동작을 디자인 단계에서 검증한다

주의할 점:

- 절대 위치 레이어를 섞으면 리사이즈 시 깨진다

예시:

- [Figma](https://www.figma.com)

출처:

- [Figma Help — Guide to variables in Figma](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)

### 다크 모드와 테마

Dark Mode & Theming

분류: 모든 유형

의미 토큰을 맥락(라이트/다크/고대비/브랜드)별 값으로 매핑해 테마를 전환하는 기법이다. 다크 모드는 단순 색 반전이 아니라 표면 엘리베이션·채도·대비를 다시 설계하는 작업이다.

언제 쓰나: OS 설정을 따르는 앱·웹 대부분에 쓴다. 사용자 선택(라이트/다크/시스템)을 저장해 존중한다.

어울리는 상황: 모든 유형

라벨 근거: when이 OS 설정을 따르는 앱·웹 대부분에 쓴다고 적었다.

구현 요령:

- prefers-color-scheme으로 OS 설정을 따르고, 수동 토글 시 data-theme 등으로 덮어쓴다
- 순수 검정(#000) 대신 짙은 회색 표면을 쓰고, 위로 올라온 표면일수록 밝게 해 엘리베이션을 표현한다
- 채도 높은 브랜드 색은 다크에서 톤을 낮춘 변형을 쓴다
- 모든 텍스트/배경 조합을 테마별로 대비 검사한다
- 이미지·일러스트·차트 색도 테마별 변형을 준비한다
- CSS color-scheme 속성으로 폼 컨트롤·스크롤바도 테마에 맞춘다

주의할 점:

- 그림자는 다크에서 거의 보이지 않으므로 표면 밝기로 위계를 만든다

출처:

- [Design Tokens Resolver Module 2025.10 (theming contexts)](https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/)
- [Figma Help — Guide to variables (modes)](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma)

### 디자인-개발 핸드오프

Design-to-Development Handoff

분류: 모든 유형

디자인 의도를 개발 구현으로 손실 없이 전달하는 과정이다. 토큰·컴포넌트 이름 일치, 모든 상태·엣지 케이스 명세, 동작(인터랙션·반응형) 주석이 핵심이며, 일회성 전달이 아니라 지속적 협업으로 본다.

언제 쓰나: 모든 제품 팀에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 제품 팀에 적용한다고 적었다.

구현 요령:

- 디자인 컴포넌트·속성 이름을 코드 컴포넌트·props와 1:1로 맞춘다
- 빈·로딩·오류·긴 텍스트·권한 없음 상태를 화면별로 명세한다
- 브레이크포인트별 동작과 반응형 규칙을 주석으로 남긴다
- 하드코딩 값 대신 토큰 이름을 명세에 쓴다
- Storybook 등 코드 컴포넌트 카탈로그를 디자인과 함께 기준 소스로 유지한다
- 구현 후 디자인 QA(시각 비교)를 정례화한다

주의할 점:

- 정적 목업만 넘기면 상태·전환이 개발자 추측으로 채워진다

출처:

- [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/)
- [Brad Frost — Atomic Design, Chapter 2](https://atomicdesign.bradfrost.com/chapter-2/)

### 디자인 시스템 거버넌스와 문서화

Design System Governance & Documentation

분류: 모든 유형

컴포넌트를 언제 쓰고 언제 쓰지 말지, 어떤 접근성 요구가 있는지를 문서화하고 기여·변경·폐기 절차를 운영하는 체계다. GOV.UK·Carbon처럼 '사용 시기/피할 때 + 연구 근거'를 함께 적는 문서가 좋은 예다.

언제 쓰나: 여러 팀이 같은 시스템을 쓸 때 필요하다.

어울리는 상황: 모든 유형

라벨 근거: when이 여러 팀이 같은 시스템을 쓰는 경우 전반을 든다.

구현 요령:

- 컴포넌트 문서에 용도·사용하지 말 때·변형·접근성·코드 예시·연구 근거를 둔다
- 변경은 시맨틱 버저닝과 변경 기록으로 공지한다
- 기여 절차(제안→검토→디자인/코드→문서화)를 명시한다
- 사용 현황을 측정해 안 쓰이는 컴포넌트를 폐기한다

주의할 점:

- 문서 없는 컴포넌트 라이브러리는 오용과 파생 컴포넌트를 낳는다

예시:

- [GOV.UK Design System](https://design-system.service.gov.uk/)
- [Carbon Design System](https://carbondesignsystem.com/)

출처:

- [GOV.UK Design System — Question pages (doc structure example)](https://design-system.service.gov.uk/patterns/question-pages)
- [Carbon Design System — Empty states pattern](https://carbondesignsystem.com/patterns/empty-states-pattern/)


## UX 라이팅·다크 패턴 (7개)

### UX 라이팅 원칙

UX Writing Principles

분류: 모든 유형

인터페이스 문구를 명확·간결·유용하게 쓰는 원칙이다. 사용자의 말로, 행동 중심으로, 핵심 단어를 앞에 두어 스캔 가능하게 쓴다.

언제 쓰나: 버튼·레이블·에러·빈 상태·알림 등 모든 UI 텍스트에 적용한다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 UI 텍스트에 적용한다고 적었다.

구현 요령:

- 버튼은 동사로 결과를 말한다('확인' 대신 '결제하기', '변경사항 저장')
- 핵심 단어를 문장 앞에 둔다(front-loading)
- 내부 용어·기술 용어 대신 사용자의 언어를 쓴다(휴리스틱 2번)
- 같은 개념에는 같은 용어를 쓰는 용어집을 유지한다
- 문장형 대소문자(sentence case)·짧은 문장을 쓴다(GOV.UK)

주의할 점:

- 다국어에서 문구 길이가 30~50% 늘 수 있으니 레이아웃 여유를 둔다

예시:

- [GOV.UK](https://www.gov.uk)

출처:

- [NN/g — F-Shaped Pattern (front-load content)](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)
- [GOV.UK Service Manual — Help text](https://www.gov.uk/service-manual/design/help-text)

### 마이크로카피: 버튼·힌트·확인 문구

Microcopy: Buttons, Hints, Confirmations

분류: 예약·거래 흐름 / 처음 쓰는 사용자

버튼 레이블, 입력 힌트, 확인 대화상자, 성공 메시지처럼 작은 문구가 결정과 신뢰에 미치는 영향을 설계하는 기법이다.

언제 쓰나: 전환 지점(가입·결제·삭제)과 망설임이 생기는 지점(개인정보 입력)에 집중한다.

어울리는 상황: 예약·거래 흐름, 처음 쓰는 사용자

라벨 근거: when이 가입·결제·삭제 같은 전환 지점과 개인정보 입력 지점을 든다.

구현 요령:

- 확인 대화상자 버튼은 '예/아니오' 대신 결과를 쓴다('삭제', '취소')
- 개인정보 입력 옆에 왜 필요한지 한 줄로 설명한다(예: '배송 문제 시에만 연락')
- 무료 체험 CTA 근처에 '언제든 해지 가능', '카드 불필요' 같은 불안 해소 문구를 둔다(사실일 때만)
- 성공 메시지는 다음 행동을 안내한다
- 힌트는 대부분 사용자에게 필요한 내용만, 한 문장으로

주의할 점:

- 재치 있는 문구가 명확성을 해치면 안 된다

출처:

- [Baymard — Checkout Form Optimization (explain why phone is required)](https://baymard.com/blog/checkout-form-optimization)
- [GOV.UK Design System — Text input (hint text)](https://design-system.service.gov.uk/components/text-input/)

### 에러 메시지 문장 쓰기

Writing Error Messages

분류: 모든 유형

에러 문구를 무엇이 잘못됐는지 + 어떻게 고치는지로 쓰는 기법이다. '유효하지 않음', '오류가 발생했습니다' 같은 모호한 표현과 사용자를 탓하는 어조를 피한다.

언제 쓰나: 모든 검증·시스템 오류 메시지에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 검증·시스템 오류 메시지에 쓴다고 적었다.

구현 요령:

- '이메일 주소를 입력하세요' / '이메일 주소에 @를 넣어 주세요'처럼 상황별로 구체적으로
- '잘못된', '유효하지 않은', '실패' 같은 단어를 피한다
- 기술 오류는 사용자가 할 수 있는 행동(재시도·지원 문의)으로 번역한다
- 같은 오류에 같은 문구를 쓴다(일관성)

주의할 점:

- 사과만 하고 해결책이 없는 메시지는 쓸모가 없다

출처:

- [GOV.UK Design System — Error message](https://design-system.service.gov.uk/components/error-message)
- [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)

### 다크 패턴: 컨펌셰이밍·트릭 문구

Dark Patterns: Confirmshaming & Trick Wording

분류: Harry Brignull 2010 명명 · deceptive.design / 커머스 / 랜딩·마케팅

거절 버튼에 죄책감을 주는 문구('아니요, 저는 할인이 싫어요')를 쓰거나(컨펌셰이밍), 이중 부정·혼란스러운 체크박스 문구로 원치 않는 선택을 유도하는(트릭 문구) 기만적 패턴이다. 피해야 할 것으로 소개한다.

언제 쓰나: 절대 쓰지 않는다. 설계 리뷰에서 체크리스트로 점검한다.

어울리는 상황: 커머스, 랜딩·마케팅

라벨 근거: 쓰지 말아야 할 패턴이라 리뷰에서 점검할 곳으로 골랐고, summary가 할인 거절 문구를 예로 들며 앱 유형 파일의 데이팅이 점검 대상으로 둔다.

구현 요령:

- 거절 옵션은 중립적으로: '괜찮습니다', '나중에'
- 체크박스는 긍정형으로 하나의 의미만: '마케팅 이메일 받기'
- 옵트인과 옵트아웃 문구를 한 화면에서 섞지 않는다
- 수락/거절 버튼의 시각 무게를 비슷하게 맞춘다(시각적 간섭 회피)

주의할 점:

- EU DSA·GDPR, 미국 FTC 등에서 기만적 설계가 규제 대상이 되고 있다

출처:

- [Deceptive Patterns — Confirmshaming](https://www.deceptive.design/types/confirmshaming/)
- [Deceptive Patterns — Trick wording](https://www.deceptive.design/types/trick-wording/)
- [Deceptive Patterns — Types](https://www.deceptive.design/types)

### 다크 패턴: 해지 방해·숨은 구독

Dark Patterns: Hard to Cancel & Hidden Subscription

분류: 업무 도구·SaaS

가입은 한 번에 되지만 해지는 전화·여러 단계·숨은 메뉴로 어렵게 만들거나(해지 방해), 체험이 자동으로 유료 구독으로 전환된다는 사실을 숨기는(숨은 구독) 패턴이다.

언제 쓰나: 피해야 할 패턴이다. 구독 서비스는 가입과 같은 채널·단계 수로 해지할 수 있어야 한다(미국 FTC 'click-to-cancel' 논의 등).

어울리는 상황: 업무 도구·SaaS

라벨 근거: 쓰지 말아야 할 패턴이라 점검할 곳으로 골랐고, when이 구독 서비스의 해지를 들며 앱 유형 파일의 가격 페이지·명상 앱이 점검 대상으로 둔다.

구현 요령:

- 가입 경로만큼 쉬운 해지 경로를 설정에 노출한다
- 체험 종료일·첫 결제일·금액을 가입 시와 종료 전 알림으로 명확히 알린다
- 해지 시 리텐션 제안은 1회, 쉽게 건너뛸 수 있게
- 해지 완료 확인 메시지와 이메일을 보낸다

주의할 점:

- 단기 지표(해지율)는 개선돼도 신뢰·브랜드·법적 리스크가 커진다

출처:

- [Deceptive Patterns — Hard to cancel](https://www.deceptive.design/types/hard-to-cancel/)
- [Deceptive Patterns — Hidden subscription](https://www.deceptive.design/types/hidden-subscription/)

### 다크 패턴: 가짜 긴급성·희소성·숨은 비용

Dark Patterns: Fake Urgency, Fake Scarcity, Hidden Costs

분류: 커머스 / 예약·거래 흐름

끝나지 않는 카운트다운, 근거 없는 '재고 2개 남음', 결제 마지막 단계에서야 붙는 수수료처럼 압박과 정보 은폐로 결정을 왜곡하는 패턴이다.

언제 쓰나: 피해야 할 패턴이다. 진짜 마감·재고 정보만 정직하게 보여준다.

어울리는 상황: 커머스, 예약·거래 흐름

라벨 근거: 쓰지 말아야 할 패턴이라 점검할 곳으로 골랐고, 앱 유형 파일의 종합몰·숙박 예약·티켓 예매·음식 배달이 점검 대상으로 둔다.

구현 요령:

- 카운트다운은 실제 마감에만, 새로고침해도 리셋되지 않는 진짜 시간으로
- 재고·조회 수는 실제 데이터일 때만 표시한다
- 총액(수수료·세금·배송비)을 초반부터 보여준다
- 기본 선택(preselection)으로 유료 옵션을 미리 체크해 두지 않는다
- 장바구니에 몰래 상품을 넣지 않는다(sneaking)

주의할 점:

- Baymard 연구에서도 예상치 못한 추가 비용은 이탈 주요 원인이다

출처:

- [Deceptive Patterns — Fake urgency](https://www.deceptive.design/types/fake-urgency/)
- [Deceptive Patterns — Fake scarcity](https://www.deceptive.design/types/fake-scarcity/)
- [Deceptive Patterns — Hidden costs](https://www.deceptive.design/types/hidden-costs/)
- [Deceptive Patterns — Preselection](https://www.deceptive.design/types/preselection/)

### 다크 패턴: 강제 행동·방해·잔소리

Dark Patterns: Forced Action, Obstruction, Nagging

분류: 모바일 앱 / 처음 쓰는 사용자

원하는 일을 하려면 관련 없는 행동(가입·앱 설치·연락처 공유)을 강요하거나(강제 행동), 개인정보 보호 같은 선택을 일부러 어렵게 만들거나(방해), 거절해도 같은 요청을 반복하는(잔소리) 패턴이다.

언제 쓰나: 피해야 할 패턴이다. 쿠키 동의·앱 설치 유도·알림 권한 요청에서 특히 흔하다.

어울리는 상황: 모바일 앱, 처음 쓰는 사용자

라벨 근거: 쓰지 말아야 할 패턴이라 점검할 곳으로 골랐고, when이 앱 설치 유도·알림 권한 요청을 흔한 자리로 든다.

구현 요령:

- '모두 거부'를 '모두 수락'과 같은 단계·같은 시각 무게로 제공한다
- 모바일 웹에서 앱 설치 배너는 닫을 수 있고 콘텐츠를 가리지 않게 한다
- 거절한 요청은 일정 기간 다시 묻지 않는다
- 핵심 과업에 불필요한 가입을 요구하지 않는다(게스트 경로)

주의할 점:

- 규제(GDPR 쿠키 동의 등) 위반 소지가 크다

출처:

- [Deceptive Patterns — Forced action](https://www.deceptive.design/types/forced-action/)
- [Deceptive Patterns — Obstruction](https://www.deceptive.design/types/obstruction/)
- [Deceptive Patterns — Nagging](https://www.deceptive.design/types/nagging/)


## AI UI 패턴 (10개)

### AI 기능 유형 선택: 배경형·제한형·개방형

Choosing AI Interaction Type: Background, Constrained, Open-ended

분류: 2025~ / AI 제품

AI 기능을 보이지 않게 자동 실행하는 배경형, 버튼으로 범위가 정해진 작업을 실행하는 제한형, 자유 자연어를 받는 개방형 중 무엇으로 만들지 정하는 결정이다. web.dev는 AI가 처음인 팀에 배경·제한형부터 시작하라고 권한다.

언제 쓰나: 새 AI 기능을 기획할 때 먼저 쓴다. 기술 성능에 확신이 없으면 개방형(채팅)을 피한다.

어울리는 상황: AI 제품

라벨 근거: when이 새 AI 기능을 기획할 때 먼저 쓴다고 적었다.

구현 요령:

- 배경형: 중립적 레이블·가벼운 투명성(툴팁), 끄기 옵션, AI 없이도 동작하는 대체 경로
- 제한형: '생성하기'보다 구체적 결과 레이블('제목 보기'), 여러 후보 제시, 수락·편집 후 저장
- 개방형: 프롬프트 제안·후속 질문, 가정과 사용 정보 명시, 민감한 행동 전 확인
- 확신이 낮을 때는 불확실성을 인정하고 사람에게 넘기는 경로를 둔다

주의할 점:

- 모든 기능을 채팅창으로 만들면 사용자가 무엇을 물어야 할지 모른다(빈 화면 문제)

출처:

- [web.dev — Design AI user experiences](https://web.dev/learn/ai/ux-patterns)

### 채팅 UI와 프롬프트 입력

Chat UI & Prompt Input

분류: AI 제품 / 소셜·채팅

대화형 AI의 메시지 스레드와 입력창 설계다. 입력창 주변 프롬프트 컨트롤(첨부·모드·도구 선택·제안)이 기능 발견성과 프롬프트 작성을 돕는다.

언제 쓰나: 개방형 AI 어시스턴트·고객지원 봇·코파일럿에 쓴다.

어울리는 상황: AI 제품, 소셜·채팅

라벨 근거: when이 AI 어시스턴트·고객지원 봇을 들고, 앱 유형 파일의 메신저·팀 메신저도 이 패턴을 쓴다.

구현 요령:

- 입력창은 여러 줄로 자동 확장, Enter 전송/Shift+Enter 줄바꿈(모바일은 전송 버튼)
- 빈 상태에 예시 프롬프트·템플릿(갤러리)을 보여 시작을 돕는다
- 첨부 가능 파일 형식 등 기능을 툴팁·버튼으로 노출한다(NN/g)
- 아이콘에는 레이블/툴팁을 붙이고 브랜드식 모호한 기능명('Think Carefully')을 피한다
- 관련 컨트롤은 목적별로 그룹핑한다
- 응답 생성 중 정지(Stop) 버튼을 제공한다

주의할 점:

- 익숙한 텍스트 입력 관례(붙여넣기·실행 취소)를 깨지 않는다

예시:

- [ChatGPT](https://chatgpt.com)
- [Claude](https://claude.ai)

출처:

- [NN/g — Prompt Controls in GenAI Chatbots](https://www.nngroup.com/articles/prompt-controls-genai/)
- [Shape of AI — Open input](https://www.shapeof.ai/patterns/open-input)
- [Shape of AI — Example gallery](https://www.shapeof.ai/patterns/gallery)

### 스트리밍 응답과 진행 표시

Streaming Responses

분류: AI 제품

LLM 응답을 토큰 단위로 흘려보내 첫 글자가 빨리 보이게 해 체감 대기 시간을 줄이는 패턴이다. 긴 추론이 있으면 '생각 중' 단계와 사고 흐름(Stream of Thought)을 요약해 보여준다.

언제 쓰나: 텍스트 생성형 AI 응답 전반에 쓴다. 구조화된 결과(표·코드 실행 결과)는 완성 후 한 번에 보여주는 편이 나을 수 있다.

어울리는 상황: AI 제품

라벨 근거: when이 텍스트 생성형 AI 응답 전반을 든다.

구현 요령:

- 첫 토큰이 나오기 전에는 즉시 대기 표시를 보여준다(0.1초 내 피드백)
- 스트리밍 중 자동 스크롤하되 사용자가 위로 스크롤하면 멈추고 '맨 아래로' 버튼을 준다
- 정지 버튼과 재생성(Regenerate)을 제공한다
- 스크린리더에는 토큰마다 읽지 않게 완료 시 요약 알림 등 aria-live 빈도를 조절한다
- 마크다운 렌더링 중 레이아웃 점프를 최소화한다

주의할 점:

- 화려한 타이핑 애니메이션은 읽기를 방해할 수 있다 — reduced motion 존중

예시:

- [Claude](https://claude.ai)

출처:

- [Shape of AI — Stream of Thought](https://www.shapeof.ai/patterns/stream-of-thought)
- [Shape of AI — Regenerate](https://www.shapeof.ai/patterns/regenerate)
- [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

### 생성 결과 편집·변형

Editing & Refining Generated Output

분류: AI 제품

AI 결과를 처음부터 다시 쓰지 않고 부분 수정·변형하게 하는 패턴들이다. 인라인 액션(선택 영역 고치기), 변형(Variations), 재스타일·요약·확장, 인페인팅(이미지 부분 재생성), 분기(Branches)가 대표적이다.

언제 쓰나: 글쓰기·이미지·코드 생성 도구에 쓴다.

어울리는 상황: AI 제품

라벨 근거: when이 글쓰기·이미지·코드 생성 도구를 든다.

구현 요령:

- 결과에서 텍스트를 선택하면 '더 짧게/어조 바꾸기/설명' 같은 인라인 액션을 띄운다
- 여러 변형을 나란히 보여 비교·선택하게 한다
- 이미지는 영역을 칠해 그 부분만 다시 생성한다(인페인팅)
- 대화를 특정 지점에서 분기해 다른 방향을 시도하게 한다
- AI가 바꾼 부분을 diff처럼 하이라이트하고 수락/거절을 개별로 한다

주의할 점:

- 재생성 시 이전 결과를 덮어쓰지 말고 버전을 보존한다

예시:

- [Notion AI](https://www.notion.so/product/ai)
- [Cursor](https://cursor.com)

출처:

- [Shape of AI — Inline Action](https://www.shapeof.ai/patterns/inline-action)
- [Shape of AI — Variations](https://www.shapeof.ai/patterns/variations)
- [Shape of AI — Inpainting](https://www.shapeof.ai/patterns/inpainting)
- [Shape of AI — Branches](https://www.shapeof.ai/patterns/branches)

### 에이전트 진행 표시와 행동 계획

Agent Progress & Action Plans

분류: 2025~ 에이전트 제품 확산 / AI 제품

AI 에이전트가 여러 단계를 자율 실행할 때 계획(Action plan)을 먼저 보여주고, 진행 상황·현재 단계·사용 도구를 실시간으로 표시하며, 중요한 행동 전에는 사용자 승인을 받는 패턴이다.

언제 쓰나: 웹 브라우징·코드 수정·예약처럼 몇 분 이상 걸리고 외부에 영향을 주는 에이전트 작업에 쓴다.

어울리는 상황: AI 제품

라벨 근거: when이 몇 분 이상 걸리는 AI 에이전트 작업을 든다.

구현 요령:

- 실행 전 계획을 단계 목록으로 보여주고 수정·승인받는다
- 진행 중 현재 단계·완료 단계를 체크리스트로 갱신한다
- 결제·삭제·발송 등 되돌리기 어려운 행동 전에는 확인을 요구한다(Controls·Verification)
- 언제든 일시정지·중단·끼어들기를 할 수 있게 한다
- 비용·시간 추정(Cost estimates)을 미리 알린다
- 완료 후 한 일의 요약과 흔적(Footprints)을 남긴다

주의할 점:

- 진행 표시 없이 오래 돌면 사용자가 멈춘 것으로 오인한다(10초 이상은 진행 피드백 필요)

예시:

- [Claude Code](https://www.anthropic.com/claude-code)

출처:

- [Shape of AI — Action plan](https://www.shapeof.ai/patterns/action-plan)
- [Shape of AI — Controls](https://www.shapeof.ai/patterns/controls)
- [Shape of AI — Verification](https://www.shapeof.ai/patterns/verification)
- [Shape of AI — Cost estimates](https://www.shapeof.ai/patterns/cost-estimates)

### 출처 표시와 인용

Citations & Source Attribution

분류: AI 제품

AI 답변의 주장마다 근거 문서·웹페이지를 연결해 사용자가 직접 검증하게 하는 패턴이다. 환각 위험을 줄이고 과신을 막는 신뢰 장치다.

언제 쓰나: 검색형 AI, 사내 문서 질의(RAG), 리서치 도구에 쓴다.

어울리는 상황: AI 제품

라벨 근거: when이 검색형 AI·사내 문서 질의·리서치 도구를 든다.

구현 요령:

- 문장 끝에 번호 각주를 달고, 호버/탭 시 출처 제목·발췌를 미리 보여준다
- 출처 목록을 답변 하단에 모아 보여준다
- 인용 발췌가 실제 원문과 일치하는지 시스템이 확인한다
- 출처가 없거나 약한 주장은 그렇다고 표시한다

주의할 점:

- 출처 링크가 있다는 것만으로 내용이 맞다고 믿게 만들 수 있다 — 발췌를 함께 보여준다

예시:

- [Perplexity](https://www.perplexity.ai)

출처:

- [Shape of AI — Citations](https://www.shapeof.ai/patterns/citations)
- [Shape of AI — References](https://www.shapeof.ai/patterns/references)

### AI 신뢰 장치: 고지·주의 문구·워터마크

AI Trust Builders: Disclosure, Caveats, Watermarks

분류: EU AI Act 투명성 의무 2026 단계 적용 / AI 제품

AI가 만든 콘텐츠임을 알리고(고지), 한계를 경고하고(주의 문구), 생성물을 식별 가능하게 표시하며(워터마크), 데이터 사용에 동의를 받고 사용자가 데이터를 통제하게 하는 신뢰 구축 패턴 묶음이다.

언제 쓰나: AI 생성 콘텐츠를 사용자나 제3자에게 보여주는 모든 제품에 쓴다. EU AI Act 등 투명성 규제 대응과도 관련된다.

어울리는 상황: AI 제품

라벨 근거: when이 AI 생성 콘텐츠를 보여 주는 모든 제품을 든다.

구현 요령:

- AI 생성물에 일관된 아이콘·레이블(Identifiers)을 붙인다
- 'AI는 실수할 수 있습니다' 같은 주의 문구는 입력창 근처에 간결하게
- 학습 데이터 사용 여부를 명확히 알리고 끌 수 있게 한다(Consent·Data ownership)
- 메모리 기능은 무엇을 기억하는지 보여주고 삭제할 수 있게 한다
- 기록이 남지 않는 시크릿/임시 모드를 제공한다

주의할 점:

- 주의 문구를 모든 곳에 도배하면 무시된다(경고 피로)

출처:

- [Shape of AI — Disclosure](https://www.shapeof.ai/patterns/disclosure)
- [Shape of AI — Caveat](https://www.shapeof.ai/patterns/caveat)
- [Shape of AI — Watermark](https://www.shapeof.ai/patterns/watermark)
- [Shape of AI — Memory](https://www.shapeof.ai/patterns/memory)
- [Shape of AI — Consent](https://www.shapeof.ai/patterns/consent)

### 프롬프트 길잡이: 제안·템플릿·후속 질문

Prompt Wayfinders: Suggestions, Templates, Follow-ups

분류: AI 제품 / 처음 쓰는 사용자

사용자가 무엇을 물어야 할지 모르는 '빈 화면 문제'를 해결하는 패턴이다. 초기 CTA, 예시 갤러리, 템플릿, 응답 후 후속 질문 제안, Mad Libs식 빈칸 채우기 입력이 대표적이다.

언제 쓰나: 개방형 AI 입력이 있는 모든 제품의 첫 화면과 응답 직후에 쓴다.

어울리는 상황: AI 제품, 처음 쓰는 사용자

라벨 근거: summary가 무엇을 물어야 할지 모르는 빈 화면 문제를 다루고 when이 첫 화면을 든다.

구현 요령:

- 빈 상태에 사용자 맥락에 맞는 예시 프롬프트 3~4개를 칩으로 보여준다
- 응답 끝에 자연스러운 다음 질문 2~3개를 제안한다
- 반복 업무는 변수 칸이 있는 템플릿(Mad Libs식 빈칸 채우기)으로 제공한다
- 프롬프트 개선(Prompt enhancer)을 제안하되 원문을 보존한다

주의할 점:

- 너무 일반적인 제안('무엇이든 물어보세요')은 도움이 안 된다

출처:

- [Shape of AI — Suggestions](https://www.shapeof.ai/patterns/suggestions)
- [Shape of AI — Follow up](https://www.shapeof.ai/patterns/follow-up)
- [Shape of AI — Templates](https://www.shapeof.ai/patterns/templates)
- [Shape of AI — Madlibs](https://www.shapeof.ai/patterns/madlibs)
- [NN/g — Prompt Controls in GenAI Chatbots](https://www.nngroup.com/articles/prompt-controls-genai/)

### AI 튜너: 모드·파라미터·첨부·커넥터

AI Tuners: Modes, Parameters, Attachments, Connectors

분류: AI 제품 / 반복 사용(숙련)

프롬프트 외에 결과를 조정하는 컨트롤이다. 모델/모드 선택(빠름·깊은 추론), 파라미터(길이·어조), 파일 첨부, 외부 데이터 커넥터, 프리셋/저장된 스타일이 포함된다.

언제 쓰나: 고급 사용자가 결과를 일관되게 제어해야 하는 생성 도구에 쓴다. 초보자에게는 기본값을 잘 정하고 고급 컨트롤을 점진적으로 공개한다.

어울리는 상황: AI 제품, 반복 사용(숙련)

라벨 근거: when이 결과를 일관되게 제어해야 하는 고급 사용자를 들고 초보자에게는 점진적으로 공개하라고 적었다.

구현 요령:

- 모드 이름은 결과 차이를 설명하는 말로(속도·품질·비용 트레이드오프 명시)
- 현재 활성 모드·첨부·커넥터를 입력창 근처에 칩으로 보여준다
- 자주 쓰는 설정은 프리셋으로 저장하게 한다
- 커넥터 연결 시 어떤 데이터에 접근하는지 범위를 명시한다

주의할 점:

- 컨트롤을 묶지 않고 긴 목록으로 나열하면 사용자가 압도된다(NN/g: 목적별 그룹핑)

출처:

- [Shape of AI — Modes](https://www.shapeof.ai/patterns/modes)
- [Shape of AI — Parameters](https://www.shapeof.ai/patterns/parameters)
- [Shape of AI — Connectors](https://www.shapeof.ai/patterns/connectors)
- [Shape of AI — Attachments](https://www.shapeof.ai/patterns/attachments)

### AI 피드백 수집

AI Feedback Collection

분류: AI 제품

응답마다 좋아요/싫어요, 재생성, 수정 내역 같은 신호를 가볍게 수집해 품질을 개선하는 패턴이다. 사용자가 결과를 고친 행동 자체가 가장 강한 피드백이다.

언제 쓰나: 생성형 AI 기능 전반에 쓴다.

어울리는 상황: AI 제품

라벨 근거: when이 생성형 AI 기능 전반을 든다.

구현 요령:

- 응답 하단에 복사·재생성·좋아요/싫어요를 상시 배치한다
- 싫어요 후에는 선택형 이유(부정확·불완전·형식) + 선택적 자유 입력
- 피드백이 어떻게 쓰이는지(학습 사용 여부) 알린다
- 수락·편집·폐기율을 제품 지표로 추적한다

주의할 점:

- 피드백 요청 팝업을 반복하면 잔소리 다크 패턴이 된다

출처:

- [web.dev — Design AI user experiences (collect feedback)](https://web.dev/learn/ai/ux-patterns)
- [NN/g — Prompt Controls (quick actions)](https://www.nngroup.com/articles/prompt-controls-genai/)


## 전환율·지각 성능 (8개)

### 응답 시간 3가지 한계

Response Time Limits (0.1s / 1s / 10s)

분류: Miller 1968 · Card 외 1991 · Nielsen 1993 / 모든 유형

사람의 지각에 기반한 응답 시간 기준이다. 0.1초는 즉각 반응으로 느끼고, 1초까지는 생각의 흐름이 끊기지 않으며, 10초를 넘으면 주의를 잃어 진행 피드백이 필수다.

언제 쓰나: 모든 인터랙션·로딩 설계의 기준으로 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 모든 인터랙션·로딩 설계의 기준이라고 적었다.

구현 요령:

- 0.1초 이내: 버튼 누름 상태 등 즉각 시각 피드백
- 1초 이내: 별도 로딩 표시 없이 결과 표시 가능
- 1~10초: 스피너·스켈레톤
- 10초 이상: 진행률 % + 남은 시간 + 백그라운드 진행·취소 옵션

주의할 점:

- 기준은 1968년(Miller)부터 이어진 것으로, 현대 기대치는 더 엄격할 수 있다

출처:

- [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

### Core Web Vitals와 디자인

Core Web Vitals & Design Decisions

분류: INP가 FID 대체(2024-03) / 랜딩·마케팅 / 커머스 / 콘텐츠·읽기

구글의 사용자 경험 지표로 LCP(로딩, ≤2.5초), INP(반응성, ≤200ms), CLS(시각 안정성, ≤0.1)를 75백분위 기준으로 평가한다. 많은 원인이 디자인 결정(큰 히어로 이미지, 폰트, 늦게 뜨는 배너)에서 생긴다.

언제 쓰나: 랜딩·커머스·콘텐츠 사이트처럼 검색 유입과 전환이 중요한 웹 전반에 쓴다.

어울리는 상황: 랜딩·마케팅, 커머스, 콘텐츠·읽기

라벨 근거: when이 검색 유입과 전환이 중요한 랜딩·커머스·콘텐츠 사이트를 든다.

구현 요령:

- LCP: 히어로 이미지는 적정 크기·최신 포맷(AVIF/WebP)·우선 로드(fetchpriority=high), 캐러셀 대신 단일 이미지
- CLS: 이미지·광고·임베드에 width/height 또는 aspect-ratio로 공간 예약
- CLS: 쿠키 배너·프로모션 바는 콘텐츠를 밀지 않게 오버레이로
- CLS: 웹폰트 교체 시 크기 차이를 size-adjust 등으로 줄인다
- INP: 무거운 인터랙션은 즉시 시각 피드백 후 작업을 나눠 처리한다

주의할 점:

- 실험실 점수(Lighthouse)와 실사용자 데이터(CrUX)는 다를 수 있다 — 필드 데이터 기준

출처:

- [web.dev — Web Vitals](https://web.dev/articles/vitals)

### 체감 성능 기법(낙관적 UI·프리페치)

Perceived Performance: Optimistic UI & Prefetching

분류: 소셜·채팅 / 커머스

실제 처리 시간은 같아도 더 빠르게 느끼게 하는 기법이다. 성공을 가정하고 결과를 즉시 보여주는 낙관적 UI, 다음에 갈 화면을 미리 불러오는 프리페치, 점진적 이미지 로딩, 스켈레톤이 대표적이다.

언제 쓰나: 좋아요·체크·이동처럼 실패율이 낮은 액션은 낙관적 UI, 다음 단계가 예측되는 흐름은 프리페치에 쓴다. 결제처럼 실패 비용이 큰 작업에는 낙관적 UI를 쓰지 않는다.

어울리는 상황: 소셜·채팅, 커머스

맞지 않는 상황: 예약·거래 흐름

라벨 근거: when이 좋아요·체크처럼 실패율이 낮은 액션에 쓰고 결제처럼 실패 비용이 큰 작업에는 낙관적 UI를 쓰지 않는다고 적었다.

구현 요령:

- 낙관적 UI는 실패 시 롤백 + 명확한 오류 알림을 반드시 설계한다
- hover/뷰포트 진입 시 링크 대상을 프리페치한다(Speculation Rules 등)
- 이미지는 저해상도 플레이스홀더→고해상도로 점진 로딩한다
- 작업을 백그라운드로 보내고 사용자가 다른 일을 계속하게 한다(업로드)
- 애니메이션 전환으로 대기를 자연스럽게 채우되 300ms 내외로 짧게

주의할 점:

- 실패를 조용히 숨기면 데이터 불일치·신뢰 손실이 생긴다

출처:

- [Laws of UX — Doherty Threshold](https://lawsofux.com/doherty-threshold/)
- [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)

### A/B 테스트

A/B Testing

분류: 랜딩·마케팅 / 커머스

두 가지 이상 디자인 변형을 무작위로 나눈 사용자에게 보여주고 사전에 정한 지표로 차이를 통계적으로 비교하는 실험 기법이다. 의견 대신 행동 데이터로 결정하게 한다.

언제 쓰나: 트래픽이 충분하고 목표 지표가 명확한 전환 지점(CTA·가격·가입 흐름)에 쓴다. 트래픽이 적거나 '왜'를 알아야 할 때는 사용성 테스트가 낫다.

어울리는 상황: 랜딩·마케팅, 커머스

라벨 근거: when이 CTA·가격·가입 흐름처럼 트래픽이 충분한 전환 지점을 든다.

구현 요령:

- 가설·주 지표·가드레일 지표(이탈·환불)·최소 표본 수를 실험 전에 정한다
- 실험 기간은 주간 주기를 포함하도록 최소 1~2주로 잡고 중간에 몰래 들여다보고 멈추지 않는다(peeking 문제)
- 한 번에 한 가설을 시험하고, 변경이 크면 사용성 테스트로 먼저 거른다
- 세그먼트(신규/기존, 모바일/데스크톱)별 결과를 확인한다
- 다크 패턴으로 얻은 단기 전환 상승을 '승리'로 채택하지 않는다

주의할 점:

- 통계적 유의성만 보고 효과 크기·실무적 의미를 놓친다
- 새로움 효과(novelty)로 초기 결과가 부풀 수 있다

출처:

- [NN/g — 10 Usability Heuristics (pair quantitative with qualitative testing)](https://www.nngroup.com/articles/ten-usability-heuristics/)

### CTA 설계

Call-to-Action Design

분류: 랜딩·마케팅 / 커머스 / 예약·거래 흐름

사용자가 취해야 할 주요 행동을 버튼으로 명확히 제시하는 기법이다. 시각 위계·문구·위치·주변 불안 해소 요소가 클릭률을 좌우한다.

언제 쓰나: 랜딩·가격·가입·체크아웃 등 모든 전환 지점에 쓴다.

어울리는 상황: 랜딩·마케팅, 커머스, 예약·거래 흐름

라벨 근거: when이 랜딩·가격·가입·체크아웃 등 전환 지점을 든다.

구현 요령:

- 화면당 주 CTA 1개를 가장 강한 시각 무게로, 보조 CTA는 낮춘다
- 문구는 결과를 말하는 동사형 1인칭/구체형('무료로 시작하기', '내 견적 받기')
- 터치 타깃 44pt/48dp 이상, 모바일에서는 엄지 영역 또는 하단 고정
- CTA 근처에 마찰 해소 문구(카드 불필요·언제든 해지)를 사실대로 둔다
- 버튼처럼 보이는 링크/링크처럼 보이는 버튼을 섞지 않는다

주의할 점:

- 경쟁하는 CTA가 여럿이면 선택 마비가 생긴다(힉의 법칙)

예시:

- [Stripe](https://stripe.com)

출처:

- [Laws of UX — Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)
- [Laws of UX — Fitts's Law](https://lawsofux.com/fittss-law/)

### 소셜 프루프

Social Proof

분류: 랜딩·마케팅 / 커머스

다른 사람들이 이미 쓰고 만족한다는 증거(고객 로고, 후기, 평점, 사용자 수, 사례)를 보여 결정의 불확실성을 줄이는 기법이다.

언제 쓰나: 랜딩 히어로 아래, 가격표 근처, 상품 상세, 체크아웃 직전에 쓴다.

어울리는 상황: 랜딩·마케팅, 커머스

라벨 근거: when이 랜딩 히어로 아래·가격표 근처·상품 상세·체크아웃 직전을 든다.

구현 요령:

- 구체적일수록 좋다: 실명·직함·사진이 있는 후기, 검증 가능한 수치
- 타깃 고객과 비슷한 사례를 고른다(같은 업종·규모)
- 상품 평점은 평균과 리뷰 수, 별점 분포를 함께 보여준다
- 부정적 리뷰도 숨기지 않으면 신뢰가 높아진다

주의할 점:

- 가짜·조작된 후기는 '가짜 소셜 프루프' 다크 패턴이며 각국 규제 대상

예시:

- [Stripe (고객 로고)](https://stripe.com)

출처:

- [Deceptive Patterns — Fake social proof](https://www.deceptive.design/types/fake-social-proof/)

### 마찰 줄이기: 게스트 체크아웃·자동완성·스마트 기본값

Friction Reduction: Guest Checkout, Autofill, Smart Defaults

분류: Baymard 2024~2026 / 커머스 / 예약·거래 흐름 / 처음 쓰는 사용자

전환까지 필요한 입력·결정·대기를 줄이는 기법 묶음이다. Baymard에 따르면 체크아웃 복잡성 때문에 약 22%가 이탈하고, 47%의 사이트가 게스트 체크아웃을 가장 눈에 띄게 두지 않는다.

언제 쓰나: 가입·결제·견적 요청 등 전환 퍼널 전반에 쓴다.

어울리는 상황: 커머스, 예약·거래 흐름, 처음 쓰는 사용자

라벨 근거: when이 가입·결제·견적 요청 등 전환 퍼널을 들고 summary가 게스트 체크아웃을 다룬다.

구현 요령:

- 게스트 경로를 가장 눈에 띄게 두고 계정 생성은 완료 후 제안한다
- 브라우저 자동완성(autocomplete)·주소 자동완성·간편결제로 입력을 줄인다
- 필수가 아닌 필드는 없앤다(평균 11.3개 → 8개 목표)
- 스마트 기본값(국가·배송지=청구지)을 미리 채운다
- 진행 상태와 남은 단계를 보여준다(목표 경사 효과)

주의할 점:

- 마찰을 줄인다고 중요한 확인(주문 요약·약관)까지 생략하지 않는다

예시:

- [Shop Pay](https://shop.app)

출처:

- [Baymard — Checkout Form Optimization](https://baymard.com/blog/checkout-form-optimization)
- [Baymard — E-commerce Checkout Usability](https://baymard.com/blog/ecommerce-checkout-usability)

### 휴리스틱 평가와 사용성 테스트

Heuristic Evaluation & Usability Testing

분류: 모든 유형

전문가가 휴리스틱으로 화면을 점검하는 휴리스틱 평가와, 실제 사용자가 과업을 수행하는 것을 관찰하는 사용성 테스트를 조합하는 디자인 프로세스 기법이다. 정량 실험(A/B) 전에 큰 문제를 싸게 거른다.

언제 쓰나: 출시 전 디자인 리뷰, 전환율 하락 원인 탐색, 리디자인 전 진단에 쓴다.

어울리는 상황: 모든 유형

라벨 근거: when이 출시 전 디자인 리뷰와 리디자인 진단 전반을 든다.

구현 요령:

- 휴리스틱 평가는 3~5명이 독립 평가 후 결과를 합치고 심각도를 매긴다
- 사용성 테스트는 라운드당 5명 내외로 소규모 반복한다
- 과업 성공률·시간·오류를 측정하고 생각 말하기(think-aloud)로 이유를 듣는다
- 발견 문제를 수정하고 다시 테스트하는 반복 주기를 돈다

주의할 점:

- 예쁜 디자인은 만족도 응답을 부풀린다(심미적 사용성 효과) — 행동 지표 중심

출처:

- [NN/g — 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [Laws of UX — Aesthetic-Usability Effect](https://lawsofux.com/aesthetic-usability-effect/)
