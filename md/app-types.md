# 앱 유형별 레퍼런스

만들려는 제품의 유형을 찾아 그 유형에서 지켜야 할 것과 참고할 서비스를 확인하는 목록입니다. 유형마다 핵심 화면과 흐름, 근거가 붙은 UX 요점, 접근성에서 걸리는 곳을 적었습니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `app-types.html`을 엽니다.

전체 76개 항목이 아래 11개 유형으로 나뉘어 있습니다.

- 커머스·거래: 6개
- 커뮤니케이션·소셜: 4개
- 콘텐츠·미디어: 6개
- 이동·여행·예약: 6개
- 금융: 3개
- 건강·교육·생활: 9개
- 공공·기타: 2개
- 업무용 제품: 20개
- 개발자용: 5개
- AI 제품: 3개
- 웹사이트 유형: 12개

## 커머스·거래 (6개)

### 커머스(종합몰)

General e-commerce marketplace

수많은 카테고리의 상품을 검색·필터로 좁혀 고르고 결제까지 끝내는 유형이다. 설계의 핵심은 찾기(검색·목록)와 결제 단계의 마찰을 줄이는 것이고, 총액과 배송 정보를 늦게 알리지 않는 것이다.

핵심 화면:

- 홈(카테고리·추천)
- 검색 결과
- 상품 목록(PLP)
- 상품 상세(PDP)
- 장바구니
- 체크아웃(배송·결제)
- 주문 완료
- 주문 내역·배송 추적
- 반품·교환

핵심 흐름:

- 홈 → 검색(자동완성) → 필터·정렬 → 상품 목록 → 상품 상세 → 장바구니 → 결제 → 주문 추적
- 주문 내역 → 재구매 또는 반품 신청 → 반품 상태 확인
- 장바구니 → 나중에 살 상품 저장 → 다음 방문 때 결제

UX 요점과 근거:

- 배송비·세금·수수료는 상품 상세 단계에서 미리 알리고, 결제 직전에 처음 보여 주지 않는다. — Baymard 조사에서 미국 쇼핑객의 40%가 '추가 비용이 너무 높아서' 결제를 포기했고, 12%는 총액을 미리 계산할 수 없어서 포기했다. 평균 장바구니 포기율은 70.22%다.
- 회원가입을 강요하지 말고 게스트 체크아웃을 둔다. — Baymard 조사에서 18%가 계정 생성 요구 때문에 구매를 포기했다. NN/g도 결제 단계 로그인 벽에 게스트 체크아웃 같은 빠져나갈 길을 두라고 권한다.
- 체크아웃 입력 항목을 줄인다 — 기본 흐름은 폼 요소 12~14개(입력 필드만 7~8개)까지 줄일 수 있다. — Baymard는 대부분의 체크아웃에서 기본 흐름의 폼 요소를 20~60% 줄일 수 있다고 보고했고, 17%가 '너무 길고 복잡한 결제' 때문에 포기했다.
- 적용한 필터를 목록 위에 칩으로 모아 보여 주고 하나씩 지울 수 있게 한다. — Baymard 벤치마크에서 28%의 사이트가 적용된 필터 요약을 보여 주지 않았다. 목록 도구가 부실한 사이트는 같은 상품을 찾는 과제에서 이탈률이 67~90%였고, 조금만 다듬은 사이트는 17~33%였다.
- 검색창에 자동완성(검색어·카테고리·상품 제안)을 두되, 제안만 믿지 말고 결과 페이지 품질을 함께 다듬는다. — NN/g 이커머스 연구에서 제안 검색어는 제시된 경우의 23%에서만 선택됐다. Baymard는 검색 필드·자동완성·결과 페이지 설계가 검색 성패의 절반을 좌우한다고 본다.
- 검색 결과가 없을 때 결과가 없다는 사실을 분명히 알리고, 맞춤법 교정·대체 검색어·카테고리 같은 다음 행동을 준다. — NN/g는 사용자가 결과 없음 페이지에 도착하고도 결과가 없다는 사실을 알아채지 못하는 실패가 흔하다고 지적했다.
- 장바구니에 담으면 버튼 옆에 눈에 띄는 확인 메시지를 띄우고, 장바구니 아이콘의 수량도 바로 갱신한다. — NN/g는 담기 피드백이 담기 버튼 가까이에 시각적으로 두드러져야 하고, 과한 애니메이션은 피하라고 권한다.
- 장바구니에서 수량 변경은 즉시 반영하고 별도의 '업데이트' 버튼을 두지 않는다. 삭제를 위해 수량을 0으로 만들게 하지 않는다. — NN/g 모바일 체크아웃 연구에서 사용자가 업데이트 버튼을 누르는 것을 잊거나 몰라서 변경이 반영되지 않는 문제가 반복됐다.

접근성에서 걸리는 곳:

- 상품 이미지에 핵심 정보를 담은 대체 텍스트를 단다 — Baymard 벤치마크에서 55%의 사이트가 정보성 이미지의 ALT를 제대로 쓰지 않았다.
- 장바구니 담기·필터 적용 결과 수 변경처럼 화면 이동 없는 변화는 상태 메시지(WCAG 4.1.3)로 스크린리더에 알린다.
- 필터 체크박스·정렬 셀렉트는 키보드만으로 조작 가능해야 하고, 필터 적용 뒤 포커스가 엉뚱한 곳으로 튀지 않게 한다.
- 가격 할인·품절을 빨간색으로만 표시하지 않고 글자로도 적는다(WCAG 1.4.1).

관련 UI 패턴: 사이트 검색과 자동완성, 패싯 필터와 정렬, 무한 스크롤 vs 페이지네이션 vs 더보기, 카드 UI, 체크아웃·결제 흐름, 마찰 줄이기: 게스트 체크아웃·자동완성·스마트 기본값, 소셜 프루프, 다크 패턴: 가짜 긴급성·희소성·숨은 비용

참고할 실제 서비스:

- [Amazon — 상품 상세의 정보 구성(사양·리뷰 요약·Q&A)과 1-Click·구독 할인 같은 재구매 흐름의 기준점](https://www.amazon.com)
- [쿠팡 (Coupang) — 로켓배송 도착 예정일을 목록·상세·장바구니에 일관되게 보여 주는 배송 약속 표시](https://www.coupang.com)
- [Rakuten Ichiba (楽天市場) — 입점 상점마다 다른 상세 페이지를 몰 공통 장바구니·포인트 체계로 묶는 방식](https://www.rakuten.co.jp)
- [Taobao (淘宝) — 추천 피드형 홈과 라이브·쿠폰을 한 앱 안에 겹친 중화권 커머스 앱 구조](https://apps.apple.com/cn/app/id387682726)
- [Flipkart — 저사양 기기·느린 네트워크를 고려한 가벼운 화면과 현지 결제 수단(UPI·후불) 선택지](https://www.flipkart.com)
- [Shopee — 동남아 다국가 몰에서 쓰는 쿠폰·무료배송 배지와 판매자 채팅이 붙은 상품 상세](https://shopee.sg)
- [Mercado Libre — 할부 결제 금액을 목록·상세에서 함께 보여 주는 중남미 결제 관행 반영](https://www.mercadolibre.com)
- [bol.com — 유럽 종합몰의 정돈된 필터·비교 정보와 판매자(입점사) 구분 표시](https://www.bol.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)
- [Mobbin — Shopping](https://mobbin.com/explore/mobile/app-categories/shopping)
- [Mobbin — Ecommerce App](https://mobbin.com/explore/mobile/app-categories/ecommerce-app)
- [ecomm.design](https://ecomm.design)

근거 출처:

- [Baymard — Cart Abandonment Rate: 50 Statistics](https://baymard.com/blog/cart-abandonment-rate)
- [Baymard — Dark Patterns in UX: The Hidden Cost to Ecommerce Conversion](https://baymard.com/blog/dark-deceptive-patterns-ecommerce-ux)
- [Baymard — E-Commerce Product Lists & Filtering UX](https://baymard.com/research/ecommerce-product-lists)
- [NN/g — Site Search Suggestions](https://www.nngroup.com/articles/site-search-suggestions/)
- [NN/g — 3 Guidelines for Search Engine "No Results" Pages](https://www.nngroup.com/articles/search-no-results-serp/)
- [NN/g — Adding an Item to a Shopping Cart: Provide Clear, Persistent Feedback](https://www.nngroup.com/articles/cart-feedback/)
- [NN/g — The Mobile Checkout Experience](https://www.nngroup.com/articles/mobile-checkout-ux/)

### 패션 커머스

Fashion e-commerce

입어 볼 수 없는 옷을 사진·치수·후기로 판단하게 해야 하는 유형이다. 사이즈와 핏 정보, 착용 이미지, 색상·사이즈 변형 선택, 반품 정책이 구매 결정과 반품률을 좌우한다.

핵심 화면:

- 홈·기획전
- 카테고리·상품 목록
- 상품 상세(사진·영상·치수)
- 사이즈 가이드·추천
- 장바구니
- 체크아웃
- 반품·교환 신청
- 위시리스트

핵심 흐름:

- 홈 → 카테고리 → 사이즈·색상 필터 → 상품 상세 → 사이즈 가이드 → 장바구니 → 결제
- 주문 내역 → 반품 사유 선택 → 수거 방법 선택 → 환불 상태 확인
- 후기 사진 필터 → 비슷한 체형 후기 → 사이즈 결정

UX 요점과 근거:

- 옷은 사람이 입은 사진으로 보여 주고, 모델 신장과 착용 사이즈를 함께 적는다. — Baymard 의류 연구는 쇼핑객이 길이·핏·착용 모습을 판단할 수 있도록 사람 모델 이미지를 보여 주라고 정리했다.
- 사이즈 표에는 판매 지역 사이즈와 원래 사이즈를 함께 적고, 실측 치수(허리·총장 등)를 덧붙인다. — NN/g 해외 쇼핑객 연구에서 사이즈 표가 지역 체계만 보여 줄 때 참가자들이 어떤 사이즈를 골라야 할지 판단하지 못했다.
- 색상·사이즈 변형은 상품 목록에 따로 나열하지 말고 한 상품 상세 안의 선택 항목으로 묶는다. — NN/g는 '다른 상품은 다른 목록으로, 같은 상품의 변형은 한 목록 안에서 선택 속성으로' 보여 주라고 권한다.
- 반품 정책(기간·비용·방법)을 상품 상세와 장바구니에서 바로 확인할 수 있게 한다. — Baymard 조사에서 13%가 반품 정책이 만족스럽지 않아 구매를 포기했다.
- 럭셔리·브랜드 사이트라도 가격(어렵다면 가격대)과 재질·치수 같은 기본 정보를 빼지 않는다. — NN/g 럭셔리 이커머스 연구는 가격을 온라인에 밝히지 않는 브랜드도 최소한 가격대를 제공하라고 권했고, 고급스러운 연출보다 기본 정보가 먼저라고 정리했다.
- AR 가상 착용 같은 도구는 눈에 잘 띄게 두고, 버튼 문구에서 카메라 권한이 필요함을 미리 알린다. — NN/g AR 쇼핑 연구에서 도구가 눈에 띄지 않으면 쓰이지 않았고, 설명 없는 카메라 권한 요청은 사용자를 놀라게 했다.

접근성에서 걸리는 곳:

- 색상 선택 스와치에 색 이름 레이블을 달아 색각 이상 사용자와 스크린리더 사용자가 구분할 수 있게 한다.
- 품절된 사이즈를 흐린 색으로만 표시하지 말고 '품절' 글자와 비활성 상태를 함께 알린다.
- 이미지 확대·360도 보기·영상은 키보드로 조작할 수 있어야 하고, 자동 재생 영상은 멈춤 수단을 준다(WCAG 2.2.2).

관련 UI 패턴: 패싯 필터와 정렬, 카드 UI, 바텀 시트, 컴포넌트 변형과 상태, 소셜 프루프, 체크아웃·결제 흐름

참고할 실제 서비스:

- [무신사 (MUSINSA) — 실측 사이즈·후기 사진 필터 등 사이즈 판단을 돕는 상품 상세 구성](https://www.musinsa.com/)
- [29CM — 에디토리얼 콘텐츠와 상품 목록을 섞은 큐레이션형 탐색](https://www.29cm.co.kr/)
- [Zalando — 사이즈 추천과 무료 반품 안내를 구매 결정 지점에 붙인 유럽 대형 패션몰](https://www.zalando.com)
- [ZOZOTOWN — 브랜드·카테고리 필터와 착용 코디(WEAR 연동) 탐색을 함께 두는 일본 패션몰](https://zozo.jp)
- [UNIQLO — 색상·사이즈 변형을 한 상세에 모으고 재고를 변형 단위로 보여 주는 방식](https://www.uniqlo.com/)
- [SSENSE — 여백 많은 에디토리얼 화면에서도 필터·사이즈 선택을 단순하게 유지한 예](https://www.ssense.com/)

이 유형의 화면을 더 볼 수 있는 곳:

- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)
- [Mobbin — Shopping](https://mobbin.com/explore/mobile/app-categories/shopping)
- [ecomm.design](https://ecomm.design)

근거 출처:

- [Baymard — Apparel & Accessories Ecommerce UX Research](https://baymard.com/research/apparel-and-accessories)
- [NN/g — Size Guides and Product Measurements for International Shoppers](https://www.nngroup.com/articles/sizes-measurements-ecommerce/)
- [NN/g — Design Guidelines for Selling Products with Multiple Variants](https://www.nngroup.com/articles/products-with-multiple-variants/)
- [Baymard — Cart Abandonment Rate: 50 Statistics](https://baymard.com/blog/cart-abandonment-rate)
- [NN/g — Applying Luxury Principles to Ecommerce Design](https://www.nngroup.com/articles/luxury-principles-ecommerce-design/)
- [NN/g — UX Guidelines for Augmented-Reality Shopping Tools](https://www.nngroup.com/articles/augmented-reality-ecommerce-guidelines/)

### 식료품·퀵커머스

Grocery & quick commerce

한 번에 많은 품목을 자주 반복해서 사는 유형이다. 빠른 담기와 수량 조절, 지난 주문 재구매, 배송 시간대 선택, 품절 시 대체 상품 설정이 핵심이다.

핵심 화면:

- 홈(배송 가능 시간·주소)
- 카테고리 그리드
- 검색 결과
- 상품 상세(원산지·보관·영양)
- 장바구니
- 배송 시간대 선택
- 대체 상품 설정
- 주문 추적
- 자주 산 상품·재구매

핵심 흐름:

- 주소 확인 → 배송 가능 시간 확인 → 검색·카테고리 → 담기(수량 조절) → 장바구니 → 시간대 선택 → 결제 → 배송 추적
- 홈 → 지난 주문 → 한 번에 다시 담기 → 결제
- 품절 알림 → 대체 상품 승인/거절 → 최종 금액 확인

UX 요점과 근거:

- 배송·픽업 가능 시간대를 쇼핑을 시작하기 전에 보여 주고, 시간대 예약은 쇼핑 중 어느 시점에서도 할 수 있게 한다. — NN/g 식료품 연구는 로그인 여부와 무관하게 가능 시간대를 미리 알리고, 장바구니를 채우기 전이나 중간에도 예약할 수 있게 하라고 권했다.
- 담기 버튼은 누르면 그 자리에서 수량 조절기로 바뀌게 해, 목록을 떠나지 않고 담은 양을 확인하게 한다. — Baymard 식료품 연구는 담기 컨트롤을 수량 선택기로 바꾸는 방식이 쇼핑을 이어가면서 주문 내용을 이해하는 데 도움이 된다고 정리했다.
- 품절 시 대체 상품 선호를 품목별로 미리 고를 수 있게 하고, 대체 결과를 결제 전에 알린다. — Baymard 식료품 연구는 상품을 구할 수 없을 때 고객이 언제, 어떤 정보로 대체 선호를 정하는지를 핵심 과제로 다룬다.
- 홈에서 지난 주문과 자주 사는 상품으로 바로 돌아갈 수 있게 한다. — Baymard는 반복 주문이 많은 식료품·음식 배달에서 홈의 과거 구매 진입점이 재주문을 돕는다고 정리했다.
- 배송비·최소 주문 금액·봉투비·팁 같은 추가 비용을 장바구니에 도달하기 전에 알린다. — NN/g는 비표준 수수료는 쇼핑 과정 초기에 알려야 하며 그러지 않으면 고객을 잃는다고 정리했다.
- 10분·30분 배송 같은 약속 시간은 실제 주소 기준으로 계산해 보여 주고, 지연되면 바로 갱신한다. — 약속한 도착 시간이 틀리면 재구매 신뢰가 무너진다. (업계 관행)

접근성에서 걸리는 곳:

- 수량 조절기의 +/− 버튼에 '양파 수량 늘리기'처럼 상품 이름이 들어간 접근 가능한 이름을 붙인다.
- 수량이 바뀌면 바뀐 수량과 장바구니 합계를 상태 메시지로 알린다(WCAG 4.1.3).
- +/− 버튼은 최소 24×24 CSS px 이상(WCAG 2.5.8), 가능하면 그보다 크게 만든다.
- 원산지·알레르기 정보를 이미지 속 글자로만 넣지 않고 텍스트로 제공한다.

관련 UI 패턴: 카드 UI, 바텀 내비게이션(탭 바), 터치 타깃 크기, 지각 성능 기법(낙관적 UI·프리페치), 체크아웃·결제 흐름, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드

참고할 실제 서비스:

- [컬리 (Kurly) — 새벽배송 마감 시각 안내와 상품 상세의 원산지·보관 정보 정리](https://www.kurly.com/)
- [Instacart — 품절 시 대체 상품 선택과 장보기 대행자와의 실시간 소통 흐름](https://www.instacart.com)
- [Ocado — 배송 시간대 예약과 지난 주문 기반 '자주 사는 상품' 재구매](https://www.ocado.com)
- [Blinkit — 10분대 배송 약속을 홈 상단에 고정하고 담기 버튼을 수량 조절기로 바꾸는 UI](https://blinkit.com)
- [Zepto — 퀵커머스의 큰 썸네일 그리드와 빠른 담기 중심 목록](https://www.zeptonow.com)
- [Getir — 도착 예정 분 단위 표시와 단순한 카테고리 그리드](https://getir.com)
- [Rappi — 장보기·음식·약국을 한 앱에서 묶은 중남미 슈퍼앱 구조](https://www.rappi.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — grocery delivery apps](https://screensdesign.com/categories/grocery-delivery-apps/)
- [Mobbin — Shopping](https://mobbin.com/explore/mobile/app-categories/shopping)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)

근거 출처:

- [NN/g — Online Shopping for Food and Groceries During Covid-19](https://www.nngroup.com/articles/food-shopping-covid19/)
- [Baymard — Online Grocery Ecommerce UX Research](https://baymard.com/research/online-grocery)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)

### 중고거래·C2C 마켓플레이스

Second-hand & C2C marketplace

개인이 판매자이자 구매자인 유형이다. 상품 정보만큼 상대방에 대한 신뢰가 중요해서, 판매자 평가·인증·안전결제·채팅·신고 기능이 설계의 중심이 된다. 출품 흐름이 짧아야 매물이 늘어난다.

핵심 화면:

- 피드·검색(지역 기반)
- 상품 상세(판매자 정보)
- 판매자 프로필·평가
- 채팅
- 가격 제안
- 안전결제·배송 선택
- 출품(사진·가격·설명)
- 거래 후기
- 신고·차단

핵심 흐름:

- 피드 → 상품 상세 → 판매자 프로필 확인 → 채팅 → 가격 제안 → 안전결제 → 수령 확인 → 후기
- 사진 촬영 → 카테고리·가격 입력 → 거래 방법 선택 → 등록 → 채팅 응답
- 의심 매물 → 신고 → 차단 → 처리 결과 확인

UX 요점과 근거:

- 수수료·배송비·구매자 보호 비용을 가격 옆에 처음부터 밝힌다. — NN/g 신뢰성 연구는 사전 공개(upfront disclosure)를 웹 신뢰의 4요소 중 하나로 꼽았다.
- 판매자 평가·거래 수·응답률 같은 실제 활동 기반 신뢰 지표를 상품 상세에 보여 준다. — NN/g는 리뷰·행동 기반 소셜 프루프를 의사결정을 돕는 인터페이스 패턴으로 정리했다.
- 거짓 '지금 N명이 보는 중' 같은 꾸민 활동 표시를 쓰지 않는다. — Deceptive Patterns는 가짜 리뷰·추천사·활동 메시지로 인기를 부풀리는 것을 가짜 소셜 프루프로 분류한다.
- 콘텐츠 필터, 신고와 빠른 대응, 사용자 차단, 연락처 공개를 기본 기능으로 둔다. — App Store 심사 지침 1.2는 사용자 생성 콘텐츠 앱에 객관적으로 불쾌한 자료 필터·신고·차단·연락처 공개를 요구한다.
- 위치 권한은 동네 인증처럼 필요한 순간에 이유와 함께 요청한다. — NN/g가 인용한 연구에서 이유를 함께 준 권한 요청은 승인 확률이 12% 높았고, 가장 설득력 있는 이유는 승인을 81% 끌어올렸다.
- 카드 결제를 낯선 개인에게 직접 하게 하지 말고 플랫폼의 안전결제(에스크로)를 기본으로 둔다. — Baymard 조사에서 19%가 사이트에 카드 정보를 맡길 만큼 믿지 못해 결제를 포기했다 — 개인 간 거래에서는 이 불안이 더 크다.

접근성에서 걸리는 곳:

- 채팅 새 메시지는 role="log" 영역으로 알려 스크린리더가 도착 순서대로 읽게 한다.
- 출품 사진 업로드는 드래그만이 아니라 파일 선택 버튼으로도 할 수 있게 한다(WCAG 2.5.7).
- 판매자 인증 배지는 아이콘만 두지 말고 '본인 인증 완료' 같은 텍스트를 함께 준다.

관련 UI 패턴: 소셜 프루프, 카드 UI, 채팅 UI와 프롬프트 입력, 푸시 알림과 권한 요청 타이밍, 단계형 폼(한 페이지 한 질문), 다크 패턴: 가짜 긴급성·희소성·숨은 비용

참고할 실제 서비스:

- [당근 (Daangn) — 동네 인증·매너온도 같은 거래 신뢰 지표와 채팅 중심 거래 흐름](https://www.daangn.com)
- [Mercari (メルカリ) — 사진 촬영→AI 가격 제안→배송 방법 선택으로 이어지는 짧은 출품 흐름](https://jp.mercari.com)
- [Vinted — 구매자 보호 수수료를 가격 옆에 명시하고 판매 수수료 없는 출품 흐름](https://www.vinted.com)
- [Depop — 인스타그램형 판매자 프로필과 피드로 탐색하는 중고 패션](https://www.depop.com)
- [eBay — 판매자 평점·거래 수, 경매/즉시구매 구분 등 오래 다듬어진 신뢰 표시](https://www.ebay.com)
- [Xianyu (闲鱼) — 알리바바 계정·신용 점수와 연결된 중화권 중고거래](https://www.goofish.com)
- [Carousell — 판매자 응답률·인증 배지와 가격 제안(오퍼) 흐름](https://www.carousell.sg)
- [OLX — 인도·남미 등 신흥 시장의 지역 기반 분류광고와 안전 거래 안내](https://www.olx.in)
- [번개장터 — 안전결제(에스크로)를 거래 흐름 기본값으로 둔 국내 중고거래](https://www.bunjang.co.kr)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Shopping](https://mobbin.com/explore/mobile/app-categories/shopping)
- [Mobbin — Lifestyle](https://mobbin.com/explore/mobile/app-categories/lifestyle)
- [Page Flows — iOS](https://pageflows.com/ios/)

근거 출처:

- [NN/g — Trustworthiness in Web Design: 4 Credibility Factors](https://www.nngroup.com/articles/trustworthy-design/)
- [NN/g — Social Proof in the User Experience](https://www.nngroup.com/articles/social-proof-ux/)
- [Deceptive Patterns — Fake social proof](https://www.deceptive.design/types/fake-social-proof/)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [NN/g — 3 Design Considerations for Effective Mobile-App Permission Requests](https://www.nngroup.com/articles/permission-requests/)
- [Baymard — Cart Abandonment Rate: 50 Statistics](https://baymard.com/blog/cart-abandonment-rate)

### 라이브 커머스

Livestream shopping

실시간 방송을 보면서 진행자에게 묻고 바로 사는 유형이다. 영상 위에 상품 카드·채팅·구매 버튼을 겹쳐야 하므로 영상을 가리지 않는 배치, 방송 중 끊김 없는 결제, 진행자의 신뢰도가 중요하다.

핵심 화면:

- 라이브 목록·예고(알림 신청)
- 방송 시청 화면(영상+채팅+상품 카드)
- 상품 목록 시트
- 상품 상세 시트
- 결제 시트
- 다시보기
- 판매자 채널

핵심 흐름:

- 추천 영상 피드 → 라이브 진입 → 채팅으로 질문 → 상품 카드 → 결제 시트 → 방송으로 복귀
- 방송 예고 → 알림 신청 → 시작 알림 → 시청 → 구매
- 다시보기 → 상품 구간 이동 → 구매

UX 요점과 근거:

- 방송을 떠나지 않고 상품 상세 확인과 결제를 끝낼 수 있게 한다. — NN/g 라이브 커머스 가이드라인은 '매끄러운 쇼핑과 체크아웃 경험'과 '고객 지원에 쉽게 닿게 하기'를 성공 조건으로 꼽았다.
- 진행자가 실시간 질문에 답하는 흐름을 살려 채팅을 영상 가까이에 두고, 질문이 묻히지 않게 한다. — NN/g 중국 사용자 연구에서 참가자들은 진행자가 질문에 즉시 전문적으로 답해 줄 때 라이브 쇼핑을 가치 있게 느꼈다.
- 진행자가 대가를 받고 추천하는지 고지하고, 할인·혜택 조건을 정확하게 보여 준다. — NN/g는 인플루언서 추천이 대가 때문인지에 대한 신뢰 문제를 라이브 커머스의 위험으로 지적했다.
- 방송 예고와 알림 신청을 사용자의 관심사·지역에 맞춰 보여 준다. — NN/g 가이드라인 7번은 사용자의 관심사와 지역에 맞춰 방송을 홍보하라고 정리했다.
- '마감 임박' 타이머는 실제 방송 혜택 마감에만 쓴다. — Deceptive Patterns는 가짜 시간 제한으로 행동을 재촉하는 것을 가짜 긴급성으로 분류한다.

접근성에서 걸리는 곳:

- 라이브 영상에 실시간 자막을 제공한다(WCAG 1.2.4 실시간 캡션).
- 채팅이 빠르게 흐를 때 스크린리더가 모든 메시지를 읽어 흐름을 끊지 않도록, 채팅 읽기 끄기·일시 정지 옵션을 둔다.
- 영상 위에 겹친 버튼과 글자는 영상 밝기와 무관하게 대비를 확보하도록 반투명 배경을 깐다(WCAG 1.4.3).

관련 UI 패턴: 바텀 시트, 채팅 UI와 프롬프트 입력, 체크아웃·결제 흐름, 푸시 알림과 권한 요청 타이밍, 다크 패턴: 가짜 긴급성·희소성·숨은 비용

참고할 실제 서비스:

- [Whatnot — 라이브 경매 입찰 버튼·남은 시간을 영상 위에 겹쳐 보여 주는 화면](https://www.whatnot.com)
- [TikTok Shop — 숏폼·라이브 영상 하단에 상품 카드와 장바구니를 붙인 구조](https://shop.tiktok.com)
- [Douyin (抖音) — 추천 영상 사이에 라이브 방송을 끼워 넣는 발견 흐름(NN/g 연구 대상)](https://www.douyin.com)
- [네이버 쇼핑라이브 — 방송 중 상품 목록·혜택·알림 신청을 한 화면에 정리](https://shoppinglive.naver.com)
- [Grip (그립) — 판매자-시청자 채팅과 즉시 구매를 묶은 국내 라이브 커머스 앱](https://www.grip.show)
- [Shopee Live — 동남아 몰 앱 안의 라이브 탭과 방송 중 쿠폰 지급](https://shopee.sg)
- [Amazon Live — 라이브 영상 옆에 상품 캐러셀을 두는 서구형 라이브 쇼핑](https://www.amazon.com/live)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — live streaming apps](https://screensdesign.com/categories/live-streaming-apps/)
- [Mobbin — Shopping](https://mobbin.com/explore/mobile/app-categories/shopping)
- [Mobbin — Entertainment](https://mobbin.com/explore/mobile/app-categories/entertainment)

근거 출처:

- [NN/g — How to Create a Successful Livestream-Ecommerce Experience](https://www.nngroup.com/articles/successful-livestream-ecommerce-guidelines/)
- [NN/g — Livestream Ecommerce Supports Both Goal-Oriented and Impulsive Shoppers](https://www.nngroup.com/articles/how-livestream-supports-shoppers/)
- [NN/g — Livestream Ecommerce: What We Can Learn from China](https://www.nngroup.com/articles/livestream-ecommerce-china/)
- [Deceptive Patterns — Fake urgency](https://www.deceptive.design/types/fake-urgency/)

### 음식 배달

Food delivery & takeout

메뉴를 고르고 옵션을 정해 주문한 뒤 도착까지 기다리는 유형이다. 메뉴 옵션 선택, 수수료가 투명한 결제, 주문 이후 상태 추적이 핵심이고, 같은 가게를 다시 주문하는 경우가 많다.

핵심 화면:

- 홈(주소·카테고리)
- 가게 목록(배달비·예상 시간)
- 가게 메뉴
- 메뉴 옵션 시트
- 장바구니
- 결제
- 주문 상태 추적(지도)
- 리뷰 작성
- 주문 내역·재주문

핵심 흐름:

- 주소 설정 → 카테고리 → 가게 목록 → 메뉴 → 옵션 선택 → 장바구니 → 결제 → 상태 추적 → 수령 → 리뷰
- 주문 내역 → 같은 메뉴 다시 담기 → 결제
- 지연 알림 → 고객 지원 채팅 → 보상·취소

UX 요점과 근거:

- 주문 뒤에는 접수→조리→픽업→도착 단계를 한 상태 추적 화면에서 쉬운 말로 보여 주고, 최신 단계를 가장 위에 둔다. — NN/g 상태 추적 가이드라인은 최신 업데이트 우선, 전문 용어 없는 쉬운 말, 고객센터와 같은 정보 제공을 권한다.
- 배달 상태는 잠금 화면의 라이브 액티비티처럼 앱을 열지 않아도 보이는 곳에 띄우되, 광고는 넣지 않는다. — Apple HIG는 라이브 액티비티를 시작과 끝이 정해진 8시간 이하의 작업에 쓰고, 광고·프로모션에 쓰지 말라고 한다.
- 메뉴 옵션(맵기·추가 재료·알레르기)은 필수/선택을 구분해 한 시트에서 고르게 한다. — Baymard 음식 배달 연구는 메뉴 이해, 올바른 커스터마이즈, 수령 방식 확인을 주문 흐름의 핵심 과제로 정리했다.
- 배달비·서비스 수수료·소액 주문 수수료를 가게 목록과 장바구니에서 미리 보여 준다. — NN/g는 비표준 수수료와 특수 배송비를 상품 페이지 단계에서 최소한 추정치로라도 알리라고 권한다.
- 재주문 진입점을 홈에 둔다. — Baymard 2026 벤치마크는 반복 주문·식이 정보·커스터마이즈·수령 방식을 음식 배달 모바일 경험의 평가 축으로 다뤘다.
- '남은 시간' 같은 희소성 표시는 실제 마감 조건에만 쓰고, 타이머가 끝나면 바로 결제로 갈 수 있게 한다. — Growth.Design의 Uber Eats 분석은 희소성을 윤리적으로 쓰는 법을 다루며, 시간이 얼마 남지 않았을 때 결제 페이지로 바로 보내지 않는 마찰을 지적했다.

접근성에서 걸리는 곳:

- 지도 위 배달원 위치만으로 정보를 주지 말고 '도착까지 약 8분' 같은 텍스트를 함께 둔다.
- 상태가 바뀔 때 스크린리더에 상태 메시지로 알린다(WCAG 4.1.3).
- 옵션 시트의 라디오·체크박스는 그룹 이름(필수 여부 포함)을 가진 fieldset/legend로 묶는다.

관련 UI 패턴: OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 바텀 시트, 카드 UI, 푸시 알림과 권한 요청 타이밍, 체크아웃·결제 흐름, 다크 패턴: 가짜 긴급성·희소성·숨은 비용

참고할 실제 서비스:

- [배달의민족 — 가게 목록의 배달팁·최소주문·예상 시간 표시와 주문 진행 단계 화면](https://www.baemin.com)
- [DoorDash — 배달 추적 지도와 단계별 상태(주문 접수→조리→픽업→도착) 표시](https://www.doordash.com)
- [Uber Eats — 메뉴 옵션 선택 시트와 배달비·서비스 수수료 분리 표시](https://www.ubereats.com)
- [Deliveroo — 알레르기 정보와 메뉴 커스터마이즈를 상세에서 처리하는 방식](https://deliveroo.co.uk)
- [Wolt — 정돈된 큰 사진 메뉴와 배달 상태 알림 문구](https://wolt.com)
- [Swiggy — 음식·퀵커머스·식당 예약을 한 앱에 묶은 인도 슈퍼앱 구조](https://www.swiggy.com)
- [Zomato — 식당 리뷰·사진과 배달 주문을 함께 다루는 화면](https://www.zomato.com)
- [Meituan (美团) — 배달·식당·생활 서비스를 아우르는 중국 최대 생활 플랫폼](https://www.meituan.com)
- [iFood — 중남미 최대 음식 배달 앱의 카테고리 그리드와 쿠폰 표시](https://www.ifood.com.br)
- [foodpanda — 아시아 여러 국가에서 같은 구조로 운영되는 배달 앱의 지역화](https://www.foodpanda.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Food Delivery](https://mobbin.com/explore/mobile/app-categories/food-delivery-app)
- [ScreensDesign — food delivery apps](https://screensdesign.com/categories/food-delivery-apps/)
- [ScreensDesign — restaurant finder apps](https://screensdesign.com/categories/restaurant-finder-apps/)

근거 출처:

- [NN/g — Status Trackers and Progress Updates: 16 Design Guidelines](https://www.nngroup.com/articles/status-tracker-progress-update/)
- [Apple HIG — Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities)
- [Baymard — Food Delivery & Takeout UX Research](https://baymard.com/research/online-food-delivery)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)
- [Growth.Design — Uber Eats: How To Ethically Use Scarcity To Increase Sales](https://growth.design/case-studies/uber-eats-scarcity)


## 커뮤니케이션·소셜 (4개)

### 메신저·채팅

Messaging & chat

실시간으로 메시지를 주고받는 유형이다. 누가 보낸 메시지인지, 전송·읽음 상태가 어떤지 한눈에 보여야 하고, 알림을 존중하는 기본값과 프라이버시 제어가 중요하다.

핵심 화면:

- 대화 목록
- 대화방
- 메시지 입력(첨부·이모지)
- 미디어·파일 보기
- 그룹 정보·멤버
- 프로필
- 알림 설정
- 검색
- 통화 화면

핵심 흐름:

- 대화 목록 → 대화방 → 입력 → 전송 → 읽음 확인
- 대화 목록 → 새 그룹 → 멤버 선택 → 이름 정하기 → 첫 메시지
- 알림 → 대화방 진입 → 답장 → 알림 끄기

UX 요점과 근거:

- 참여자별 메시지를 색·정렬·이름으로 뚜렷하게 구분한다. — NN/g 채팅 가이드라인 9번은 서로 다른 참여자의 메시지를 시각적으로 구분하라고 한다.
- 응답이 늦을 수 있으면 예상 응답 시간과 상대 상태를 알린다. — NN/g 채팅 가이드라인은 대기 시간을 줄이고 응답 속도를 계속 알려 주라고 권한다.
- 첫 실행 직후 알림 권한을 묻지 말고, 알림이 어떤 내용을 담을지 먼저 설명한다. 알림 끄기는 숨기지 않는다. — NN/g는 첫 실행 직후 권한 요청, 알림 내용 미설명, 몰아서 보내기, 끄기 어렵게 만들기를 푸시 알림의 대표 실수로 꼽았다.
- 앱 안에서 알림 설정을 관리할 수 있게 하고, 마케팅 알림은 명시적 동의 없이 보내지 않는다. — Apple HIG는 동의 없는 마케팅 알림을 금지하고, Time Sensitive 등급은 지금 중요한 알림에만 쓰라고 한다.
- 유료 '친밀감' 기능(자동 메시지로 1:1 대화처럼 보이게 하기)은 실제 대화인지 분명히 밝힌다. — NN/g K-Pop 메시지 앱 연구는 자동화로 친밀감을 흉내 내는 방식에 신중하라고 지적했고, 구독 해지를 죄책감으로 막는 다크 패턴을 지적했다.
- 계정이 있다면 앱 안에서 계정 삭제를 쉽게 찾을 수 있게 둔다. — Apple HIG는 계정 삭제 경로를 개인정보 처리방침 속에 묻지 말라고 하며, App Store 지침 5.1.1(v)은 계정 생성 앱에 앱 내 삭제를 요구한다.

접근성에서 걸리는 곳:

- 메시지 목록은 role="log"(암묵적 aria-live=polite)로 만들어 새 메시지를 도착 순서대로 알린다 — 입력 중인 사용자를 끊지 않게 assertive는 피한다.
- 보낸 사람·시간·읽음 상태를 말풍선 위치나 색이 아닌 텍스트로도 제공한다(WCAG 1.4.1).
- 음성 메시지에는 받아쓰기(텍스트 변환)를, 이미지에는 대체 텍스트 입력란을 둔다.
- 스와이프로 답장하기 같은 제스처에는 길게 누르기 메뉴 같은 대체 조작을 둔다(WCAG 2.5.1).

관련 UI 패턴: 채팅 UI와 프롬프트 입력, 푸시 알림과 권한 요청 타이밍, 제스처 설계와 대체 조작, 알림: 토스트·배너·인라인, 설정 화면, 바텀 내비게이션(탭 바)

참고할 실제 서비스:

- [카카오톡 — 채팅방 안 송금·선물·예약 등 기능을 붙여도 대화 흐름이 유지되는 구조](https://www.kakaocorp.com/page/service/service/KakaoTalk)
- [LINE — 스티커 중심 표현과 읽음 표시, 공식 계정 채팅의 일본·대만·태국 표준](https://line.me)
- [WhatsApp — 전송·도착·읽음 체크 표시와 종단간 암호화 고지](https://www.whatsapp.com)
- [Telegram — 대규모 채널·그룹 관리와 메시지 편집·예약 전송](https://telegram.org)
- [Signal — 사라지는 메시지·안전 번호 확인 등 프라이버시 기능을 단순하게 노출](https://signal.org)
- [WeChat (微信) — 채팅 위에 결제·미니프로그램을 얹은 슈퍼앱 구조(NN/g 연구 대상)](https://www.wechat.com)
- [Zalo — 베트남 대표 메신저의 공식 계정·결제 연동](https://zalo.me)
- [Messenger — 반응(이모지 리액션)·답장 스레드·통화 전환 UI](https://www.messenger.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Communication](https://mobbin.com/explore/mobile/app-categories/communication)
- [ScreensDesign — messaging apps](https://screensdesign.com/categories/messaging-apps/)
- [Mobbin — Web Chat Application](https://mobbin.com/explore/web/app-categories/web-chat-application)

근거 출처:

- [NN/g — The User Experience of Customer-Service Chat: 20 Guidelines](https://www.nngroup.com/articles/chat-ux/)
- [NN/g — Five Mistakes in Designing Mobile Push Notifications](https://www.nngroup.com/articles/push-notification/)
- [Apple HIG — Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)
- [NN/g — K-Pop Apps Create the Illusion of Private Messaging with Celebrities](https://www.nngroup.com/articles/kpop-private-messaging/)
- [Apple HIG — Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts)

### 커뮤니티·포럼

Community & forum

주제별로 글을 쓰고 댓글로 토론하는 유형이다. 긴 글과 중첩 댓글을 읽기 쉽게 보여 주는 것, 투표·평판으로 좋은 글을 올리는 것, 신고·차단·규칙 안내로 공간을 안전하게 지키는 것이 핵심이다.

핵심 화면:

- 커뮤니티(게시판) 목록
- 게시글 피드(정렬)
- 게시글 상세·댓글 스레드
- 글쓰기
- 프로필·활동 내역
- 알림
- 신고·차단
- 커뮤니티 규칙·소개

핵심 흐름:

- 피드 → 정렬(인기·최신) → 게시글 → 댓글 읽기 → 투표·댓글 → 다시 피드의 같은 위치로
- 커뮤니티 검색 → 규칙 확인 → 가입 → 첫 글 작성
- 불쾌한 글 → 신고 사유 선택 → 사용자 차단

UX 요점과 근거:

- 게시글을 보고 목록으로 돌아오면 원래 읽던 스크롤 위치로 돌려 준다. — NN/g 스크롤 동작 연구는 상세를 보고 돌아왔을 때 위치를 기억해야 하는 경우를 정리했다.
- 무한 스크롤을 쓴다면 '더 보기' 버튼이나 페이지 표시를 섞어 다시 찾기와 푸터 접근을 살린다. — NN/g는 무한 스크롤이 다시 찾기 어려움, 끝났다는 착각, 푸터 접근 불가, 접근성 문제를 일으킨다고 정리했다.
- 필터·신고·차단·운영자 연락처를 기본 기능으로 둔다. — App Store 심사 지침 1.2는 사용자 생성 콘텐츠 앱에 이 네 가지를 요구한다.
- 글을 읽는 데 로그인을 요구하지 않는다 — 쓰기·투표 시점에만 묻는다. — NN/g는 로그인 벽이 첫 경험에 있어서는 안 되며 사용자가 크게 이득을 볼 때만 쓰라고 한다.
- 추천 피드에는 왜 이 글이 보이는지(구독·인기·관심사)를 밝히고 사용자가 조정하게 한다. — NN/g 추천 가이드라인은 데이터 출처를 명확히 밝히고, 추천 범주를 나누고, 사용자가 추천을 조정할 수 있게 하라고 권한다.
- 공개 범위(커뮤니티 내/전체 공개)를 글쓰기 화면에서 분명히 보여 준다. — NN/g는 소셜 미디어에서 서로 다른 관계의 사람들이 한 공간에 섞이는 문제(merging contexts)를 UX 설계 과제로 지적했다.

접근성에서 걸리는 곳:

- 중첩 댓글은 들여쓰기만이 아니라 목록 구조(ul/li)와 'N단계 답글' 정보로 스크린리더에 계층을 전달한다.
- 투표 버튼은 '추천, 현재 128' 같은 상태를 aria-pressed와 숫자로 함께 알린다.
- 글 제목·소제목에 제목 태그를 써서 스크린리더 사용자가 제목 단위로 건너뛸 수 있게 한다 — NN/g 연구에서 스크린리더는 정보를 순서대로만 읽어 훑어보기가 어렵다.

관련 UI 패턴: 무한 스크롤 vs 페이지네이션 vs 더보기, 카드 UI, 빈 상태, 로그인·회원가입, 알림: 토스트·배너·인라인, 스크린리더 대응과 시맨틱 마크업

참고할 실제 서비스:

- [Reddit — 추천/비추천 투표와 중첩 댓글, 커뮤니티별 규칙 고지](https://www.reddit.com)
- [Discord — 서버-채널 구조와 역할(권한) 기반 커뮤니티 운영 도구](https://discord.com)
- [Discourse — 신뢰 레벨에 따라 권한을 넓히는 오픈소스 포럼 소프트웨어](https://www.discourse.org)
- [Stack Overflow — 질문-답변 채택·평판 점수로 품질을 끌어올리는 구조](https://stackoverflow.com)
- [디시인사이드 — 갤러리 단위 커뮤니티와 개념글(추천) 승격 방식](https://www.dcinside.com)
- [블라인드 (Blind) — 회사 이메일 인증 기반 익명 커뮤니티의 신원·익명성 균형](https://www.teamblind.com)
- [Zhihu (知乎) — 중화권 질문-답변 커뮤니티의 답변 정렬·찬성 표시](https://www.zhihu.com)
- [PTT (批踢踢) — 텍스트 위주 게시판 문화가 남아 있는 대만 대형 커뮤니티](https://www.ptt.cc)
- [5ch — 익명 스레드형 게시판의 일본식 구조](https://5ch.net)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Social Networking](https://mobbin.com/explore/mobile/app-categories/social-networking)
- [ScreensDesign — social media apps](https://screensdesign.com/categories/social-media-apps/)
- [Mobbin — Reference](https://mobbin.com/explore/mobile/app-categories/reference)

근거 출처:

- [NN/g — Designing Scroll Behavior: When to Save a User's Place](https://www.nngroup.com/articles/saving-scroll-position/)
- [NN/g — Infinite Scrolling: When to Use It, When to Avoid It](https://www.nngroup.com/articles/infinite-scrolling-tips/)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [NN/g — Login Walls Stop Users in Their Tracks](https://www.nngroup.com/articles/login-walls/)
- [NN/g — UX Guidelines for Recommended Content](https://www.nngroup.com/articles/recommendation-guidelines/)
- [NN/g — Social Media Natives: Growing Up with Social Networking](https://www.nngroup.com/articles/social-media-natives/)

### SNS 피드(사진·숏폼)

Social feed (photo & short video)

추천 알고리즘이 고른 사진·영상을 끝없이 넘기며 보는 유형이다. 몰입을 만드는 설계가 곧 과몰입 위험이기도 해서, 사용자가 피드를 이해하고 조절할 수 있게 하는 장치와 업로드·공유 흐름이 함께 중요하다.

핵심 화면:

- 추천 피드
- 팔로잉 피드
- 스토리·짧은 영상 뷰어
- 게시물 상세·댓글
- 업로드(촬영·편집·캡션)
- 프로필
- 탐색·검색
- 알림
- DM

핵심 흐름:

- 앱 실행 → 추천 피드 → 좋아요·댓글·공유 → 프로필 → 팔로우
- 촬영 → 편집(필터·음악) → 캡션·공개 범위 → 업로드
- 피드의 원치 않는 콘텐츠 → '관심 없음' → 피드 변화 확인

UX 요점과 근거:

- '관심 없음'·키워드 숨기기처럼 사용자가 추천을 직접 조정하는 도구를 두고, 추천 이유를 밝힌다. — NN/g 추천 가이드라인은 데이터 출처를 밝히고 사용자가 추천을 세밀하게 조정할 수 있게 하라고 권한다. Growth.Design 분석은 TikTok 피드가 수동 설정보다 행동 데이터에 훨씬 더 의존한다고 지적했다.
- 같은 종류만 반복해서 보여 주지 않도록 다양성을 섞는다. — NN/g는 과도한 개인화가 획일적 경험, 콘텐츠 피로, 중복, 에코 체임버, '소름 끼치는' 느낌을 만든다고 정리했다.
- 무한 스크롤·자동 재생·연속 기록 같은 장치는 시청 시간 알림이나 끝 지점과 함께 설계한다. — Deceptive Patterns는 무한 스크롤, 당겨서 새로고침, 자동 재생, 연속 기록, 사회적 인정 루프를 중독적 설계의 예로 든다.
- 전체 화면 세로 영상 피드는 한 번에 하나에 집중하게 해 참여를 높이지만, 소리·자막을 바로 켜고 끌 수 있게 한다. — Growth.Design은 자체 사례에서 전체 화면 기본값으로 참여가 280% 늘었다고 보고했다.
- 콘텐츠 필터·신고·차단과 연락처를 기본 기능으로 둔다. — App Store 심사 지침 1.2는 소셜 미디어와 AI 콘텐츠 생성 앱을 포함한 UGC 앱에 이를 요구한다.
- 업로드 화면에서 공개 범위(전체·친구·비공개)를 게시 직전에 다시 보여 준다. — NN/g는 소셜 미디어에서 서로 다른 관계의 사람들이 한곳에 섞이는 문제(merging contexts)가 사용자를 곤란하게 한다고 지적했다.

접근성에서 걸리는 곳:

- 자동 재생 영상은 5초 넘게 움직이면 멈춤·숨김 수단을 준다(WCAG 2.2.2). 기본값은 소리 끔으로 둔다.
- 업로드 시 대체 텍스트 입력란과 자동 자막 생성을 제공하고, 크리에이터가 자막을 고칠 수 있게 한다.
- 세로 스와이프만으로 다음 영상으로 넘기게 하지 말고 버튼 대체 조작을 둔다(WCAG 2.5.1).
- 번쩍이는 효과 필터는 1초에 3회 넘게 깜빡이지 않게 한다(WCAG 2.3.1).

관련 UI 패턴: 무한 스크롤 vs 페이지네이션 vs 더보기, 제스처 설계와 대체 조작, 모션 감소 대응, 카드 UI, 푸시 알림과 권한 요청 타이밍, 다크 패턴: 강제 행동·방해·잔소리

참고할 실제 서비스:

- [Instagram — 사진·릴스·스토리를 탭과 상단 링으로 나눈 피드 구성](https://www.instagram.com)
- [TikTok — 전체 화면 세로 영상 피드와 추천/팔로잉 탭 전환](https://www.tiktok.com)
- [Threads — 텍스트 중심 피드와 팔로잉/추천 피드 선택](https://www.threads.com)
- [Bluesky — 사용자가 피드 알고리즘을 골라 쓰는 맞춤 피드 구조](https://bsky.app)
- [BeReal — 하루 한 번 알림·전후면 동시 촬영으로 피드 소비량을 제한한 설계](https://bereal.com)
- [Xiaohongshu (小红书) — 두 열 이미지 카드 피드와 검색 중심의 후기 탐색](https://www.xiaohongshu.com)
- [Pinterest — 메이슨리 그리드와 보드 저장 중심의 수집형 피드](https://www.pinterest.com)
- [Weibo (微博) — 실시간 검색 순위와 짧은 글 피드](https://weibo.com)
- [ShareChat — 인도 지역 언어별 피드를 앞세운 SNS](https://sharechat.com)
- [Kwai — 남미에서 널리 쓰이는 숏폼 피드](https://www.kwai.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Social Networking](https://mobbin.com/explore/mobile/app-categories/social-networking)
- [ScreensDesign — social media apps](https://screensdesign.com/categories/social-media-apps/)
- [ScreensDesign — video editor apps](https://screensdesign.com/categories/video-editor-apps/)

근거 출처:

- [NN/g — UX Guidelines for Recommended Content](https://www.nngroup.com/articles/recommendation-guidelines/)
- [NN/g — The Dangers of Overpersonalization](https://www.nngroup.com/articles/overpersonalization/)
- [Deceptive Patterns — Addictive design](https://www.deceptive.design/types/addictive-design/)
- [Growth.Design — The Psychology Behind TikTok's Addictive Feed](https://growth.design/case-studies/tiktok-feed-psychology)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [NN/g — Social Media Natives: Growing Up with Social Networking](https://www.nngroup.com/articles/social-media-natives/)

### 데이팅

Dating

낯선 사람을 프로필로 판단하고 대화를 시작하는 유형이다. 안전(인증·신고·차단·위치 노출 제어)과 프로필 표현이 핵심이며, 유료 전환 장치가 많아 다크 패턴을 특히 조심해야 한다.

핵심 화면:

- 온보딩(사진·기본 정보·선호)
- 추천 카드
- 프로필 상세
- 매칭 목록
- 채팅
- 안전 센터·신고
- 필터(거리·나이)
- 유료 플랜·부스트
- 계정·탈퇴

핵심 흐름:

- 가입 → 본인·사진 인증 → 프로필 작성 → 추천 카드 → 좋아요 → 매칭 → 채팅
- 불쾌한 메시지 → 신고 → 차단 → 확인
- 무료 한도 도달 → 유료 플랜 안내 → 가격·갱신 조건 확인 → 결제 또는 닫기

UX 요점과 근거:

- 신고와 차단은 프로필·채팅 어디서든 두 번 안에 닿게 하고, 콘텐츠 필터와 운영자 연락처를 둔다. — App Store 심사 지침 1.2는 UGC 앱에 필터·신고·빠른 대응·차단·연락처를 요구하며, 무작위·익명 채팅 중심 서비스는 거절될 수 있다고 적는다.
- 위치 권한은 거리 기반 추천을 시작하는 순간 이유와 함께 요청하고, 정확한 위치 대신 거리 범위만 남에게 보여 준다. — NN/g가 인용한 연구에서 이유가 있는 권한 요청은 승인 확률이 12% 높았다. 정확한 위치 노출은 안전 문제로 이어진다.
- 유료 전환 화면의 각 요소는 그 순간 사용자에게 분명한 가치를 줄 때만 둔다. — Growth.Design의 Tinder 분석은 화면의 모든 단어·요소가 그 순간에 가치를 더해야 자리를 얻는다고 정리했다.
- 유료 플랜 거절 버튼에 죄책감을 주는 문구를 쓰지 않고, 같은 권유를 반복해 띄우지 않는다. — Deceptive Patterns는 감정적으로 조종하는 거절 문구를 컨펌셰이밍, 반복 요청으로 하려던 일을 방해하는 것을 잔소리로 분류한다.
- 구독 가격은 청구 총액과 주기로 표시하고, 앱 안에서 해지·계정 삭제를 쉽게 찾게 한다. — Apple HIG는 인앱 구매마다 총 청구 가격을 표시하라고 한다. Deceptive Patterns는 가입은 쉽고 해지는 어려운 구조를 해지 방해로 분류한다.
- 만남 전 안전 수칙과 위급 시 도움받는 방법을 안전 센터에 모아 둔다. — 낯선 사람과 오프라인에서 만나는 서비스의 기본 책임이다. (업계 관행)

접근성에서 걸리는 곳:

- 스와이프 카드에는 '좋아요'·'넘기기' 버튼을 함께 두어 스와이프 없이도 쓸 수 있게 한다(WCAG 2.5.1).
- 프로필 사진에 사용자가 대체 텍스트를 쓸 수 있게 하고, 프로필의 핵심 정보는 이미지 밖 텍스트로 둔다.
- 매칭 성공 애니메이션은 모션 감소 설정을 따른다(prefers-reduced-motion).

관련 UI 패턴: 제스처 설계와 대체 조작, 카드 UI, 온보딩, 가격표, 다크 패턴: 컨펌셰이밍·트릭 문구, 다크 패턴: 해지 방해·숨은 구독, 푸시 알림과 권한 요청 타이밍

참고할 실제 서비스:

- [Tinder — 좌우 스와이프 카드와 매칭 후 채팅 전환, 안전 도구 모음](https://tinder.com)
- [Bumble — 여성이 먼저 메시지를 보내는 규칙과 사진 인증](https://bumble.com)
- [Hinge — 프로필의 특정 사진·답변에 '좋아요'와 댓글을 다는 대화 시작 방식](https://hinge.co)
- [Pairs (ペアーズ) — 본인 확인·커뮤니티(관심사) 기반 매칭의 일본 데이팅 앱](https://www.pairs.lv)
- [Tantan (探探) — 중국 시장의 스와이프형 매칭 앱](https://thetantanapp.com)
- [Badoo — 사진 인증 배지와 신고 흐름을 앞세운 유럽 대형 데이팅 앱](https://badoo.com)
- [Aisle — 인도 시장의 진지한 관계 지향 매칭과 프로필 검증](https://www.aisle.co)
- [Coffee Meets Bagel — 하루 정해진 수의 추천만 보여 주는 속도 제한형 매칭](https://coffeemeetsbagel.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Dating](https://mobbin.com/explore/mobile/app-categories/dating-app)
- [ScreensDesign — dating apps](https://screensdesign.com/categories/dating-apps/)
- [Paywall Screens](https://www.paywallscreens.com)

근거 출처:

- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [NN/g — 3 Design Considerations for Effective Mobile-App Permission Requests](https://www.nngroup.com/articles/permission-requests/)
- [Growth.Design — How Tinder Converts 8% Of Singles Into Customers](https://growth.design/case-studies/tinder-monetization)
- [Deceptive Patterns — Confirmshaming](https://www.deceptive.design/types/confirmshaming/)
- [Apple HIG — In-app purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase)


## 콘텐츠·미디어 (6개)

### 영상 스트리밍(OTT)

Video streaming (OTT)

방대한 영상 카탈로그에서 볼 것을 고르고 끊김 없이 이어 보는 유형이다. TV·모바일·웹을 오가므로 리모컨 포커스 이동, 이어보기, 프로필 분리, 플레이어 제어가 설계의 중심이다.

핵심 화면:

- 프로필 선택
- 홈(행 단위 추천·이어보기)
- 작품 상세(회차 목록)
- 검색
- 플레이어(자막·음성·속도)
- 다운로드
- 내가 찜한 콘텐츠
- 키즈 프로필

핵심 흐름:

- 프로필 선택 → 홈 → 이어보기 → 재생
- 홈 → 검색 → 작품 상세 → 회차 선택 → 재생 → 자막 언어 변경
- 작품 상세 → 다운로드 → 오프라인 재생

UX 요점과 근거:

- TV에서는 리모컨 클릭 수를 줄이고, 화면 요소가 재생 중인 콘텐츠를 가리지 않게 한다. — NN/g 스마트 TV 연구는 리모컨 버튼 누름 최소화, 콘텐츠 가리지 않기, 명확한 위계·내비게이션 단서, 검색 지원, 결정 지원을 핵심으로 꼽았다.
- TV 화면은 약 3m(10피트) 거리에서 D-pad로 움직인다는 전제로 글자 크기와 포커스 표시를 정한다. — Android TV 디자인 가이드는 TV와 시청자 사이 평균 거리를 3m로 보고, 대부분의 TV가 D-pad로 UI를 탐색한다고 설명한다.
- 시스템 플레이어를 우선 쓰고, 영상은 원래 화면비로 보여 주며, 플레이어 위 추가 동작은 한두 단계 안에 끝나게 한다. — Apple HIG의 영상 재생 지침이다.
- 라이브 콘텐츠는 한 번(또는 0번) 탭으로 재생을 시작하고, 지금 생방송임이 분명히 보이게 한다. — Apple HIG 라이브 시청 앱 지침이며, '보기·처음부터·녹화·찜' 같은 동작을 앱 전체에서 같은 순서로 두라고 한다.
- 추천 행은 '시청 기록 기반'처럼 출처를 밝히고 범주를 나눈다. — NN/g 추천 가이드라인의 권고이며, 과도한 개인화는 콘텐츠 피로와 에코 체임버를 만든다.
- 키즈 프로필에서는 자동 재생 다음 화를 끄는 옵션을 둔다. — Deceptive Patterns는 어린이 TV 프로그램의 자동 재생을 중독적 설계 사례로 든다.

접근성에서 걸리는 곳:

- 자막(WCAG 1.2.2)과 화면 해설(WCAG 1.2.5)을 제공하고, 자막 글자 크기·배경을 사용자가 바꿀 수 있게 한다.
- TV·웹 모두 현재 포커스가 어디인지 크고 뚜렷하게 보여 준다(WCAG 2.4.7) — 리모컨 사용자는 포커스 표시가 유일한 위치 단서다.
- 플레이어 버튼은 키보드·스위치로 조작 가능해야 하고, 재생/일시정지에 접근 가능한 이름을 단다.
- 미리보기 자동 재생은 끌 수 있게 한다(WCAG 2.2.2).

관련 UI 패턴: 카드 UI, 포커스 관리와 포커스 표시, 키보드 접근성, 크로스플랫폼 일관성, 로딩 상태: 스켈레톤·스피너·진행률, 다크 모드와 테마

참고할 실제 서비스:

- [Netflix — 프로필 선택, 행(row) 단위 추천, 미리보기 재생, 이어보기](https://www.netflix.com)
- [YouTube — 자막·재생 속도·챕터 등 플레이어 제어와 추천 피드](https://www.youtube.com)
- [Disney+ — 브랜드별 허브 타일과 키즈 프로필](https://www.disneyplus.com)
- [iQIYI (爱奇艺) — 아시아 드라마 중심 OTT의 회차 목록·자막 언어 선택](https://www.iq.com)
- [JioHotstar — 스포츠 라이브와 다국어 오디오 트랙 전환](https://www.hotstar.com)
- [Viu — 동남아 시장의 다국어 자막 OTT](https://www.viu.com)
- [TVING — 실시간 TV와 VOD를 함께 두는 국내 OTT](https://www.tving.com)
- [U-NEXT — 영상·만화·잡지를 한 구독으로 묶은 일본 OTT](https://video.unext.jp)
- [Globoplay — 방송사 기반 OTT의 라이브 채널·VOD 병행](https://globoplay.globo.com)
- [Mubi — 편집자가 고른 큐레이션 중심의 작은 카탈로그 탐색](https://mubi.com)
- [Bilibili (哔哩哔哩) — 영상 위를 흐르는 탄막 댓글과 시청 참여](https://www.bilibili.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Streaming](https://mobbin.com/explore/mobile/app-categories/streaming-app)
- [Mobbin — Entertainment](https://mobbin.com/explore/mobile/app-categories/entertainment)
- [Android Developers — TV design](https://developer.android.com/design/ui/tv)

근거 출처:

- [NN/g — Smart-TV Usability: Accessing Content is Key](https://www.nngroup.com/articles/smart-tv-usability/)
- [Android Developers — Design for TV](https://developer.android.com/design/ui/tv/guides/foundations/design-for-tv)
- [Apple HIG — Playing video](https://developer.apple.com/design/human-interface-guidelines/playing-video)
- [Apple HIG — Live-viewing apps](https://developer.apple.com/design/human-interface-guidelines/live-viewing-apps)
- [NN/g — UX Guidelines for Recommended Content](https://www.nngroup.com/articles/recommendation-guidelines/)
- [Deceptive Patterns — Addictive design](https://www.deceptive.design/types/addictive-design/)

### 음악·팟캐스트

Music & podcast

화면을 거의 보지 않은 채 오래 듣는 유형이다. 백그라운드 재생, 잠금 화면·차량·이어폰의 시스템 재생 제어와 잘 맞물리는 것, 대기열과 라이브러리 관리, 개인화 추천이 핵심이다.

핵심 화면:

- 홈(추천 플레이리스트)
- 검색
- 앨범·아티스트·프로그램 상세
- 지금 재생(가사·대기열)
- 미니 플레이어
- 라이브러리
- 다운로드
- 팟캐스트 에피소드 목록

핵심 흐름:

- 홈 → 추천 플레이리스트 → 재생 → 미니 플레이어로 다른 화면 탐색
- 검색 → 곡 → 대기열에 추가 → 지금 재생 → 가사
- 팟캐스트 구독 → 새 에피소드 알림 → 이어 듣기(재생 속도)

UX 요점과 근거:

- 백그라운드 재생을 지원하고, 시스템 볼륨·재생 제어를 쓰며, 기존 오디오 컨트롤의 의미를 바꾸지 않는다. — Apple HIG 오디오 재생 지침이다.
- 전화·다른 앱 소리로 재생이 끊긴 뒤 자동으로 다시 재생할지는 끊긴 종류와 앱 유형에 따라 정한다. — Apple HIG는 인터럽션 유형과 앱 유형을 보고 자동 재개 여부를 정하라고 한다.
- 개인화 추천은 근거를 밝히고, 사용자가 '이 곡 추천하지 않기'처럼 조정할 수 있게 한다. — NN/g 추천 가이드라인의 권고이며, 개인 추천은 자주·빠르게 갱신하라고 한다.
- 차량에서 쓰일 때는 CarPlay·Android Auto 템플릿을 따르고 운전 중 조작을 최소로 둔다. — Apple HIG는 CarPlay가 운전 중 쓰도록 단순화된 인터페이스를 쓰며, 운전석에서 훑어보기 쉬운 깔끔한 배치로 가치 있는 정보만 주라고 한다.
- 연말 결산 같은 기록 회고 콘텐츠는 이야기 형식과 공유하기 쉬운 카드로 만든다. — Growth.Design의 Spotify Wrapped 분석은 이야기가 단순한 사실·통계보다 기억에 오래 남는다고 설명한다.

접근성에서 걸리는 곳:

- 재생 진행 슬라이더는 키보드 화살표로 조작 가능하고 현재 시간을 '1분 20초 / 3분 45초'처럼 읽어 준다.
- 가사는 텍스트로 제공하고, 팟캐스트에는 대본(트랜스크립트)을 제공한다(WCAG 1.2.1).
- 재생/일시정지 같은 아이콘 버튼에 상태를 반영한 접근 가능한 이름을 단다.

관련 UI 패턴: 바텀 시트, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 바텀 내비게이션(탭 바), 카드 UI, 크로스플랫폼 일관성

참고할 실제 서비스:

- [Spotify — 개인화 플레이리스트와 미니 플레이어·지금 재생 화면 전환](https://www.spotify.com)
- [Apple Music — 실시간 가사 표시와 시스템 재생 제어 연동](https://www.apple.com/apple-music/)
- [멜론 (Melon) — 실시간 차트와 이용권 구매 흐름](https://www.melon.com)
- [NetEase Cloud Music (网易云音乐) — 곡별 댓글 문화와 사용자 플레이리스트](https://music.163.com)
- [JioSaavn — 인도 지역 언어별 음악 탐색](https://www.jiosaavn.com)
- [Deezer — Flow 같은 끝없는 개인화 재생과 가사 표시](https://www.deezer.com)
- [Pocket Casts — 팟캐스트 재생 속도·무음 구간 건너뛰기·대기열 관리](https://pocketcasts.com)
- [SoundCloud — 파형 위 타임스탬프 댓글](https://soundcloud.com)
- [Anghami — 오른쪽에서 왼쪽으로 쓰는(RTL) 아랍어 인터페이스의 음악 앱](https://www.anghami.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Music & Audio](https://mobbin.com/explore/mobile/app-categories/music-audio)
- [ScreensDesign — music streaming apps](https://screensdesign.com/categories/music-streaming-apps/)
- [ScreensDesign — podcast player apps](https://screensdesign.com/categories/podcast-player-apps/)

근거 출처:

- [Apple HIG — Playing audio](https://developer.apple.com/design/human-interface-guidelines/playing-audio)
- [NN/g — UX Guidelines for Recommended Content](https://www.nngroup.com/articles/recommendation-guidelines/)
- [Apple HIG — CarPlay](https://developer.apple.com/design/human-interface-guidelines/carplay)
- [Growth.Design — Spotify Wrapped: 6 psychology principles](https://growth.design/case-studies/spotify-wrapped-psychology)

### 뉴스·매거진

News & magazine

빠르게 훑고 골라 읽는 유형이다. 첫 화면의 정보 위계와 헤드라인, 읽기 좋은 본문 타이포그래피, 광고·페이월이 읽기를 방해하지 않게 하는 배치가 핵심이다.

핵심 화면:

- 홈(주요 기사·섹션)
- 섹션 목록
- 기사 본문
- 라이브 블로그(속보)
- 검색
- 저장한 기사
- 뉴스레터·알림 설정
- 구독(페이월)

핵심 흐름:

- 홈 → 헤드라인 훑기 → 기사 → 관련 기사
- 속보 알림 → 라이브 블로그 → 최신 업데이트
- 기사 N편 열람 → 페이월 → 구독 또는 로그인

UX 요점과 근거:

- 가장 중요한 기사는 첫 두 화면 안에 둔다. — NN/g 아이트래킹 연구에서 사용자는 페이지 열람 시간의 57%를 첫 화면 위쪽에, 74%를 첫 두 화면(2160px까지)에 썼다.
- 본문 중간의 큰 광고 위에는 '아래에서 계속 읽기' 같은 단서를 두어 기사가 끝났다고 착각하지 않게 한다. — NN/g 모바일 광고 배치 연구는 큰 광고가 기사가 끝난 것처럼 보이는 지점(false floor)을 만든다고 지적하고, 이 처리도 마지막 수단일 뿐이라고 했다.
- 긴 기사는 소제목·굵은 글씨·글머리표·콜아웃·이미지로 훑어 읽을 수 있게 다듬는다. — NN/g 장문 콘텐츠 연구가 정리한 다섯 가지 서식 기법이다.
- 본문 글꼴은 하나의 정답을 찾기보다 크기·줄 길이·줄 간격을 사용자가 조절할 수 있게 한다. — NN/g 연구는 온라인 읽기에 가장 좋은 단일 글꼴은 없으며 개인차가 크다고 정리했다.
- 페이월·로그인 벽은 기사를 고른 뒤에 보여 주고, 무료로 읽을 수 있는 범위를 미리 알린다. — NN/g는 로그인 벽이 첫 경험에 있으면 사용자가 바로 떠난다고 보고했다.
- 속보 알림은 정말 급한 소식에만 쓰고 주제별로 끌 수 있게 한다. — NN/g 거래성 알림 연구는 알림을 급한 내용에만 쓰라고 하며, Apple HIG는 Time Sensitive 등급을 지금 중요한 알림에만 쓰라고 한다.

접근성에서 걸리는 곳:

- 기사 제목·소제목에 제목 태그 계층을 지켜 스크린리더 사용자가 구조로 건너뛸 수 있게 한다.
- 확대 시 가로 스크롤 없이 320 CSS px 폭으로 리플로되게 한다(WCAG 1.4.10).
- 차트·인포그래픽에는 핵심 수치를 담은 텍스트 요약을 둔다.
- 자동 갱신되는 라이브 블로그는 새 업데이트를 강제로 끼워 넣지 말고 '새 소식 3건' 버튼으로 불러오게 한다(WCAG 2.2.2).

관련 UI 패턴: F 패턴·텍스트 스캔 패턴, 시각적 위계, 무한 스크롤 vs 페이지네이션 vs 더보기, 텍스트 크기 조절과 반응형 리플로, 푸시 알림과 권한 요청 타이밍, 다크 모드와 테마

참고할 실제 서비스:

- [The New York Times — 속보·라이브 블로그와 계량형 페이월 안내](https://www.nytimes.com/)
- [The Guardian — 페이월 없이 후원 요청을 기사 끝에 두는 방식과 섹션별 색 체계](https://www.theguardian.com/)
- [Financial Times — 연어색 배경 브랜드와 촘촘한 정보 밀도의 기사 목록](https://www.ft.com/)
- [BBC News — 간결한 헤드라인과 라이브 페이지의 시간순 업데이트](https://www.bbc.com/news)
- [NHK NEWS WEB — 재난 정보·속보를 상단에 고정하는 공영 방송 뉴스](https://news.web.nhk/newsweb)
- [SmartNews — 탭형 채널과 빠른 기사 로딩의 뉴스 모음 앱](https://www.smartnews.com)
- [Ground News — 같은 사건을 다룬 매체들의 정치 성향 분포를 막대로 보여 주는 비교 UI](https://ground.news)
- [Rest of World — 비서구권 기술 보도의 읽기 좋은 장문 레이아웃](https://restofworld.org/)
- [South China Morning Post — 중화권 영문 뉴스의 인포그래픽 기사](https://www.scmp.com)
- [Folha de S.Paulo — 남미 일간지의 페이월·뉴스레터 안내](https://www.folha.uol.com.br)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — News](https://mobbin.com/explore/mobile/app-categories/news)
- [Mobbin — News (Web)](https://mobbin.com/explore/web/app-categories/news)

근거 출처:

- [NN/g — Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/)
- [NN/g — Ad Placement for Mobile](https://www.nngroup.com/articles/ad-placement-mobile/)
- [NN/g — 5 Formatting Techniques for Long-Form Content](https://www.nngroup.com/articles/formatting-long-form-content/)
- [NN/g — Best Font for Online Reading: No Single Answer](https://www.nngroup.com/articles/best-font-for-online-reading/)
- [NN/g — Login Walls Stop Users in Their Tracks](https://www.nngroup.com/articles/login-walls/)
- [NN/g — Transactional Notifications: Their Characteristics and When to Use Them](https://www.nngroup.com/articles/transactional-notifications/)

### 웹툰·전자책 리더

Webtoon & e-book reader

한 작품을 길게 몰입해 읽는 유형이다. 뷰어의 읽기 설정(글자 크기·배경·넘김 방식), 읽던 위치 기억, 회차·목차 이동, 회차 결제(코인)의 명확성이 핵심이다.

핵심 화면:

- 홈(연재 요일·추천)
- 작품 상세(회차 목록)
- 뷰어(세로 스크롤·페이지 넘김)
- 뷰어 설정
- 목차·북마크·메모
- 코인 충전·회차 구매
- 서재
- 댓글

핵심 흐름:

- 홈 → 작품 → 회차 목록 → 뷰어 → 다음 화
- 서재 → 이어 읽기(마지막 위치) → 뷰어 설정 변경
- 유료 회차 → 가격 확인 → 코인 충전 → 구매 → 열람

UX 요점과 근거:

- 뷰어에서 나갔다 돌아오면 마지막으로 읽던 위치로 돌려 준다. — NN/g 스크롤 연구는 사용자가 돌아왔을 때 위치를 기억해야 하는 상황을 정리했다.
- 본문 속 링크·각주·목차 이동 뒤에는 원래 읽던 자리로 돌아오는 방법을 분명히 둔다. — NN/g 전자책 연구는 빈약한 하이퍼링크, iOS 독서 앱의 뒤로 가기 문제, 작은 도판을 주요 문제로 꼽았다.
- 글꼴·크기·줄 간격·배경색을 독자가 고르게 한다. — NN/g 연구는 모두에게 맞는 단일 글꼴은 없다고 정리했다.
- 회차 가격은 코인 수와 실제 금액을 함께, 구매 전에 보여 준다. — Apple HIG는 인앱 구매마다 총 청구 가격을 표시하라고 한다.
- '기다리면 무료' 같은 대기 조건은 남은 시간과 조건을 숨기지 않고 보여 준다. — Deceptive Patterns는 가짜 시간 제한으로 결제를 재촉하는 것을 가짜 긴급성으로 분류한다.

접근성에서 걸리는 곳:

- 전자책 텍스트는 확대해도 가로 스크롤 없이 리플로되게 한다(WCAG 1.4.10).
- 웹툰 이미지는 대사가 이미지 속에만 있어 스크린리더로 읽을 수 없다 — 대사 텍스트·대체 텍스트를 제공하는 방식을 검토한다.
- 페이지 넘김을 화면 가장자리 탭·스와이프로만 하지 않고 버튼·키보드로도 할 수 있게 한다.

관련 UI 패턴: 텍스트 크기 조절과 반응형 리플로, 다크 모드와 테마, 제스처 설계와 대체 조작, 가격표, 설정 화면

참고할 실제 서비스:

- [WEBTOON (네이버웹툰) — 세로 스크롤 회차 뷰어와 회차 목록·다음 화 이동](https://www.webtoons.com)
- [카카오페이지 — '기다리면 무료' 같은 시간 기반 무료 회차 표시](https://page.kakao.com)
- [Piccoma (ピッコマ) — 일본 만화 앱의 회차별 무료/유료 표시](https://piccoma.com)
- [리디 (RIDI) — 전자책 뷰어의 글꼴·줄간격·배경 설정](https://ridibooks.com)
- [Kindle — 글꼴 크기·여백·테마 조절과 읽기 진행률 표시](https://www.amazon.com/kindle-dbs/fd/kcp)
- [Kobo — 전자책 스토어와 뷰어의 읽기 통계](https://www.kobo.com)
- [Wattpad — 사용자 연재 소설의 문단 댓글](https://www.wattpad.com)
- [Kuaikan Manhua (快看漫画) — 중국 세로 스크롤 만화 플랫폼](https://www.kuaikanmanhua.com)
- [Pratilipi — 인도 지역 언어별 연재 소설·만화](https://www.pratilipi.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — manga reader apps](https://screensdesign.com/categories/manga-reader-apps/)
- [ScreensDesign — ebook reader apps](https://screensdesign.com/categories/ebook-reader-apps/)
- [Mobbin — Reference](https://mobbin.com/explore/mobile/app-categories/reference)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)

근거 출처:

- [NN/g — Designing Scroll Behavior: When to Save a User's Place](https://www.nngroup.com/articles/saving-scroll-position/)
- [NN/g — Nonfiction Books on Tablets: Still a Work in Progress](https://www.nngroup.com/articles/nonfiction-ebooks/)
- [NN/g — Best Font for Online Reading: No Single Answer](https://www.nngroup.com/articles/best-font-for-online-reading/)
- [Apple HIG — In-app purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase)
- [Deceptive Patterns — Fake urgency](https://www.deceptive.design/types/fake-urgency/)

### 사진·영상 편집

Photo & video editing

원본을 망칠까 걱정하지 않고 실험하게 해야 하는 유형이다. 비파괴 편집과 되돌리기, 전후 비교, 작은 화면에서도 정밀하게 조정하는 컨트롤, 내보내기 진행 표시가 핵심이다.

핵심 화면:

- 사진·영상 선택
- 편집 캔버스
- 도구 막대(조정·필터·자르기)
- 조정 슬라이더
- 전후 비교
- 타임라인(영상)
- 내보내기·공유 설정
- 프리셋·템플릿

핵심 흐름:

- 사진 선택 → 필터 → 세부 조정 → 전후 비교 → 저장
- 영상 선택 → 타임라인에서 자르기 → 음악·자막 → 내보내기 진행 → 공유
- 편집 취소 → 변경 사항 사라짐 확인 → 나가기

UX 요점과 근거:

- 되돌리기는 여러 번 가능하게 하고, 되돌린 결과를 화면에 보여 준다. — Apple HIG는 되돌리기 결과를 예측 가능하게 보여 주고, 횟수를 불필요하게 제한하지 말라고 한다.
- 편집을 취소할 때 변경 사항이 사라진다고 알리고 확인을 받는다. 결과는 닫기 전에 미리 보여 준다. — Apple HIG 사진 편집 확장 지침이다.
- AI 생성·보정 결과는 언제든 거절·되돌리기·다시 생성할 수 있게 하고, AI를 쓰는 곳을 밝힌다. — Apple HIG 생성형 AI 지침은 원치 않는 결과를 버리고 되돌리거나 다시 시도할 수 있게 하라고 한다.
- 슬라이더 조정에는 현재 값과 기본값 복귀(더블탭 등)를 함께 둔다. — 작은 화면에서 손가락으로 정밀한 값을 맞추기 어렵다. (업계 관행)
- 내보내기처럼 오래 걸리는 작업은 진행률과 남은 시간을 보여 주고 다른 화면으로 나가도 계속되게 한다. — Apple HIG 로딩 지침은 로딩 중임과 걸릴 시간을 분명히 알리고, 오래 걸리면 기다리는 동안 볼 것을 주라고 한다.

접근성에서 걸리는 곳:

- 슬라이더는 키보드·스크린리더로 값을 바꿀 수 있어야 하고 현재 값을 읽어 준다(role=slider, aria-valuenow).
- 핀치·드래그로만 하는 자르기·확대에는 버튼·수치 입력 대체 조작을 둔다(WCAG 2.5.1, 2.5.7).
- 아이콘만 있는 도구 막대 버튼에 이름 레이블을 붙인다.
- 색 보정 결과를 색으로만 설명하지 말고 수치(노출 +0.5 등)도 보여 준다.

관련 UI 패턴: 실행 취소(Undo) 우선 설계, 제스처 설계와 대체 조작, 바텀 시트, 로딩 상태: 스켈레톤·스피너·진행률, 생성 결과 편집·변형, 엄지 영역 설계

참고할 실제 서비스:

- [VSCO — 필터 강도 슬라이더와 비파괴 편집](https://www.vsco.co)
- [Adobe Lightroom — 조정 항목별 패널·전후 비교·마스크](https://www.adobe.com/products/photoshop-lightroom.html)
- [Snapseed — 화면 위 세로·가로 드래그로 조정값을 바꾸는 제스처](https://apps.apple.com/us/app/snapseed-photo-editor-camera/id439438619)
- [CapCut — 타임라인 영상 편집과 템플릿](https://www.capcut.com)
- [Halide — 전문 카메라 기능을 단순한 제스처로 정리한 카메라 앱](https://halide.cam)
- [Meitu (美图秀秀) — 얼굴 보정·뷰티 필터 편집](https://www.meitu.com)
- [SNOW — 실시간 AR 필터 카메라](https://snow.me)
- [Canva — 템플릿에서 시작하는 디자인 편집](https://www.canva.com)
- [Picsart — 레이어·스티커 기반 모바일 편집](https://picsart.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — photo editor apps](https://screensdesign.com/categories/photo-editor-apps/)
- [ScreensDesign — video editor apps](https://screensdesign.com/categories/video-editor-apps/)
- [Mobbin — Graphics & Design](https://mobbin.com/explore/mobile/app-categories/graphics-design)
- [Mobbin — Photo Gallery](https://mobbin.com/explore/mobile/app-categories/photo-gallery-app)

근거 출처:

- [Apple HIG — Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
- [Apple HIG — Photo editing](https://developer.apple.com/design/human-interface-guidelines/photo-editing)
- [Apple HIG — Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [Apple HIG — Loading](https://developer.apple.com/design/human-interface-guidelines/loading)

### 게임 런처·스토어

Game launcher & store

게임을 발견해 사고, 설치·실행하고, 친구와 함께하는 유형이다. 스토어의 정보 구성과 구매 투명성(확률형 아이템·가상 화폐), 컨트롤러 조작, 게임 접근성 정보 표시가 핵심이다.

핵심 화면:

- 스토어 홈(할인·추천)
- 게임 상세(영상·리뷰·등급·접근성 기능)
- 위시리스트
- 장바구니·결제
- 라이브러리(설치·업데이트)
- 친구·파티
- 업적·통계
- 설정

핵심 흐름:

- 스토어 홈 → 태그·검색 → 게임 상세 → 리뷰 요약 확인 → 위시리스트 → 할인 알림 → 구매 → 설치 → 실행
- 라이브러리 → 업데이트 → 실행 → 친구 초대
- 게임 안 가상 화폐 구매 → 실제 금액 확인 → 결제

UX 요점과 근거:

- 확률형 아이템은 구매 전에 각 아이템의 획득 확률을 공개한다. — App Store 심사 지침 3.1.1은 무작위 아이템을 파는 '루트 박스'에 구매 전 확률 공개를 요구한다.
- 가상 화폐 가격은 실제 통화 금액과 함께 보여 준다. — Deceptive Patterns는 가상 화폐 등으로 실제 가격을 헷갈리게 만드는 것을 통화 혼동(currency confusion)으로 분류한다.
- 게임 상세에서 영상·이미지·구매 정보를 결제 전에 판단할 수 있게 구성한다. — Baymard 비디오 게임 스토어 연구는 카탈로그 발견, 게임 정보 평가, 이해하기 쉬운 결제 흐름을 핵심 과제로 정리했다.
- 게임 시스템 상태(저장 중·연결 상태)를 항상 보이게 하고, 실수를 되돌릴 수 있게 한다. — NN/g는 닐슨의 10가지 휴리스틱을 비디오 게임에 적용해 시스템 상태 표시, 사용자 통제와 자유, 오류 예방을 짚었다.
- Game Center 같은 플랫폼 접근 지점은 메뉴 화면에 두고, 플레이 중에는 띄우지 않는다. — Apple HIG Game Center 지침이다.

접근성에서 걸리는 곳:

- 조작 키 재설정, 길게 누르기 대체, 연타 피하기, 감도 조절을 제공한다(Game Accessibility Guidelines).
- 필수 정보를 색만으로 전달하지 않고 글자 색·대비 선택지를 준다(Game Accessibility Guidelines).
- 효과음·음성·배경음 볼륨을 따로 조절하게 하고, 자막을 제공한다.
- 스토어 상세에 게임의 접근성 기능(자막·색각 모드·난이도 조절)을 표기해 구매 전에 확인하게 한다.

관련 UI 패턴: 카드 UI, 포커스 관리와 포커스 표시, 키보드 접근성, 소셜 프루프, 다크 패턴: 가짜 긴급성·희소성·숨은 비용, 다크 모드와 테마

참고할 실제 서비스:

- [Steam — 리뷰 요약('매우 긍정적')·태그·위시리스트·할인 표시](https://store.steampowered.com)
- [Epic Games Store — 주간 무료 게임과 단순한 상점 레이아웃](https://store.epicgames.com)
- [Xbox app — 게임 패스 카탈로그와 접근성 기능 태그](https://www.xbox.com/en-US/apps/xbox-app-for-pc)
- [PlayStation Store — 컨트롤러 포커스 이동에 맞춘 타일 상점](https://store.playstation.com)
- [Nintendo eShop — 연령 등급·플레이 인원 표시](https://www.nintendo.com/us/store/)
- [itch.io — 인디 게임 상점의 '원하는 만큼 지불' 가격](https://itch.io)
- [GOG — DRM 없음·환불 정책을 상세에 명시](https://www.gog.com)
- [TapTap — 중화권 모바일 게임 커뮤니티 겸 스토어](https://www.taptap.io)
- [Garena — 동남아 게임 퍼블리셔 런처](https://www.garena.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Mobile Game UI](https://mobbin.com/explore/mobile/app-categories/mobile-game-ui)
- [Game UI Database](https://www.gameuidatabase.com)
- [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com)

근거 출처:

- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Deceptive Patterns — Currency confusion](https://www.deceptive.design/types/currency-confusion/)
- [Baymard — Video Games Ecommerce UX Research](https://baymard.com/research/video-games)
- [NN/g — 10 Usability Heuristics Applied to Video Games](https://www.nngroup.com/articles/usability-heuristics-applied-video-games/)
- [Apple HIG — Game Center](https://developer.apple.com/design/human-interface-guidelines/game-center)


## 이동·여행·예약 (6개)

### 지도·내비게이션

Maps & navigation

장소를 찾고 경로를 비교해 따라가는 유형이다. 지도 조작과 페이지 스크롤의 충돌, 작은 핀의 터치 영역, 길 안내 중 최소한의 주의 분산, 지도에 의존하지 않는 텍스트 정보가 핵심이다.

핵심 화면:

- 지도 홈(검색창)
- 검색 결과(목록/지도 전환)
- 장소 상세 시트
- 경로 비교(수단별)
- 길 안내(턴바이턴)
- 대중교통 실시간 도착
- 저장한 장소
- 오프라인 지도

핵심 흐름:

- 검색 → 결과 목록 → 장소 상세 → 경로 → 수단 비교 → 안내 시작
- 현재 위치 → 주변 카테고리(카페) → 지도에서 선택 → 길찾기
- 정류장 → 실시간 도착 → 하차 알림 설정

UX 요점과 근거:

- 검색 결과는 목록을 기본으로 보여 주고 지도 보기로 전환할 수 있게 한다. — NN/g 모바일 지도 연구는 목록이 위치 정보를 더 촘촘하게 보여 주므로 기본값은 목록, 지도는 전환 옵션으로 두라고 권한다.
- 페이지 안에 지도를 넣을 때는 스크롤하다 지도가 움직여 버리는 충돌을 막는다(두 손가락 이동, 정적 미리보기 후 전체 화면 열기 등). — NN/g는 지도 이동이 페이지 스크롤을 방해하고, 지도 핀이 터치 타깃 기준을 지키지 않으며, 터치 지도 조작이 느리고 부정확하다고 보고했다.
- 지도 검색은 카테고리 필터와 함께 두고, 선택한 장소를 분명히 강조한다. — Apple HIG 지도 지침이다.
- 길 안내 중에는 다음 동작 하나만 크게 보여 주고 나머지 정보는 줄인다. — Apple HIG CarPlay 지침은 운전석에서 훑어보기 쉬운 깔끔한 배치와 가치 있는 정보만 담으라고 하며, 밤의 밝기와 햇빛 아래 저대비 색이 바래는 문제도 고려하라고 한다.
- 위치 권한은 '내 주변'이나 길 안내를 시작할 때 이유와 함께 요청한다. — NN/g가 인용한 연구에서 이유가 있는 권한 요청은 승인 확률이 12% 높았다.

접근성에서 걸리는 곳:

- 지도에 표시된 정보(주소·영업시간·경로 단계)를 텍스트 목록으로도 제공한다 — 지도만으로는 스크린리더 사용자가 정보에 닿지 못한다.
- 지도 핀·컨트롤은 최소 24×24 CSS px(WCAG 2.5.8)보다 넉넉하게 만들고 겹치지 않게 한다.
- 핀치·드래그 없이 확대·이동할 수 있는 버튼을 둔다(WCAG 2.5.1, 2.5.7).
- 경로 안내 음성과 함께 진동·텍스트 안내를 제공한다.

관련 UI 패턴: 바텀 시트, 사이트 검색과 자동완성, 제스처 설계와 대체 조작, 터치 타깃 크기, 푸시 알림과 권한 요청 타이밍, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드

참고할 실제 서비스:

- [Google Maps — 장소 상세 시트, 경로 비교, 오프라인 지도](https://www.google.com/maps)
- [Apple Maps — 단계별 안내와 바텀 시트 기반 장소 카드](https://www.apple.com/maps/)
- [네이버 지도 — 대중교통 실시간 도착·환승 정보와 장소 예약 연동](https://map.naver.com)
- [카카오맵 — 로드뷰·실시간 버스 위치 등 국내 지도 기능](https://map.kakao.com)
- [Citymapper — 대중교통 경로를 '지금 출발/도착 시각' 중심으로 비교하는 화면](https://citymapper.com)
- [Waze — 운전자 제보(사고·단속)를 지도 위에 띄우는 참여형 내비](https://www.waze.com)
- [Amap (高德地图) — 중국 지도·내비의 차로 안내](https://www.amap.com)
- [NAVITIME — 일본 철도 환승 경로 검색](https://www.navitime.co.jp)
- [Moovit — 전 세계 대중교통 실시간 도착과 하차 알림](https://moovitapp.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Maps & Navigation](https://mobbin.com/explore/mobile/app-categories/maps-navigation)
- [ScreensDesign — map apps](https://screensdesign.com/categories/map-apps/)
- [ScreensDesign — navigation apps](https://screensdesign.com/categories/navigation-apps/)

근거 출처:

- [NN/g — Maps and Location Finders on Mobile Devices](https://www.nngroup.com/articles/mobile-maps-locations/)
- [Apple HIG — Maps](https://developer.apple.com/design/human-interface-guidelines/maps)
- [Apple HIG — CarPlay](https://developer.apple.com/design/human-interface-guidelines/carplay)
- [NN/g — 3 Design Considerations for Effective Mobile-App Permission Requests](https://www.nngroup.com/articles/permission-requests/)

### 승차 호출·모빌리티

Ride-hailing & mobility

출발지·목적지를 정하고 차를 불러 기다렸다 타는 유형이다. 픽업 위치의 정확성, 차량 유형별 가격·도착 시간 비교, 호출 이후 실시간 상태, 탑승 중 안전 기능이 핵심이다.

핵심 화면:

- 지도 홈(목적지 입력)
- 출발지 핀 조정
- 차량 유형·가격 선택
- 결제 수단
- 배차 대기
- 기사 정보·도착 예정(차량 번호)
- 탑승 중 화면(안전·경로 공유)
- 도착·평가·영수증

핵심 흐름:

- 목적지 입력 → 출발지 핀 확인 → 차량 유형 비교 → 호출 → 배차 → 차량 번호 확인 → 탑승 → 도착 → 평가
- 탑승 중 → 경로 공유 → 긴급 지원
- 예약 호출 → 시간 선택 → 출발 전 알림

UX 요점과 근거:

- 호출부터 도착까지 상태를 잠금 화면 라이브 액티비티에 보여 준다 — 기사 도착 시간·차량 번호처럼 지금 필요한 정보만 굵게. — Apple HIG는 라이브 액티비티를 시작과 끝이 있는 8시간 이하의 작업에 쓰고, 큰 굵은 글자를 쓰며, 민감한 정보는 띄우지 말라고 한다.
- 상태 업데이트는 쉬운 말로, 가장 최근 상태를 맨 위에 둔다. — NN/g 상태 추적 가이드라인의 권고다.
- 배차·도착처럼 급한 알림만 푸시로 보내고, 기사 정보와 위치 같은 세부는 앱 안·SMS로 보완한다. — NN/g는 알림을 급한 내용에만 쓰고, 중요한 시간 민감 정보는 SMS로 남기라고 정리했다.
- 위치 권한 요청은 호출 시작 시점에 이유와 함께 하고, 거부해도 주소 입력으로 쓸 수 있게 한다. — NN/g 권한 요청 연구는 문구·시점·결정 번복 가능성을 세 가지 고려 사항으로 정리했다.
- 예상 요금·할증·취소 수수료를 호출 전에 보여 준다. — NN/g는 비표준 비용을 초기에 알리지 않으면 고객이 떠난다고 정리했다.

접근성에서 걸리는 곳:

- 지도 위 차량 위치에 더해 '차량이 2분 뒤 도착' 같은 텍스트 상태를 제공하고, 바뀔 때 상태 메시지로 알린다(WCAG 4.1.3).
- 출발지 핀을 지도 드래그로만 옮기게 하지 말고 주소 검색·선택으로도 정하게 한다(WCAG 2.5.7).
- 휠체어 탑승 가능 차량 등 이동 약자 옵션을 차량 선택 단계에서 찾기 쉽게 둔다.

관련 UI 패턴: OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 바텀 시트, 푸시 알림과 권한 요청 타이밍, 제스처 설계와 대체 조작, 체크아웃·결제 흐름

참고할 실제 서비스:

- [Uber — 차량 유형별 가격·도착 시간 비교와 탑승 상태 라이브 액티비티](https://www.uber.com)
- [카카오T — 택시·대리·주차를 한 앱에서 호출하는 모빌리티 슈퍼앱](https://www.kakaomobility.com)
- [Grab — 탑승·배달·결제를 묶은 동남아 슈퍼앱과 안전 기능](https://www.grab.com)
- [Lyft — 픽업 위치 조정과 공유 승차 안내](https://www.lyft.com)
- [Bolt — 유럽·아프리카의 저렴한 호출과 킥보드 대여](https://bolt.eu)
- [DiDi (滴滴) — 중국·중남미 승차 호출의 긴급 버튼·운행 공유](https://www.didiglobal.com)
- [Ola — 오토릭샤 등 인도 교통수단별 호출](https://www.olacabs.com)
- [Gojek — 오토바이 택시와 생활 서비스를 묶은 인도네시아 슈퍼앱](https://www.gojek.com)
- [Cabify — 스페인·중남미 승차 호출](https://cabify.com)
- [GO (タクシーアプリ) — 일본 택시 호출의 도착 예정 시각 표시](https://go.goinc.jp)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — ride-hailing apps](https://screensdesign.com/categories/ride-hailing-apps/)
- [Mobbin — Travel & Transportation](https://mobbin.com/explore/mobile/app-categories/travel-transportation)
- [ScreensDesign — parking finder apps](https://screensdesign.com/categories/parking-finder-apps/)

근거 출처:

- [Apple HIG — Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities)
- [NN/g — Status Trackers and Progress Updates: 16 Design Guidelines](https://www.nngroup.com/articles/status-tracker-progress-update/)
- [NN/g — Transactional Notifications: Their Characteristics and When to Use Them](https://www.nngroup.com/articles/transactional-notifications/)
- [NN/g — 3 Design Considerations for Effective Mobile-App Permission Requests](https://www.nngroup.com/articles/permission-requests/)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)

### 숙박·여행 예약

Lodging & travel booking

위치·날짜·가격·시설을 저울질해 숙소를 고르는 유형이다. 지도와 목록을 함께 쓰는 검색, 필터, 총액이 투명한 가격 표시, 취소 조건과 객실 선택이 핵심이다.

핵심 화면:

- 검색(목적지·날짜·인원)
- 결과 목록·지도
- 필터(가격·시설·평점)
- 숙소 상세(사진·리뷰·위치)
- 객실·요금 플랜 선택
- 예약자 정보·결제
- 예약 확인
- 예약 관리(변경·취소)

핵심 흐름:

- 목적지·날짜·인원 → 결과 목록 → 지도에서 위치 확인 → 필터 → 숙소 상세 → 객실 선택 → 결제 → 예약 확인
- 예약 관리 → 취소 조건 확인 → 취소 → 환불 상태
- 투어·체험 검색 → 소요 시간·집합 장소 확인 → 예약

UX 요점과 근거:

- 세금·수수료를 포함한 총액을 검색 결과 단계부터 보여 주거나 쉽게 켤 수 있게 한다. — Baymard 숙박 연구는 예약 가격과 상세를 이해시키는 것을 핵심 과제로 꼽았고, NN/g는 비표준 수수료를 초기에 알리라고 권한다.
- 숙박 플랫폼·호텔 체인·단일 숙소마다 검색의 역할이 다르다 — 단일 숙소 사이트라면 날짜 선택부터 시작한다. — Baymard는 예약 맥락에 따라 검색 요구가 다르다는 점을 숙박 UX의 첫 과제로 정리했다.
- 가격을 낮게 보이게 한 뒤 결제 직전에 비용을 더하지 않는다. — Deceptive Patterns는 낮은 광고 가격으로 유인한 뒤 비용을 더하는 것을 숨은 비용으로 분류한다.
- '남은 객실 1개'·'지금 N명이 보는 중' 같은 표시는 사실일 때만 쓴다. — Deceptive Patterns는 거짓 재고·인기 표시를 가짜 희소성으로 분류한다.
- 투어·체험은 소요 시간·가격·집합 장소 같은 실무 정보를 예약 전에 찾기 쉽게 둔다. — Baymard 투어·체험 연구의 핵심 과제다.
- 날짜 선택은 가까운 미래 날짜라 달력 선택기가 맞고, 체크인/체크아웃 범위를 한 달력에서 고르게 한다. — NN/g 날짜 입력 연구는 1년 이내 가까운 일정에 달력 선택기를 쓰라고 권한다.

접근성에서 걸리는 곳:

- 달력 날짜 선택기는 화살표 키로 날짜를 이동하고 선택 범위를 스크린리더에 알린다(ARIA APG 날짜 선택 대화상자 패턴).
- 지도 위 가격 핀만으로 정보를 주지 말고 목록에 같은 정보를 둔다.
- 숙소 접근성 정보(계단 없는 출입구, 엘리베이터)를 필터와 상세에 사진·텍스트로 제공한다.

관련 UI 패턴: 패싯 필터와 정렬, 바텀 시트, 카드 UI, 체크아웃·결제 흐름, 다크 패턴: 가짜 긴급성·희소성·숨은 비용, 소셜 프루프

참고할 실제 서비스:

- [Airbnb — 지도-목록 분할 검색, 총액 표시 토글, 숙소 사진 투어](https://www.airbnb.com)
- [Booking.com — 필터·리뷰 점수·무료 취소 표시가 촘촘한 예약 흐름(다크 패턴 비판 사례도 함께 검토)](https://www.booking.com)
- [Agoda — 아시아 숙소 검색의 가격 표시 방식과 쿠폰 적용](https://www.agoda.com)
- [Trip.com (携程) — 항공·호텔·열차를 묶은 중화권 여행 플랫폼](https://www.trip.com)
- [야놀자 — 대실/숙박 구분과 당일 예약 중심 국내 숙박 앱](https://www.yanolja.com)
- [Rakuten Travel (楽天トラベル) — 일본 료칸 상세의 플랜(식사 포함 여부) 비교](https://travel.rakuten.co.jp)
- [Despegar — 중남미 여행 예약의 할부 가격 표시](https://www.despegar.com)
- [Hoshino Resorts (星野リゾート) — 브랜드 경험과 예약 흐름을 잇는 호텔 직판 사이트](https://www.hoshinoresorts.com/)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — hotel booking apps](https://screensdesign.com/categories/hotel-booking-apps/)
- [ScreensDesign — travel planner apps](https://screensdesign.com/categories/travel-planner-apps/)
- [Mobbin — Travel & Transportation](https://mobbin.com/explore/mobile/app-categories/travel-transportation)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)

근거 출처:

- [Baymard — Hotel & Property Rental Ecommerce UX Research](https://baymard.com/research/travel-accommodations)
- [Deceptive Patterns — Hidden costs](https://www.deceptive.design/types/hidden-costs/)
- [Deceptive Patterns — Fake scarcity](https://www.deceptive.design/types/fake-scarcity/)
- [Baymard — Travel Tours & Experience Booking](https://baymard.com/research/travel-tours-experience-booking)
- [NN/g — Date-Input Form Fields: UX Design Guidelines](https://www.nngroup.com/articles/date-input/)

### 항공·교통 예매

Flight, rail & bus booking

노선·시간·운임 규정을 비교해 표를 사고, 여행 당일 변경 사항을 받아 보는 유형이다. 운임 비교, 탑승객 정보 입력, 좌석 선택, 탑승권과 지연 알림이 핵심이다.

핵심 화면:

- 검색(출발·도착·날짜·승객)
- 날짜별 가격 달력
- 검색 결과(시간·운임)
- 운임 등급 비교
- 승객 정보 입력
- 좌석 선택
- 결제
- 탑승권(QR·지갑)
- 예약 관리·운항 상태

핵심 흐름:

- 출발·도착·날짜 → 가격 달력 → 결과 → 운임 비교 → 승객 정보 → 좌석 → 결제 → 탑승권 지갑 추가
- 운항 상태 알림(지연·게이트 변경) → 예약 관리 → 변경·환불
- 가격 알림 설정 → 가격 하락 알림 → 예매

UX 요점과 근거:

- 승객·결제 입력 폼은 꼭 필요한 항목만 두고 목적을 분명히 한다. — Baymard 항공 연구는 승객·결제 폼을 '명확하고 목적 있는 필드'로 관리하라고 정리했다.
- 탑승권은 Wallet 같은 시스템 지갑에 추가하는 버튼을 두고, 관련 시점에 자동으로 떠오르게 한다. — Apple HIG Wallet 지침은 새 패스 추가를 권하고, 앱에서 지갑의 패스로 바로 갈 수 있게 하며, 시스템이 관련 시점에 패스를 제안하도록 돕게 한다.
- 지연·게이트 변경은 라이브 액티비티와 짧고 분명한 알림으로 전한다. — Apple HIG는 라이브 액티비티를 8시간 이하의 정해진 일정에 쓰라고 한다.
- 위탁 수하물·좌석 지정 등 선택 비용을 운임 비교 단계에서 보여 준다. — NN/g는 비표준 수수료는 쇼핑 과정 초기에 알려야 한다고 정리했다.
- 알림·위치 권한은 가치가 분명한 순간(가격 알림 설정 등)에 요청한다. — Growth.Design의 Hopper 분석은 맥락에 맞는 권한 요청으로 위치 권한 승인과 날짜 입력 완료가 늘어난 사례를 다룬다.
- 생년월일·여권 만료일처럼 먼 날짜는 달력 대신 숫자 입력 칸으로 받는다. — GOV.UK 날짜 패턴과 NN/g 날짜 입력 연구는 날짜의 종류에 따라 입력 방식을 고르라고 한다 — 달력은 가까운 날짜용이다.

접근성에서 걸리는 곳:

- 좌석 배치도는 그리드 패턴처럼 화살표 키로 이동하고 '12A, 창가, 선택 가능, 15,000원'처럼 좌석 정보를 읽어 준다.
- 좌석 상태(선택 가능·선택됨·불가)를 색만으로 구분하지 않고 모양·패턴·텍스트를 함께 쓴다(WCAG 1.4.1).
- 예매 대기·결제 제한 시간이 있으면 끝나기 전에 알리고 연장할 수 있게 한다(WCAG 2.2.1 — 20초 이상 연장 여유).
- QR 탑승권은 밝기를 자동으로 올리고, 확대해도 깨지지 않게 한다.

관련 UI 패턴: 단계형 폼(한 페이지 한 질문), 폼 레이블과 입력 필드, 체크아웃·결제 흐름, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 푸시 알림과 권한 요청 타이밍, 데이터 테이블

참고할 실제 서비스:

- [Google Flights — 날짜별 가격 그리드·가격 추이 그래프·가격 알림](https://www.google.com/travel/flights)
- [Skyscanner — '어디든지' 검색과 월별 최저가 달력](https://www.skyscanner.net)
- [Hopper — 가격 예측(지금 살지/기다릴지)과 가격 동결](https://hopper.com)
- [Flighty — 항공편 지연·게이트 변경을 라이브 액티비티로 알리는 추적 화면](https://flighty.com)
- [Trainline — 유럽 철도 승차권 예매와 분할 승차권 할인](https://www.thetrainline.com)
- [코레일톡 (KORAIL) — 좌석 지정·승차권 QR 등 국내 철도 예매](https://www.korail.com)
- [IRCTC — 대규모 동시 접속을 감당하는 인도 철도 예매](https://www.irctc.co.in)
- [Traveloka — 동남아 항공·숙소·버스를 묶은 여행 앱](https://www.traveloka.com)
- [FlixBus — 유럽 장거리 버스의 단순한 예매 흐름](https://www.flixbus.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — flight booking apps](https://screensdesign.com/categories/flight-booking-apps/)
- [Mobbin — Travel & Transportation](https://mobbin.com/explore/mobile/app-categories/travel-transportation)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)

근거 출처:

- [Baymard — Flight Booking & Airlines UX Data](https://baymard.com/research/flight-booking-and-airlines)
- [Apple HIG — Wallet](https://developer.apple.com/design/human-interface-guidelines/wallet)
- [Apple HIG — Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)
- [Growth.Design — How Hopper Perfectly Nails Permission Requests UX](https://growth.design/case-studies/hopper-permission-requests-ux)
- [GOV.UK Design System — Dates](https://design-system.service.gov.uk/patterns/dates/)

### 공연·티켓 예매(좌석 선택)

Event ticketing & seat selection

한정된 좌석을 짧은 시간 안에 골라 사는 유형이다. 좌석 배치도에서 위치와 시야를 판단하게 하는 것, 수수료를 포함한 가격을 먼저 보여 주는 것, 대기열·제한 시간을 공정하게 다루는 것이 핵심이다.

핵심 화면:

- 공연 상세(일정·가격대)
- 회차·날짜 선택
- 대기열 화면
- 좌석 배치도(구역→좌석)
- 좌석 시야 미리보기
- 가격·수수료 확인
- 결제
- 모바일 티켓·입장 QR
- 양도·환불

핵심 흐름:

- 공연 상세 → 회차 선택 → 대기열 → 구역 선택 → 좌석 선택 → 가격·수수료 확인 → 결제 → 모바일 티켓
- 예매 내역 → 티켓 양도·환불 → 상태 확인
- 예매 오픈 알림 → 대기열 진입 → 순번 확인

UX 요점과 근거:

- 좌석을 고르기 전에 수수료를 포함한 가격을 보여 준다. — Baymard 티켓 연구는 티켓 선택에 시간을 들이기 전에 가격을 보여 주고, 필수 수수료를 비교가 가능할 만큼 일찍 설명하라고 정리했다. NN/g 연구 참가자도 극장 수수료가 늦게 드러나자 구매를 미루려 했다.
- 티켓 목록과 인터랙티브 좌석 배치도·좌석 시야 정보를 연결해, 예매 흐름을 떠나지 않고 위치와 시야를 판단하게 한다. — Baymard 티켓 연구의 핵심 과제 '좌석 선택을 구체적으로 만들기'다.
- 단체 구매자가 원하는 수의 붙은 좌석이 있는지 먼저 알 수 있게 가용성과 제약을 보여 준다. — Baymard는 단체가 적합한 티켓 옵션을 미리 파악하게 하라고 정리했다.
- 좌석 점유 제한 시간을 보여 주고, 끝나기 전에 연장 기회를 준다. — WCAG 2.2.1(시간 조절)은 시간 제한이 있을 때 끝나기 전 경고하고 20초 이상 여유를 두고 연장할 수 있게 하라고 한다(실시간 경매 등 예외 있음).
- '잔여석 얼마 없음' 같은 표시는 실제 재고 기반으로만 쓴다. — Deceptive Patterns는 거짓 재고 표시를 가짜 희소성으로 분류한다.

접근성에서 걸리는 곳:

- 좌석 배치도 SVG는 그리드 패턴(role=grid)으로 만들어 화살표 키로 좌석 사이를 이동하게 하고, 각 좌석의 열·번호·등급·가격·상태를 접근 가능한 이름으로 준다.
- 배치도 대신 '구역·열·좌석 목록'으로 고르는 대체 경로를 둔다 — 시각 정보에 의존하지 않는 구매 경로다.
- 좌석 상태를 색만으로 구분하지 않는다(WCAG 1.4.1). 선택된 좌석에는 체크 모양 등 형태 차이를 더한다.
- 휠체어석·동반석은 필터와 배치도 양쪽에서 찾을 수 있게 한다.

관련 UI 패턴: 키보드 접근성, 포커스 관리와 포커스 표시, 체크아웃·결제 흐름, 다크 패턴: 가짜 긴급성·희소성·숨은 비용, 로딩 상태: 스켈레톤·스피너·진행률

참고할 실제 서비스:

- [Ticketmaster — 좌석 배치도와 가격대 필터, 수수료 포함 총액 표시 옵션](https://www.ticketmaster.com)
- [DICE — 수수료 포함 가격 고지와 대기 명단(웨이팅 리스트) 방식](https://dice.fm)
- [NOL 티켓 (구 인터파크 티켓) — 공연 회차·좌석 등급 선택과 대기열 화면](https://tickets.interpark.com)
- [Damai (大麦) — 중국 공연 예매의 실명 인증 입장권](https://www.damai.cn)
- [BookMyShow — 영화관 좌석 지도 선택과 상영 시간 비교](https://in.bookmyshow.com)
- [チケットぴあ (Ticket Pia) — 추첨(로터리) 방식 예매 흐름](https://t.pia.jp)
- [SeatGeek — 좌석별 시야 미리보기와 거래 점수(Deal Score)](https://seatgeek.com)
- [Fever — 도시별 체험·공연을 카드 피드로 보여 주는 발견형 예매](https://feverup.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Event Booking](https://mobbin.com/explore/mobile/app-categories/event-booking-app)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)

근거 출처:

- [Baymard — Event Ticketing Ecommerce UX Research](https://baymard.com/research/event-ticketing)
- [WCAG 2.2 Understanding — Timing Adjustable (GitHub 원문)](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/timing-adjustable.html)
- [Deceptive Patterns — Fake scarcity](https://www.deceptive.design/types/fake-scarcity/)

### 레스토랑·미용실 예약

Restaurant & salon reservations

날짜·시간·인원(또는 서비스·담당자)을 골라 자리를 잡는 유형이다. 가능한 시간 슬롯을 한눈에 보여 주는 것, 예약 확인과 리마인더, 변경·취소·노쇼 정책을 분명히 하는 것이 핵심이다.

핵심 화면:

- 매장 검색·목록
- 매장 상세(메뉴·가격·리뷰)
- 날짜·인원 선택
- 시간 슬롯
- 서비스·담당자 선택(미용)
- 예약자 정보·요청 사항
- 예약 확인
- 리마인더·변경·취소
- 원격 줄서기

핵심 흐름:

- 매장 상세 → 날짜·인원 → 가능한 시간 슬롯 → 예약 정보 → 확인 → 리마인더 → 방문
- 서비스 선택 → 담당자 선택 → 시간 → 예약 → 변경
- 원격 줄서기 등록 → 순번 알림 → 입장

UX 요점과 근거:

- 예약 끝에는 예약 번호·일시·장소·다음 할 일을 담은 확인 페이지를 보여 준다. — GOV.UK 확인 페이지 패턴은 거래 끝에 확인 페이지와 참조 번호를 보여 주라고 한다.
- 예약 확정 전에 입력 내용을 모아 보여 주고 항목별로 바로 고칠 수 있게 한다. — GOV.UK '답변 확인' 패턴의 방식이다.
- 가까운 날짜를 고르게 하므로 달력이나 날짜 버튼 줄을 쓰고, 가능한 시간만 버튼으로 보여 준다. — NN/g 날짜 입력 연구는 1년 이내 일정에는 달력 선택기를 쓰라고 권한다.
- 리마인더는 급한 예약 정보만 담아 짧게 보내고, 변경·취소 링크를 함께 준다. — NN/g 거래성 알림 연구는 알림을 짧고 시기적절하게, 사용자에게 직접 이득이 되는 정보로 제한하라고 한다.
- 노쇼 위약금·예약금·취소 마감 시각을 결제 전에 밝힌다. — NN/g는 비표준 비용을 초기에 알리라고 정리했다.

접근성에서 걸리는 곳:

- 시간 슬롯 버튼은 '오후 7시 30분, 예약 가능'처럼 상태를 포함한 이름을 갖게 하고, 불가 슬롯은 비활성 상태를 알린다.
- 달력은 키보드로 날짜를 이동할 수 있게 한다.
- 매장 접근성(휠체어 출입, 단차)을 상세 정보에 텍스트로 제공한다.

관련 UI 패턴: 폼 레이블과 입력 필드, 단계형 폼(한 페이지 한 질문), 푸시 알림과 권한 요청 타이밍, 바텀 시트, 빈 상태

참고할 실제 서비스:

- [Resy — 인기 식당 빈자리 알림(Notify)](https://resy.com)
- [TheFork — 유럽 식당 예약의 할인 시간대 표시](https://www.thefork.com)
- [食べログ (Tabelog) — 평점 분포와 예약 가능 시간 표시](https://tabelog.com)
- [Hot Pepper Beauty — 미용실의 메뉴·스타일리스트 지정 후 시간 선택 흐름](https://beauty.hotpepper.jp)
- [캐치테이블 — 식당 예약·원격 줄서기(웨이팅) 상태 표시](https://app.catchtable.co.kr)
- [Fresha — 살롱·스파 예약의 서비스-직원-시간 3단계 선택](https://www.fresha.com)
- [Booksy — 미용·이발 예약과 예약 전 알림](https://booksy.com)
- [Dianping (大众点评) — 리뷰와 예약·쿠폰을 묶은 중국 생활 리뷰 플랫폼](https://www.dianping.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — restaurant finder apps](https://screensdesign.com/categories/restaurant-finder-apps/)
- [Mobbin — Lifestyle](https://mobbin.com/explore/mobile/app-categories/lifestyle)
- [GOV.UK Design System — Patterns](https://design-system.service.gov.uk/patterns/)

근거 출처:

- [GOV.UK Design System — Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/)
- [GOV.UK Design System — Check answers](https://design-system.service.gov.uk/patterns/check-answers/)
- [NN/g — Date-Input Form Fields: UX Design Guidelines](https://www.nngroup.com/articles/date-input/)
- [NN/g — Transactional Notifications: Their Characteristics and When to Use Them](https://www.nngroup.com/articles/transactional-notifications/)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)


## 금융 (3개)

### 은행·간편결제

Banking & mobile payments

돈을 보내고 결제하고 잔액을 확인하는 유형이다. 실수하면 되돌리기 어렵기 때문에 금액·받는 사람 확인, 수수료·환율의 사전 공개, 안전하면서도 접근 가능한 인증이 핵심이다.

핵심 화면:

- 홈(잔액·최근 거래)
- 송금(금액·받는 사람)
- 송금 확인
- 결제(QR·카드)
- 거래 내역·상세
- 카드 관리(동결·한도)
- 해외 송금(환율·수수료)
- 인증·보안 설정
- 알림

핵심 흐름:

- 홈 → 송금 → 금액 입력 → 받는 사람 선택 → 확인(이름·금액·수수료) → 인증 → 완료
- 결제 알림 → 거래 상세 → 이상 거래 신고 → 카드 동결
- 해외 송금 → 금액 → 환율·수수료·도착 예정 확인 → 송금 → 추적

UX 요점과 근거:

- 송금·결제처럼 되돌리기 어려운 거래는 제출 전에 확인·수정 단계를 둔다. — WCAG 3.3.4(오류 예방: 법적·금융·데이터)는 금융 거래에 되돌리기, 입력 확인, 제출 전 검토 중 하나를 요구한다. GOV.UK '답변 확인' 패턴이 그 구현 예다.
- 카드뿐 아니라 그 시장에서 흔한 결제 수단(지갑·계좌이체 등)을 함께 제공한다. — NN/g는 2017년 중국 이커머스 지출의 65%가 모바일 지갑이었다는 보고를 인용하며, 카드를 유일한 수단으로 두지 말라고 권한다.
- Apple Pay 같은 시스템 결제가 가능하면 기본 결제 수단으로 두고 별도 단계로 떼어 놓지 않는다. — Apple HIG Apple Pay 지침이다.
- 카드 정보 수정 화면은 기존 정보를 '편집하는' 흐름처럼 보이게 설계한다. — Baymard 앱 벤치마크에서 78%가 카드 정보 갱신 시 이런 편집 흐름을 쓰지 않았다.
- 카드 번호 입력 칸은 카드사별 자릿수 묶음에 맞춰 자동으로 띄어 쓴다. — Baymard는 카드 브랜드별 IIN 범위와 자릿수 띄어쓰기 패턴을 정리해 공개한다.
- 비밀번호를 외우거나 옮겨 적게 하는 인증 대신 생체 인증·패스키·붙여넣기를 허용한다. — WCAG 3.3.8(접근 가능한 인증)은 인지 기능 테스트(암기·옮겨 적기·퍼즐)에 의존하는 인증에 대안을 요구한다.

접근성에서 걸리는 곳:

- 인증 단계에서 비밀번호 붙여넣기·비밀번호 관리자 자동 입력을 막지 않는다(WCAG 3.3.8).
- OTP·세션 시간 제한은 끝나기 전에 경고하고 연장 가능하게 한다(WCAG 2.2.1).
- 금액·잔액은 스크린리더가 '1,250,000원'을 바르게 읽도록 숫자 서식과 통화를 텍스트로 둔다.
- 입출금을 빨강/파랑으로만 구분하지 않고 +/− 기호나 '입금' 텍스트를 함께 쓴다(WCAG 1.4.1).

관련 UI 패턴: 접근 가능한 폼과 인증, 체크아웃·결제 흐름, 실행 취소(Undo) 우선 설계, 인라인 검증, 알림: 토스트·배너·인라인, 로그인·회원가입

참고할 실제 서비스:

- [토스 (Toss) — 송금 금액 입력→받는 사람 확인→완료의 짧은 단계와 쉬운 금융 용어](https://toss.im)
- [카카오뱅크 — 계좌 개설 단계 축소와 모임통장 같은 공유 기능](https://www.kakaobank.com)
- [Monzo — 실시간 결제 알림과 카드 동결·지출 분류](https://monzo.com)
- [Revolut — 다통화 계좌와 환전 금액 미리보기](https://www.revolut.com)
- [Nubank — 보라색 브랜드와 단순한 카드·대출 화면으로 중남미 디지털 은행 표준 제시](https://nubank.com.br)
- [PayPay — QR 결제 화면과 포인트 적립 표시](https://paypay.ne.jp)
- [Cash App — 큰 숫자 키패드 중심의 송금 화면](https://cash.app)
- [Wise — 해외 송금 수수료·환율·도착 예정 시각을 미리 분해해 보여 주는 화면](https://wise.com)
- [Alipay (支付宝) — 결제·생활 서비스를 묶은 중국 슈퍼앱](https://global.alipay.com)
- [PhonePe — UPI 결제 중심의 인도 간편결제](https://www.phonepe.com)
- [GCash — 필리핀 전자지갑의 송금·공과금 납부](https://www.gcash.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Finance](https://mobbin.com/explore/mobile/app-categories/finance)
- [Mobbin — Fintech App Design](https://mobbin.com/explore/mobile/app-categories/fintech-app-design)
- [ScreensDesign — banking apps](https://screensdesign.com/categories/banking-apps/)
- [Uiland](https://uiland.design)

근거 출처:

- [GOV.UK Design System — Check answers](https://design-system.service.gov.uk/patterns/check-answers/)
- [NN/g — Alternative Payment Methods Enable International Purchases](https://www.nngroup.com/articles/international-payment-methods/)
- [Apple HIG — Apple Pay](https://developer.apple.com/design/human-interface-guidelines/apple-pay)
- [Baymard — Native Mobile App UX Research](https://baymard.com/research/mobile-app)
- [Baymard — Credit Card IIN Ranges & Spacing Patterns](https://baymard.com/blog/credit-card-patterns)
- [WCAG 2.2 Understanding — Accessible Authentication (Minimum) (GitHub 원문)](https://raw.githubusercontent.com/w3c/wcag/main/understanding/22/accessible-authentication-minimum.html)

### 증권·투자

Brokerage & investing

시세를 보고 판단해 사고파는 유형이다. 초보자를 위한 쉬운 정보와 숙련자를 위한 촘촘한 데이터를 함께 다뤄야 하며, 게임처럼 거래를 부추기는 설계를 피하고 위험을 정직하게 알리는 것이 핵심이다.

핵심 화면:

- 홈(보유 자산·수익률)
- 종목 상세(차트·호가·뉴스)
- 주문(매수·매도·주문 유형)
- 주문 확인
- 거래 내역
- 관심 종목
- 입출금
- 투자 정보·교육
- 알림(가격·체결)

핵심 흐름:

- 검색 → 종목 상세 → 차트 기간 변경 → 주문 → 수량·가격 → 주문 확인 → 체결 알림
- 홈 → 보유 종목 → 손익 확인 → 매도
- 가격 알림 설정 → 알림 → 종목 상세

UX 요점과 근거:

- 첫 버전은 사용자의 상위 과업에 집중하고, 고급 기능은 단계적으로 더한다. — NN/g의 Vanguard 앱 사례는 '기어가기-걷기-뛰기' 접근으로 첫 버전에 상위 과업의 75%를 담고 숙련자 기능을 나중에 더했다.
- 축하 애니메이션·무작위 보상·한 번 탭 거래처럼 충동 거래를 부추기는 장치를 쓰지 않는다. — Deceptive Patterns는 '한 번 탭 거래', '축하 애니메이션', 무작위 주식 보상을 중독적 설계 사례로 든다.
- 차트의 축 범위·기간을 조작해 수익을 부풀려 보이게 하지 않는다. — NN/g 차트 대비 연구는 차트에서 편향과 조작을 피하라고 한다.
- 차트 유형은 맥락에 맞게 고른다 — 시간에 따른 변화는 선 그래프, 범주 비교는 막대. — NN/g 차트 유형 선택 글의 정리다.
- 주문 전에 수수료·주문 유형(시장가·지정가) 의미·예상 금액을 확인 화면에서 쉬운 말로 보여 준다. — WCAG 3.3.4는 금융 거래에서 중요한 제출을 확인·수정·취소할 수 있게 하라고 한다.
- 차트는 단순하게 두고 세부 정보는 사용자가 원할 때 보여 준다. — Apple HIG 차트 지침은 차트를 단순하게 유지하고, 모든 차트를 접근 가능하게 만들라고 한다.

접근성에서 걸리는 곳:

- 상승·하락을 빨강/초록(지역에 따라 반대)으로만 표시하지 않고 ▲▼ 기호와 +/− 숫자를 함께 쓴다(WCAG 1.4.1).
- 차트는 오디오 그래프나 데이터 표 같은 대체 표현을 제공한다(Apple HIG: 모든 차트를 접근 가능하게).
- 실시간 시세 갱신을 매번 스크린리더로 읽게 하지 말고, 사용자가 요청할 때 읽게 한다.
- 주문 버튼 '매수'·'매도'의 색 대비를 4.5:1 이상으로 한다(WCAG 1.4.3).

관련 UI 패턴: 데이터 시각화 기본, 대시보드 설계, 점진적 공개, 체크아웃·결제 흐름, 다크 패턴: 강제 행동·방해·잔소리, 색 대비

참고할 실제 서비스:

- [Robinhood — 단순한 주문 흐름과 가격 그래프(게임화 비판 사례로도 함께 검토)](https://robinhood.com)
- [토스증권 — 소수점 주문·쉬운 용어 중심의 국내 증권 앱](https://tossinvest.com)
- [Trade Republic — 유럽 저가 브로커의 정기 매수(적립식) 설정](https://traderepublic.com)
- [Zerodha Kite — 인도 대형 증권사의 가벼운 호가·차트 화면](https://kite.zerodha.com)
- [moomoo — 홍콩·미국 주식의 촘촘한 데이터 화면](https://www.moomoo.com)
- [Coinbase — 가상자산 매수 전 수수료·위험 고지](https://www.coinbase.com)
- [업비트 (Upbit) — 실시간 호가창과 거래 경고 표시](https://upbit.com)
- [eToro — 소셜 트레이딩(따라 투자)과 위험 경고 문구](https://www.etoro.com)
- [SBI証券 — 일본 NISA 계좌 화면](https://www.sbisec.co.jp)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — stock trading apps](https://screensdesign.com/categories/stock-trading-apps/)
- [ScreensDesign — investment portfolio tracker apps](https://screensdesign.com/categories/investment-portfolio-tracker-apps/)
- [Mobbin — Crypto & Web3](https://mobbin.com/explore/mobile/app-categories/crypto-web-3)
- [Crypto Design Club](https://cryptodesign.club)

근거 출처:

- [NN/g — Prioritizing User Needs: Vanguard Mobile App](https://www.nngroup.com/articles/vanguard-mobile-app/)
- [Deceptive Patterns — Addictive design](https://www.deceptive.design/types/addictive-design/)
- [NN/g — Contrast: One of the 3Cs for Better Charts](https://www.nngroup.com/articles/contrast-charts/)
- [NN/g — Choosing Chart Types: Consider Context](https://www.nngroup.com/articles/choosing-chart-types/)
- [WCAG 2.2 Understanding — Error Prevention (Legal, Financial, Data) (GitHub 원문)](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/error-prevention-legal-financial-data.html)
- [Apple HIG — Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data)

### 가계부·자산 관리

Budgeting & personal finance

여러 계좌의 거래를 모아 분류하고 예산 대비 지출을 보는 유형이다. 자동 분류의 정확성과 손쉬운 수정, 이해하기 쉬운 차트, 민감한 금융 데이터 연동에 대한 신뢰가 핵심이다.

핵심 화면:

- 홈(이번 달 지출·예산)
- 계좌 연동
- 거래 목록·분류 수정
- 카테고리별 지출 차트
- 예산 설정
- 구독·반복 지출
- 목표(저축)
- 알림(과소비·결제 예정)

핵심 흐름:

- 가입 → 계좌 연동(권한·데이터 범위 안내) → 자동 분류 → 홈 요약
- 거래 목록 → 분류 수정 → 같은 가맹점 규칙 저장
- 월말 → 카테고리 차트 → 예산 조정

UX 요점과 근거:

- 차트는 핵심만 단순하게 보여 주고 세부는 사용자가 원할 때 펼친다. 여러 차트의 형식은 일관되게 둔다. — Apple HIG 차트 지침이다.
- 지출 비교는 막대, 추이는 선 그래프처럼 맥락에 맞는 차트를 고른다. — NN/g 차트 유형 선택 글은 맥락이 차트 선택의 첫 기준이라고 정리했다.
- 강조하고 싶은 값에만 색·제목·콜아웃으로 대비를 주고, 나머지는 차분하게 둔다. — NN/g는 색·제목·콜아웃을 차트 대비의 요소로 정리했다.
- 자동 분류를 바꾸면 결과를 바로 보여 주고 되돌릴 수 있게 한다. — Apple HIG 되돌리기 지침은 결과를 보여 주고 여러 번 되돌릴 수 있게 하라고 한다.
- 계좌 연동 전에 어떤 데이터를 왜 가져오는지, 언제 끊을 수 있는지 설명한다. — App Store 지침 5.1.1은 수집 데이터·용도·삭제와 동의 철회 방법을 명시하라고 요구한다.

접근성에서 걸리는 곳:

- 원형 차트 조각을 색으로만 구분하지 않고 레이블·패턴을 더한다(WCAG 1.4.1). 인접 조각의 대비는 3:1 이상(WCAG 1.4.11).
- 차트 옆에 같은 내용을 담은 표나 텍스트 요약을 둔다.
- 금액 입력 칸은 숫자 키패드(inputmode=decimal)를 띄우고 레이블을 붙인다.

관련 UI 패턴: 데이터 시각화 기본, 대시보드 설계, 실행 취소(Undo) 우선 설계, 빈 상태, 온보딩, 색 대비

참고할 실제 서비스:

- [YNAB — '모든 돈에 할 일을 정한다'는 예산 배분 화면](https://www.ynab.com)
- [Monarch Money — 가족 공유 예산과 현금 흐름 차트](https://www.monarch.com)
- [Copilot Money — 자동 분류·반복 지출 감지와 정돈된 차트](https://www.copilot.money)
- [뱅크샐러드 — 여러 금융사 계좌를 모아 보는 자산 관리](https://www.banksalad.com)
- [Money Forward ME (マネーフォワード ME) — 일본 가계부의 자동 연동·카테고리 분류](https://moneyforward.com)
- [Emma — 구독 감지와 과소비 알림](https://emma-app.com)
- [Spendee — 수동 입력 가계부의 빠른 입력 화면](https://www.spendee.com)
- [CRED — 카드 대금 납부를 보상과 엮은 인도 핀테크](https://cred.club)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — budget planner apps](https://screensdesign.com/categories/budget-planner-apps/)
- [ScreensDesign — expense tracking apps](https://screensdesign.com/categories/expense-tracking-apps/)
- [Mobbin — Finance](https://mobbin.com/explore/mobile/app-categories/finance)

근거 출처:

- [Apple HIG — Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data)
- [NN/g — Choosing Chart Types: Consider Context](https://www.nngroup.com/articles/choosing-chart-types/)
- [NN/g — Contrast: One of the 3Cs for Better Charts](https://www.nngroup.com/articles/contrast-charts/)
- [Apple HIG — Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)


## 건강·교육·생활 (9개)

### 헬스·피트니스 기록

Health & fitness tracking

운동과 신체 지표를 기록하고 진행을 보는 유형이다. 운동 중에는 큰 숫자와 쉬운 조작, 끝나면 요약, 장기적으로는 동기 부여를 주되 연속 기록의 압박을 조심해야 하고, 건강 데이터 권한은 엄격히 다뤄야 한다.

핵심 화면:

- 오늘 요약(활동·목표)
- 운동 시작(종류 선택)
- 운동 중 화면(시간·거리·심박)
- 운동 요약
- 기록·통계 차트
- 목표·챌린지
- 친구·피드
- 건강 데이터 권한 설정

핵심 흐름:

- 운동 종류 선택 → 시작 → 운동 중 화면 → 일시정지/종료 → 요약 → 공유
- 오늘 요약 → 주간 추이 차트 → 목표 조정
- 가입 → 건강 데이터 권한(필요한 항목만) → 첫 기록

UX 요점과 근거:

- 운동 중에는 관련 없는 정보로 주의를 빼앗지 않고, 진행 중인 운동임을 뚜렷하게 보여 주며, 조작 버튼을 크게 둔다. — Apple HIG 운동 지침이며, 끝나면 요약을 제공하라고 한다.
- 건강 데이터 권한은 필요할 때만 요청하고, 표준 권한 화면을 흉내 낸 자체 화면을 만들지 않는다. — Apple HIG HealthKit 지침이다. 개인정보 처리방침도 분명하게 제공하라고 한다.
- 연속 기록(스트릭)은 동기 부여가 되지만 끊겼을 때 이탈을 부를 수 있으니 휴식·복구 장치를 함께 설계한다. — Growth.Design의 Duolingo 분석은 스트릭이 재방문을 늘리지만, 스트릭을 잃는 것도 그만두는 큰 이유라고 지적했다.
- 센서 데이터가 없을 때 기록된 수치가 무엇을 뜻하는지 설명한다. — Apple HIG 운동 지침의 권고다.
- 측정 정확도를 과장하지 않고, 의료 판단은 의사와 상의하라고 안내한다. — App Store 지침 1.4.1은 건강 측정 정확도의 근거 공개를 요구하고, 의료 결정 전 의사 확인을 권하라고 한다.

접근성에서 걸리는 곳:

- 운동 중 핵심 수치는 큰 글씨와 높은 대비로, 텍스트 크기 설정(Dynamic Type)을 따른다.
- 목표 달성 링·게이지는 색만이 아니라 퍼센트 숫자로도 보여 준다.
- 심박 구간 경고는 소리·진동·화면 표시 중 여럿으로 알린다.
- 휠체어 사용자용 운동 종류처럼 다양한 몸을 전제로 기록 항목을 설계한다.

관련 UI 패턴: 데이터 시각화 기본, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 목표 경사 효과·자이가르닉 효과, 푸시 알림과 권한 요청 타이밍, 엄지 영역 설계

참고할 실제 서비스:

- [Strava — 운동 기록 지도·구간 기록과 친구 응원(Kudos)](https://www.strava.com)
- [Apple Fitness — 활동 링과 운동 중 큰 숫자 표시](https://www.apple.com/apple-fitness-plus/)
- [WHOOP — 회복·수면·부하 점수를 색과 숫자로 요약](https://www.whoop.com)
- [Oura — 준비도(Readiness) 점수와 근거 지표 설명](https://ouraring.com)
- [Gentler Streak — 연속 기록 압박 대신 휴식을 인정하는 부드러운 목표 표시](https://gentler.app)
- [Keep — 중국 홈 트레이닝 영상과 기록](https://www.gotokeep.com)
- [cult.fit — 오프라인 센터 예약과 온라인 운동을 묶은 인도 피트니스](https://www.cult.fit)
- [Samsung Health — 워치 연동 건강 지표 대시보드](https://www.samsung.com/global/galaxy/apps/samsung-health/)
- [Ladder — 코치 주도 근력 운동 프로그램 화면](https://www.joinladder.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Health & Fitness](https://mobbin.com/explore/mobile/app-categories/health-fitness)
- [ScreensDesign — fitness tracker apps](https://screensdesign.com/categories/fitness-tracker-apps/)
- [ScreensDesign — workout planner apps](https://screensdesign.com/categories/workout-planner-apps/)
- [ScreensDesign — habit tracker apps](https://screensdesign.com/categories/habit-tracker-apps/)

근거 출처:

- [Apple HIG — Workouts](https://developer.apple.com/design/human-interface-guidelines/workouts)
- [Apple HIG — HealthKit](https://developer.apple.com/design/human-interface-guidelines/healthkit)
- [Growth.Design — Duolingo's User Retention: 8 Tactics](https://growth.design/case-studies/duolingo-user-retention)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

### 명상·수면

Meditation & sleep

마음을 가라앉히고 잠드는 것을 돕는 유형이다. 화면 자체가 차분해야 하고(어두운 색·느린 모션), 시작까지의 단계가 짧아야 하며, 구독 결제를 정직하게 다루는 것이 중요하다.

핵심 화면:

- 온보딩(목표 선택)
- 오늘의 추천
- 세션 목록(명상·수면 이야기·소리)
- 재생 화면(타이머)
- 수면 기록·알람
- 진행 기록
- 구독(페이월)
- 알림 설정

핵심 흐름:

- 온보딩 → 목표 선택 → 첫 세션 → 완료 → 알림 시간 설정
- 밤 → 수면 이야기 → 타이머 → 화면 꺼짐
- 무료 체험 안내 → 가격·갱신일 확인 → 구독 또는 닫기

UX 요점과 근거:

- 온보딩은 사용자가 이루려는 목표(잠 잘 자기, 불안 줄이기)부터 묻고 첫 세션까지 짧게 이어 준다. — Growth.Design의 Headspace 분석은 Jobs-To-Be-Done 관점의 온보딩과 추가 단계 대신 애니메이션 전환으로 흐름을 이어 가는 방법을 다룬다.
- 온보딩을 하나의 긴 흐름으로 만들기보다 맥락별 팁으로 나누고, 큰 다운로드가 첫 사용을 막지 않게 한다. — Apple HIG 온보딩 지침이다.
- 무료 체험은 기간, 끝나면 사라지는 기능, 이후 청구 금액을 시작 전에 밝힌다. — App Store 지침 3.1.1은 체험 시작 전에 기간·종료 후 접근 불가 콘텐츠·이후 청구 금액을 명확히 알리라고 요구한다.
- 해지는 가입만큼 쉽게 한다. — Deceptive Patterns는 가입은 쉽고 해지는 어려운 구조를 해지 방해(Roach Motel)로 분류한다.
- 리마인더 알림은 사용자가 고른 시간에, 마케팅은 명시적 동의가 있을 때만 보낸다. — Apple HIG 알림 지침은 동의 없는 마케팅 알림을 금지한다.

접근성에서 걸리는 곳:

- 배경의 느린 애니메이션·파도 영상은 모션 감소 설정을 따르고 끌 수 있게 한다(WCAG 2.3.3, prefers-reduced-motion).
- 어두운 화면에서도 글자 대비 4.5:1을 지킨다(WCAG 1.4.3).
- 음성 안내 세션에 대본을 제공해 청각 장애 사용자도 따라 할 수 있게 한다.
- 재생 타이머와 남은 시간을 스크린리더가 읽을 수 있게 한다.

관련 UI 패턴: 온보딩, 가격표, 다크 패턴: 해지 방해·숨은 구독, 다크 모드와 테마, 모션 감소 대응, 푸시 알림과 권한 요청 타이밍

참고할 실제 서비스:

- [Headspace — 목표 선택으로 시작하는 온보딩과 따뜻한 일러스트](https://www.headspace.com)
- [Calm — 수면 이야기·배경음과 어두운 색 위주 화면](https://www.calm.com)
- [Insight Timer — 무료 명상 라이브러리와 타이머](https://insighttimer.com)
- [Balance — 질문 답변으로 매일 바뀌는 개인화 명상](https://themindcompany.com/apps/balance)
- [Sleep Cycle — 수면 단계 기반 알람과 아침 요약](https://www.sleepcycle.com)
- [Endel — 시간·날씨에 따라 바뀌는 생성 음향](https://endel.io)
- [Pokémon Sleep — 수면 기록을 게임 보상으로 바꾼 사례](https://www.pokemonsleep.net)
- [Wysa — AI 대화형 정신 건강 도구와 위기 시 연결 안내](https://www.wysa.com)
- [Finch — 자기 돌봄 습관을 펫 키우기로 감싼 부드러운 게임화](https://finchcare.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Meditation](https://mobbin.com/explore/mobile/app-categories/meditation)
- [ScreensDesign — meditation apps](https://screensdesign.com/categories/meditation-apps/)
- [ScreensDesign — sleep tracker apps](https://screensdesign.com/categories/sleep-tracker-apps/)
- [Paywall Screens](https://www.paywallscreens.com)

근거 출처:

- [Growth.Design — How To Properly Apply Jobs-To-Be-Done To User Onboarding (Headspace)](https://growth.design/case-studies/headspace-user-onboarding)
- [Apple HIG — Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Deceptive Patterns — Hard to cancel](https://www.deceptive.design/types/hard-to-cancel/)
- [Apple HIG — Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)

### 원격 진료·병원 예약

Telehealth & clinic booking

아픈 상태의 사용자가 병원을 찾고 예약하거나 화상으로 진료받는 유형이다. 쉬운 말로 쓴 의료 정보, 짧은 예약 흐름, 진료 전후 안내, 민감 정보 보호가 핵심이다.

핵심 화면:

- 증상·진료과 검색
- 의사·병원 목록(가능 시간)
- 의사 상세
- 예약 시간 선택
- 문진표
- 화상 진료 대기실
- 진료 화면
- 처방·결과 확인
- 예약 관리

핵심 흐름:

- 진료과 검색 → 의사 목록 → 가능 시간 → 예약 → 문진표 → 리마인더 → 진료
- 화상 진료 대기실 → 카메라·마이크 확인 → 진료 → 처방 → 약 수령
- 예약 관리 → 변경·취소 → 확인

UX 요점과 근거:

- 의료 정보와 안내는 건강 정보 이해력이 낮은 사람도 이해할 수 있는 쉬운 말로 쓴다. — NHS 서비스 매뉴얼은 영국 성인의 10명 중 4명 이상이 일반 대상 건강 콘텐츠를, 10명 중 6명 이상이 숫자·통계가 들어간 건강 콘텐츠를 어려워한다고 인용한다.
- 디지털 상호작용의 대부분은 예약이므로 예약 흐름을 가장 짧고 확실하게 만든다. — NN/g 헬스케어 고객 여정 연구에서 대부분의 상호작용이 예약에 관한 것이었고, 사용자는 스마트폰을 선호했으며 화상 진료 만족도는 상대적으로 낮았다.
- 한 페이지에 한 질문씩 묻는 문진표로 만들고, 자격이 안 되는 경우를 먼저 확인한다. — GOV.UK 폼 구조 지침은 한 페이지 한 가지로 시작하고, 자격 확인 질문을 앞에 두라고 한다.
- 건강 측정·진단 기능은 근거를 밝히고, 의료 결정 전 의사와 상의하라고 안내한다. — App Store 지침 1.4.1의 요구다.
- 진료 화면에서 의료진의 결정에 영향을 주는 정보는 오류가 없도록 검증한다. — NN/g '의료 사용성' 글은 병원 시스템의 나쁜 설계가 투약 오류로 이어진 연구를 소개한다.

접근성에서 걸리는 곳:

- 화상 진료에 실시간 자막이나 수어 통역 연결 옵션을 둔다.
- 문진표는 레이블·오류 메시지·오류 요약을 갖춘 접근 가능한 폼으로 만든다.
- 약 이름·복용량 같은 중요 정보는 글자 크기 확대에도 잘리지 않게 한다(WCAG 1.4.4).
- 세션 시간 제한이 있으면 연장할 수 있게 한다(WCAG 2.2.1).

관련 UI 패턴: 단계형 폼(한 페이지 한 질문), 에러 요약(폼 제출 실패), 폼 레이블과 입력 필드, 푸시 알림과 권한 요청 타이밍, UX 라이팅 원칙

참고할 실제 서비스:

- [굿닥 (goodoc) — 병원 검색·접수·비대면 진료 흐름](https://www.goodoc.co.kr)
- [Doctolib — 의사 검색→가능 시간 슬롯→예약 확인의 표준 흐름](https://www.doctolib.fr)
- [Zocdoc — 보험 적용 여부 필터와 예약 가능 시간 표시](https://www.zocdoc.com)
- [NHS App — 처방 재발급·진료 예약·진료 기록 열람을 한 앱에 묶은 공공 의료](https://www.nhs.uk/nhs-app/)
- [Practo — 인도 의사 예약·온라인 상담](https://www.practo.com)
- [Halodoc — 인도네시아 원격 진료와 약 배달](https://www.halodoc.com)
- [Doctoralia — 중남미 의사 예약 플랫폼](https://www.doctoralia.com.br)
- [Teladoc Health — 가상 진료 대기실과 화상 진료](https://www.teladochealth.com)
- [Ping An Health (平安健康) — 중국 온라인 진료 플랫폼](https://health.pingan.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — telemedicine apps](https://screensdesign.com/categories/telemedicine-apps/)
- [Mobbin — Healthcare](https://mobbin.com/explore/mobile/app-categories/healthcare-app)
- [Mobbin — Medical](https://mobbin.com/explore/mobile/app-categories/medical)
- [NHS digital service manual — Patterns](https://service-manual.nhs.uk/design-system/patterns)

근거 출처:

- [NHS digital service manual — Health literacy](https://service-manual.nhs.uk/content/health-literacy)
- [NN/g — Digital Interactions in Healthcare Customer Journeys](https://www.nngroup.com/articles/healthcare-customer-journeys/)
- [GOV.UK Service Manual — Structuring forms](https://www.gov.uk/service-manual/design/form-structure)
- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [NN/g — Medical Usability: How to Kill Patients Through Bad Design](https://www.nngroup.com/articles/medical-usability/)

### 교육·언어 학습

Education & language learning

매일 조금씩 꾸준히 배우게 하는 유형이다. 짧은 단위의 레슨, 즉각적인 피드백, 진도와 복습 일정, 동기 부여 장치(스트릭·보상)를 해롭지 않게 설계하는 것이 핵심이다.

핵심 화면:

- 학습 경로·진도
- 레슨 화면(문제)
- 정답·오답 피드백
- 복습
- 목표·스트릭
- 리더보드·친구
- 강의 영상(자막·속도)
- 강좌 목록·상세
- 구독

핵심 흐름:

- 앱 실행 → 오늘의 레슨 → 문제 풀이 → 즉시 피드백 → 레슨 완료 → 스트릭 갱신
- 강좌 탐색 → 강좌 상세(커리큘럼·후기·가격) → 수강 신청
- 오답 → 복습 목록 → 다시 풀기

UX 요점과 근거:

- 스트릭과 알림은 재방문을 늘리지만, 끊겼을 때의 좌절도 함께 설계한다(복구·휴식 장치). — Growth.Design의 Duolingo 분석은 스트릭이 재방문을 늘리지만 스트릭 상실이 그만두는 큰 이유이기도 하다고 정리했다.
- 강좌 상세에는 커리큘럼·후기·가격 옵션을 구매 결정에 쓸 수 있게 정리한다. — Baymard 온라인 학습 연구는 강좌 발견, 유용한 강좌 정보·후기, 명확한 구매 경로를 핵심 과제로 정리했다.
- 평점 요청은 사용자가 학습을 어느 정도 해 본 뒤에, 레슨 중간이 아닌 때에 한다. — Apple HIG 평점·리뷰 지침은 첫 실행·온보딩·작업 도중 요청을 피하고 요청 사이에 1~2주 이상 두라고 한다.
- 강의 영상에는 자막과 대본을 제공하고, 영상에만 의존하지 않는 학습 자료를 함께 둔다. — NN/g 영상 사용성 연구는 영상에만 의존하지 말고, 사용자에게 재생 제어권을 주며, 자막과 전체 대본을 포함하라고 권한다.
- 어린 학습자용이라면 연령에 맞는 지시문과 행동 방식을 쓴다. — NN/g 아동 인지 연구는 아이들의 인지 발달 단계에 맞춰 명확하고 구체적인 지시를 주라고 한다.

접근성에서 걸리는 곳:

- 시간 제한 퀴즈는 시간 연장이나 끄기 옵션을 둔다(WCAG 2.2.1).
- 정답·오답을 초록/빨강으로만 표시하지 않고 아이콘·텍스트로 알린다(WCAG 1.4.1).
- 말하기 문제에 마이크를 쓸 수 없는 사용자를 위한 건너뛰기·대체 문제를 둔다.
- 드래그로 단어를 배치하는 문제는 탭으로 고르는 방식도 지원한다(WCAG 2.5.7).

관련 UI 패턴: 목표 경사 효과·자이가르닉 효과, 온보딩, 로딩 상태: 스켈레톤·스피너·진행률, 푸시 알림과 권한 요청 타이밍, 다크 패턴: 강제 행동·방해·잔소리, 피크-엔드 규칙

참고할 실제 서비스:

- [Duolingo — 짧은 레슨·연속 학습일(스트릭)·즉시 피드백](https://www.duolingo.com)
- [Khan Academy — 숙련도 단계와 단계별 힌트](https://www.khanacademy.org)
- [Brilliant — 조작해 보며 배우는 인터랙티브 문제](https://brilliant.org)
- [Coursera — 강의 영상 대본·속도 조절과 과제 마감 관리](https://www.coursera.org)
- [Speak — 말하기 중심 AI 튜터 화면](https://www.speak.com)
- [콴다 (QANDA) — 문제 사진 촬영→풀이 검색 흐름](https://qanda.ai)
- [Busuu — 원어민 커뮤니티 첨삭](https://www.busuu.com)
- [Babbel — 실생활 대화 중심 레슨과 복습 일정](https://www.babbel.com)
- [BYJU'S — 인도 학습 앱의 영상 중심 레슨](https://byjus.com)
- [Platzi — 스페인어권 온라인 강의 학습 경로](https://platzi.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Education](https://mobbin.com/explore/mobile/app-categories/education)
- [ScreensDesign — language learning apps](https://screensdesign.com/categories/language-learning-apps/)
- [Mobbin — Education (Web)](https://mobbin.com/explore/web/app-categories/education)

근거 출처:

- [Growth.Design — Duolingo's User Retention: 8 Tactics](https://growth.design/case-studies/duolingo-user-retention)
- [Baymard — Online Learning UX Research](https://baymard.com/research/online-learning)
- [Apple HIG — Ratings and reviews](https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews)
- [NN/g — Video Usability](https://www.nngroup.com/articles/video-usability/)
- [NN/g — Designing for Kids: Cognitive Considerations](https://www.nngroup.com/articles/kids-cognition/)

### 어린이용 앱

Apps for children

글을 잘 읽지 못하고 손 조작이 서툰 아이가 쓰는 유형이다. 연령별 인지·신체 발달에 맞춘 조작, 광고·구매·외부 링크로부터 아이를 지키는 부모 영역 분리, 개인정보 보호 법규 준수가 핵심이다.

핵심 화면:

- 캐릭터·활동 선택(그림 중심)
- 놀이·학습 화면
- 보상·칭찬 화면
- 부모 영역(게이트 뒤)
- 시청·사용 시간 설정
- 프로필(연령)
- 진도 보고(부모용)

핵심 흐름:

- 앱 실행 → 캐릭터 선택 → 활동 → 보상 → 다음 활동
- 부모 게이트 통과 → 사용 시간 설정 → 콘텐츠 제한
- 부모 영역 → 진도 보고 → 구독 관리

UX 요점과 근거:

- 외부 링크·구매·기타 방해 요소는 부모 게이트 뒤의 별도 영역에만 둔다. — App Store 심사 지침 1.3(키즈 카테고리)의 요구다.
- 가족 대상 앱은 인증된 광고 SDK만 쓰고 맞춤형 광고를 하지 않는다. 혼합 연령 대상이면 중립적인 연령 확인을 둔다. — Google Play 가족 정책의 요구다.
- 9세 미만용 터치 화면은 스와이프·탭·드래그 중심으로, 작은 닫기 버튼처럼 정교한 조작이 필요한 요소를 피한다. — NN/g 아동 신체 발달 연구에서 5mm 너비 닫기 버튼은 높은 소근육 조절력을 요구해 문제가 됐다.
- 지시는 아이의 이해 수준에 맞춰 명확하고 구체적으로 주고, 실제로 이해하는지 확인한다. — NN/g 아동 인지 연구의 권고다.
- 어린이 영상의 자동 재생 다음 편처럼 끝없이 이어지는 장치를 쓰지 않는다. — Deceptive Patterns는 어린이 TV 프로그램의 자동 재생을 중독적 설계 사례로 든다.
- 아이용 콘텐츠도 연령대별로 따로 검증한다 — 아이들은 '작은 어른'이 아니다. — NN/g 아동 UX 연구는 어린이와 성인 사용자의 차이와 연령에 맞는 디자인을 강조한다.

접근성에서 걸리는 곳:

- 글을 읽지 못하는 아이를 위해 지시문을 음성으로 읽어 주고, 아이콘과 그림으로 의미를 보완한다.
- 터치 영역을 성인 기준보다 크게, 간격을 넓게 둔다.
- 번쩍이는 보상 효과는 1초 3회 이하로(WCAG 2.3.1), 소리 끄기를 쉽게 한다.
- 부모 게이트는 인지 테스트 방식이라도 장애가 있는 보호자가 통과할 수 있는 대안을 둔다.

관련 UI 패턴: 터치 타깃 크기, 제스처 설계와 대체 조작, 인지 부하 줄이기, 설정 화면, 모션 감소 대응

참고할 실제 서비스:

- [YouTube Kids — 연령대별 프로필·시청 시간 제한·부모 승인 콘텐츠](https://www.youtubekids.com)
- [Khan Academy Kids — 광고·구매 없는 유아 학습 앱](https://learn.khanacademy.org/khan-academy-kids/)
- [PBS KIDS — 캐릭터 중심의 큰 버튼 게임 허브](https://pbskids.org)
- [Toca Boca — 글 없이 조작으로 탐색하는 열린 놀이 앱](https://tocaboca.com)
- [Sago Mini — 유아용 큰 터치 영역과 부모 영역 분리](https://sagomini.com)
- [핑크퐁 (Pinkfong) — 노래·영상 중심 유아 콘텐츠 앱](https://www.pinkfong.com)
- [Lingokids — 어린이 영어 학습과 부모용 진도 보고](https://lingokids.com)
- [CBeebies — 공영방송 유아 채널의 안전한 게임·영상 허브](https://www.bbc.co.uk/cbeebies)
- [しまじろうクラブ (Shimajiro) — 일본 유아 교육 브랜드의 학습 앱](https://shimajiro.benesse.ne.jp)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — children’s book apps](https://screensdesign.com/categories/childrens-book-apps/)
- [Mobbin — Education](https://mobbin.com/explore/mobile/app-categories/education)
- [Apple — App Review Guidelines (1.3 Kids Category)](https://developer.apple.com/app-store/review/guidelines/)

근거 출처:

- [Apple — App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play — Families Policies](https://support.google.com/googleplay/android-developer/answer/9893335)
- [NN/g — Design for Kids Based on Their Stage of Physical Development](https://www.nngroup.com/articles/children-ux-physical-development/)
- [NN/g — Designing for Kids: Cognitive Considerations](https://www.nngroup.com/articles/kids-cognition/)
- [Deceptive Patterns — Addictive design](https://www.deceptive.design/types/addictive-design/)
- [NN/g — Children's UX: Usability Issues in Designing for Young People](https://www.nngroup.com/articles/childrens-websites-usability-issues/)

### 구인구직

Job search & recruiting

많은 공고에서 맞는 일을 찾아 지원하고 결과를 기다리는 유형이다. 검색·필터와 공고의 핵심 정보(급여·근무지·형태), 짧은 지원 흐름, 지원 상태의 투명한 추적이 핵심이다.

핵심 화면:

- 검색(직무·지역)
- 공고 목록·필터
- 공고 상세(급여·회사 정보)
- 회사 페이지·리뷰
- 이력서·프로필
- 지원 폼
- 지원 현황
- 추천 공고
- 알림(새 공고·면접)

핵심 흐름:

- 검색(직무·지역) → 필터(급여·근무 형태) → 공고 상세 → 간편 지원 → 지원 현황
- 프로필 작성 → 추천 공고 → 저장 → 지원
- 지원 현황 → 상태 변경 알림 → 면접 일정 선택

UX 요점과 근거:

- 공고 열람과 검색은 로그인 없이 하게 하고, 지원 시점에 계정을 요구한다. — NN/g는 로그인 벽이 첫 경험에 있어서는 안 된다고 보고했다.
- 지원 상태(접수→검토→면접→결과)를 상태 추적 화면에 쉬운 말로 보여 준다. — NN/g 상태 추적 가이드라인은 최신 업데이트 우선과 쉬운 말을 권한다 — 지원 결과를 기다리는 불안이 큰 유형이다.
- 긴 지원 폼은 한 페이지 한 가지씩 나누고, 자격 요건 확인을 앞에 둔다. — GOV.UK 폼 구조 지침의 권고다.
- 추천 공고는 추천 근거(프로필·검색 기록)를 밝히고 조정할 수 있게 한다. — NN/g 추천 가이드라인의 권고다.
- 공고에 급여 범위·근무지·근무 형태를 표준 위치에 둔다. — 급여·근무 조건은 구직자가 공고를 비교하는 첫 기준이다. (업계 관행)

접근성에서 걸리는 곳:

- 이력서 업로드는 파일 선택 버튼을 기본으로 두고, 드래그는 보조로만 쓴다(WCAG 2.5.7).
- 이미 입력한 경력 정보를 지원마다 다시 쓰게 하지 않는다(WCAG 3.3.7 중복 입력).
- 필수 항목·오류를 폼 상단 오류 요약과 필드별 메시지로 함께 알린다.

관련 UI 패턴: 패싯 필터와 정렬, 단계형 폼(한 페이지 한 질문), 에러 요약(폼 제출 실패), 로그인·회원가입, 푸시 알림과 권한 요청 타이밍

참고할 실제 서비스:

- [LinkedIn — 간편 지원(Easy Apply)과 지원 현황 추적](https://www.linkedin.com)
- [Indeed — 키워드·지역 두 칸 검색과 급여 범위 필터](https://www.indeed.com)
- [원티드 (Wanted) — 채용 공고 상세의 회사 정보·합격 보상금 표시](https://www.wanted.co.kr)
- [Welcome to the Jungle — 회사 문화 영상·사진으로 공고를 보완하는 방식](https://www.welcometothejungle.com)
- [BOSS 直聘 — 구직자-채용 담당자 직접 채팅으로 시작하는 채용](https://www.zhipin.com)
- [Naukri — 인도 대형 구인 사이트의 이력서 기반 추천](https://www.naukri.com)
- [JobStreet — 동남아 구인 사이트의 지원 상태 표시](https://www.jobstreet.com)
- [BizReach (ビズリーチ) — 헤드헌터 스카우트 방식의 일본 이직 플랫폼](https://www.bizreach.jp)
- [Glassdoor — 회사 리뷰·연봉 정보 열람](https://www.glassdoor.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Jobs & Recruitment](https://mobbin.com/explore/mobile/app-categories/jobs-recruitment)
- [Mobbin — Jobs & Recruitment (Web)](https://mobbin.com/explore/web/app-categories/jobs-recruitment)

근거 출처:

- [NN/g — Login Walls Stop Users in Their Tracks](https://www.nngroup.com/articles/login-walls/)
- [NN/g — Status Trackers and Progress Updates: 16 Design Guidelines](https://www.nngroup.com/articles/status-tracker-progress-update/)
- [GOV.UK Service Manual — Structuring forms](https://www.gov.uk/service-manual/design/form-structure)
- [NN/g — UX Guidelines for Recommended Content](https://www.nngroup.com/articles/recommendation-guidelines/)

### 부동산

Real estate

큰돈이 걸린 결정을 위해 지역·가격·조건을 오래 비교하는 유형이다. 지도와 목록을 함께 쓰는 검색, 세밀한 필터, 매물 사진과 정보의 신뢰성, 저장·알림이 핵심이다.

핵심 화면:

- 지도 검색(가격 핀)
- 목록·필터(가격·면적·방 수·통근)
- 매물 상세(사진·평면도·가격 이력)
- 주변 정보(학교·교통)
- 관심 매물
- 새 매물 알림
- 중개사·집주인 연락
- 방문 예약
- 대출 계산기

핵심 흐름:

- 지역 검색 → 지도·목록 → 필터 → 매물 상세 → 저장 → 방문 예약
- 저장 검색 → 새 매물 알림 → 상세 → 문의
- 매물 상세 → 허위 매물 신고

UX 요점과 근거:

- 지도와 목록을 함께 쓰되, 정보 밀도가 높은 목록을 모바일 기본값으로 두는 것을 검토한다. — NN/g 모바일 지도 연구는 위치 결과에서 목록을 기본, 지도를 전환 옵션으로 두라고 권한다.
- 지도 위 가격 핀은 터치 영역을 충분히 두고, 겹치는 핀은 묶어 보여 준다. — NN/g는 지도 핀이 터치 타깃 기준을 지키지 않아 조작이 부정확해진다고 보고했다.
- 적용한 필터를 칩으로 모아 보여 주고 개별 해제할 수 있게 한다. — Baymard 벤치마크에서 28%의 사이트가 적용된 필터 요약을 보여 주지 않았다.
- 매물 사진은 크고 일관되게, 차이를 판단할 수 있을 만큼 자세히 보여 준다. — NN/g 목록 이미지 연구는 사진이 상품을 구분할 만큼 크고 자세해야 한다고 권한다.
- 관리비·중개 수수료 등 가격 외 비용을 상세에서 미리 밝힌다. — NN/g는 비표준 비용을 초기에 알리라고 정리했다.

접근성에서 걸리는 곳:

- 지도에 의존하지 않는 목록 보기와 주소 텍스트를 제공한다.
- 평면도·사진에 방 구성(방 3·욕실 2, 84㎡)을 텍스트로 함께 제공한다.
- 대출 계산기의 결과 변화는 상태 메시지로 알린다(WCAG 4.1.3).

관련 UI 패턴: 패싯 필터와 정렬, 바텀 시트, 카드 UI, 터치 타깃 크기, 푸시 알림과 권한 요청 타이밍

참고할 실제 서비스:

- [Zillow — 지도-목록 분할, 그리기로 지역 지정, 매물 사진·3D 투어](https://www.zillow.com)
- [Rightmove — 영국 매물 검색의 지도 그리기 검색과 가격 변동 표시](https://www.rightmove.co.uk)
- [Idealista — 스페인·이탈리아 매물의 지도 검색과 알림](https://www.idealista.com)
- [직방 — 원룸·아파트 매물의 지도 기반 탐색과 허위 매물 신고](https://www.zigbang.com)
- [SUUMO — 역·통근 시간 기준 검색과 상세 조건 필터](https://suumo.jp)
- [PropertyGuru — 동남아 부동산 포털의 가격 추이·대출 계산기](https://www.propertyguru.com.sg)
- [QuintoAndar — 보증금 없는 임대 계약 흐름과 방문 예약](https://www.quintoandar.com.br)
- [NoBroker — 중개 수수료 없는 직거래와 매물 인증](https://www.nobroker.in)
- [贝壳找房 (Beike) — VR 매물 투어와 표준화된 매물 정보](https://www.ke.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Real Estate](https://mobbin.com/explore/mobile/app-categories/real-estate)
- [Mobbin — Real Estate (Web)](https://mobbin.com/explore/web/app-categories/real-estate)

근거 출처:

- [NN/g — Maps and Location Finders on Mobile Devices](https://www.nngroup.com/articles/mobile-maps-locations/)
- [Baymard — Product Listing Page (PLP) UX](https://baymard.com/blog/product-listing-page-plp-ux)
- [NN/g — Product Photos on Listing Pages: 6 Tips](https://www.nngroup.com/articles/product-photos-listing-pages/)
- [NN/g — How to Display Taxes, Fees, and Shipping Charges](https://www.nngroup.com/articles/ecommerce-taxes-fees/)

### 날씨

Weather

잠깐 열어 지금과 앞으로의 날씨를 확인하는 유형이다. 한눈에 읽히는 요약, 시간·일 단위 예보 차트, 위젯 같은 앱 밖 표면, 그리고 위험 특보를 제때 정확히 알리는 것이 핵심이다.

핵심 화면:

- 현재 날씨 요약
- 시간별 예보
- 일별(10일) 예보
- 레이더·지도
- 기상 특보
- 지역 관리
- 위젯
- 알림 설정

핵심 흐름:

- 앱 실행 → 현재 요약 → 시간별 예보 → 강수 레이더
- 특보 알림 → 특보 상세(행동 요령) → 지역 확인
- 지역 추가 → 위젯 설정

UX 요점과 근거:

- 위험 특보 알림은 상황의 긴급도에 맞는 강도로, 사용자가 지금 해야 할 일에 답하는 구체적인 내용으로 보낸다. — NN/g 스마트홈 알림 원칙(시기적절, 관련성, 구체성, 긴급도에 맞는 강도, 알맞은 빈도)은 날씨 특보에도 그대로 적용된다.
- Time Sensitive 같은 높은 알림 등급은 정말 지금 중요한 특보에만 쓴다. — Apple HIG 알림 지침이다.
- 기온·강수 예보 차트는 단순하게 두고 세부는 탭해서 보게 한다. — Apple HIG 차트 지침이다.
- 긴급 경보 화면은 무엇을, 어디서, 어떻게 해야 하는지가 먼저 읽히게 한다. — Growth.Design의 Amber Alert 분석은 휴대폰 긴급 경보가 다른 매체보다 효과가 낮다는 점을 짚고 개선안을 다룬다.
- 위치 권한은 '현재 위치 날씨'를 켤 때 요청하고, 거부하면 지역 검색으로 쓰게 한다. — NN/g 권한 요청 연구는 요청 이유와 결정 번복 가능성을 함께 설계하라고 한다.

접근성에서 걸리는 곳:

- 날씨 아이콘에 '비, 강수 확률 70%' 같은 텍스트 대안을 단다.
- 특보 단계를 색(노랑·주황·빨강)만으로 구분하지 않고 단계 이름을 쓴다(WCAG 1.4.1).
- 레이더 애니메이션은 일시정지할 수 있게 한다(WCAG 2.2.2).
- 시간별 예보 가로 스크롤 목록은 키보드·스크린리더로도 이동할 수 있게 한다.

관련 UI 패턴: OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 데이터 시각화 기본, 푸시 알림과 권한 요청 타이밍, 알림: 토스트·배너·인라인, 시각적 위계

참고할 실제 서비스:

- [Apple Weather — 시간·일 단위 예보를 카드로 쌓고 기상 특보를 상단에 고정](https://support.apple.com/guide/iphone/check-the-weather-iph0f8f9d7f0/ios)
- [CARROT Weather — 재치 있는 문구와 레이아웃 사용자 정의](https://www.meetcarrot.com/weather/)
- [Windy — 바람·강수 레이어 애니메이션 지도와 시간 슬라이더](https://www.windy.com)
- [tenki.jp — 일본 기상 정보의 지역 지도 탐색](https://tenki.jp)
- [날씨누리 (기상청) — 공식 특보·영향 예보를 전달하는 공공 날씨 서비스](https://www.weather.go.kr)
- [Met Office — 영국 공식 예보의 시간대별 표와 경보 색 단계](https://www.metoffice.gov.uk)
- [AccuWeather — 분 단위 강수 예보(MinuteCast)](https://www.accuweather.com)
- [Zoom Earth — 위성 사진·태풍 경로 시각화](https://zoom.earth)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — Weather](https://mobbin.com/explore/mobile/app-categories/weather-app)
- [ScreensDesign — weather forecast apps](https://screensdesign.com/categories/weather-forecast-apps/)

근거 출처:

- [NN/g — Designing Useful Smart Home Notifications](https://www.nngroup.com/articles/smart-home-notifications/)
- [Apple HIG — Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)
- [Apple HIG — Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data)
- [Growth.Design — Amber Alert Redesign: 5 UX Improvements](https://growth.design/case-studies/amber-alert-ux)
- [NN/g — 3 Design Considerations for Effective Mobile-App Permission Requests](https://www.nngroup.com/articles/permission-requests/)

### 스마트홈·IoT

Smart home & IoT

집 안의 기기를 연결하고 원격으로 상태를 보고 조작하는 유형이다. 기기 연결(설정) 과정, 기기 상태를 한눈에 보여 주는 것, 자동화 설정, 가족 등 여러 사용자를 고려하는 것이 핵심이다.

핵심 화면:

- 홈(방·기기 타일)
- 기기 추가·연결
- 기기 상세·제어
- 자동화(루틴) 편집
- 장면(Scene)
- 알림·이벤트 기록
- 구성원·권한 관리
- 에너지 사용량

핵심 흐름:

- 기기 추가 → 단계별 연결(QR·블루투스) → 이름·방 지정 → 첫 제어
- 자동화 만들기 → 조건(시간·센서) → 동작 → 저장 → 실행 확인
- 이상 알림(문 열림) → 카메라 확인 → 조치

UX 요점과 근거:

- 기기 연결은 그림 중심의 단계별 안내로, 한 번에 한 작업만 보여 주고 기기가 보여 줄 반응(불빛 등)을 미리 알린다. — NN/g 스마트 기기 온보딩 가이드라인의 권고이며, 재연결도 첫 설정처럼 다루고 오류는 투명하게 처리하라고 한다.
- 기기 상태를 즉시 알아볼 수 있게 하고 색·아이콘·텍스트를 함께 쓴다. — NN/g 스마트 기기 앱 모범 사례 2·3번이다.
- 사용자가 기기 이름을 짓고 방별로 분류하게 한다. — NN/g 모범 사례 1번과 Apple HIG HomeKit 지침(설정·이름·정리를 도와라)이 같은 내용을 권한다.
- 알림은 '무슨 일이 일어났다'(반응형)·'곧 일어난다'(예고형)·'이렇게 하면 낫다'(최적화형)로 나누고 긴급도에 맞춰 강도를 정한다. — NN/g 스마트홈 알림 연구의 분류와 원칙이다.
- 주 사용자 외에 가족·손님 같은 다른 사용자의 권한과 경험을 설계한다. — NN/g 연구는 스마트홈 사용자를 주 사용자 너머 세 유형으로 나눠 설명한다.

접근성에서 걸리는 곳:

- 켜짐/꺼짐을 색만으로 구분하지 않고 텍스트 상태를 둔다(WCAG 1.4.1).
- 온도 조절 다이얼은 키보드·스크린리더로 값을 바꿀 수 있는 슬라이더로 구현한다.
- 음성 비서 연동은 말하기 어려운 사용자를 위해 화면 조작을 늘 함께 둔다.
- 도어락·경보 같은 중요한 이벤트는 소리·진동·화면 표시로 함께 알린다.

관련 UI 패턴: 카드 UI, 설정 화면, 온보딩, 알림: 토스트·배너·인라인, OS 표면: 위젯·라이브 액티비티·다이내믹 아일랜드, 빈 상태

참고할 실제 서비스:

- [Apple Home — 방·구역별 기기 타일과 자동화 설정](https://www.apple.com/home-app/)
- [Google Home — 기기 상태 즐겨찾기와 자동화(루틴) 편집기](https://home.google.com)
- [SmartThings — 여러 제조사 기기를 묶는 삼성 IoT 허브 앱](https://www.smartthings.com)
- [Amazon Alexa — 음성 비서 루틴과 기기 그룹](https://alexa.amazon.com)
- [Philips Hue — 조명 장면(Scene) 선택과 방 단위 제어](https://www.philips-hue.com)
- [Xiaomi Home (米家) — 저가 IoT 기기 생태계의 기기 카드](https://home.mi.com)
- [Tuya Smart — 여러 브랜드가 공유하는 화이트라벨 IoT 앱](https://www.tuya.com)
- [LG ThinQ — 가전 상태·원격 제어와 에너지 사용량](https://www.lg.com/us/lg-thinq)
- [SwitchBot — 기존 기기를 버튼 로봇으로 자동화하는 앱](https://www.switch-bot.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [ScreensDesign — smart home control apps](https://screensdesign.com/categories/smart-home-control-apps/)
- [Mobbin — Utilities](https://mobbin.com/explore/mobile/app-categories/utilities)
- [Mobbin — Lifestyle](https://mobbin.com/explore/mobile/app-categories/lifestyle)

근거 출처:

- [NN/g — Onboarding and Connecting Smart Devices: 5 Guidelines](https://www.nngroup.com/articles/smart-device-onboarding/)
- [NN/g — Smart-Device Apps: 7 Best Practices](https://www.nngroup.com/articles/smart-device-best-practices/)
- [Apple HIG — HomeKit](https://developer.apple.com/design/human-interface-guidelines/homekit)
- [NN/g — Designing Useful Smart Home Notifications](https://www.nngroup.com/articles/smart-home-notifications/)
- [NN/g — Beyond the Primary User: 3 Types of Smart-Home Users](https://www.nngroup.com/articles/smart-home-users/)


## 공공·기타 (2개)

### 정부·공공 민원

Government & public services

모든 국민이 써야 하는, 고를 수 없는 서비스 유형이다. 누구나 이해하는 쉬운 말, 한 페이지 한 질문 같은 검증된 패턴, 접근성 준수, 신청 뒤 확인과 진행 상태 안내가 핵심이다.

핵심 화면:

- 서비스 시작 페이지(자격·준비물)
- 본인 인증
- 질문 페이지(한 페이지 한 질문)
- 답변 확인
- 제출 완료(접수 번호)
- 신청 현황
- 문서 발급·다운로드
- 도움말·문의

핵심 흐름:

- 검색 → 서비스 시작 페이지 → 자격 확인 → 본인 인증 → 질문 페이지들 → 답변 확인 → 제출 → 접수 번호 → 진행 상태 알림
- 신청 현황 → 보완 요청 → 서류 제출
- 증명서 검색 → 발급 → 저장·제출

UX 요점과 근거:

- 한 페이지에 한 가지(한 질문)로 시작하고, 자격이 안 되는 사람을 먼저 걸러 시간을 아끼게 한다. — GOV.UK 폼 구조 지침이다.
- 모든 질문은 왜 묻는지 알고 꼭 필요한 정보만 묻는다. 결제·신청처럼 한 번만 해야 하는 동작 뒤에는 뒤로 가기로 중복 제출되지 않게 한다. — GOV.UK 질문 페이지 패턴이다.
- 제출 전에 답변을 모아 보여 주고 항목별로 고치게 하며, 끝에는 참조 번호가 있는 확인 페이지를 보여 준다. — GOV.UK '답변 확인'과 '확인 페이지' 패턴이다.
- 누구나 쓸 수 있게 만들고, 모든 채널(온라인·전화·방문)에서 같은 경험을 준다. — GOV.UK 서비스 표준 5번(누구나 쓸 수 있게)과 3번(모든 채널에서 이어진 경험)이다.
- 가정폭력 지원처럼 민감한 서비스에는 화면을 빨리 벗어나는 버튼을 둔다. — GOV.UK 디자인 시스템은 '페이지 빨리 나가기(Exit a page quickly)'를 공식 패턴으로 둔다.
- 노년층을 기본 사용자로 보고 작은 글자·작은 터치 영역·실수를 용납하지 않는 인터페이스를 피한다. — NN/g 노년층 연구는 작은 글꼴·작은 타깃·융통성 없는 인터페이스를 주요 문제로 꼽았다.

접근성에서 걸리는 곳:

- WCAG 2.2 AA를 기본선으로 삼는다(공공 부문은 국가별 접근성 법규 적용 대상인 경우가 많다).
- 오류는 페이지 상단 오류 요약과 필드 옆 메시지로 함께 보여 주고, 요약에서 해당 필드로 이동하게 한다.
- 본인 인증에서 인지 테스트(퍼즐형 CAPTCHA 등)만 두지 않는다(WCAG 3.3.8).
- 도움 받는 방법(전화·채팅)을 모든 페이지의 같은 위치에 둔다(WCAG 3.2.6).

관련 UI 패턴: 단계형 폼(한 페이지 한 질문), 에러 요약(폼 제출 실패), 폼 레이블과 입력 필드, 접근 가능한 폼과 인증, UX 라이팅 원칙, 브레드크럼

참고할 실제 서비스:

- [GOV.UK — 한 페이지 한 질문, 쉬운 말, 시작 페이지-확인-완료 패턴의 기준](https://www.gov.uk/)
- [정부24 — 민원 신청·발급 통합 포털](https://www.gov.kr/)
- [Gov.sg — 싱가포르 정부 정보 포털(Singpass 연계)](https://www.gov.sg/)
- [e-Estonia — 디지털 신분 기반 전자 정부 사례](https://e-estonia.com/)
- [デジタル庁 (Digital Agency) — 일본 디지털청 디자인 시스템과 행정 서비스](https://www.digital.go.jp/)
- [Canada.ca — 과업 중심 내비게이션과 디자인 시스템](https://www.canada.ca/)
- [govt.nz — 뉴질랜드 정부 정보의 생활 사건(이사·출생 등) 기준 정리](https://www.govt.nz/)
- [gov.br — 브라질 연방 정부 서비스 포털과 단일 로그인](https://www.gov.br)
- [UMANG — 인도 정부 서비스 통합 앱](https://web.umang.gov.in)
- [Diia — 우크라이나 디지털 신분증·행정 서비스 앱](https://diia.gov.ua)

이 유형의 화면을 더 볼 수 있는 곳:

- [GOV.UK Design System — Patterns](https://design-system.service.gov.uk/patterns/)
- [ScreensDesign — government services apps](https://screensdesign.com/categories/government-services-apps/)
- [KRDS 범정부 UI/UX 디자인 시스템](https://www.krds.go.kr/)

근거 출처:

- [GOV.UK Service Manual — Structuring forms](https://www.gov.uk/service-manual/design/form-structure)
- [GOV.UK Design System — Question pages](https://design-system.service.gov.uk/patterns/question-pages/)
- [GOV.UK Design System — Check answers](https://design-system.service.gov.uk/patterns/check-answers/)
- [GOV.UK — Service Standard](https://www.gov.uk/service-manual/service-standard)
- [GOV.UK Design System — Patterns](https://design-system.service.gov.uk/patterns/)
- [NN/g — Usability for Older Adults: Challenges and Changes](https://www.nngroup.com/articles/usability-for-senior-citizens/)

### AI 챗봇·어시스턴트

AI chatbot & assistant

자연어로 묻고 생성된 답을 받는 유형이다. 무엇을 할 수 있는지 알려 주는 첫 화면, 간결하고 훑기 쉬운 답, 출처와 불확실성 표시, 결과의 편집·재생성·저장, AI임을 밝히는 정직함이 핵심이다.

핵심 화면:

- 새 대화(제안 프롬프트)
- 대화 화면(스트리밍 응답)
- 입력창(첨부·모드)
- 출처·인용 보기
- 결과 편집·재생성
- 대화 목록·검색
- 공유·내보내기
- 설정(메모리·데이터 사용)

핵심 흐름:

- 새 대화 → 제안 프롬프트 선택 또는 입력 → 응답 스트리밍 → 출처 확인 → 후속 질문
- 응답 → 재생성·수정 요청 → 결과 비교 → 복사·저장
- 대화 목록 → 이전 대화 검색 → 이어서 대화

UX 요점과 근거:

- 답은 먼저 핵심부터 짧게 주고, 세부는 요청할 때 펼친다. 도울 수 없으면 분명히 말한다. — NN/g '덜 대화하고 더 답하라' 연구는 군말을 빼고, 훑기 쉽게, 답 먼저·세부는 요청 시로 정리하라고 권한다.
- 첫 화면에서 할 수 있는 일을 알리는 안내 메시지와 제안 질문 버튼을 두고, 긴 응답을 끝까지 자동 스크롤하지 않는다. — NN/g 사이트 AI 챗봇 10가지 가이드라인(제안 질문은 텍스트가 아닌 버튼으로, 자동 스크롤 금지, 저장·공유 허용 등)이다.
- 출처를 보여 주고, 불확실한 답에는 불확실성을 드러내는 표현을 쓴다. 단일 신뢰도 숫자를 단독으로 내세우지 않는다. — NN/g 환각 연구는 출처 표시·불확실한 언어·근거 설명 등을 제안하며, 한 연구에서 ChatGPT가 인용문 200개 중 76%의 출처를 틀리게 댔다고 인용한다.
- 사용자가 답을 검증하도록 돕는다 — '다음으로 넘어가라'는 식의 유도 대신 추론 근거나 신뢰 정도를 보여 준다. — NN/g는 AI 챗봇이 오류 확인을 방해하는 경향을 지적하고, 근거와 신뢰도를 드러내는 출력 구조를 권한다.
- AI가 사람인 척하지 않게 하고, AI를 쓰는 곳을 밝히며, 원치 않는 결과는 버리고 되돌리거나 다시 시도할 수 있게 한다. — Apple HIG 생성형 AI 지침이다.
- 사용자의 의견에 무조건 맞장구치는 답을 경계한다. — NN/g 아첨(sycophancy) 연구는 생성형 AI가 사용자 의견에 동조하는 경향을 다룬다.

접근성에서 걸리는 곳:

- 스트리밍 응답을 글자마다 스크린리더로 읽히지 않게 하고, 응답이 끝났을 때 한 번 알린다(aria-busy, 완료 후 상태 메시지).
- 대화 기록 영역은 role="log"로 두되, 스트리밍 중 포커스를 입력창에서 빼앗지 않는다.
- 코드·표·수식이 섞인 응답은 시맨틱 마크업으로 렌더링해 구조를 전달한다.
- 음성 입력과 텍스트 입력을 모두 지원하고, 생성 이미지에는 대체 텍스트를 단다.

관련 UI 패턴: 채팅 UI와 프롬프트 입력, 스트리밍 응답과 진행 표시, 출처 표시와 인용, AI 신뢰 장치: 고지·주의 문구·워터마크, 프롬프트 길잡이: 제안·템플릿·후속 질문, 생성 결과 편집·변형, AI 피드백 수집, 에이전트 진행 표시와 행동 계획

참고할 실제 서비스:

- [ChatGPT — 대화 목록·프롬프트 입력·응답 스트리밍의 사실상 기준 UI](https://chatgpt.com)
- [Claude — 긴 결과물을 대화 옆 별도 영역(Artifacts)에 띄우는 구성](https://claude.ai)
- [Perplexity — 답변 문장마다 출처 번호를 다는 인용 중심 화면](https://www.perplexity.ai)
- [Gemini — 여러 초안 보기와 Google 서비스 연결](https://gemini.google.com)
- [Character.AI — 캐릭터 대화형 AI와 미성년자 보호 장치](https://character.ai)
- [뤼튼 (wrtn) — 목적별 도구 템플릿을 앞세운 국내 AI 서비스](https://wrtn.ai)
- [Kimi — 긴 문서 입력 중심의 중국 AI 챗봇](https://www.kimi.com)
- [Le Chat (Mistral) — 유럽 AI 챗봇의 웹 검색·문서 기능](https://chat.mistral.ai)
- [DeepSeek — 추론 과정 표시를 켜고 끄는 대화 화면](https://chat.deepseek.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Mobbin — AI](https://mobbin.com/explore/mobile/app-categories/ai)
- [ScreensDesign — AI chatbot apps](https://screensdesign.com/categories/ai-chatbot-apps/)
- [aiverse](https://www.aiverse.design)
- [Shape of AI](https://www.shapeof.ai)
- [Mobbin — Chatbot Website Examples](https://mobbin.com/explore/sites/categories/chatbot-website-examples)

근거 출처:

- [NN/g — Less Chat, More Answer: Site AI Chatbots Need to Get to the Point](https://www.nngroup.com/articles/less-chat-more-answer/)
- [NN/g — 10 Guidelines for Designing Your Site's AI Chatbots](https://www.nngroup.com/articles/ai-chatbots-design-guidelines/)
- [NN/g — AI Hallucinations: What Designers Need to Know](https://www.nngroup.com/articles/ai-hallucinations/)
- [NN/g — AI Chatbots Discourage Error Checking](https://www.nngroup.com/articles/ai-chatbots-discourage-error-checking/)
- [Apple HIG — Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [NN/g — Sycophancy in Generative-AI Chatbots](https://www.nngroup.com/articles/sycophancy-generative-ai-chatbots/)


## 업무용 제품 (20개)

### 분석 대시보드

Analytics dashboard

여러 지표를 한 화면에 모아, 사용자가 몇 초 안에 '지금 괜찮은가'를 판단하고 다음 행동을 고르게 하는 화면이다. 실시간 감시용(운영형)인지 주기적 분석용(분석형)인지를 먼저 정하고, 가장 중요한 지표가 가장 먼저 보이도록 위계를 세우는 것이 핵심이다.

핵심 화면:

- 개요(KPI 요약) 대시보드
- 지표 상세·드릴다운
- 기간·세그먼트 필터 바
- 차트 편집기(위젯 만들기)
- 대시보드 목록·공유
- 리포트 내보내기·예약 발송
- 알림 규칙 설정
- 빈 상태(데이터 연결 전)

핵심 흐름:

- 대시보드 열기 → KPI 확인 → 이상치 발견 → 드릴다운 → 원인 세그먼트 확인
- 기간·필터 변경 → 연결된 차트 동시 갱신 → 비교 기간과 대조
- 위젯 추가 → 지표·차트 유형 선택 → 실시간 미리보기 → 저장·공유
- 리포트 예약 → 수신자 지정 → 이메일·PDF로 정기 발송

UX 요점과 근거:

- 운영형(실시간 감시)과 분석형(의사결정) 중 어느 쪽인지 먼저 정하고 갱신 주기와 강조 방식을 그에 맞춘다. — NN/g는 운영형 대시보드는 시간 압박 속 즉시 판단을, 분석형은 추가 분석이 필요한 지점을 알려 주는 것을 목적으로 구분한다. 두 경우 모두 한 화면에서 한눈에 읽혀야 한다.
- 양(量)은 막대 길이와 2D 위치로 표현하고, 색은 범주 구분에만 쓴다. — 사람은 길이와 위치를 주의를 기울이지 않고도 정확히 비교하지만 색에는 순서를 느끼지 못한다. NN/g는 색각 이상이 남성 약 8%, 여성 약 0.5%라는 수치도 함께 든다.
- 가장 중요한 지표를 가장 크고 대비가 높게, 화면 왼쪽 위에 둔다. — Carbon은 데이터를 중요도 순으로 정렬해 위계를 만들고 F 패턴 순서로 배치하라고 권한다. 같은 문서는 여백이 이해도를 20% 가까이 높인다는 Human Factors International 연구를 인용한다.
- 한 차트에서 필터·줌을 바꾸면 관련 차트도 함께 바뀌게 하고, 같은 데이터셋에는 대시보드 전체에서 같은 색을 쓴다. — Carbon은 탐색형 대시보드에서 차트 조작을 서로 연동하고 범례 위치·단위 체계를 통일하라고 한다. 한 차트만 바뀌면 사용자가 비교 기준을 잃는다.
- 숫자 하나만 보여 주지 말고 지난 기간·목표 같은 비교값을 함께 둔다. — NN/g는 전환율 24%라는 숫자도 작년 17%와 나란히 놓아야 의미가 생긴다고 설명한다. 사람은 다른 숫자와 비교해야 숫자를 해석한다.
- 차트마다 데이터를 표로 보기와 CSV 내려받기를 제공한다. — Primer는 차트 툴바에서 표 미리보기와 CSV 다운로드를 지원하라고 하며, 축 레이블 4.5:1, 축선 3:1 대비와 선 차트의 선 스타일 구분(첫 선은 실선)을 요구한다.
- 데이터 변화 주기보다 자주 새로고침하지 않고, 쌓은(stacked) 그래프는 기본으로 끈다. — Grafana 문서는 한 시간마다 바뀌는 데이터를 30초마다 새로고침할 필요가 없다고 하며, 누적 그래프는 오해를 부르고 중요한 데이터를 가릴 수 있어 대부분 끄라고 권한다.

접근성에서 걸리는 곳:

- 차트마다 짧은 설명(무엇을 보여 주는지)과 긴 설명(핵심 값·추세)을 따로 둔다 — W3C WAI 복잡한 이미지 튜토리얼의 2단 대체 텍스트 방식
- 색만으로 계열을 구분하지 말고 선 스타일·마커·직접 레이블을 함께 쓴다
- 같은 데이터를 표로 볼 수 있게 해 스크린리더 사용자가 값을 하나씩 읽을 수 있게 한다
- 자동 갱신되는 숫자는 스크린리더에 매번 읽히지 않게 하고, 임계값을 넘은 경고만 상태 메시지로 알린다

관련 UI 패턴: 대시보드 설계, 데이터 시각화 기본, 시각적 위계, F 패턴·텍스트 스캔 패턴, 패싯 필터와 정렬, 빈 상태, 로딩 상태: 스켈레톤·스피너·진행률, 점진적 공개

참고할 실제 서비스:

- [Amplitude — 이벤트 기반 제품 분석에서 차트 편집기와 코호트 드릴다운 흐름](https://amplitude.com)
- [Mixpanel — 퍼널·리텐션 리포트를 몇 번의 선택으로 만드는 쿼리 빌더](https://mixpanel.com)
- [PostHog — 분석·세션 리플레이·기능 플래그를 한 사이드바로 묶는 정보구조](https://posthog.com)
- [Metabase — 비개발자용 질문 만들기와 대시보드 필터 연동](https://www.metabase.com)
- [Plausible Analytics — 한 화면에 핵심 지표만 남긴 단순한 대시보드의 대표 사례](https://plausible.io)
- [Vercel Analytics — 웹 성능·방문 지표를 개발자 콘솔 안에서 보여 주는 방식](https://vercel.com/analytics)
- [Hex — 노트북 분석 결과를 앱형 대시보드로 발행하는 흐름](https://hex.tech)
- [Tremor — 대시보드용 KPI 카드·차트 컴포넌트의 기본 스타일](https://www.tremor.so)
- [Looker Studio — 데이터 소스 연결부터 리포트 공유까지 이어지는 무료 BI 흐름](https://lookerstudio.google.com)
- [Tableau Public — 공개 대시보드 갤러리로 인터랙티브 시각화 사례를 다양하게 볼 수 있음](https://public.tableau.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — Dashboard](https://www.saasframe.io/categories/dashboard)
- [SaaS Interface — Dashboard](https://saasinterface.com/pages/dashboard/)
- [SaaSUI — Analytics](https://www.saasui.design/category/analytics)
- [Nicelydone — Analytics](https://nicelydone.club/examples/apps/categories/analytics)
- [Dashboard Design Patterns](https://dashboarddesignpatterns.github.io)

근거 출처:

- [Dashboards: Making Charts and Graphs Easier to Understand (NN/g)](https://www.nngroup.com/articles/dashboards-preattentive/)
- [Dashboards | Carbon Design System](https://carbondesignsystem.com/data-visualization/dashboards/)
- [Choosing Chart Types: Consider Context (NN/g)](https://www.nngroup.com/articles/choosing-chart-types/)
- [Data visualization | Primer](https://primer.style/product/ui-patterns/data-visualization)
- [Grafana dashboard best practices | Grafana documentation](https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/best-practices/)

### 관리자(Admin)·백오피스

Admin panel / back office

운영자가 회원·주문·콘텐츠 같은 자원을 찾아서 고치고, 여러 건을 한꺼번에 처리하는 내부 도구다. 화려함보다 목록-상세-편집 흐름이 빠르고, 되돌리기 어려운 작업에 실수를 막는 장치가 있는지가 품질을 결정한다.

핵심 화면:

- 자원 목록(테이블)
- 자원 상세
- 생성·편집 폼
- 일괄 작업 툴바
- 검색·필터 패널
- 권한·역할 관리
- 감사 로그(활동 기록)
- 설정

핵심 흐름:

- 검색·필터 → 목록에서 행 선택 → 상세 확인 → 수정 → 저장 → 성공 알림
- 여러 행 선택 → 일괄 작업 선택 → 영향 범위 확인 → 실행 → 결과 요약
- 삭제 요청 → 위험도에 맞는 확인 → 실행 → 실행 취소 또는 감사 로그 기록
- 사용자 초대 → 역할 지정 → 권한 범위 확인 → 초대 발송

UX 요점과 근거:

- 자원 모음은 비교가 많으면 테이블로, 이미지가 중요하고 개수가 적으면 카드로, 상세를 자주 확인하면 분할 보기(split view)로 보여 준다. — Cloudscape는 테이블·카드·분할 패널 세 가지 보기를 데이터 성격에 따라 고르라고 하고, 분할 보기는 여러 자원의 상세를 목록 맥락 안에서 비교해야 할 때만 쓰라고 한다.
- 삭제는 위험도에 따라 세 단계로 나눈다: 쉽게 다시 만들 수 있으면 바로 삭제, 다시 만들기 어려우면 모달 확인, 연쇄·되돌릴 수 없는 결과가 있으면 이름을 직접 입력하게 한다. — Cloudscape 삭제 패턴은 '마찰 수준'을 자원의 중요도와 다른 인프라에 미치는 영향으로 정한다.
- 확인 대화상자는 결과가 심각한 작업에만 쓰고, '정말 하시겠습니까?' 대신 무엇이 어떻게 되는지 구체적으로 적는다. — NN/g는 일상 작업마다 확인을 띄우면 사용자가 내용을 읽지 않고 누르게 되어 확인 대화상자가 효과를 잃는다고 경고한다.
- 필드가 2~15개면 한 페이지 폼, 16개를 넘거나 설정 묶음이 5개를 넘으면 여러 단계 폼(마법사)을 쓴다. — Cloudscape 자원 생성 패턴이 제시하는 기준이다. 긴 설정을 한 페이지에 몰면 사용자가 자기 위치를 잃는다.
- 실험해도 일을 잃지 않게, 긴 작업 순서를 끝까지 결과 없이 진행하게 만들지 않는다. — NN/g는 복잡한 앱 사용자도 설명서보다 직접 써 보며 배우기를 원한다(능동적 사용자의 역설)며, 결과를 바로 보여 주는 미리보기를 예로 든다.
- 되돌리기·취소·뒤로 가기를 모든 작업 흐름에 둔다. — NN/g는 복잡한 업무 사용자가 작업에 시간과 인지 자원을 많이 쓰기 때문에 이전 상태로 돌아가는 수단이 특히 중요하다고 설명한다.

접근성에서 걸리는 곳:

- 일괄 선택 체크박스에 '전체 선택'과 행별 레이블(행 제목 포함)을 붙인다
- 작업 결과(저장됨·실패)는 포커스를 옮기지 않고 상태 메시지로 스크린리더에 알린다(WCAG 4.1.3)
- 필터 패널·모달을 닫으면 포커스를 원래 누른 버튼으로 되돌린다
- 아이콘만 있는 행 작업 버튼에는 '삭제: 주문 #1234'처럼 대상까지 들어간 이름을 준다

관련 UI 패턴: 데이터 테이블, 패싯 필터와 정렬, 모달 vs 시트 vs 페이지, 실행 취소(Undo) 우선 설계, 알림: 토스트·배너·인라인, 브레드크럼, 내비게이션 레일·사이드바(적응형 내비), 커맨드 팔레트(⌘K)

참고할 실제 서비스:

- [Retool — 테이블·폼·버튼을 조립해 사내 관리 도구를 만드는 표준적인 레이아웃](https://retool.com)
- [Shopify Polaris — Shopify 관리자 화면의 목록·상세 레이아웃 규칙을 문서로 볼 수 있음](https://polaris-react.shopify.com)
- [Cloudscape Design System — AWS 콘솔의 자원 관리(보기·생성·삭제) 패턴을 상세히 공개](https://cloudscape.design)
- [Supabase — DB 테이블 편집기를 스프레드시트처럼 다루는 관리 화면](https://supabase.com)
- [Directus — 어떤 SQL DB든 관리 화면을 자동 생성하는 데이터 스튜디오](https://directus.com)
- [Strapi — 콘텐츠 타입 빌더와 역할·권한 관리 화면](https://strapi.io)
- [React-admin — 목록·상세·편집·필터 화면의 오픈소스 표준 구현](https://marmelab.com/react-admin/)
- [Refine — CRUD 관리 화면을 빠르게 만드는 React 프레임워크와 예제](https://refine.dev)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Admin panel](https://www.saasui.design/category/admin-panel)
- [SaaSUI — Table](https://www.saasui.design/pattern/table)
- [SaaS Interface — Lists & tables](https://saasinterface.com/pages/lists-tables/)
- [SaaS Interface — Item details](https://saasinterface.com/pages/item-details/)

근거 출처:

- [View resources | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/view/)
- [Delete patterns | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/delete/)
- [Confirmation Dialogs Can Prevent User Errors (NN/g)](https://www.nngroup.com/articles/confirmation-dialog/)
- [Create resource | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/create/)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)
- [10 Usability Heuristics Applied to Complex Applications (NN/g)](https://www.nngroup.com/articles/usability-heuristics-complex-applications/)

### CRM

CRM (customer relationship management)

고객·회사·거래(딜) 기록을 쌓고 영업 단계별로 관리하는 도구다. 한 고객에 대한 모든 맥락(메일·통화·메모·거래)을 한 레코드 화면에서 보고, 파이프라인에서 다음에 연락할 대상을 빨리 찾게 하는 것이 중심이다.

핵심 화면:

- 연락처·회사 목록
- 레코드 상세(활동 타임라인)
- 거래 파이프라인(칸반)
- 작업·후속 연락 목록
- 이메일·통화 기록
- 리포트·예측
- 가져오기(CSV)·중복 병합
- 필드·단계 설정

핵심 흐름:

- 리드 생성(폼·가져오기) → 중복 검사 → 담당자 배정 → 첫 연락 작업 생성
- 파이프라인 보기 → 거래 카드 다음 단계로 이동 → 금액·확률 갱신 → 예측 반영
- 레코드 열기 → 지난 활동 타임라인 확인 → 메모·후속 작업 추가
- 필터로 세그먼트 저장 → 일괄 이메일·태그 → 결과 추적

UX 요점과 근거:

- 레코드 상세에서 지난 활동과 메모를 시간순으로 모아 보여 주고, 사용자가 직접 메모·코멘트를 남길 수 있게 한다. — NN/g는 복잡한 업무가 자주 중단되므로 사용자 메모와 과거 기록 접근을 시스템 안에 두라고 권한다(긴 대기·중단 대응 5원칙 중 3·4번).
- 목록에서 레코드를 열 때 목록 맥락을 잃지 않게 분할 패널이나 측면 패널로 상세를 띄운다. — Cloudscape는 여러 자원의 상세를 목록 옆에서 빠르게 비교해야 할 때 분할 보기를 쓰라고 한다.
- 파이프라인 단계 이동은 드래그 외에 '단계 변경' 메뉴로도 할 수 있게 한다. — WCAG 2.5.7은 드래그로 하는 기능에 한 번의 포인터 동작으로 하는 대안을 요구한다.
- 자주 쓰는 사용자를 위해 더 빠른 방법(단축키·저장된 보기)을 작업 맥락 안에서 알려 준다. — NN/g는 복잡한 앱 사용자 대부분이 '그럭저럭 되는' 비효율적 방법에 머문다며, 툴팁 같은 맥락 속 힌트로 단축키 같은 빠른 방법(accelerator)을 알리라고 한다.
- 테이블 열 숨기기·순서 변경은 현재 상태(숨긴 열 개수 등)가 보이는 메뉴로 제공한다. — NN/g 데이터 테이블 글은 열 헤더 드래그는 발견하기 어렵고 접근성이 낮지만 익히면 빠른 방법이라며, 메뉴 방식과 함께 제공하는 예를 든다.
- CSV 가져오기는 필드 매핑 미리보기와 중복 병합 확인을 거친 뒤 실행한다. — 가져오기는 한 번에 수천 건을 바꾸므로 실행 전 결과를 보여 주는 편이 안전하다 (업계 관행)

접근성에서 걸리는 곳:

- 파이프라인 칸반에 키보드로 카드를 옮기는 방법과 '단계 변경' 메뉴를 함께 둔다
- 타임라인 항목은 목록(ul/li) 구조와 시각·유형 텍스트로 읽히게 한다
- 필드 인라인 편집은 편집 모드 진입·저장·취소가 키보드로 되고 상태 변화가 알려지게 한다

관련 UI 패턴: 데이터 테이블, 카드 UI, 패싯 필터와 정렬, 인라인 검증, 커맨드 팔레트(⌘K), 점진적 공개, 칸반 보드

참고할 실제 서비스:

- [Attio — 스프레드시트처럼 유연한 레코드 구조와 빠른 키보드 중심 UI](https://attio.com)
- [HubSpot — 연락처·회사·거래를 잇는 레코드 상세와 활동 타임라인](https://www.hubspot.com)
- [Salesforce — 대규모 조직용 CRM의 레코드 페이지·리스트 뷰 구성](https://www.salesforce.com)
- [Pipedrive — 거래 파이프라인 칸반이 첫 화면인 영업 중심 설계](https://www.pipedrive.com)
- [folk — 관계 관리에 맞춘 가벼운 CRM, 연락처 보강과 그룹 보기](https://www.folk.app)
- [Twenty — 오픈소스 CRM으로 Notion식 보기 전환(테이블·칸반) 구현을 볼 수 있음](https://twenty.com)
- [Close — 통화·이메일을 CRM 안에서 바로 하는 인사이드 세일즈 흐름](https://close.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — CRM](https://www.saasui.design/category/crm)
- [Nicelydone — CRM](https://nicelydone.club/examples/apps/categories/crm)
- [SaaS Interface — Boards](https://saasinterface.com/pages/boards/)

근거 출처:

- [Designing for Long Waits and Interruptions in Complex Applications (NN/g)](https://www.nngroup.com/articles/designing-for-waits-and-interruptions/)
- [View resources | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/view/)
- [Understanding SC 2.5.7: Dragging Movements | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)
- [Data Tables: Four Major User Tasks (NN/g)](https://www.nngroup.com/articles/data-tables/)

### 프로젝트·이슈 관리

Project & issue tracking

할 일·이슈를 만들고 담당자·상태·우선순위를 붙여 팀이 진행 상황을 함께 보는 도구다. 이슈를 쓰는 속도, 여러 보기(목록·보드·타임라인) 사이 전환, 그리고 '나에게 지금 필요한 것'을 걸러 주는 필터·알림이 사용성을 좌우한다.

핵심 화면:

- 내 작업(받은 편지함·할당됨)
- 이슈 목록
- 보드(칸반)
- 이슈 상세(설명·코멘트·활동)
- 타임라인·로드맵
- 사이클·스프린트
- 저장된 보기·필터
- 알림 설정

핵심 흐름:

- 단축키·빠른 생성 → 제목 입력 → 담당자·레이블 지정 → 생성
- 목록 필터 → 보기 저장 → 팀과 공유
- 이슈 열기 → 상태 변경 → 코멘트·멘션 → 알림 발송
- 사이클 계획 → 백로그에서 이슈 끌어오기 → 진행률 확인

UX 요점과 근거:

- 단축키는 수정자 키(Ctrl·⌘)와 조합하고, 한 글자 단축키를 쓴다면 끄거나 바꿀 수 있게 한다. — WCAG 2.1.4는 한 글자 단축키에 끄기·재지정·포커스 시에만 동작 중 하나를 요구한다. Primer는 한 글자 단축키가 음성 입력·운동 장애 사용자의 오작동을 가장 많이 일으킨다고 지적한다.
- 드문 작업·되돌릴 수 없는 작업에는 단축키를 만들지 않는다. — Primer는 드물거나 확인 없이 파괴적인 작업에 단축키를 붙이면 인지 부하와 충돌 가능성만 늘어난다고 한다.
- 사용자가 지금까지 무엇을 했는지(작업 이력·상태 변화)를 이슈마다 남겨 다시 돌아왔을 때 맥락을 이어 가게 한다. — NN/g 복잡한 앱 8원칙 중 '사용자의 행동과 사고 과정을 추적하게 돕기'에 해당한다.
- 다른 사람의 코멘트나 접속 표시처럼 사용자 행동과 무관한 변화는 스크린리더에 일일이 알리지 않는다. — Primer는 위치 변화와 실패 결과는 항상 알리되, 다른 사용자의 코멘트·접속 표시는 방해가 되는 알림의 예로 든다.
- 단일 페이지 앱에서 보기를 바꾸면 새 영역으로 포커스를 옮기고 문서 제목을 갱신한다. — Primer는 클라이언트 라우팅 뒤 tabindex="-1"로 포커스를 옮기라고 한다. 그렇지 않으면 스크린리더 사용자는 화면이 바뀐 것을 모른다.
- 보드 열 사이 카드 이동에 드래그 핸들, 키보드 이동, '이동' 대화상자를 모두 제공한다. — Primer는 드래그 앤 드롭을 모두가 쓰려면 키보드 드래그·클릭 이동·대화상자 이동 같은 여러 방법이 필요하다고 한다.

접근성에서 걸리는 곳:

- 보드 카드 이동은 키보드·메뉴 대안을 둔다(WCAG 2.5.7)
- 한 글자 단축키는 끄기·재지정을 제공한다(WCAG 2.1.4)
- 상태 레이블은 색과 텍스트를 함께 쓴다
- SPA 화면 전환 뒤 포커스와 제목을 갱신한다

관련 UI 패턴: 커맨드 팔레트(⌘K), 데이터 테이블, 칸반 보드, 패싯 필터와 정렬, 키보드 접근성, 알림: 토스트·배너·인라인, 빈 상태, 내비게이션 레일·사이드바(적응형 내비)

참고할 실제 서비스:

- [Linear — 키보드 중심 이슈 생성·이동과 사이클 개념, 빠른 반응 속도](https://linear.app)
- [GitHub — 이슈·PR·Projects 보기를 오가는 개발 협업 흐름](https://github.com)
- [Jira — 복잡한 워크플로·권한을 다루는 엔터프라이즈 이슈 관리](https://www.atlassian.com/software/jira)
- [Asana — 목록·보드·타임라인·캘린더 보기 전환과 '내 작업' 받은 편지함](https://asana.com)
- [Plane — 오픈소스 이슈 트래커로 사이클·모듈 구조를 참고](https://plane.so)
- [Shortcut — 스토리·에픽·이터레이션 구조와 키보드 흐름](https://www.shortcut.com)
- [ClickUp — 한 작업을 여러 보기로 보는 고밀도 UI의 장단점](https://clickup.com)
- [Basecamp — 기능을 줄이고 메시지·할 일·일정만 남긴 단순한 프로젝트 관리](https://basecamp.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Project management](https://www.saasui.design/category/project-management-software)
- [Nicelydone — Task management](https://nicelydone.club/examples/apps/categories/task-management)
- [Nicelydone — Product management](https://nicelydone.club/examples/apps/categories/product-management)
- [SaaS Interface — Boards](https://saasinterface.com/pages/boards/)

근거 출처:

- [Keyboard shortcuts | Primer](https://primer.style/accessibility/patterns/keyboard-shortcuts)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)
- [Accessible notifications and messages | Primer](https://primer.style/accessibility/patterns/accessible-notifications-and-messages)
- [App-like web experiences | Primer](https://primer.style/accessibility/design-guidance/app-like-web-experiences)
- [Drag and Drop | Primer](https://primer.style/accessibility/patterns/drag-and-drop)

### 칸반 보드

Kanban board

작업을 카드로, 단계를 열로 두고 카드를 옮겨 상태를 바꾸는 화면이다. 드래그 앤 드롭이 주된 조작이므로, 잡을 수 있다는 표시와 놓일 위치 표시가 분명해야 하고, 드래그를 못 하는 사람을 위한 대안이 반드시 있어야 한다.

핵심 화면:

- 보드(열·카드)
- 카드 상세(모달·측면 패널)
- 열 설정(WIP 제한)
- 스윔레인
- 보드 필터
- 빠른 카드 추가
- 보관함

핵심 흐름:

- 카드 잡기 → 다른 열 위로 끌기 → 놓일 위치 표시 확인 → 놓기 → 상태 갱신 알림
- 카드 포커스 → 키보드로 '이동' 메뉴 열기 → 대상 열·위치 선택 → 확정
- 열 하단 '추가' → 제목 입력 → Enter로 연속 추가
- 필터 적용 → 해당 카드만 표시 → 이동 → 필터 해제

UX 요점과 근거:

- 잡을 수 있다는 표시(그랩 핸들 아이콘·커서 변경)와 잡혔다는 피드백을 모두 준다. — NN/g는 드래그 앤 드롭 표시가 '잡을 수 있음'과 '끌면 무엇이 되는지' 두 가지를 알려야 한다며, 시각 표시로 그랩 핸들과 커서 변화를 든다.
- 놓일 자리는 카드 사이의 선(drop indicator)으로 보여 준다. — Atlassian Pragmatic drag and drop 지침은 앞·뒤 같은 상대 위치를 알릴 때 선 형태의 드롭 표시를 쓰라고 한다.
- 드래그가 시작되면 카드에 열려 있던 드롭다운 메뉴는 닫는다. — Atlassian 지침에 있는 세부 규칙이다. 메뉴가 열린 채 카드가 움직이면 무엇을 조작 중인지 알기 어렵다.
- 드래그 대신 카드의 동작 메뉴에서 '이동'을 골라 같은 결과를 얻게 한다. — WCAG 2.5.7은 드래그가 필요한 기능에 한 번의 포인터 동작 대안을 요구하며, Atlassian도 드래그 가능한 항목에 동작 메뉴 트리거를 두라고 안내한다.
- 키보드 드래그만으로 충분하다고 보지 말고 대화상자형 이동도 둔다. — Primer는 키보드 드래그가 모바일·음성 제어 사용자에게 통하지 않고, 긴 목록에서는 키보드 사용자에게도 번거롭다고 지적한다.

접근성에서 걸리는 곳:

- 드래그의 단일 포인터 대안(이동 메뉴·대화상자) — WCAG 2.5.7
- 이동 결과('카드 X를 진행 중 3번째로 옮김')를 라이브 영역으로 알린다
- 열과 카드에 목록 구조와 개수를 주어 스크린리더가 '열 3개 중 2번째, 카드 5개'처럼 읽게 한다
- 그랩 핸들은 24×24 CSS px 이상 타깃으로 만든다(WCAG 2.5.8)

관련 UI 패턴: 칸반 보드, 드래그 앤 드롭, 제스처 설계와 대체 조작, 카드 UI, 어포던스와 시그니파이어, 키보드 접근성, 실행 취소(Undo) 우선 설계

참고할 실제 서비스:

- [Trello — 칸반 보드의 원형 — 카드 끌기, 빠른 추가, 카드 뒷면 상세](https://trello.com)
- [Linear — 목록과 보드 보기를 같은 데이터로 즉시 전환](https://linear.app)
- [GitHub — Projects 보드의 열·필드 기반 그룹화](https://github.com)
- [Jira — 스윔레인·WIP 제한이 있는 애자일 보드](https://www.atlassian.com/software/jira)
- [Notion — 데이터베이스를 보드로 보는 범용 칸반](https://www.notion.com)
- [Atlassian Design System — Pragmatic drag and drop 라이브러리와 드래그 접근성 지침](https://atlassian.design)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Interface — Boards](https://saasinterface.com/pages/boards/)
- [Nicelydone — Task management](https://nicelydone.club/examples/apps/categories/task-management)
- [SaaSUI — Project management](https://www.saasui.design/category/project-management-software)

근거 출처:

- [Drag–and–Drop: How to Design for Ease of Use (NN/g)](https://www.nngroup.com/articles/drag-drop/)
- [Pragmatic drag and drop: Design guidelines | Atlassian Design](https://atlassian.design/components/pragmatic-drag-and-drop/design-guidelines/)
- [Understanding SC 2.5.7: Dragging Movements | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [Drag and Drop | Primer](https://primer.style/accessibility/patterns/drag-and-drop)

### 문서 편집기·위키(블록 에디터)

Document editor / wiki (block editor)

글·표·이미지 같은 블록을 쌓아 문서를 쓰고, 문서를 계층으로 엮어 팀 지식을 쌓는 도구다. 쓰는 흐름을 끊지 않는 입력(슬래시 명령·마크다운 단축)과 '내 글이 저장됐는가'를 사용자가 늘 알 수 있게 하는 표시, 그리고 편집기 자체의 키보드 접근성이 중요하다.

핵심 화면:

- 문서 편집 화면
- 슬래시 명령·블록 삽입 메뉴
- 서식 툴바(플로팅)
- 사이드바 페이지 트리
- 공유·권한 설정
- 버전 기록
- 코멘트·제안 모드
- 검색

핵심 흐름:

- 새 페이지 → 템플릿 선택 또는 빈 문서 → '/'로 블록 삽입 → 자동 저장 표시
- 텍스트 선택 → 서식 툴바 → 링크·강조 적용
- 공유 → 초대·권한 선택 → 링크 복사
- 버전 기록 열기 → 이전 버전 비교 → 복원

UX 요점과 근거:

- 문서 편집은 사용자가 따로 저장하지 않아도 주기적으로 자동 저장하고, 저장 상태를 보여 준다. — Apple HIG 파일 관리 지침은 취소·삭제하지 않는 한 작업이 늘 보존된다고 사용자가 믿을 수 있어야 하며, 명시적 저장을 요구하지 말라고 한다.
- 한 화면(한 폼) 안에서 자동 저장과 명시적 저장을 섞지 않는다. — Primer 저장 패턴은 한 폼 안에 두 방식을 섞지 말라고 하며, 여러 항목 선택 드롭다운처럼 선언형 컨트롤은 명시적 저장이 접근성에 유리하다고 한다.
- 실행 취소는 횟수 제한 없이 여러 번 되게 하고, 무엇이 되돌려지는지 짧게 알려 준다. — Apple HIG는 사람들이 무언가 바뀔 때까지 실행 취소를 여러 번 누른다며, 문서를 연 뒤 한 모든 동작을 되돌릴 수 있기를 기대한다고 설명한다.
- 서식 툴바는 Tab 한 번으로 들어가고 화살표로 버튼 사이를 움직이게 한다. — ARIA APG 툴바 패턴은 툴바를 탭 순서에서 한 정류장으로 두고 내부는 화살표 키로 이동하게 해 탭 횟수를 줄이라고 한다.
- 편집기가 만들어 내는 결과물도 접근성을 갖추도록, 이미지 대체 텍스트·제목 구조 입력을 돕는다. — W3C ATAG는 저작 도구가 도구 자체의 접근성(Part A)과 작성자가 접근 가능한 콘텐츠를 만들도록 돕는 것(Part B) 두 부분을 요구한다.
- 공동 편집 중임을 계속 보이게 하고, 권한은 '초대한 사람만 편집 가능'처럼 한 문장으로 요약한다. — Apple HIG 협업 지침은 협업 버튼을 눈에 띄게 두고 공유 권한을 간결한 문구로 요약하라고 한다.

접근성에서 걸리는 곳:

- 편집 영역 안에서 Tab이 들여쓰기로 쓰인다면 Esc 다음 Tab 같은 빠져나가는 방법을 알린다(WCAG 2.1.2)
- 블록 삽입 메뉴는 콤보박스·리스트박스 패턴으로 만들어 화살표·Enter로 고른다
- 제목 블록은 실제 h1~h3로 출력해 문서 구조가 스크린리더에 드러나게 한다
- 공동 작업자 커서·접속 표시는 기본적으로 알리지 않고 요청할 때만 읽게 한다

관련 UI 패턴: 커맨드 팔레트(⌘K), 실행 취소(Undo) 우선 설계, 점진적 공개, 키보드 접근성, 스크린리더 대응과 시맨틱 마크업, 빈 상태, 로딩 상태: 스켈레톤·스피너·진행률

참고할 실제 서비스:

- [Notion — 블록 에디터·슬래시 명령·페이지 트리의 대표 사례](https://www.notion.com)
- [Craft — 블록 문서를 카드처럼 정리하는 깔끔한 네이티브 감각](https://www.craft.do)
- [Confluence — 조직 위키의 공간·페이지 계층과 권한 관리](https://www.atlassian.com/software/confluence)
- [Coda — 문서 안에 표·버튼·수식을 넣어 앱처럼 쓰는 흐름](https://coda.io)
- [Google Docs — 실시간 공동 편집·제안 모드·코멘트의 표준](https://workspace.google.com/products/docs/)
- [Outline — 오픈소스 팀 위키, 빠른 검색과 마크다운 단축](https://www.getoutline.com)
- [Obsidian — 로컬 마크다운 파일 기반 노트와 링크 그래프](https://obsidian.md)
- [Tiptap — 블록 에디터를 직접 만들 때 쓰는 헤드리스 편집기 프레임워크](https://tiptap.dev)
- [iA Writer — 글쓰기에만 집중하게 하는 최소한의 편집 화면](https://ia.net/writer)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Interface — Builder & editor](https://saasinterface.com/pages/builder-editor/)
- [SaaSUI — Editor](https://www.saasui.design/pattern/editor)
- [Nicelydone — Knowledge management](https://nicelydone.club/examples/apps/categories/knowledge-management)
- [Nicelydone — Writing tools](https://nicelydone.club/examples/apps/categories/writing-tools)

근거 출처:

- [File management | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/file-management)
- [Saving | Primer](https://primer.style/product/ui-patterns/saving)
- [Undo and redo | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
- [Toolbar Pattern | ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/)
- [Authoring Tool Accessibility Guidelines (ATAG) Overview | W3C WAI](https://www.w3.org/WAI/standards-guidelines/atag/)
- [Collaboration and sharing | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing)

### 스프레드시트·데이터 테이블 도구

Spreadsheet / data grid tool

행과 열로 된 대량 데이터를 보고, 고르고, 고치고, 계산하는 도구다. 사용자의 네 가지 작업(찾기, 비교하기, 한 행 보고 고치기, 여러 행에 작업하기)을 모두 막힘없이 지원하고, 그리드 전체를 키보드로 다룰 수 있어야 한다.

핵심 화면:

- 그리드(시트) 화면
- 셀 편집·수식 입력줄
- 열 설정(정렬·필터·숨기기·고정)
- 행 상세(확장·측면 패널)
- 보기 전환(그리드·칸반·갤러리)
- 가져오기·내보내기
- 공유·권한

핵심 흐름:

- 열 헤더 클릭 → 정렬 → 필터 추가 → 원하는 행 찾기
- 셀 선택 → Enter로 편집 → 값 입력 → Tab으로 다음 셀
- 여러 행 선택 → 일괄 작업(삭제·태그·내보내기)
- 행 확장 → 상세 필드 편집 → 닫기

UX 요점과 근거:

- 화면보다 큰 표는 헤더 행과 첫 열을 고정한다. — NN/g는 고정 헤더·첫 열, 연한 테두리, 줄무늬(zebra)가 사용자가 표를 가로질러 볼 때 자기 위치를 지키게 돕는다고 한다.
- 카드 대신 표를 쓰는 이유(비교)를 살려, 비교할 값이 서로 붙어 있도록 열 순서를 정한다. — NN/g는 표가 카드보다 비교에 유리한 이유로, 인접한 두 값을 시선 이동이나 기억 없이 동시에 볼 수 있다는 점을 든다.
- 숫자 열은 오른쪽 정렬하고 표에 캡션을 단다. — GOV.UK Table 컴포넌트는 숫자 열을 비교할 때 셀 안에서 오른쪽 정렬하라고 하고, caption과 th scope를 쓰는 예시를 제공한다.
- 그리드는 탭 순서에서 한 정류장만 차지하고, 안에서는 화살표·Home·End로 셀을 움직인다. — ARIA APG 그리드 패턴은 그리드 내부 포커스를 컴포넌트가 관리하고 탭 순서에는 하나만 넣으라고 한다. 일반 표는 모든 포커스 요소가 탭 순서에 들어간다는 점이 다르다.
- 정렬 상태를 시각적으로도, 보조 기술에도 분명히 알리고, 로딩·정렬 중 상태도 똑같이 알린다. — Primer DataTable 접근성 문서는 보이는 로딩·정렬 상태와 보조 기술에 전달되는 상태가 일치해야 한다고 한다.
- 행 작업 버튼의 접근 가능한 이름에 행 제목을 붙인다(예: 'Download "보고서.csv"'). — Primer DataTable은 행 헤더 문자열을 행 작업 버튼 이름 앞에 붙이고, 너무 길면 이슈 번호처럼 짧은 식별자를 쓰라고 한다.
- 행 높이(밀도)를 여러 단계로 제공하고, 선택·일괄 작업·검색·설정은 표 위 툴바 한 곳에 모은다. — Carbon 데이터 테이블은 다섯 가지 행 크기와 툴바(주요 버튼·검색·필터·표시 설정)를 정의한다.
- 모바일에서는 헤더를 고정하고 사용자가 볼 열을 고르게 한다. — NN/g 모바일 표 글은 헤더 고정과 필요한 데이터 일부만 고르게 하는 방식이 큰 표를 작은 화면에서 쓸 수 있게 한다고 정리한다.

접근성에서 걸리는 곳:

- 편집 가능한 그리드는 role=grid와 화살표 키 이동, Enter·F2 편집 진입, Esc 취소를 갖춘다(ARIA APG)
- 표에는 캡션과 th scope로 행·열 머리를 연결한다
- 열 크기 조절·순서 변경은 키보드와 메뉴로도 된다(VS Code도 키보드 열 크기 조절을 제공)
- 셀 값 변경·수식 오류는 셀 안 텍스트와 상태 메시지로 알린다

관련 UI 패턴: 데이터 테이블, 패싯 필터와 정렬, 인라인 검증, 키보드 접근성, 무한 스크롤 vs 페이지네이션 vs 더보기, 실행 취소(Undo) 우선 설계, 점진적 공개

참고할 실제 서비스:

- [Airtable — 스프레드시트와 DB를 섞은 그리드, 보기 전환과 필드 유형](https://www.airtable.com)
- [Google Sheets — 웹 스프레드시트의 키보드·공동 편집 표준](https://workspace.google.com/products/sheets/)
- [Microsoft Excel — 고급 사용자 기능과 리본 UI의 기준점](https://www.microsoft.com/en-us/microsoft-365/excel)
- [Grist — 관계형 데이터와 스프레드시트 수식을 결합한 오픈소스](https://www.getgrist.com)
- [Baserow — 오픈소스 노코드 DB 그리드](https://baserow.io)
- [NocoDB — 기존 DB를 스프레드시트 UI로 여는 오픈소스](https://nocodb.com)
- [AG Grid — 대용량 데이터 그리드 컴포넌트, 접근성·키보드 구현 참고](https://www.ag-grid.com)
- [Glide Data Grid — 대용량 데이터를 빠르게 그리는 React 데이터 그리드 컴포넌트](https://grid.glideapps.com)
- [Rows — 함수·API 연동을 시트 안에 넣은 현대적 스프레드시트](https://rows.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Table](https://www.saasui.design/pattern/table)
- [SaaS Interface — Lists & tables](https://saasinterface.com/pages/lists-tables/)
- [SaaSUI — Data management](https://www.saasui.design/category/data-management)

근거 출처:

- [Data Tables: Four Major User Tasks (NN/g)](https://www.nngroup.com/articles/data-tables/)
- [Table | GOV.UK Design System](https://design-system.service.gov.uk/components/table/)
- [Grid (Interactive Tabular Data and Layout Containers) Pattern | ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/grid/)
- [Accessibility - DataTable | Primer](https://primer.style/product/components/data-table/accessibility)
- [Data table | Carbon Design System](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines)
- [Mobile Tables: Comparisons and Other Data Tables (NN/g)](https://www.nngroup.com/articles/mobile-tables/)

### 캘린더·일정

Calendar & scheduling

일정을 보고 만들고, 다른 사람과 시간을 맞추는 도구다. 날짜·시간 입력, 시간대 처리, 겹치는 일정 표시가 까다롭고, 일정 블록을 끌어 옮기는 조작에는 키보드 대안이 필요하다.

핵심 화면:

- 주·일·월 보기
- 일정 생성·편집 폼
- 일정 상세 팝오버
- 가능 시간 찾기(여러 사람)
- 예약 링크(공개 예약 페이지)
- 시간대 설정
- 캘린더 목록·공유
- 알림 설정

핵심 흐름:

- 빈 시간 칸 클릭·드래그 → 빠른 생성 → 제목·참석자 → 저장
- 참석자 추가 → 가능 시간 확인 → 시간 선택 → 초대 발송
- 예약 링크 공유 → 상대가 시간 선택 → 확인 메일·캘린더 등록
- 일정 블록 끌어 옮기기(또는 편집 폼에서 시간 변경) → 참석자 알림

UX 요점과 근거:

- 달력 선택기는 가까운 날짜(1년 이내)와 기간 선택에 쓰고, 먼 날짜는 직접 입력이 빠르다. — NN/g는 달력 선택기가 먼 날짜를 고를 때 이동이 너무 많아 답답하다며, 기간 선택에는 두 달을 나란히 보여 주는 방식을 예로 든다.
- 생년월일처럼 기억하는 날짜는 텍스트 입력으로 받고, 달력 컨트롤만 유일한 입력 수단으로 두지 않는다. — GOV.UK는 요일·주차를 알아야 하거나 날짜 간 관계를 봐야 할 때만 달력 컨트롤을 쓰라고 하며, JavaScript에 의존하는 달력만으로 입력받지 말라고 한다.
- 사용자의 시간대를 자동으로 잡아 주고, 바꿀 때는 도시·국가 이름으로 검색하게 한다. — NN/g는 사용자가 시간대 선택기에서 자기 시간대를 찾기 어려워한다며, 서머타임으로 UTC 오프셋이 바뀌는 점도 반영하라고 한다.
- 일정 블록 이동·길이 조절은 드래그 외에 편집 폼이나 메뉴로도 된다. — WCAG 2.5.7은 드래그 동작에 단일 포인터 대안을 요구한다.
- 일정 시간 변경처럼 남에게 영향을 주는 작업은 참석자 알림 여부를 묻는다. — 확인은 결과가 심각하거나 남에게 영향을 줄 때만 쓰고, 무엇이 일어나는지 구체적으로 적어야 효과가 있다.

접근성에서 걸리는 곳:

- 달력 그리드는 ARIA APG 날짜 선택기 예제처럼 화살표로 날짜 이동, PageUp/Down으로 달 이동이 되게 한다
- 일정 블록에 시작·종료 시각과 제목이 텍스트로 읽히게 한다(색 띠만으로 캘린더를 구분하지 않는다)
- 드래그 생성·이동의 키보드·폼 대안
- 알림·리마인더 시간은 사용자가 조정하게 한다

관련 UI 패턴: 폼 레이블과 입력 필드, 제스처 설계와 대체 조작, 모달 vs 시트 vs 페이지, 마찰 줄이기: 게스트 체크아웃·자동완성·스마트 기본값, 키보드 접근성, 푸시 알림과 권한 요청 타이밍

참고할 실제 서비스:

- [Google Calendar — 주 보기·빠른 생성·가능 시간 찾기의 기준](https://workspace.google.com/products/calendar/)
- [Notion Calendar — 키보드 중심 일정 편집과 여러 시간대 표시(구 Cron)](https://www.notion.com/product/calendar)
- [Cal.com — 오픈소스 예약 링크와 가능 시간 설정 화면](https://cal.com)
- [Calendly — 예약 페이지에서 상대가 시간을 고르는 흐름의 표준](https://calendly.com)
- [Fantastical — 자연어로 일정을 만드는 입력 방식](https://flexibits.com/fantastical)
- [Amie — 할 일과 일정을 한 화면에서 끌어 배치하는 방식](https://amie.so)
- [Vimcal — 여러 시간대를 동시에 다루는 단축키 중심 캘린더](https://www.vimcal.com)
- [Structured — 하루를 타임라인으로 보여 주는 일정 플래너](https://structured.app)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Interface — Calendar](https://saasinterface.com/pages/calendar/)
- [SaaSUI — Calendar](https://www.saasui.design/pattern/calendar)
- [SaaSUI — Scheduling](https://www.saasui.design/category/scheduling)
- [Nicelydone — Calendar](https://nicelydone.club/examples/apps/categories/calendar)

근거 출처:

- [Date-Input Form Fields: UX Design Guidelines (NN/g)](https://www.nngroup.com/articles/date-input/)
- [Dates | GOV.UK Design System](https://design-system.service.gov.uk/patterns/dates/)
- [It’s Time We Addressed Time-Zone Selectors (NN/g)](https://www.nngroup.com/articles/time-zone-selectors/)
- [Understanding SC 2.5.7: Dragging Movements | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [Confirmation Dialogs Can Prevent User Errors (NN/g)](https://www.nngroup.com/articles/confirmation-dialog/)

### 이메일 클라이언트

Email client

메일을 읽고 분류하고 답장하는 도구로, 받은 편지함을 빨리 비우는 흐름이 핵심이다. 단축키로 처리하는 고급 사용자와 처음 쓰는 사용자를 함께 지원하되, 한 글자 단축키의 오작동과 되돌릴 수 없는 전송을 막아야 한다.

핵심 화면:

- 받은 편지함(목록)
- 스레드 읽기 화면
- 작성·답장 편집기
- 분류(라벨·폴더·분할 받은 편지함)
- 검색 결과
- 설정(서명·자동 응답·필터)
- 명령 팔레트

핵심 흐름:

- 받은 편지함 → 스레드 열기 → 답장·보관·나중에 알림 → 다음 메일로 이동
- 작성 → 수신자 자동완성 → 본문 → 보내기 → 몇 초간 보내기 취소
- 검색 연산자 입력 → 결과 → 일괄 보관·라벨
- 필터 규칙 만들기 → 조건·동작 지정 → 기존 메일에도 적용

UX 요점과 근거:

- 'r로 답장' 같은 한 글자 단축키는 설정에서 끄거나 수정자 키 조합으로 바꿀 수 있게 한다. — WCAG 2.1.4(A등급)는 한 글자 단축키에 끄기·재지정·포커스 시에만 동작 중 하나를 요구한다. 음성 입력 사용자는 단어를 말하다 단축키를 잘못 실행하기 쉽다.
- 단축키가 브라우저·운영체제·보조 기술 단축키와 겹치지 않게 고른다. — Primer 키보드 단축키 지침의 첫 조건이다. 겹치면 스크린리더 사용자의 탐색 키를 빼앗는다.
- 전송·삭제·보관 직후 일정 시간 동안 실행 취소를 제공한다. — 되돌릴 수 있으면 확인 대화상자를 줄일 수 있다. NN/g는 일상 작업마다 확인을 띄우면 사용자가 읽지 않고 누르게 된다고 경고한다.
- 메일 같은 알림과 앱 푸시는 용도를 나눠, 짧고 급한 정보만 푸시로 보낸다. — NN/g는 사용자가 알림을 메일보다 더 짧고 즉각적이며 급한 내용일 때만 받기를 기대한다고 정리한다.
- 고급 사용자 속도를 지원하되, 처음 쓰는 사람도 보이는 버튼으로 같은 일을 할 수 있게 한다. — NN/g는 학습 용이성뿐 아니라 전문가 성능도 진지하게 다뤄야 할 때라고 하며, 두 집단을 함께 지원하는 설계를 권한다.

접근성에서 걸리는 곳:

- 한 글자 단축키 끄기·재지정(WCAG 2.1.4)
- 메일 목록에 보낸 사람·제목·읽음 여부·첨부를 텍스트로 읽히게 한다
- 새 메일 도착은 방해되지 않게 알리고, 사용자가 원할 때만 상세를 읽게 한다
- 작성 창 모달은 포커스를 가두되 Esc로 닫고 원래 위치로 포커스를 돌린다

관련 UI 패턴: 커맨드 팔레트(⌘K), 키보드 접근성, 실행 취소(Undo) 우선 설계, 사이트 검색과 자동완성, 알림: 토스트·배너·인라인, 빈 상태

참고할 실제 서비스:

- [Superhuman — 단축키·명령 팔레트로 받은 편지함을 비우는 속도 중심 설계](https://superhuman.com)
- [Gmail — 보내기 취소·분할 받은 편지함·검색 연산자의 표준](https://workspace.google.com/products/gmail/)
- [HEY — 처음 보내는 사람을 걸러 내는 스크리너 등 받은 편지함 재설계](https://www.hey.com)
- [Spark — 스마트 받은 편지함과 팀 공유 메일](https://sparkmailapp.com)
- [Fastmail — 빠르고 단순한 웹 메일 UI](https://www.fastmail.com)
- [Proton Mail — 암호화를 기본으로 하면서도 익숙한 메일 UI](https://proton.me/mail)
- [Shortwave — AI 요약·묶음을 받은 편지함에 넣은 방식](https://www.shortwave.com)
- [Missive — 팀이 함께 메일에 코멘트·배정하는 공유 받은 편지함](https://missiveapp.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Email](https://www.saasui.design/pattern/email)
- [Nicelydone — Email](https://nicelydone.club/examples/apps/categories/email)
- [Really Good Emails](https://reallygoodemails.com)

근거 출처:

- [Understanding SC 2.1.4: Character Key Shortcuts | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)
- [Keyboard shortcuts | Primer](https://primer.style/accessibility/patterns/keyboard-shortcuts)
- [Confirmation Dialogs Can Prevent User Errors (NN/g)](https://www.nngroup.com/articles/confirmation-dialog/)
- [Transactional Notifications: Their Characteristics and When to Use Them (NN/g)](https://www.nngroup.com/articles/transactional-notifications/)
- [Novice vs. Expert Users (NN/g)](https://www.nngroup.com/articles/novice-vs-expert-users/)

### 팀 메신저

Team chat / messenger

채널·스레드·DM으로 팀 대화를 실시간으로 주고받는 도구다. 메시지가 계속 흘러들어오므로 '무엇을 읽어야 하는지'를 정리해 주는 읽지 않음·멘션 표시와, 흐르는 대화를 보조 기술 사용자도 따라갈 수 있게 하는 알림 설계가 중요하다.

핵심 화면:

- 채널 목록 사이드바
- 채널 대화창
- 스레드 패널
- 메시지 작성창(서식·첨부·멘션)
- 검색
- 멘션·활동 모아보기
- 프로필·상태
- 알림 설정

핵심 흐름:

- 사이드바에서 읽지 않은 채널 선택 → 마지막 읽은 위치로 이동 → 답장·리액션
- 메시지에 스레드 열기 → 답장 → 원 채널에도 보내기 선택
- @멘션 입력 → 자동완성에서 사람 선택 → 전송 → 상대 알림
- 알림 설정 → 채널별 '멘션만' 지정 → 방해 금지 시간 설정

UX 요점과 근거:

- 대화 목록은 role=log 같은 순서 있는 라이브 영역으로 만들어 새 메시지가 끝에 추가될 때 보조 기술이 알게 한다. — MDN은 log 역할을 새 정보가 의미 있는 순서로 끝에 추가되는 라이브 영역이라고 설명하며 채팅 기록을 대표 예로 든다.
- 다른 사람의 메시지·접속 표시 알림은 사용자가 고를 수 있게 하고, 자기 행동의 실패는 항상 알린다. — Primer는 다른 사용자의 코멘트·접속 표시 알림을 방해가 될 수 있는 예로, 실패한 사용자 행동 결과는 항상 알려야 할 예로 나눈다.
- 전송 실패·업로드 실패는 포커스를 빼앗지 않는 상태 메시지로 알린다. — WCAG 4.1.3은 상태 메시지를 포커스 이동 없이 보조 기술이 알 수 있게 하라고 요구한다.
- 알림은 채널별로 '전부·멘션만·끄기'를 고르게 하고, 알림이 너무 많아지지 않게 기본값을 보수적으로 둔다. — NN/g 상태 업데이트 지침은 사용자가 받을 업데이트 유형을 고르게 하고 업데이트로 압도하지 말라고 한다(16원칙 중 14·15번).
- 새 메시지가 와도 사용자가 읽던 위치에서 화면을 맨 아래로 강제로 내리지 않고 '새 메시지' 버튼을 보여 준다. — 스크롤 위치를 빼앗기면 읽던 내용을 잃는다 (업계 관행)

접근성에서 걸리는 곳:

- 대화 영역 role=log·aria-live로 새 메시지 알림
- 메시지마다 보낸 사람·시각·내용 순서로 읽히게 한다
- 이모지 리액션 버튼에 '👍 3명, 반응 추가'처럼 텍스트 이름을 준다
- 작성창 단축키(Enter 전송·Shift+Enter 줄바꿈)를 설정에서 바꿀 수 있게 한다

관련 UI 패턴: 채팅 UI와 프롬프트 입력, 알림: 토스트·배너·인라인, 푸시 알림과 권한 요청 타이밍, 사이트 검색과 자동완성, 내비게이션 레일·사이드바(적응형 내비), 키보드 접근성

참고할 실제 서비스:

- [Slack — 채널·스레드·허들 구조와 사이드바 정리 기능](https://slack.com)
- [Discord — 서버·채널 계층과 음성 채널이 섞인 커뮤니티형 메신저](https://discord.com)
- [잔디 (JANDI) — 국내 업무 환경에 맞춘 토픽·파일 공유 메신저](https://www.jandi.com)
- [Microsoft Teams — 채팅·회의·파일이 한 앱에 묶인 엔터프라이즈 협업](https://www.microsoft.com/en-us/microsoft-teams/group-chat-software)
- [Mattermost — 자체 호스팅 가능한 오픈소스 팀 메신저](https://mattermost.com)
- [Zulip — 모든 메시지에 주제를 붙이는 스레드 중심 대화 모델](https://zulip.com)
- [LINE WORKS — LINE과 비슷한 대화 UI를 업무용으로 옮긴 사례](https://line-works.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Interface — Messaging & chat](https://saasinterface.com/pages/messaging-chat/)
- [SaaSUI — Chat](https://www.saasui.design/pattern/chat)
- [Nicelydone — Messaging](https://nicelydone.club/examples/apps/categories/messaging)
- [SaaSUI — Communication](https://www.saasui.design/category/communication)

근거 출처:

- [ARIA: log role | MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/log_role)
- [Accessible notifications and messages | Primer](https://primer.style/accessibility/patterns/accessible-notifications-and-messages)
- [Understanding SC 4.1.3: Status Messages | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [Status Trackers and Progress Updates: 16 Design Guidelines (NN/g)](https://www.nngroup.com/articles/status-tracker-progress-update/)

### 화상 회의

Video conferencing

여러 사람이 영상·음성·화면 공유로 실시간 회의를 하는 도구다. 입장 전 장치 점검부터 회의 중 음소거·발언·공유, 회의 후 녹화·자막까지 이어지는 흐름에서, 실시간 자막과 키보드 조작처럼 장애가 있는 참가자가 함께할 수 있는 장치가 기본 기능이어야 한다.

핵심 화면:

- 회의 대기실(카메라·마이크 점검)
- 회의 화면(갤러리·발표자 보기)
- 하단 컨트롤 바(음소거·카메라·공유·나가기)
- 참가자 목록
- 회의 채팅
- 화면 공유 선택
- 자막·대본 패널
- 녹화·요약 화면

핵심 흐름:

- 링크 열기 → 대기실에서 장치 선택·미리보기 → 입장
- 음소거 해제 → 발언 → 손들기·반응
- 화면 공유 → 창 선택 → 공유 중 표시 → 공유 중지
- 회의 종료 → 녹화·자막·요약 확인 → 공유

UX 요점과 근거:

- 실시간 자막(라이브 캡션)과 대본을 기본 제공하고, 자동 인식 자막의 품질 한계를 알린다. — W3C 'Accessibility of Remote Meetings'는 WCAG 1.2.4(라이브 캡션)를 실시간 회의에 적용하며, 집필 시점의 자동 음성 인식 자막은 품질 문제가 있다고 지적한다.
- 자막과 수어 통역 영상의 위치·크기를 사용자가 옮길 수 있게 한다. — 같은 W3C 문서는 자막·수어 영상을 위·아래·좌·우·겹치기 중 두 곳 이상으로 옮길 수 있게 하는 요구를 정리한다.
- 음성·영상·실시간 텍스트·수어 통역 사이를 끊김 없이 전환하게 하고, 중계 서비스(relay service)를 회의에 부를 수 있게 한다. — W3C 문서가 제시하는 회의 플랫폼 요구 사항이다. 청각 장애 참가자는 대화 수단을 바꿔 가며 참여한다.
- 자동 자막 외에 사람이 직접 자막을 입력하는 역할도 지정할 수 있게 한다. — Zoom은 자동 생성 자막과 함께, 회의 중 누군가를 지정해 자막을 직접 입력하는 수동 자막 옵션을 제공한다.
- 화면 공유 중임을 화면 가장자리 표시 등으로 계속 보여 주고, 한 번에 공유를 멈출 수 있게 한다. — 공유 중인지 모르면 개인 정보가 노출된다. 시스템 상태를 늘 보이게 하는 것은 첫 번째 사용성 휴리스틱이다.

접근성에서 걸리는 곳:

- 실시간 자막·대본(WCAG 1.2.4 라이브 캡션)
- 음소거·카메라·손들기·나가기에 키보드 단축키와 스크린리더 이름
- 발언자 변경·입장·퇴장 알림을 사용자가 켜고 끌 수 있게 한다
- 공유되는 화면 콘텐츠도 색 대비·깜빡임 기준(WCAG 1.4.3, 2.3.1)을 지키도록 발표자에게 안내한다

관련 UI 패턴: 알림: 토스트·배너·인라인, 키보드 접근성, 푸시 알림과 권한 요청 타이밍, 모션 감소 대응, 엄지 영역 설계

참고할 실제 서비스:

- [Zoom — 대기실·갤러리 보기·자막 옵션 등 화상 회의의 기준 UI](https://www.zoom.com)
- [Google Meet — 브라우저만으로 들어가는 가벼운 입장 흐름과 실시간 자막](https://workspace.google.com/products/meet/)
- [Microsoft Teams — 회의·채팅·파일이 연결된 업무형 회의](https://www.microsoft.com/en-us/microsoft-teams/group-chat-software)
- [Whereby — 설치 없이 링크로 들어가는 단순한 회의실](https://whereby.com)
- [Jitsi Meet — 오픈소스 화상 회의, 자체 호스팅 구성](https://jitsi.org)
- [Tuple — 소프트웨어 개발자의 페어 작업에 맞춘 화면 공유](https://tuple.app)
- [Loom — 실시간 회의 대신 비동기 화면 녹화로 대체하는 흐름](https://www.loom.com)
- [Granola — 회의 중 메모와 AI 요약을 합치는 회의 노트](https://www.granola.ai)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Video communications](https://www.saasui.design/category/video-communications)
- [Nicelydone — VoIP](https://nicelydone.club/examples/apps/categories/voip)
- [Nicelydone — Video](https://nicelydone.club/examples/apps/categories/video)

근거 출처:

- [Accessibility of Remote Meetings | W3C](https://www.w3.org/TR/remote-meetings/)
- [Accessibility | Zoom](https://www.zoom.com/en/accessibility/)
- [10 Usability Heuristics Applied to Complex Applications (NN/g)](https://www.nngroup.com/articles/usability-heuristics-complex-applications/)

### 파일 관리·클라우드 스토리지

File manager / cloud storage

파일과 폴더를 올리고, 찾고, 정리하고, 공유하는 도구다. 사용자가 이미 아는 운영체제 파일 탐색기의 관례를 따르고, 업로드 진행·충돌·실패를 분명히 알리며, 공유 권한을 실수 없이 설정하게 하는 것이 중요하다.

핵심 화면:

- 파일 목록(목록·격자 보기)
- 폴더 트리 사이드바
- 업로드 영역·진행 패널
- 파일 미리보기
- 공유·권한 대화상자
- 최근 항목·즐겨찾기
- 휴지통·버전 기록
- 검색 결과

핵심 흐름:

- '업로드' 버튼 또는 드래그 → 진행률 → 완료·실패 목록 → 실패 항목 재시도
- 파일 선택 → 공유 → 사람 또는 링크 권한 선택 → 복사
- 여러 파일 선택 → 이동 → 대상 폴더 선택 → 실행 취소 알림
- 삭제 → 휴지통 → 복원 또는 영구 삭제

UX 요점과 근거:

- 직접 파일 탐색기를 만든다면 운영체제(Finder·Files)의 파일 체계 이해를 그대로 쓸 수 있게 한다. — Apple HIG 파일 관리 지침은 사용자가 이미 아는 Finder·Files 앱의 구조를 존중하라고 한다.
- 업로드는 '파일 선택' 버튼을 기본으로 두고 드래그 앤 드롭은 보조 수단으로 둔다. — GOV.UK File upload 컴포넌트는 '파일 선택' 버튼과 드롭 영역을 함께 제공하고, JavaScript로 만든 개선 버전도 실제 <input type="file">을 바탕으로 만든다.
- 꼭 필요할 때만 파일 업로드를 요구한다. — GOV.UK는 서비스 제공에 결정적일 때만 사용자에게 업로드를 요청하라고 한다. 업로드는 많은 사용자에게 어려운 작업이다.
- 업로드 컴포넌트에는 기본형과 드래그 앤 드롭형을 두고, 파일별 진행·오류·제거를 보여 준다. — Carbon File uploader는 기본형과 드래그 앤 드롭형 두 변형을 정의하며 진행 표시와 함께 쓰도록 구성한다.
- 폴더 트리는 화살표 키로 펼치고 접는 트리 패턴을 따르고, 웹사이트 내비게이션과 구분한다. — Primer TreeView는 운영체제 파일 탐색기 경험을 재현하는 컴포넌트이며 웹사이트 내비게이션과는 다른 경험이라고 명시한다.
- 이동·삭제처럼 많은 파일에 영향을 주는 작업은 휴지통·실행 취소로 되돌릴 수 있게 한다. — Apple HIG는 사람들이 한 모든 동작을 되돌릴 수 있기를 기대하며, 관련된 여러 변경을 한 번에 되돌리는 선택지도 고려하라고 한다.

접근성에서 걸리는 곳:

- 폴더 트리는 ARIA APG 트리 뷰 패턴(화살표로 이동·펼치기, Home·End)
- 드래그로 파일 옮기기의 메뉴 대안('이동…')
- 업로드 진행·완료·실패를 상태 메시지로 알린다(WCAG 4.1.3)
- 격자 보기 썸네일에도 파일 이름·유형·크기를 텍스트로 준다

관련 UI 패턴: 데이터 테이블, 카드 UI, 드래그 앤 드롭, 로딩 상태: 스켈레톤·스피너·진행률, 실행 취소(Undo) 우선 설계, 브레드크럼, 빈 상태

참고할 실제 서비스:

- [Dropbox — 업로드·공유·버전 기록이 단순하게 정리된 파일 목록](https://www.dropbox.com)
- [Google Drive — 최근 항목·검색 중심의 파일 찾기와 공유 대화상자](https://workspace.google.com/products/drive/)
- [Box — 기업용 권한·보존 정책을 다루는 콘텐츠 관리](https://www.box.com)
- [Microsoft OneDrive — Office 문서와 연결된 공동 편집·공유](https://www.microsoft.com/en-us/microsoft-365/onedrive/online-cloud-storage)
- [Proton Drive — 종단 간 암호화 스토리지에서의 공유 링크 설계](https://proton.me/drive)
- [Primer TreeView — 파일 트리 접근성 구현 세부 사항을 공개한 문서](https://primer.style/product/components/tree-view/accessibility)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — File sharing](https://nicelydone.club/examples/apps/categories/file-sharing)
- [SaaS Interface — Library](https://saasinterface.com/pages/library/)
- [SaaSUI — Document management](https://www.saasui.design/category/document-management)

근거 출처:

- [File management | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/file-management)
- [File upload | GOV.UK Design System](https://design-system.service.gov.uk/components/file-upload/)
- [File uploader | Carbon Design System](https://carbondesignsystem.com/components/file-uploader/usage/)
- [Accessibility - TreeView | Primer](https://primer.style/product/components/tree-view/accessibility)
- [Undo and redo | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)

### 디자인 도구(캔버스형 편집기)

Design tool (canvas editor)

무한 캔버스 위에서 도형·텍스트·이미지를 배치하고 속성을 조절하는 편집기다. 캔버스는 기본적으로 보조 기술에 보이지 않으므로, 레이어 목록·속성 패널 같은 DOM 기반 대체 경로와 키보드 조작을 따로 설계해야 한다.

핵심 화면:

- 캔버스(무한 작업 영역)
- 도구 툴바
- 레이어 패널
- 속성(인스펙터) 패널
- 컴포넌트·에셋 라이브러리
- 코멘트 모드
- 공유·내보내기
- 버전 기록

핵심 흐름:

- 도구 선택 → 캔버스에 그리기 → 속성 패널에서 값 조정
- 레이어 선택 → 정렬·그룹 → 컴포넌트로 만들기
- 코멘트 모드 → 위치 지정 → 멘션 → 해결
- 프레임 선택 → 내보내기 형식·배율 선택 → 다운로드

UX 요점과 근거:

- 캔버스 그림은 접근성 트리에 나타나지 않으므로, 같은 객체를 레이어 목록·속성 패널 같은 DOM 요소로도 다룰 수 있게 한다. — MDN은 <canvas>가 그 자체로 비트맵일 뿐 그려진 객체 정보를 보조 기술에 전달하지 않는다고 설명한다.
- 선택한 것이 없을 때 화살표 키로 캔버스를 이동하고, 도구가 켜진 상태에서도 이동할 수 있게 한다. — Figma는 키보드 조작을 기본으로 켜 두고 끌 수 없게 했으며, 일부 기능은 여전히 마우스·트랙패드로만 가능하다고 밝힌다.
- 객체 이동·크기 조절에 드래그 대신 속성 패널 숫자 입력이나 방향키 이동을 제공한다. — WCAG 2.5.7은 드래그 기능에 단일 포인터 대안을 요구하며, 슬라이더 트랙 클릭처럼 대안의 예를 든다.
- 실행 취소를 무제한에 가깝게 제공하고, 같은 속성을 조금씩 바꾼 여러 동작은 묶어서 되돌릴 수 있게 한다. — Apple HIG는 사람들이 실행 취소를 여러 번 시도한다며, 한 속성의 점진적 조정처럼 관련된 동작 묶음을 한 번에 되돌리는 선택지를 권한다.
- 결과를 바로 보면서 조정하게 하고, 긴 설정을 끝낸 뒤에야 결과가 보이게 하지 않는다. — NN/g 복잡한 앱 지침은 실시간 미리보기가 사용자가 작업 끝까지 기다리지 않고도 의도대로 되었는지 확인하게 한다고 설명한다.
- 고급 기능은 숨기되 능력을 줄이지 않고, 자주 쓰는 도구만 툴바에 남긴다. — NN/g 복잡한 앱 8원칙 중 '능력을 줄이지 않고 혼잡함 줄이기'에 해당한다.

접근성에서 걸리는 곳:

- 레이어 패널을 트리 패턴으로 만들어 캔버스 객체를 키보드·스크린리더로 고르고 이름을 바꿀 수 있게 한다
- 드래그 이동·크기 조절의 숫자 입력 대안(WCAG 2.5.7)
- 한 글자 도구 단축키(V, R, T 등)는 텍스트 편집 중에는 꺼지고 재지정이 되게 한다(WCAG 2.1.4)
- UI 테마와 캔버스 배경 대비를 분리해, 패널 UI가 4.5:1 대비를 지키게 한다

관련 UI 패턴: 커맨드 팔레트(⌘K), 실행 취소(Undo) 우선 설계, 제스처 설계와 대체 조작, 키보드 접근성, 점진적 공개, 오토 레이아웃(코드와 같은 레이아웃 모델), 컴포넌트 변형과 상태

참고할 실제 서비스:

- [Figma — 캔버스·레이어·속성 패널 3분할 구조와 공동 편집 커서](https://www.figma.com)
- [Framer — 디자인 캔버스에서 바로 반응형 웹사이트를 발행하는 흐름](https://www.framer.com)
- [Penpot — 오픈소스 디자인 도구로 SVG 기반 캔버스 구현을 볼 수 있음](https://penpot.app)
- [Sketch — macOS 네이티브 디자인 도구의 인스펙터·심볼 체계](https://www.sketch.com)
- [Spline — 3D 캔버스 편집기의 객체 계층·속성 패널](https://spline.design)
- [Rive — 인터랙티브 애니메이션 편집기의 타임라인·상태 머신 UI](https://rive.app)
- [Photopea — 브라우저 안에서 동작하는 레이어 기반 이미지 편집기](https://www.photopea.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Design](https://nicelydone.club/examples/apps/categories/design)
- [SaaS Interface — Builder & editor](https://saasinterface.com/pages/builder-editor/)
- [SaaSUI — Editor](https://www.saasui.design/pattern/editor)

근거 출처:

- [<canvas>: The Graphics Canvas element | MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)
- [Use Figma products with a keyboard | Figma Learn](https://help.figma.com/hc/en-us/articles/360040328653-Use-Figma-products-with-a-keyboard)
- [Understanding SC 2.5.7: Dragging Movements | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [Undo and redo | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)

### 화이트보드

Online whiteboard

여러 사람이 무한 캔버스에 포스트잇·도형·연결선을 놓으며 생각을 정리하는 협업 도구다. 실시간 공동 작업 표시가 핵심 경험이지만, 캔버스와 드래그 중심 조작 때문에 접근성 장벽이 크므로 보드 내용을 목록으로 읽는 경로와 키보드 조작이 필요하다.

핵심 화면:

- 보드 캔버스
- 도구 툴바(포스트잇·도형·연결선·펜)
- 템플릿 갤러리
- 공동 작업자 커서·프레임 목록
- 코멘트·투표·타이머
- 공유·권한
- 내보내기

핵심 흐름:

- 템플릿 선택 → 보드 생성 → 팀 초대
- 포스트잇 추가 → 텍스트 입력 → 그룹으로 묶기 → 투표
- 프레임 목록에서 발표 순서 지정 → 발표 모드
- 보드 내보내기(이미지·PDF) 또는 링크 공유

UX 요점과 근거:

- 자주 쓰는 작업은 명령 팔레트와 보드 위 키보드 이동으로 할 수 있게 한다. — Miro는 가장 많이 쓰는 작업을 명령 팔레트와 보드 키보드 탐색으로 제공하고, 보드 객체를 스크린리더·음성 제어 사용자가 인식하고 편집할 수 있게 했다고 밝힌다.
- 보드를 만드는 사람이 접근성 문제를 찾도록 돕는 검사 도구를 둔다. — Miro는 보드의 접근성 문제를 찾아 고칠 방법을 알려 주는 접근성 검사기를 제공한다. 이는 ATAG Part B(작성자가 접근 가능한 콘텐츠를 만들게 돕기)와 같은 방향이다.
- 포스트잇 이동·연결선 그리기에 드래그 외 대안을 둔다. — WCAG 2.5.7은 드래그 동작에 단일 포인터 대안을 요구한다.
- 공유가 시작되면 누가 함께 있는지와 권한을 계속 보여 준다. — Apple HIG 협업 지침은 협업이 시작되면 협업 버튼을 눈에 띄게 두어 콘텐츠가 공유 중이며 누가 공유하는지 알리라고 한다.
- 캔버스 객체 정보를 DOM으로도 제공해 보조 기술이 읽게 한다. — MDN은 canvas 내용이 시맨틱 HTML처럼 보조 기술에 노출되지 않는다고 경고한다.

접근성에서 걸리는 곳:

- 보드 객체를 목록·개요 보기로도 제공해 스크린리더가 순서대로 읽게 한다
- 드래그의 대안 — 선택 후 방향키 이동·'이동' 메뉴(WCAG 2.5.7)
- 공동 작업자 커서 움직임은 모션 감소 설정 시 줄인다
- 포스트잇 색상 의미(투표·카테고리)를 텍스트 태그로도 표시

관련 UI 패턴: 커맨드 팔레트(⌘K), 드래그 앤 드롭, 제스처 설계와 대체 조작, 키보드 접근성, 모션 감소 대응, 빈 상태

참고할 실제 서비스:

- [Miro — 템플릿·프레임·투표까지 갖춘 화이트보드와 접근성 기능 공개](https://miro.com)
- [FigJam — 디자인 도구와 이어진 가벼운 화이트보드, 스탬프·위젯](https://www.figma.com/figjam/)
- [tldraw — 손그림 느낌의 캔버스와 SDK로 공개된 화이트보드 구현](https://www.tldraw.com)
- [Excalidraw — 가입 없이 바로 쓰는 오픈소스 스케치 화이트보드](https://excalidraw.com)
- [Whimsical — 플로차트·와이어프레임·마인드맵에 특화된 정돈된 도구](https://whimsical.com)
- [Mural — 워크숍 진행(타이머·투표·퍼실리테이션) 중심 화이트보드](https://www.mural.co)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Collaboration](https://nicelydone.club/examples/apps/categories/collaboration)
- [SaaSUI — Collaboration](https://www.saasui.design/category/collaboration)

근거 출처:

- [Miro Accessibility | Miro](https://miro.com/accessibility/)
- [Understanding SC 2.5.7: Dragging Movements | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [Collaboration and sharing | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing)
- [<canvas>: The Graphics Canvas element | MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

### 노코드 빌더·폼 빌더

No-code builder / form builder

코드를 쓰지 않고 폼·페이지·앱을 조립하는 도구다. 만드는 사람에게는 편집 결과를 바로 보여 주는 미리보기가, 응답하는 사람에게는 잘 설계된 폼(한 열 배치, 분명한 레이블, 친절한 오류)이 필요하므로, 빌더가 기본값으로 좋은 폼을 만들게 이끄는 것이 중요하다.

핵심 화면:

- 빌더 캔버스(필드·블록 배치)
- 필드 설정 패널(유효성·조건 로직)
- 미리보기(데스크톱·모바일)
- 테마·브랜딩
- 응답 결과 목록·요약
- 연동(웹훅·스프레드시트)
- 발행·공유 설정
- 템플릿 갤러리

핵심 흐름:

- 템플릿 선택 → 필드 추가·순서 변경 → 조건 로직 → 미리보기 → 발행
- 응답자: 링크 열기 → 질문 답변 → 오류 수정 → 제출 → 확인 화면
- 응답 보기 → 필터 → 내보내기 또는 연동
- 필드 수정 → 이미 받은 응답에 미치는 영향 확인 → 저장

UX 요점과 근거:

- 빌더가 만드는 기본 폼은 한 열 배치를 쓴다. — NN/g는 여러 열이 폼을 따라 내려가는 흐름을 끊는다며 한 열 배치를 권한다.
- 긴 폼은 한 페이지에 한 가지만 묻는 방식으로 나누는 선택지를 준다. — GOV.UK는 '한 페이지에 한 가지'로 시작하라고 권하며, 같은 정보가 다시 필요하면 앞서 입력한 답을 재사용하게 하라고 한다.
- 오류는 필드 옆에 표시하고, 입력을 마치기 전에 검증하지 않으며, 툴팁으로만 알리지 않는다. — NN/g 폼 오류 10원칙 중 3·7·9번이다. 오류 요약만으로 알리는 것도 피하라고 한다(8번).
- 편집하는 동안 실제 응답 화면을 실시간으로 보여 준다. — NN/g는 실시간 미리보기가 사용자가 작업이 끝날 때까지 기다리지 않고도 의도대로 되었는지 확인하게 한다고 설명한다.
- 만드는 사람이 레이블·도움말·오류 문구를 빠뜨리지 않도록 빌더가 경고한다. — W3C ATAG Part B는 저작 도구가 작성자가 접근 가능한 콘텐츠를 만들도록 도와야 한다고 요구한다.
- 필드 사이 관계가 헷갈리지 않도록 관련 필드를 묶고, 두 열 배치는 피한다. — Baymard 테스트에서 두 열로 놓인 계정 생성 폼을 참가자들이 세 가지 다른 방식으로 해석했다. Baymard는 체크아웃 흐름 개선(상당 부분이 폼 설계)으로 전환율이 평균 35% 오른다고도 보고한다.

접근성에서 걸리는 곳:

- 빌더가 출력하는 폼에 label·fieldset·legend·aria-describedby가 자동으로 들어가게 한다
- 필드 순서 바꾸기 드래그의 키보드·버튼 대안('위로·아래로')
- 응답 화면 오류 요약은 제출 시 맨 위에 두고 각 필드로 링크한다
- 조건 로직으로 나타나는 질문은 순서상 바로 뒤에 두어 포커스 흐름이 끊기지 않게 한다

관련 UI 패턴: 폼 레이블과 입력 필드, 인라인 검증, 에러 요약(폼 제출 실패), 단계형 폼(한 페이지 한 질문), 접근 가능한 폼과 인증, 드래그 앤 드롭, 빈 상태

참고할 실제 서비스:

- [Typeform — 한 화면 한 질문 형식의 대화형 폼](https://www.typeform.com)
- [Tally — 문서를 쓰듯 '/'로 필드를 넣는 폼 빌더](https://tally.so)
- [Jotform — 많은 필드 유형과 조건 로직을 가진 범용 폼 빌더](https://www.jotform.com)
- [GOV.UK Forms — 정부 디자인 시스템 패턴을 기본값으로 따르는 폼 빌더](https://www.forms.service.gov.uk)
- [Webflow — CSS 박스 모델을 그대로 드러내는 시각적 웹 빌더](https://webflow.com)
- [Bubble — 워크플로·DB까지 다루는 노코드 앱 빌더](https://bubble.io)
- [Softr — Airtable 등 데이터를 포털·내부 도구로 만드는 블록 빌더](https://www.softr.io)
- [Glide — 스프레드시트를 앱으로 바꾸는 노코드 빌더](https://www.glideapps.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Form builder](https://www.saasui.design/category/form-builder)
- [SaaS Interface — Forms](https://saasinterface.com/pages/forms/)
- [Nicelydone — No-code](https://nicelydone.club/examples/apps/categories/no-code)
- [Nicelydone — Surveys](https://nicelydone.club/examples/apps/categories/surveys)

근거 출처:

- [Website Forms Usability: Top 10 Recommendations (NN/g)](https://www.nngroup.com/articles/web-form-design/)
- [Question pages | GOV.UK Design System](https://design-system.service.gov.uk/patterns/question-pages/)
- [10 Design Guidelines for Reporting Errors in Forms (NN/g)](https://www.nngroup.com/articles/errors-forms-design-guidelines/)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)
- [Authoring Tool Accessibility Guidelines (ATAG) Overview | W3C WAI](https://www.w3.org/WAI/standards-guidelines/atag/)
- [Form Design: 6 Best Practices for Better Ecommerce UI (Baymard)](https://baymard.com/blog/form-design)

### 고객 지원·헬프데스크

Customer support / helpdesk

고객 문의를 티켓으로 받아 상담원이 배정·응답·해결하는 도구와, 고객이 보는 채팅·문의 창으로 이뤄진다. 상담원 쪽은 대기열을 빠르게 처리하는 효율이, 고객 쪽은 '언제 답을 받는지'에 대한 예측 가능성과 대화 기록이 중요하다.

핵심 화면:

- 티켓 받은 편지함(대기열)
- 티켓 상세(대화·고객 정보·이력)
- 답장 편집기(매크로·저장된 답변)
- 고객 채팅 위젯
- 지식 베이스 연결
- 자동화 규칙
- SLA·리포트
- 상담원 상태·배정

핵심 흐름:

- 고객 문의(채팅·메일) → 티켓 생성 → 자동 분류·배정 → 상담원 응답 → 해결·만족도 조사
- 상담원: 대기열에서 다음 티켓 → 고객 이력 확인 → 매크로로 답변 → 상태 변경
- 고객: 채팅 열기 → 예상 대기 시간 확인 → 대화 → 대화 기록 받기
- 봇 응답 실패 → 사람 상담원 연결 → 맥락 그대로 넘김

UX 요점과 근거:

- 채팅 링크는 '문의하기' 페이지에 '채팅'이라는 이름으로 두고, 떠 있는 버튼 하나에만 의존하지 않는다. — NN/g 고객 지원 채팅 20원칙 중 1·2번이다. '질문하기' 같은 모호한 이름 뒤에 채팅을 숨기지 말라고도 한다(4번).
- 응답까지 얼마나 걸릴지 계속 알려 주고, 특히 모바일에서 대기를 줄인다. — NN/g 채팅 원칙 6·7번이다. 사용자는 기다리는 동안 다른 창에서 일을 하므로 예상 시간이 있어야 돌아올 때를 안다.
- 대화 기록을 남기고 나중에 볼 수 있게 한다. — NN/g는 채팅의 장점으로 양쪽이 나중에 참고할 수 있는 글로 된 기록이 남는다는 점을 든다.
- 도움말은 검색하기 쉽고, 사용자 작업에 맞춰져 있고, 구체적인 단계를 담고, 너무 길지 않게 쓴다. — NN/g 10번째 휴리스틱(도움말과 문서)의 정의다.
- 상담원 화면에서 고객 이력·지난 대화·메모를 한곳에 모아 중단 후에도 이어서 일하게 한다. — NN/g는 복잡한 업무가 자주 중단되므로 사용자 메모와 과거 기록 접근을 제공하라고 한다.

접근성에서 걸리는 곳:

- 채팅 위젯 대화 영역은 role=log로 새 메시지를 알린다
- 위젯 열기·닫기 버튼에 이름을 주고 닫으면 포커스를 원래 자리로 돌린다
- 상담원 연결 대기 시간 같은 상태 변화는 상태 메시지로 알린다(WCAG 4.1.3)
- 세션 만료가 있으면 미리 경고하고 연장할 수 있게 한다(WCAG 2.2.1)

관련 UI 패턴: 채팅 UI와 프롬프트 입력, 데이터 테이블, 알림: 토스트·배너·인라인, 사이트 검색과 자동완성, 빈 상태, 마이크로카피: 버튼·힌트·확인 문구

참고할 실제 서비스:

- [Zendesk — 티켓 대기열·매크로·SLA를 갖춘 헬프데스크의 표준](https://www.zendesk.com)
- [Intercom — 메신저 위젯과 AI 상담원이 결합된 고객 대화 플랫폼](https://www.intercom.com)
- [Front — 공유 받은 편지함 형태로 메일·채팅 문의를 함께 처리](https://front.com)
- [Help Scout — 메일처럼 보이는 단순한 상담 화면과 지식 베이스](https://www.helpscout.com)
- [Freshdesk — 티켓·자동화·셀프 서비스 포털 구성](https://www.freshworks.com/freshdesk/)
- [채널톡 (Channel Talk) — 국내 서비스에서 흔한 채팅 상담 위젯과 CRM 결합](https://channel.io)
- [Plain — B2B 지원에 맞춘 키보드 중심 상담원 화면](https://www.plain.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Customer support](https://www.saasui.design/category/customer-support)
- [Nicelydone — Customer service](https://nicelydone.club/examples/apps/categories/customer-service)
- [SaaS Interface — Messaging & chat](https://saasinterface.com/pages/messaging-chat/)

근거 출처:

- [The User Experience of Customer-Service Chat: 20 Guidelines (NN/g)](https://www.nngroup.com/articles/chat-ux/)
- [Help and Documentation (Usability Heuristic #10) (NN/g)](https://www.nngroup.com/articles/help-and-documentation/)
- [Designing for Long Waits and Interruptions in Complex Applications (NN/g)](https://www.nngroup.com/articles/designing-for-waits-and-interruptions/)

### HR·급여

HR & payroll

직원 정보, 근태·휴가, 급여·세금, 평가를 다루는 도구다. 직원은 드물게 쓰고 HR 담당자는 매일 쓰므로 두 사용자를 나눠 설계하고, 이름·계좌·주민 정보 같은 민감한 개인정보 입력을 정확하고 안전하게 받는 폼 설계가 핵심이다.

핵심 화면:

- 직원 디렉터리
- 직원 프로필(인사 정보)
- 입사 온보딩 체크리스트
- 휴가 신청·승인
- 급여 실행·명세서
- 근태·시간 기록
- 평가·목표
- 보고서·감사 로그

핵심 흐름:

- 신규 입사자 초대 → 개인정보·계좌·세금 정보 입력 → 서류 서명 → 완료
- 휴가 신청 → 기간·유형 선택 → 남은 일수 확인 → 승인 요청 → 결과 알림
- 급여 실행 → 변동 사항 검토 → 미리보기 → 승인 → 지급·명세서 발송
- 관리자: 승인 대기 목록 → 일괄 승인·반려

UX 요점과 근거:

- 입사 온보딩처럼 여러 일을 해야 하는 과정은 과제 목록으로 보여 주고, 가능한 한 순서와 관계없이 완료하게 한다. — GOV.UK 'Complete multiple tasks' 패턴은 사용자가 시간을 계획하고 할 수 있는 것부터 끝내도록 과제를 어떤 순서로든 완료하게 하라고 한다.
- 이름은 성·이름 형식을 강요하지 말고, 필요하면 하나의 이름 필드로 받는다. — GOV.UK Names 패턴은 모든 이름이 성·이름 구조에 맞지 않으며 한 필드가 가장 넓은 범위의 이름을 받아들인다고 설명한다. 숫자·기호 등 필요한 모든 문자를 허용하라고 한다.
- 제출 전에 입력한 답을 한 화면에서 확인하고 항목별로 고치게 한다. — GOV.UK Check answers 패턴은 제출 전 답을 확인하고 바꿀 수 있게 해 사용자가 확신을 갖고 제출하게 한다.
- 급여·세금처럼 드물고 복잡한 과정은 단계형(마법사)으로 안내한다. — NN/g는 마법사가 가끔 하는 과정에 잘 맞는다고 정리한다. 매일 하는 작업에는 오히려 느리다.
- 급여 실행처럼 돈이 걸린 작업은 영향(인원·금액)을 구체적으로 적은 확인을 거친다. — NN/g는 사용자의 작업을 파괴하거나 큰 돈이 드는 행동 앞에 확인 대화상자를 쓰고 결과를 구체적으로 적으라고 한다.
- 세션 만료가 있는 긴 입력 폼에서는 만료 전에 경고하고 연장할 수 있게 한다. — WCAG 2.2.1은 시간 제한을 끄거나 조정·연장할 수 있게 하라고 하며, 만료 전 경고와 최소 20초의 연장 기회를 예로 든다.

접근성에서 걸리는 곳:

- 세션 시간 제한 경고와 연장(WCAG 2.2.1)
- 계좌번호·주민번호 등 형식이 있는 입력은 예시 힌트를 레이블과 연결한다(aria-describedby)
- 서명·동의 단계는 키보드로 완료할 수 있게 한다
- 급여 명세서 표에 캡션·머리 셀을 넣는다

관련 UI 패턴: 단계형 폼(한 페이지 한 질문), 폼 레이블과 입력 필드, 에러 요약(폼 제출 실패), 접근 가능한 폼과 인증, 데이터 테이블, 온보딩

참고할 실제 서비스:

- [Deel — 여러 나라 직원·계약자 급여를 다루는 글로벌 HR 흐름](https://www.deel.com)
- [Workday — 대기업 HR·재무 시스템의 셀프 서비스 화면](https://www.workday.com)
- [BambooHR — 중소기업용 직원 정보·휴가 관리](https://www.bamboohr.com)
- [HiBob — 직원 경험 중심의 HR 플랫폼 UI](https://www.hibob.com)
- [Remote — 해외 고용(EOR) 온보딩 과제 목록](https://remote.com)
- [Lattice — 성과 평가·목표 관리 화면](https://lattice.com)
- [플렉스 (flex) — 국내 근태·급여 규정에 맞춘 HR 플랫폼](https://flex.team)
- [GOV.UK Design System — 이름·계좌·날짜 등 개인정보 입력 패턴의 검증된 기준](https://design-system.service.gov.uk/)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — HR](https://www.saasui.design/category/hr-hrm)
- [Nicelydone — Human resources](https://nicelydone.club/examples/apps/categories/human-resources)
- [SaaS Interface — Forms](https://saasinterface.com/pages/forms/)

근거 출처:

- [Complete multiple tasks | GOV.UK Design System](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/)
- [Names | GOV.UK Design System](https://design-system.service.gov.uk/patterns/names/)
- [Check answers | GOV.UK Design System](https://design-system.service.gov.uk/patterns/check-answers/)
- [Wizards: Definition and Design Recommendations (NN/g)](https://www.nngroup.com/articles/wizards/)
- [Confirmation Dialogs Can Prevent User Errors (NN/g)](https://www.nngroup.com/articles/confirmation-dialog/)
- [Understanding SC 2.2.1: Timing Adjustable | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html)

### ERP·재고·물류

ERP / inventory / logistics

주문·구매·재고·출고·회계를 잇는 대규모 업무 시스템이다. 숙련된 사용자가 많은 데이터를 매일 처리하므로, 화면을 '목록에서 찾기 → 객체 상세 → 처리'라는 일관된 틀로 맞추고, 긴 처리 대기와 업무 중단을 견디게 하는 설계가 필요하다.

핵심 화면:

- 업무 홈(할 일·알림 위젯)
- 목록 리포트(필터·테이블)
- 객체 상세(주문·품목·거래처)
- 생성·편집 폼
- 재고 현황·창고 위치
- 출고·배송 추적
- 대량 처리(가져오기·일괄 변경)
- 보고서

핵심 흐름:

- 필터로 주문 찾기 → 주문 상세 → 출고 지시 → 상태 갱신
- 재고 부족 알림 → 품목 상세 → 구매 발주 생성 → 승인
- 대량 처리 실행 → 백그라운드 진행 → 완료 알림 → 실패 건 확인
- 배송 추적 → 단계별 상태 확인 → 예외 처리

UX 요점과 근거:

- 오래 걸리는 처리는 백그라운드에서 돌리고, 진행 정도와 남은 시간·단계를 보여 준다. — NN/g의 긴 대기·중단 대응 5원칙 중 1번(진행과 남은 시간 표시)과 5번(긴 처리를 백그라운드로)이다.
- 완료 메시지에 무엇이 처리됐는지 세부 내용을 담는다. — 같은 NN/g 글의 2번 원칙(성공 대화상자에 맥락 정보 담기)이다. 중단 뒤 돌아온 사용자는 무엇이 끝났는지 기억하지 못한다.
- 서비스 홈 대시보드는 감시(상태 확인)·조사(드릴다운)·안내(새 사용자 가이드) 중 어떤 용도인지 정하고, 사용자가 위젯을 추가·이동·숨기게 한다. — Cloudscape 서비스 대시보드 패턴은 세 가지 주요 용도를 정의하고 구성 가능한 대시보드를 별도 유형으로 둔다.
- 배송·처리 상태 추적은 가장 최근 업데이트를 먼저 보여 주고, 이전 업데이트도 함께 남긴다. — NN/g 상태 추적 16원칙 중 2·11번이다. 오래 걸리는 과정은 단위가 크더라도 정기적으로 업데이트하라고 한다(9번).
- 숙련 사용자도 비효율적 방법에 머물기 쉬우므로, 더 빠른 방법을 작업 맥락 안에서 알려 준다. — NN/g는 복잡한 앱 사용자 대부분이 중간 수준 성능에 머무르며 이것이 수년간 큰 생산성 차이로 쌓인다고 지적한다.

접근성에서 걸리는 곳:

- 밀도 높은 테이블에도 키보드 셀 이동과 머리 셀 연결
- 상태 색(정상·경고·지연)에 텍스트·아이콘을 함께 쓴다
- 백그라운드 작업 완료는 상태 메시지로 알리고 포커스를 빼앗지 않는다
- 바코드 스캐너 입력 필드는 스캔 결과와 오류를 소리·텍스트로 함께 알린다

관련 UI 패턴: 데이터 테이블, 패싯 필터와 정렬, 대시보드 설계, 로딩 상태: 스켈레톤·스피너·진행률, 알림: 토스트·배너·인라인, 브레드크럼

참고할 실제 서비스:

- [Odoo — 판매·재고·회계 앱을 같은 목록·폼 틀로 맞춘 오픈소스 ERP](https://www.odoo.com)
- [ERPNext — 오픈소스 ERP의 문서(DocType) 중심 화면 구성](https://frappe.io/erpnext)
- [Flexport — 국제 물류 배송 추적과 예외 처리 화면](https://www.flexport.com)
- [Katana — 제조·재고 관리를 단순화한 클라우드 MRP](https://katanamrp.com)
- [Cloudscape Design System — 자원 목록·상세·대시보드 패턴을 대규모 업무 시스템에 적용한 사례](https://cloudscape.design)
- [Shopify Polaris — 주문·재고 관리 화면의 레이아웃 규칙](https://polaris-react.shopify.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Data management](https://www.saasui.design/category/data-management)
- [Nicelydone — Business](https://nicelydone.club/examples/apps/categories/business)
- [SaaS Interface — Lists & tables](https://saasinterface.com/pages/lists-tables/)

근거 출처:

- [Designing for Long Waits and Interruptions in Complex Applications (NN/g)](https://www.nngroup.com/articles/designing-for-waits-and-interruptions/)
- [Service dashboards | Cloudscape Design System](https://cloudscape.design/patterns/general/service-dashboard/)
- [Status Trackers and Progress Updates: 16 Design Guidelines (NN/g)](https://www.nngroup.com/articles/status-tracker-progress-update/)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)

### POS·키오스크

POS / self-service kiosk

매장 계산대(POS)와 손님이 직접 쓰는 무인 단말(키오스크)이다. 큰 터치스크린을 서서 빠르게 조작하고, 사용자가 보조 기술을 연결할 수 없는 '닫힌 기기'이므로 음성 출력·시간 연장·손이 닿는 높이 같은 기기 차원의 접근성이 필요하다.

핵심 화면:

- 홈(상품 타일 그리드)
- 장바구니·주문 요약
- 결제(카드·간편결제·현금)
- 영수증·완료
- 할인·쿠폰 입력
- 직원 로그인·교대
- 환불·취소
- 접근성 모드(음성·낮은 화면 배치)

핵심 흐름:

- 상품 타일 터치 → 옵션 선택 → 장바구니 → 결제 → 영수증
- 키오스크: 시작 → 언어·접근성 모드 선택 → 주문 → 결제 → 번호표
- 직원: 주문 조회 → 환불 사유 선택 → 관리자 승인 → 환불 완료
- 결제 지연 → 시간 연장 안내 → 계속 또는 처음으로

UX 요점과 근거:

- 키오스크처럼 보조 기술을 연결할 수 없는 기기는 화면 내용을 음성으로 출력해야 한다. — 미국 Section 508 기준은 셀프서비스 기기·정보 키오스크를 '닫힌 기능' 기기로 정의하고, 화면이 있는 이런 기기에 음성 출력을 요구한다(402.2).
- 응답 시간 제한이 있으면 화면뿐 아니라 소리나 진동으로도 알리고, 시간을 더 달라고 할 수 있게 한다. — Section 508의 407.5(Timed Response) 요구 사항이다.
- 조작 부품은 휠체어 사용자도 닿는 높이에 하나 이상 둔다. — Section 508 407.8은 고정형 기기의 조작부 높이·깊이 기준을 정한다. 화면 하단에 주요 버튼을 모은 '낮은 배치' 모드가 소프트웨어 쪽 대응이다.
- 터치 대상은 최소 1cm×1cm(약 0.4인치) 이상으로 만든다. — NN/g는 충분한 선택 시간과 오터치를 막기 위해 터치 요소가 최소 1cm×1cm여야 한다고 한다. WCAG 2.5.8 최소 기준은 24×24 CSS px다.
- 큰 화면에서는 화면 키보드 입력을 줄이고, 입력 필드와 키보드를 가까이 둔다. — NN/g 대형 터치스크린 관찰에서 24인치 화면 키보드는 키마다 팔을 움직여야 했고, 입력한 글자가 키보드에서 멀리 떨어져 오타 확인이 어려웠다.
- POS 홈 화면 타일에는 상태를 보여 주고 자주 쓰는 작업으로 바로 가게 한다. — Shopify POS UI 확장의 Tile 대상은 POS 홈(스마트 그리드)에서 상태 표시·빠른 작업·작업 흐름 시작에 쓰도록 정의된다.

접근성에서 걸리는 곳:

- 음성 출력과 헤드폰 단자·볼륨 조절(Section 508 402)
- 시간 제한 경고와 연장(Section 508 407.5, WCAG 2.2.1)
- 터치 대상 24×24 CSS px 이상, 가능하면 1cm 이상
- PIN 입력 시 음성 대신 신호음으로 보안 유지(Section 508 402.2 예외)
- 고대비 모드와 큰 글자 모드

관련 UI 패턴: 터치 타깃 크기, 엄지 영역 설계, 피츠의 법칙, 체크아웃·결제 흐름, 카드 UI, 에러 메시지와 에러 상태

참고할 실제 서비스:

- [Square — 타일 그리드 판매 화면과 직원 권한이 있는 POS](https://squareup.com)
- [Shopify POS — 온라인 스토어와 재고가 연동되는 매장 POS](https://www.shopify.com/pos)
- [Clover — 하드웨어와 결합된 매장 POS 화면](https://www.clover.com)
- [토스플레이스 — 국내 매장용 POS·결제 단말 UI](https://tossplace.com)
- [Lightspeed — 소매·외식 업종별 POS 화면 구성](https://www.lightspeedhq.com)
- [SumUp — 소상공인용 간편 결제 단말과 앱](https://www.sumup.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Restaurants](https://nicelydone.club/examples/apps/categories/restaurants)
- [Nicelydone — Payments](https://nicelydone.club/examples/apps/categories/payments)

근거 출처:

- [Revised 508 Standards and 255 Guidelines | U.S. Access Board](https://www.access-board.gov/ict/)
- [Touch Targets on Touchscreens (NN/g)](https://www.nngroup.com/articles/touch-target-size/)
- [Large Touchscreens: What's Different? (NN/g)](https://www.nngroup.com/articles/large-touchscreens/)
- [POS UI extensions | Shopify Dev](https://shopify.dev/docs/api/pos-ui-extensions/latest)

### 결제 관리 콘솔

Payments management console

사업자가 결제·환불·분쟁(차지백)·정산·구독을 관리하는 대시보드다. 돈이 움직이는 작업이라 되돌리기 어려운 결과를 정확히 알리고, 테스트 환경과 실제 환경을 혼동하지 않게 하며, 거래를 빠르게 찾는 검색·필터가 중요하다.

핵심 화면:

- 홈(매출·잔액 요약)
- 거래 목록(검색·필터·내보내기)
- 결제 상세(타임라인·고객·카드 정보)
- 환불 대화상자
- 분쟁 대응(증빙 제출)
- 정산·잔액
- 구독·청구서
- 팀원·권한, API 키·웹훅

핵심 흐름:

- 거래 검색 → 결제 상세 → 환불(전액·부분) → 확인 → 상태 '대기 중' → 완료
- 분쟁 알림 → 사유 코드 확인 → 증빙 업로드 → 기한 내 제출
- 필터(기간·상태) → 거래 내보내기(CSV) → 회계 처리
- 테스트 모드 전환 → 테스트 결제 → 실제 모드로 돌아오기

UX 요점과 근거:

- 환불은 기본값(전액)과 부분 금액 입력을 분명히 구분하고, 처리 상태(대기·완료)와 되돌릴 수 있는 기간을 알려 준다. — Stripe 문서에 따르면 기본은 전액 환불이며 부분 환불은 금액을 바꿔 입력한다. 카드 환불은 생성 후 30분 이내에만 대시보드에서 취소할 수 있고, 잔액이 부족하면 대기 상태로 남는다.
- 분쟁은 사유 코드별로 필요한 증빙과 제출 기한을 한 화면에 모아 준다. — Stripe 분쟁 대응 문서는 사유 코드별 증빙 예시와 증빙 묶음 샘플을 제공한다. 기한을 놓치면 되돌릴 수 없다.
- 거래 목록은 상태가 보이는 테이블과 필터·내보내기를 기본으로 제공한다. — Stripe 대시보드는 거래(Transactions) 화면에서 결제·수수료·이체와 상태를 보여 주고, 필터와 내보내기를 지원한다.
- 큰 돈이 드는 작업에만 확인을 쓰고, 금액·대상·결과를 구체적으로 적는다. — NN/g는 큰 돈이 드는 행동 앞에서 확인을 쓰되 일상 작업에는 쓰지 말라고 한다. 남용하면 사용자가 읽지 않고 누른다.
- API 키 삭제·웹훅 엔드포인트 제거처럼 연쇄 영향이 있는 작업은 이름을 직접 입력하게 하는 등 한 단계 더 확인한다. — Cloudscape는 되돌릴 수 없거나 연쇄 결과가 있는 삭제에 글로 쓴 확인을 요구하는 '추가 확인 삭제'를 정의한다.

접근성에서 걸리는 곳:

- 금액은 통화 기호·소수점까지 텍스트로 읽히게 하고, 표에서 숫자는 오른쪽 정렬
- 상태 배지(성공·실패·대기·환불됨)는 색과 텍스트를 함께 쓴다
- 테스트 모드 표시는 색 띠뿐 아니라 '테스트 모드' 글자로도 보인다
- 환불 확인 대화상자는 포커스를 가두고 기본 포커스를 취소 쪽에 둔다

관련 UI 패턴: 데이터 테이블, 패싯 필터와 정렬, 모달 vs 시트 vs 페이지, 마이크로카피: 버튼·힌트·확인 문구, 알림: 토스트·배너·인라인, 대시보드 설계

참고할 실제 서비스:

- [Stripe Dashboard — 결제 상세 타임라인·환불·분쟁·테스트 모드의 기준](https://stripe.com/payments)
- [Adyen — 대형 가맹점용 결제·리스크 관리 콘솔](https://www.adyen.com)
- [Paddle — 구독·세금을 대행하는 SaaS 결제 관리](https://www.paddle.com)
- [Lemon Squeezy — 디지털 상품 판매자를 위한 단순한 결제 대시보드](https://www.lemonsqueezy.com)
- [토스페이먼츠 — 국내 PG 상점 관리자의 결제·정산 화면](https://www.tosspayments.com)
- [Chargebee — 구독 청구·플랜 변경·청구서 관리](https://www.chargebee.com)
- [Mercury — 스타트업 뱅킹 콘솔의 거래 목록·권한 관리](https://mercury.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Billing](https://www.saasui.design/category/billing)
- [SaaS Interface — Billing & plan](https://saasinterface.com/pages/billing-plan/)
- [Nicelydone — Payments](https://nicelydone.club/examples/apps/categories/payments)
- [Nicelydone — Finance](https://nicelydone.club/examples/apps/categories/finance)

근거 출처:

- [Refund and cancel payments | Stripe Documentation](https://docs.stripe.com/refunds)
- [Respond to disputes | Stripe Documentation](https://docs.stripe.com/disputes/responding)
- [Web Dashboard | Stripe Documentation](https://docs.stripe.com/dashboard/basics)
- [Confirmation Dialogs Can Prevent User Errors (NN/g)](https://www.nngroup.com/articles/confirmation-dialog/)
- [Delete patterns | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/delete/)


## 개발자용 (5개)

### 개발자 콘솔·클라우드 콘솔

Developer / cloud console

서버·DB·배포·도메인 같은 클라우드 자원을 만들고 상태를 보고 지우는 관리 화면이다. 자원 수가 많고 잘못된 삭제·설정이 서비스 장애로 이어지므로, 일관된 자원 관리 패턴(목록·생성·상세·삭제)과 위험도에 맞춘 확인 장치가 핵심이다.

핵심 화면:

- 프로젝트·조직 선택
- 서비스 대시보드(상태·비용 요약)
- 자원 목록
- 자원 생성(한 페이지·여러 단계)
- 자원 상세(설정·로그·지표 탭)
- 환경 변수·비밀값
- API 키·권한(IAM)
- 결제·사용량

핵심 흐름:

- 새 프로젝트 → 템플릿·저장소 연결 → 설정 기본값 확인 → 배포 → 상태 확인
- 자원 목록 → 상세 → 설정 변경 → 재시작·재배포 → 결과 확인
- 자원 삭제 → 연결된 자원 영향 확인 → 이름 입력 확인 → 삭제
- 사용량 경고 → 결제 화면 → 한도·알림 설정

UX 요점과 근거:

- 자원 생성은 필드 수에 따라 한 페이지(2~15개)와 여러 단계(16개 이상 또는 설정 묶음 5개 초과)로 나눈다. — Cloudscape 자원 생성 패턴이 제시하는 구체적 기준이다. 하위 자원은 생성 흐름 안에서 바로 만들 수 있게 하라고도 한다.
- 삭제는 자원이 다른 인프라에 미치는 영향에 따라 즉시 삭제·모달 확인·이름 입력 확인 세 단계로 나눈다. — Cloudscape 삭제 패턴은 실행 중이며 다른 인프라를 깨뜨릴 수 있는 자원, 연관 자원과 함께 지우는 경우에 글로 쓴 확인을 요구한다.
- 서비스 대시보드는 감시·조사·안내 중 무엇을 위한 것인지 정해 위젯을 배치한다. — Cloudscape는 서비스 대시보드의 세 가지 주요 용도로 시스템 상태 감시, 원인 조사와 조치, 새 사용자 안내를 든다.
- 자원 모음은 테이블·카드·분할 보기 중 데이터 성격에 맞게 보여 준다. — Cloudscape는 숫자·텍스트 비교가 많으면 테이블, 이미지가 있는 적은 수의 자원이면 카드, 상세 비교가 필요하면 분할 보기를 권한다.
- SPA 라우팅 뒤에는 새 화면의 제목으로 포커스를 옮긴다. — Primer는 클라이언트 라우팅 후 tabindex="-1"을 써서 포커스를 설정하라고 한다. 콘솔은 대부분 SPA라 이 처리가 빠지기 쉽다.

접근성에서 걸리는 곳:

- 자원 상태(실행 중·중지·오류)를 색·아이콘·텍스트로 함께 표시
- 긴 배포·생성 진행 상황은 상태 메시지로 알리고, 실패 결과는 항상 알린다
- 비밀값 표시·숨기기 토글에 이름과 상태(aria-pressed)를 준다
- 탭으로 나뉜 상세 화면은 ARIA 탭 패턴(화살표로 탭 이동)을 따른다

관련 UI 패턴: 데이터 테이블, 단계형 폼(한 페이지 한 질문), 대시보드 설계, 모달 vs 시트 vs 페이지, 브레드크럼, 커맨드 팔레트(⌘K), 빈 상태

참고할 실제 서비스:

- [Vercel — 저장소 연결부터 배포·미리보기 URL까지 짧은 흐름](https://vercel.com)
- [Railway — 서비스를 캔버스 위 노드로 보여 주는 프로젝트 화면](https://railway.com)
- [Supabase — DB·인증·스토리지를 한 사이드바로 묶은 콘솔](https://supabase.com)
- [Neon — DB 브랜치를 만들고 비교하는 서버리스 Postgres 콘솔](https://neon.com)
- [Cloudflare — 도메인·보안·워커 설정을 다루는 대규모 콘솔](https://www.cloudflare.com)
- [Cloudscape Design System — AWS 콘솔의 자원 관리 패턴 문서](https://cloudscape.design)
- [Google Cloud — 프로젝트 선택기·자원 계층·IAM 화면](https://cloud.google.com)
- [Fly.io — CLI 중심 플랫폼의 웹 대시보드 구성](https://fly.io)
- [Render — 서비스 유형별 생성 마법사와 배포 로그](https://render.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSUI — Developer tools](https://www.saasui.design/category/developer-tools)
- [Nicelydone — Developer tools](https://nicelydone.club/examples/apps/categories/developer-tools)
- [Nicelydone — Web development](https://nicelydone.club/examples/apps/categories/web-development)

근거 출처:

- [Create resource | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/create/)
- [Delete patterns | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/delete/)
- [Service dashboards | Cloudscape Design System](https://cloudscape.design/patterns/general/service-dashboard/)
- [View resources | Cloudscape Design System](https://cloudscape.design/patterns/resource-management/view/)
- [App-like web experiences | Primer](https://primer.style/accessibility/design-guidance/app-like-web-experiences)

### API 문서 사이트

API documentation site

개발자가 API를 처음 연동하고, 나중에 필요한 엔드포인트·파라미터를 찾아 보는 사이트다. 처음 배우는 사람을 위한 안내(튜토리얼·가이드)와 일하는 중에 찾아보는 참고 자료(레퍼런스)를 섞지 않고 나누는 정보구조, 그리고 바로 복사해 실행할 수 있는 코드 예시가 품질을 결정한다.

핵심 화면:

- 시작하기(빠른 시작)
- 가이드·튜토리얼
- API 레퍼런스(엔드포인트별)
- 코드 예시(언어 전환 탭)
- API 탐색기(직접 호출)
- 검색
- 변경 이력(changelog)
- SDK·라이브러리 목록

핵심 흐름:

- 시작하기 → API 키 발급 → 첫 요청 복사·실행 → 응답 확인
- 검색 → 엔드포인트 레퍼런스 → 파라미터 표 → 예시 요청 복사
- 가이드 읽기 → 관련 레퍼런스 링크로 이동 → 다시 가이드로
- 버전 선택 → 변경 이력 확인 → 마이그레이션 가이드

UX 요점과 근거:

- 문서를 튜토리얼·방법 안내(how-to)·레퍼런스·설명 네 종류로 나누고 한 문서에 섞지 않는다. — Diátaxis는 네 종류가 각각 다른 필요에 답하며 다르게 써야 한다고 설명한다. 레퍼런스는 정확하고 완전한 사실을 담되 해석·안내를 섞지 않는다.
- 튜토리얼과 how-to는 행동을, 레퍼런스와 설명은 지식을 다룬다는 점을 기준으로 내비게이션을 나눈다. — Diátaxis 지도는 네 종류를 행동과 지식, 학습과 업무라는 두 축으로 배치한다.
- 코드 예시는 80자 안팎에서 줄을 바꾸고, 생략한 부분은 그 언어의 주석으로 표시한다. — Google 개발자 문서 스타일 가이드는 좁은 브라우저와 인쇄에서도 읽히도록 코드 줄을 80자에서 감싸라고 하며, 생략은 언어별 주석으로 나타내라고 한다.
- 코드 예시의 바꿔야 하는 값(플레이스홀더)은 일관된 형식으로 표시한다. — Google 스타일 가이드는 플레이스홀더 서식을 별도 규칙으로 정해 둔다. 사용자가 그대로 복사해 실행했다가 실패하는 일을 줄인다.
- 검색만으로 충분하다고 보지 말고, 탐색 가능한 목차·내비게이션을 함께 제공한다. — NN/g는 사이트가 검색을 내비게이션보다 우선하면 사용자가 질의를 만들고 약한 검색 품질을 견디는 데 인지 부담을 진다고 한다.

접근성에서 걸리는 곳:

- 코드 블록은 <pre><code>로 두고 언어를 표시하며, 복사 버튼에 '코드 복사' 이름과 완료 알림을 준다
- 언어 전환 탭은 ARIA 탭 패턴을 따르고 선택을 페이지 전체에서 기억한다
- 파라미터 표는 머리 셀과 캡션을 갖춘 실제 표로 만든다
- 구문 강조 색은 배경과 4.5:1 대비를 지킨다

관련 UI 패턴: 사이트 검색과 자동완성, 정보구조 설계(카드 소팅·트리 테스트), 내비게이션 레일·사이드바(적응형 내비), 브레드크럼, 다크 모드와 테마, UX 라이팅 원칙

참고할 실제 서비스:

- [Stripe Docs — 3단 레이아웃(내비·본문·코드)과 실제 키가 들어간 예시](https://docs.stripe.com)
- [Twilio Docs — 언어별 코드 예시와 빠른 시작 흐름](https://www.twilio.com/docs)
- [Plaid Docs — 금융 API의 개념 설명과 레퍼런스 분리](https://plaid.com/docs/)
- [Resend Docs — 짧고 단정한 이메일 API 문서](https://resend.com/docs)
- [GitHub REST API docs — 방대한 엔드포인트를 버전·카테고리로 정리한 레퍼런스](https://docs.github.com/en/rest)
- [Dropbox API Explorer — 문서에서 바로 API를 호출해 보는 탐색기](https://dropbox.github.io/dropbox-api-v2-explorer/)
- [Scalar — OpenAPI 명세로 만드는 인터랙티브 레퍼런스](https://scalar.com)
- [Mintlify — API 레퍼런스와 가이드를 함께 만드는 문서 플랫폼](https://www.mintlify.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Beautiful Docs](https://github.com/matheusfelipeog/beautiful-docs)
- [Nicelydone — Developer APIs](https://nicelydone.club/examples/apps/categories/developer-apis)
- [SaaS Interface — Documentation & support](https://saasinterface.com/pages/documentation-support/)

근거 출처:

- [Start here: Diátaxis in five minutes](https://diataxis.fr/start-here/)
- [Code samples | Google developer documentation style guide](https://developers.google.com/style/code-samples)
- [Search Is Not Enough: Synergy Between Navigation and Search (NN/g)](https://www.nngroup.com/articles/search-not-enough/)

### 코드 편집기·IDE형 웹앱

Code editor / web IDE

브라우저에서 코드를 쓰고 실행·디버깅하는 도구다. 편집기 안에서는 Tab이 들여쓰기에 쓰이므로 키보드 사용자가 빠져나오는 방법이 꼭 필요하고, 오류·경고·중단점 같은 시각 정보를 소리·텍스트로도 전달해야 한다.

핵심 화면:

- 편집기(탭·분할)
- 파일 탐색기 트리
- 명령 팔레트
- 검색·바꾸기
- 터미널
- 문제(오류) 패널
- 디버거
- 미리보기·실행 결과

핵심 흐름:

- 파일 열기(빠른 열기) → 편집 → 저장 → 오류 패널 확인 → 해당 줄로 이동
- 명령 팔레트 → 명령 이름 입력 → 실행
- 터미널에서 실행 → 출력 확인 → 오류 위치 클릭 → 편집기로
- 프로젝트 템플릿 선택 → 브라우저에서 바로 실행 → 공유 링크

UX 요점과 근거:

- 편집기에서 Tab이 들여쓰기로 쓰일 때 포커스를 밖으로 옮기는 전환(Tab trapping 토글)을 제공하고 알려 준다. — VS Code는 Ctrl+M(macOS ⌃⇧M)으로 Tab 동작을 바꿔 다음 Tab이 포커스를 이동하게 하며, 통합 터미널에도 같은 기능이 있다.
- 편집기 컴포넌트가 Tab을 가로챈다면 Esc 다음 Tab처럼 빠져나가는 방법을 두고 어딘가에 명시한다. — CodeMirror는 기본적으로 Tab을 처리하지 않으며, Tab을 바인딩하려면 이런 탈출 수단을 알리라고 권한다.
- 키보드 포커스를 한 컴포넌트 안에 가두지 않는다. — WCAG 2.1.2(A등급) 키보드 함정 없음 기준이다. 포커스가 갇히면 키보드 사용자는 페이지를 더 쓸 수 없다.
- 오류·경고·중단점·접힌 영역 같은 줄 표시를 소리 신호로도 알린다. — VS Code의 접근성 신호(Accessibility Signals)는 현재 줄에 오류·경고·중단점·접힌 영역·인라인 제안이 있는지 알려 준다.
- 호버·알림·코멘트처럼 잠깐 나타나는 내용을 한 글자씩 살펴볼 수 있는 보기로 열게 한다. — VS Code는 Accessible View(Alt+F2)로 호버·알림·코멘트 등을 글자·줄 단위로 읽게 한다.
- 기능이 많을수록 명령 팔레트로 모든 명령을 이름으로 찾게 한다. — NN/g는 복잡한 앱이 다양한 경로를 유연하게 제공해야 한다고 하며(8원칙 중 3번), 숙련자에게 더 빠른 방법을 알려 주라고 한다.

접근성에서 걸리는 곳:

- Tab 탈출 수단(WCAG 2.1.2)
- 스크린리더 최적화 모드 — VS Code는 스크린리더 모드를 별도로 둔다
- 오류·중단점의 소리 신호와 텍스트 대체
- 파일 트리는 트리 뷰 패턴, 편집기 탭은 탭 패턴을 따른다
- 구문 강조 테마의 대비와 고대비 테마 제공

관련 UI 패턴: 커맨드 팔레트(⌘K), 키보드 접근성, 포커스 관리와 포커스 표시, 스크린리더 대응과 시맨틱 마크업, 다크 모드와 테마, 알림: 토스트·배너·인라인

참고할 실제 서비스:

- [VS Code for the Web — 데스크톱 IDE를 브라우저로 옮긴 레이아웃과 접근성 기능](https://vscode.dev)
- [GitHub Codespaces — 저장소에서 바로 클라우드 개발 환경을 여는 흐름](https://github.com/features/codespaces)
- [StackBlitz — 브라우저 안에서 Node 환경을 실행하는 웹 IDE](https://stackblitz.com)
- [CodeSandbox — 템플릿 기반 샌드박스와 공유 미리보기](https://codesandbox.io)
- [Replit — 편집·실행·배포·AI 에이전트를 한 화면에 모은 구성](https://replit.com)
- [CodeMirror — 접근성을 고려한 웹 코드 편집기 컴포넌트](https://codemirror.net)
- [Monaco Editor — VS Code 편집기 핵심을 웹 컴포넌트로 제공](https://microsoft.github.io/monaco-editor/)
- [Zed — 빠른 반응과 공동 편집을 강조한 편집기 UI](https://zed.dev)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Developer tools](https://nicelydone.club/examples/apps/categories/developer-tools)
- [SaaSUI — Developer tools](https://www.saasui.design/category/developer-tools)

근거 출처:

- [Accessibility | Visual Studio Code Docs](https://code.visualstudio.com/docs/configure/accessibility/accessibility)
- [CodeMirror Tab Handling Example](https://codemirror.net/examples/tab/)
- [Understanding SC 2.1.2: No Keyboard Trap | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html)
- [8 Design Guidelines for Complex Applications (NN/g)](https://www.nngroup.com/articles/complex-application-design/)

### 모니터링·로그 뷰어

Monitoring & log viewer

서비스 지표·로그·트레이스·알림을 보고 장애를 찾는 도구다. 평소에는 한눈에 이상 여부를 알려 주고, 장애 때는 시간 범위를 좁히며 로그로 빠르게 파고들게 해야 하며, 대시보드가 무분별하게 늘어나지 않게 관리하는 것도 설계의 일부다.

핵심 화면:

- 서비스 개요 대시보드
- 지표 탐색기(쿼리·차트)
- 로그 스트림·검색
- 트레이스 상세(워터폴)
- 알림 규칙·온콜
- 인시던트 타임라인
- 대시보드 목록·태그

핵심 흐름:

- 알림 수신 → 대시보드에서 이상 지표 확인 → 시간 범위 좁히기 → 관련 로그 → 원인 트레이스
- 로그 검색어 입력 → 필드 필터 → 실시간 스트림 일시정지 → 공유 링크
- 알림 규칙 만들기 → 임계값·기간 → 알림 채널 → 테스트
- 인시던트 선언 → 담당자 배정 → 타임라인 기록 → 사후 분석

UX 요점과 근거:

- 대시보드 구성 전략(사용자 관점 RED, 자원 관점 USE, Four Golden Signals 등)을 하나 정해 문서로 남기고 지킨다. — Grafana 모범 사례는 USE가 기계 상태를, RED가 사용자 경험을 보여 준다고 설명하며, 전략을 정해 쓰고 따르라고 한다.
- 대시보드 무분별 증가(dashboard sprawl)를 막기 위해 복제 대신 원본에 링크하고 변수로 보기를 바꾸며, 주기적으로 정리한다. — Grafana는 '한 가지만 바꾼' 복제가 가장 흔한 sprawl이며, 복제본은 원본의 수정·문서 업데이트를 놓치고 태그 복사는 검색에 거짓 일치를 만든다고 한다.
- 패널마다 목적과 사용법 설명을 붙이고, 단위가 다른 시계열은 좌우 Y축을 나눠 쓴다. — Grafana는 텍스트 패널과 패널 설명(i 아이콘)으로 대시보드 목적·링크·안내를 기록하라고 한다.
- 운영형 대시보드는 계속 바뀌는 데이터에서 허용 범위를 벗어난 값이 바로 눈에 띄게 만든다. — NN/g는 서버 가용성 감시 같은 운영형 대시보드가 시간에 민감한 결정을 돕기 위해 허용할 수 없는 편차를 빠르게 드러내야 한다고 한다.
- 실시간으로 흐르는 로그 줄 알림은 필수 알림으로 다루되, 사용자가 멈추거나 끌 수 있게 한다. — Primer는 GitHub Actions 실행 페이지에 로그 줄이 들어오는 것을 '필수 변경 알림'의 예로 든다. 자동 갱신 정보를 멈추는 기능은 아래 접근성 항목의 WCAG 2.2.2가 요구한다.

접근성에서 걸리는 곳:

- 자동 갱신되는 로그·차트에 일시정지(WCAG 2.2.2 Pause, Stop, Hide)
- 심각도(error·warn·info)를 색과 텍스트로 함께 표시
- 차트 값을 표로도 볼 수 있게 하고 내보내기 제공
- 로그 줄은 고정폭 글꼴과 충분한 줄 간격, 확대 시 가로 스크롤 대신 줄바꿈 옵션

관련 UI 패턴: 대시보드 설계, 데이터 시각화 기본, 데이터 테이블, 패싯 필터와 정렬, 알림: 토스트·배너·인라인, 다크 모드와 테마

참고할 실제 서비스:

- [Grafana — 패널·변수·대시보드 관리 체계와 공개 모범 사례 문서](https://grafana.com)
- [Datadog — 지표·로그·트레이스를 한 시간축으로 잇는 통합 화면](https://www.datadoghq.com)
- [Sentry — 오류 이슈 묶음과 스택 트레이스·브레드크럼 화면](https://sentry.io)
- [Honeycomb — 고차원 이벤트를 쿼리로 쪼개 보는 탐색 UI](https://www.honeycomb.io)
- [Better Stack — 로그·업타임·상태 페이지를 묶은 깔끔한 화면](https://betterstack.com)
- [Axiom — 로그 검색·대시보드의 빠른 쿼리 경험](https://axiom.co)
- [PagerDuty — 온콜·알림 에스컬레이션 흐름](https://www.pagerduty.com)
- [incident.io — 인시던트 선언부터 사후 분석까지 Slack과 잇는 흐름](https://incident.io)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Monitoring](https://nicelydone.club/examples/apps/categories/monitoring)
- [SaaSUI — Dashboard](https://www.saasui.design/pattern/dashboard)
- [SaaSUI — Analytics](https://www.saasui.design/category/analytics)

근거 출처:

- [Grafana dashboard best practices | Grafana documentation](https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/best-practices/)
- [Dashboards: Making Charts and Graphs Easier to Understand (NN/g)](https://www.nngroup.com/articles/dashboards-preattentive/)
- [Accessible notifications and messages | Primer](https://primer.style/accessibility/patterns/accessible-notifications-and-messages)

### CLI와 짝을 이루는 웹 대시보드

Web dashboard paired with a CLI

개발자가 터미널(CLI)에서 배포·로그인·설정을 하고, 웹 대시보드에서 상태·로그·설정을 확인하는 짝 구조다. CLI가 웹으로 보내는 링크와 기기 인증 흐름, 두 화면에서 같은 이름과 상태를 쓰는 일관성, 그리고 색·기호에 기대지 않는 CLI 출력이 핵심이다.

핵심 화면:

- CLI 로그인(기기 코드 입력 페이지)
- 배포·실행 목록
- 실행 상세(로그 스트림)
- 프로젝트 설정(웹)
- 토큰·키 관리
- CLI 설치·시작 안내
- 웹에서 실행할 명령 복사

핵심 흐름:

- CLI login → 브라우저 열림 → 기기 코드 확인·승인 → CLI에 성공 메시지
- CLI deploy → 진행 표시 → 결과 URL 출력 → 웹 대시보드에서 로그 확인
- 웹 설정 변경 → 'CLI에서 이 명령 실행' 안내 → 복사
- CLI 오류 → 도움말 링크 → 웹 문서의 해당 항목

UX 요점과 근거:

- 헤드리스 CLI 로그인은 기기 인증 흐름(device flow)으로, 브라우저에서 코드를 확인·승인하게 한다. — GitHub는 CLI 도구나 Git Credential Manager 같은 헤드리스 앱에 device flow를 쓰라고 안내한다.
- CLI가 상태를 바꿨으면 무엇이 바뀌었는지 알리고, 다음에 실행할 명령을 제안한다. — clig.dev는 '상태를 바꾸면 사용자에게 알려라', '사용자가 실행해야 할 명령을 제안하라', '현재 시스템 상태를 쉽게 보게 하라'를 원칙으로 든다.
- CLI 도움말에서 웹 문서의 해당 페이지·앵커로 바로 링크한다. — clig.dev는 최상위 도움말에 웹사이트·GitHub 링크를 두고, 하위 명령마다 웹 문서의 특정 페이지로 직접 링크하라고 한다.
- 오래 걸리는 작업은 진행을 보여 주되 빠르게 반응을 먼저 돌려준다. — clig.dev는 '빠른 것보다 반응하는 것이 중요하다'와 '오래 걸리면 진행을 보여 줘라'를 원칙으로 든다. 사람과 스크립트를 위해 --json 같은 기계용 출력도 제공한다.
- CLI 출력은 특정 색·글꼴·유니코드 기호·터미널 크기 없이도 이해되게 쓴다. — Primer CLI 접근성 지침은 'Error: Deployment failed. Check your credentials and try again.'처럼 색·기호 없이도 읽히는 문장을 쓰고, 스피너만으로 작업 중임을 알리지 말라고 한다.
- 진행 표시를 다시 그리더라도 실패 메시지는 출력에 남기거나 마지막 요약에 다시 적는다. — Primer는 진행 표시가 덮어써져도 'Error: Upload failed for report.csv.' 같은 오류를 지속되는 최종 요약에 반복하라고 한다.

접근성에서 걸리는 곳:

- CLI 출력은 색 없이도 의미가 통하는 문장(Primer CLI 접근성)
- NO_COLOR 같은 색 끄기 설정과 기계용 출력(--json) 제공
- 기기 코드 입력 페이지는 코드 붙여넣기를 허용하고 자동 포커스·큰 글자로 보여 준다
- 웹 로그 스트림은 일시정지·검색이 되게 한다

관련 UI 패턴: 로그인·회원가입, 로딩 상태: 스켈레톤·스피너·진행률, 에러 메시지 문장 쓰기, 마이크로카피: 버튼·힌트·확인 문구, 알림: 토스트·배너·인라인

참고할 실제 서비스:

- [GitHub CLI — gh auth login 기기 인증과 웹·CLI 명령 이름 일관성](https://cli.github.com)
- [Vercel — vercel 명령 결과 URL과 웹 대시보드 배포 화면 연결](https://vercel.com)
- [Railway — CLI 배포와 웹 캔버스 상태가 같이 바뀌는 구조](https://railway.com)
- [Fly.io — flyctl 중심 사용과 보조 웹 대시보드](https://fly.io)
- [Supabase — 로컬 CLI 개발과 원격 프로젝트 대시보드 연동](https://supabase.com)
- [Stripe CLI — 웹훅 이벤트를 로컬로 전달하고 대시보드와 짝을 이루는 흐름](https://docs.stripe.com/stripe-cli)
- [Wrangler (Cloudflare) — Workers 배포 CLI와 대시보드 설정의 대응](https://developers.cloudflare.com/workers/wrangler/)
- [Netlify — netlify deploy와 배포 미리보기 화면](https://www.netlify.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [Nicelydone — Developer tools](https://nicelydone.club/examples/apps/categories/developer-tools)
- [Nicelydone — Web development](https://nicelydone.club/examples/apps/categories/web-development)

근거 출처:

- [Authorizing OAuth apps (Device flow) | GitHub Docs](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
- [Command Line Interface Guidelines](https://clig.dev/)
- [CLI accessibility | Primer](https://primer.style/accessibility/foundations/cli-accessibility)


## AI 제품 (3개)

### 채팅형 AI 제품

Chat-based AI product

자연어로 묻고 AI가 답하는 대화형 제품이다. 빈 입력창 앞에서 무엇을 할 수 있는지 알려 주는 길잡이, 길고 흐르는 답을 읽기 좋게 나누는 표시 방식, 그리고 답이 틀릴 수 있음을 알리고 출처·재생성·편집으로 사용자가 통제하게 하는 장치가 중심이다.

핵심 화면:

- 새 대화(빈 상태 + 제안 프롬프트)
- 대화 화면(스트리밍 답변)
- 입력창(첨부·모드·도구 선택)
- 대화 목록·검색
- 출처·인용 패널
- 공유·내보내기
- 메모리·개인화 설정
- 요금·사용량

핵심 흐름:

- 새 대화 → 제안 프롬프트 선택 또는 입력 → 스트리밍 답변 → 후속 질문
- 답변 → 출처 확인 → 복사·공유
- 답변 마음에 안 듦 → 재생성 또는 프롬프트 수정 → 비교
- 파일 첨부 → 질문 → 답변 → 피드백(좋아요·싫어요)

UX 요점과 근거:

- 빈 대화 화면에 무엇을 할 수 있는지 알려 주는 안내 메시지와 제안 프롬프트를 두고, 제안은 텍스트가 아닌 버튼으로 만든다. — NN/g 사이트 AI 챗봇 10원칙 중 3·4번이다. 같은 연구진은 사용자가 제안 프롬프트를 자리가 맞지 않거나 쓸모없어 보이면 무시한다고 보고한다.
- 답변은 짧고 스캔하기 쉽게 시작하고, 자세한 내용은 펼쳐 보게 한다. — NN/g는 9명이 8개 사이트 챗봇을 쓴 연구에서 참가자가 챗봇을 검색창처럼 다뤄 짧게 입력하고 빠르고 스캔하기 쉬운 답을 원했다며 '더 긴 답이 더 좋은 답은 아니었다'고 정리한다.
- 답변이 끝날 때 사용자를 답변 맨 끝으로 자동 스크롤하지 않는다. — NN/g 사이트 AI 챗봇 원칙 7번이다. 사용자는 답의 처음부터 읽어야 한다.
- 편집·실행 취소·재시도·조정 버튼을 생성 결과 가까이에 둔다. — Apple HIG 생성형 AI 지침은 생성 결과를 쉽게 다듬거나 되돌리게 하고 사용자의 수정이 반영됐음을 알리라고 한다.
- '처리 중…' 대신 실제로 무엇을 하고 있는지 구체적으로 알린다. — Apple HIG는 생성 중 'Processing…' 대신 실제 진행을 설명하는 메시지가 더 도움이 된다고 한다.
- 그럴듯하지만 틀린 답(환각)에 대비해 출처를 보여 주고 불확실성을 전달한다. — NN/g는 환각이 사용자 불신을 만든다며, 출처 표시와 예측 근거 예시 보여 주기를 불확실성을 전달하는 UI 방법으로 든다.
- 처음 만날 때·대화 중·AI가 틀렸을 때·시간이 지나면서의 네 단계별로 행동 원칙을 점검한다. — Microsoft HAX Toolkit은 20년 넘는 연구를 18개 지침으로 정리하고, 이를 이 네 시점으로 나눠 예시와 패턴을 제공한다.

접근성에서 걸리는 곳:

- 스트리밍 답변은 토큰마다 읽히지 않게 하고, 완료 시점에 한 번 알리거나 사용자가 읽기 시작할 때까지 기다린다
- 대화 영역에 제목 구조를 넣어 스크린리더가 질문·답변 단위로 이동하게 한다(Primer Copilot 접근성 지침)
- 생각 중·생성 중 애니메이션은 모션 감소 설정을 따른다
- 음성 입력 옵션을 제공한다(NN/g 사이트 AI 챗봇 원칙 10)

관련 UI 패턴: 채팅 UI와 프롬프트 입력, 스트리밍 응답과 진행 표시, 프롬프트 길잡이: 제안·템플릿·후속 질문, 출처 표시와 인용, AI 신뢰 장치: 고지·주의 문구·워터마크, AI 피드백 수집, AI 튜너: 모드·파라미터·첨부·커넥터, 생성 결과 편집·변형

참고할 실제 서비스:

- [ChatGPT — 대화형 AI의 기본 레이아웃 — 사이드바 대화 목록과 하단 입력창](https://chatgpt.com)
- [Claude — 긴 문서·코드를 옆 창에 띄우는 아티팩트 구조와 프로젝트](https://claude.ai)
- [Perplexity — 답변 위에 출처를 먼저 보여 주는 검색형 AI](https://www.perplexity.ai)
- [Gemini — Google 서비스와 연결된 답변·확장 기능](https://gemini.google.com)
- [Microsoft Copilot — 소비자용 AI 비서의 대화·이미지 생성 통합](https://copilot.microsoft.com)
- [Kimi — 긴 문맥 처리를 내세운 중국 대화형 AI](https://www.kimi.com)
- [뤼튼 (wrtn) — 국내 사용자용 AI 서비스와 목적별 도구 모음](https://wrtn.ai)
- [Character.AI — 캐릭터별 대화와 페르소나 표현](https://character.ai)

이 유형의 화면을 더 볼 수 있는 곳:

- [Shape of AI — Examples](https://www.shapeof.ai/examples)
- [aiverse](https://www.aiverse.design)
- [SaaSUI — Chat bot](https://www.saasui.design/category/chat-bot)
- [Nicelydone — Artificial Intelligence](https://nicelydone.club/examples/apps/categories/artificial-intelligence)

근거 출처:

- [10 Guidelines for Designing Your Site’s AI Chatbots (NN/g)](https://www.nngroup.com/articles/ai-chatbots-design-guidelines/)
- [Less Chat, More Answer: Site AI Chatbots Need to Get to the Point (NN/g)](https://www.nngroup.com/articles/less-chat-more-answer/)
- [Generative AI | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [AI Hallucinations: What Designers Need to Know (NN/g)](https://www.nngroup.com/articles/ai-hallucinations/)
- [Guidelines for Human-AI Interaction | Microsoft HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/)

### AI 에이전트 작업 화면

AI agent workspace

AI가 목표를 받아 여러 단계를 스스로 계획·실행하는 동안 사용자가 진행을 지켜보고 개입하는 화면이다. 실행 전에 계획을 보여 주고, 실행 중에는 무엇을 하고 있는지 드러내며, 되돌릴 수 없는 행동 앞에서는 멈춰 확인을 받는 것이 신뢰의 조건이다.

핵심 화면:

- 작업 지시 입력(목표·범위·첨부)
- 행동 계획 검토
- 실행 중 화면(단계 목록·추론 과정 표시)
- 브라우저·코드 실행 미리보기
- 확인 요청(승인·거절)
- 결과물·변경 사항 검토(diff)
- 작업 기록·재실행
- 비용·사용량

핵심 흐름:

- 목표 입력 → 명확화 질문 응답 → 계획 검토·수정 → 실행 시작
- 실행 중 → 단계 진행 확인 → 일시정지·지시 추가 → 재개
- 결제·전송 같은 위험 행동 → 확인 요청 → 승인 → 계속
- 완료 → 결과물·변경 검토 → 수락 또는 일부 되돌리기

UX 요점과 근거:

- 실행 전에 AI가 할 단계를 계획으로 보여 주고, 위험하거나 비용이 큰 작업은 사용자 확인 뒤에 시작한다. — Shape of AI는 계획을 참고용으로만 보여 주는 '조언형'과 진행 전 사용자 확인을 요구하는 '계약형'을 구분하고, Replit·Devin 같은 코딩 도구를 계약형 예로 든다.
- AI가 어떤 계획을 세우고 어떤 도구·코드를 썼는지 접을 수 있는 상자로 보여 준다. — Shape of AI의 Stream of Thought 패턴은 세부를 기본으로 숨기고 클릭하면 실시간 또는 완료 후 논리를 보여 주는 경계 상자 형태가 거의 보편적이라고 설명한다.
- 중지(작업 버림)와 일시정지(진행 유지)를 구분해 제공한다. — Shape of AI Controls 패턴은 정지는 진행을 잃고, 일시정지는 진행을 잃지 않는다며 Replit·Cursor 같은 AI IDE의 긴 작업을 예로 든다.
- 되돌릴 수 없거나 문제가 될 수 있는 행동 전에는 결과를 따져 보고 허락을 받는다. 위험이 낮은 단순 작업까지 확인하지는 않는다. — Shape of AI Verification 패턴은 AI가 사용자 대신 행동할 때 먼저 확인을 받으라고 하면서도, 검색 같은 저위험 작업에 확인을 붙이면 마찰과 낭비만 커진다고 경고한다.
- 시작 전에 모호한 요구를 되묻는다. — NN/g가 ChatGPT 에이전트에 점심 장소 예약을 맡긴 관찰에서, 에이전트는 명확화 질문 없이 바로 시작해 6분간 10번 검색하고 96개 출처를 썼다.
- 익숙한 작업은 익숙한 GUI 패턴(목록·장바구니 등)을 그대로 빌려 보여 준다. — NN/g의 Qwen 에이전트 연구에서 참가자 6명 중 5명은 먼저 기존 배달 앱을 찾았고, 배달 앱 관례를 따른 에이전트 화면을 보고 '이제 어디인지 알겠다'고 반응했다.
- 실행 전 예상 비용(크레딧·시간)을 보여 준다. — Shape of AI Cost estimates 패턴은 실행 전에 프롬프트·파라미터·모델 조합의 상대 비용을 알려 주라고 한다.

접근성에서 걸리는 곳:

- 단계 목록은 순서 있는 목록으로 두고, 단계 완료·확인 요청만 라이브 영역으로 알린다
- 확인 요청은 포커스를 받아 바로 응답할 수 있게 하되 시간 제한을 두지 않는다
- 실행 미리보기(스크린샷·영상)에는 단계 설명 텍스트를 함께 준다
- 긴 작업 완료 알림은 화면 밖에서도 받을 수 있게(소리·알림) 한다

관련 UI 패턴: 에이전트 진행 표시와 행동 계획, 스트리밍 응답과 진행 표시, AI 튜너: 모드·파라미터·첨부·커넥터, 실행 취소(Undo) 우선 설계, AI 신뢰 장치: 고지·주의 문구·워터마크, 응답 시간 3가지 한계

참고할 실제 서비스:

- [Cursor — 에이전트가 코드베이스를 고치고 diff로 검토받는 흐름](https://cursor.com)
- [Devin — 작업 계획·셸·브라우저를 한 화면에 보여 주는 코딩 에이전트](https://devin.ai)
- [Replit — 앱 생성 에이전트의 계획 확인과 체크포인트 되돌리기](https://replit.com)
- [Manus — 답을 넘어 작업을 실행하는 범용 에이전트의 진행 표시](https://manus.im)
- [GitHub Copilot — 이슈를 맡겨 PR로 결과를 받는 비동기 에이전트](https://github.com/features/copilot)
- [v0 — 프롬프트로 UI를 만들고 미리보기·코드를 오가는 구조](https://v0.app)
- [Lovable — 대화로 앱을 만들며 버전을 되돌리는 흐름](https://lovable.dev)
- [Bolt — 브라우저 안에서 앱을 생성·실행하는 에이전트형 빌더](https://bolt.new)

이 유형의 화면을 더 볼 수 있는 곳:

- [Shape of AI — Examples](https://www.shapeof.ai/examples)
- [aiverse](https://www.aiverse.design)
- [Nicelydone — Artificial Intelligence](https://nicelydone.club/examples/apps/categories/artificial-intelligence)
- [SaaSUI — Gen AI](https://www.saasui.design/category/gen-ai)

근거 출처:

- [Action plan | Shape of AI](https://www.shapeof.ai/patterns/action-plan)
- [Stream of Thought | Shape of AI](https://www.shapeof.ai/patterns/stream-of-thought)
- [Controls | Shape of AI](https://www.shapeof.ai/patterns/controls)
- [Verification | Shape of AI](https://www.shapeof.ai/patterns/verification)
- [Initial Impressions of ChatGPT’s Agent: Successful, Shaky, and Slow (NN/g)](https://www.nngroup.com/articles/impressions-chatgpt-agent/)
- [Designing AI Agents: 4 Lessons from China’s Qwen Agent (NN/g)](https://www.nngroup.com/articles/designing-ai-agents/)
- [Cost estimates | Shape of AI](https://www.shapeof.ai/patterns/cost-estimates)

### 생성형 이미지·영상 도구

Generative image & video tool

프롬프트·참고 이미지·파라미터로 이미지나 영상을 만들고 다듬는 도구다. 사용자는 구상 → 생성 → 다듬기 → 내보내기 단계를 반복하므로, 여러 결과를 나란히 비교하고 일부만 고치며 스타일을 재사용하는 장치와, 생성물임을 알리는 표시가 핵심이다.

핵심 화면:

- 프롬프트 입력(참고 이미지·스타일)
- 결과 그리드(여러 변형)
- 파라미터 패널(비율·스타일·시드)
- 부분 수정(인페인팅) 편집기
- 갤러리·기록
- 업스케일·내보내기
- 스타일 프리셋
- 크레딧·요금

핵심 흐름:

- 프롬프트 입력 → 변형 4장 생성 → 하나 골라 변형 반복
- 결과 선택 → 영역 지정 → 부분 재생성 → 비교
- 스타일 프리셋 선택 → 생성 → 마음에 든 설정 저장
- 최종본 → 업스케일 → 워터마크·메타데이터 포함 내보내기

UX 요점과 근거:

- 정의 → 탐색 → 다듬기 → 내보내기 네 단계를 각각 지원하도록 화면을 나눈다. — NN/g 맥락 조사 9회(참가자 전원이 Midjourney 선택)에서 사용자들은 이 네 단계를 거쳤고, 목표는 영감 수집형과 결과물 제작형으로 나뉘었다.
- 한 번에 여러 변형을 보여 주고 비교하게 한다. — Shape of AI는 생성형 AI가 확률적이라 결과에 늘 무작위성이 있으므로, 변형을 제공해 프롬프트에 대한 여러 해석을 비교하게 하라고 한다.
- 전체를 다시 만들지 않고 선택한 부분만 고치게 한다(인페인팅). — Shape of AI는 인페인팅이 AI와의 협업을 더 예측 가능하고 통제 가능하게 하며 재작업을 줄인다고 설명한다.
- 스타일 프리셋으로 시작점을 주고, 깊은 파라미터 조정은 그 다음 단계로 둔다. — Shape of AI는 프리셋 갤러리가 처음 쓰는 사람을 더 깊은 맞춤 설정으로 이끄는 출발점이 된다며 Midjourney·Krea·Leonardo를 예로 든다.
- 파라미터는 프롬프트 속 명령어 대신 보이는 컨트롤로도 제공한다. — Shape of AI는 초기 파라미터가 Midjourney의 --v 4, --no dogs 같은 프롬프트 내 플래그였다고 설명한다. 보이는 컨트롤이 있어야 초보자도 찾는다.
- 생성물에 워터마크·메타데이터를 붙여 사람이 만든 콘텐츠와 구별하게 한다. — Shape of AI는 워터마크가 소비자에게는 넘쳐나는 콘텐츠를 판단할 근거를, 창작자에게는 복제·위조에 대한 보호를 준다고 설명한다.
- 요청이 막히거나 원치 않는 결과가 나오면 어떻게 고치면 되는지 안내한다. — Apple HIG 생성형 AI 지침은 차단된 요청에 다음에 더 잘 되는 방법을 코칭하라고 하며 Image Playground를 예로 든다.

접근성에서 걸리는 곳:

- 결과 그리드 각 이미지에 프롬프트 기반 대체 텍스트를 자동으로 붙이고 수정하게 한다
- 영역 지정(인페인팅)에 브러시 드래그 외 사각형·자동 선택 대안을 둔다(WCAG 2.5.7)
- 생성 진행률은 퍼센트 텍스트로도 제공한다
- 영상 결과물 자동 재생은 끄고, 모션 감소 설정을 따른다

관련 UI 패턴: 생성 결과 편집·변형, AI 튜너: 모드·파라미터·첨부·커넥터, AI 신뢰 장치: 고지·주의 문구·워터마크, 프롬프트 길잡이: 제안·템플릿·후속 질문, 로딩 상태: 스켈레톤·스피너·진행률, 카드 UI

참고할 실제 서비스:

- [Midjourney — 변형 그리드·업스케일·스타일 참조의 원형](https://www.midjourney.com)
- [Runway — 영상 생성·편집 도구를 타임라인과 함께 제공](https://runwayml.com)
- [Krea — 이미지·영상 생성과 편집·업스케일을 한 곳에서 하는 도구 묶음](https://www.krea.ai)
- [Ideogram — 이미지 안 글자 표현에 강한 생성기와 스타일 선택](https://ideogram.ai)
- [Adobe Firefly — 이미지·영상 생성을 한 곳에 모은 Adobe의 생성 스튜디오, 기존 디자인 도구와의 연결](https://firefly.adobe.com)
- [Pika — 짧은 영상 생성과 효과 프리셋](https://pika.art)
- [Luma AI — 영상·이미지 생성 모델과 작업 에이전트를 함께 제공하는 화면 구성](https://lumalabs.ai)
- [ElevenLabs — 음성 생성에서 목소리 프리셋·파라미터 슬라이더](https://elevenlabs.io)

이 유형의 화면을 더 볼 수 있는 곳:

- [Shape of AI — Examples](https://www.shapeof.ai/examples)
- [aiverse](https://www.aiverse.design)
- [SaaSUI — Gen AI](https://www.saasui.design/category/gen-ai)
- [Nicelydone — Artificial Intelligence](https://nicelydone.club/examples/apps/categories/artificial-intelligence)

근거 출처:

- [The 4 Stages of AI Image Generation: An Experience Map (NN/g)](https://www.nngroup.com/articles/ai-imagegen-stages/)
- [Variations | Shape of AI](https://www.shapeof.ai/patterns/variations)
- [Inpainting | Shape of AI](https://www.shapeof.ai/patterns/inpainting)
- [Preset styles | Shape of AI](https://www.shapeof.ai/patterns/preset-styles)
- [Parameters | Shape of AI](https://www.shapeof.ai/patterns/parameters)
- [Watermark | Shape of AI](https://www.shapeof.ai/patterns/watermark)
- [Generative AI | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/generative-ai)


## 웹사이트 유형 (12개)

### SaaS 랜딩 페이지

SaaS landing page

처음 온 방문자에게 제품이 무엇이고 누구를 위한 것인지 몇 초 안에 알리고, 가입·데모 같은 다음 행동으로 이끄는 페이지다. B2B라면 여러 사람이 긴 기간에 걸쳐 결정하므로, 화려한 연출보다 실제 제품 화면·가격·연동 정보처럼 판단 근거가 되는 내용을 먼저 보여 주는 것이 중요하다.

핵심 화면:

- 히어로(한 줄 가치 제안 + 제품 화면 + CTA)
- 고객 로고·추천사
- 기능 소개 섹션
- 사용 사례·대상별 섹션
- 연동(integrations)
- 가격 요약·가격 페이지 링크
- FAQ
- 푸터(문서·보안·회사 정보)

핵심 흐름:

- 첫 화면 → 가치 제안 이해 → 제품 화면 확인 → 무료로 시작
- 기능 섹션 스크롤 → 관심 기능 상세 → 데모 요청
- 가격 링크 → 플랜 비교 → 가입
- 보안·연동 정보 확인 → 팀에 공유(링크)

UX 요점과 근거:

- 첫 화면에서 '누구이며 무엇을 하는지'를 말하고, 로고에 더해 홈으로 가는 명시적 링크를 모든 페이지에 둔다. — NN/g 홈페이지 5원칙 중 1·2번이다. 사용자는 내부 페이지로 들어왔다가 길을 잃으면 홈페이지로 돌아와 방향을 잡는다.
- 추상적인 설명 대신 실제 콘텐츠·제품 예시로 무엇을 할 수 있는지 보여 준다. — NN/g 홈페이지 원칙 3번(예시로 콘텐츠 드러내기)이다. 원칙 5번은 홈페이지를 단순하게 유지하라고 한다.
- B2B 제품은 결정권자와 실제 사용자를 함께 고려해 연동 세부·대표 가격을 공개한다. — NN/g는 B2B 사이트가 긴 구매 주기 동안 최종 사용자와 결정권자 모두에게 맞는 콘텐츠, 분명한 연동 정보, 복잡한 경우에도 대표 가격을 담아야 한다고 정리한다.
- 가격을 숨기고 '영업팀 문의'만 두지 않는다. — NN/g 연구에서 비즈니스 고객은 가격을 가장 필요한 정보로 꼽았고, 가격이 없는 사이트를 떠나는 모습이 반복 관찰됐다.
- 주요 CTA는 화면마다 하나로 두고, 보조 CTA(데모 요청 등)는 시각적으로 낮춘다. — 한 화면에 같은 무게의 버튼이 여럿이면 다음 행동을 고르기 어렵다 (업계 관행)

접근성에서 걸리는 곳:

- 히어로 배경 영상·애니메이션은 자동 재생을 멈출 수 있게 하고 모션 감소 설정을 따른다(WCAG 2.2.2)
- 제품 스크린샷에 무엇을 보여 주는지 대체 텍스트를 쓴다
- 고객 로고 줄은 장식이 아니라면 회사 이름을 대체 텍스트로 준다
- 배경 그라디언트 위 텍스트도 4.5:1 대비를 지킨다

관련 UI 패턴: 랜딩 페이지 구조, CTA 설계, 소셜 프루프, 시각적 위계, F 패턴·텍스트 스캔 패턴, Z 패턴 레이아웃, 모션 감소 대응

참고할 실제 서비스:

- [Linear — 어두운 배경과 실제 제품 화면을 중심에 둔 SaaS 랜딩의 대표작](https://linear.app)
- [Vercel — 개발자 대상 가치 제안과 고객 사례 배치](https://vercel.com)
- [Stripe — 그라디언트 히어로와 제품군을 정리한 메가 메뉴](https://stripe.com)
- [Raycast — 제품 동작을 짧은 애니메이션으로 보여 주는 기능 섹션](https://www.raycast.com)
- [Supabase — 개발자 친화 문구와 코드 예시를 섞은 랜딩](https://supabase.com)
- [Resend — 단정한 타이포그래피 중심의 API 제품 랜딩](https://resend.com)
- [Clerk — UI 컴포넌트를 히어로에서 직접 보여 주는 방식](https://clerk.com)
- [Attio — 제품 UI 조각을 섹션마다 배치한 B2B 랜딩](https://attio.com)
- [Cursor — 제품 시연 영상과 사용자 추천사를 앞세운 구성](https://cursor.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Landing Page](https://saaslandingpage.com)
- [SaaSFrame — Landing page](https://www.saasframe.io/categories/landing-page)
- [SaaS Pages](https://saaspages.xyz)
- [One Page Love](https://onepagelove.com)

근거 출처:

- [Homepage Design: 5 Fundamental Principles (NN/g)](https://www.nngroup.com/articles/homepage-design-principles/)
- [B2B vs. B2C Websites: Key UX Differences (NN/g)](https://www.nngroup.com/articles/b2b-vs-b2c/)
- [State the Price to Give B2B Sites a Competitive Advantage (NN/g)](https://www.nngroup.com/articles/show-price/)

### 가격 페이지

Pricing page

플랜별 가격과 차이를 비교해 고르게 하는 페이지다. 사용자가 기대하는 배치(무료는 왼쪽, 인기 플랜은 가운데, 엔터프라이즈는 오른쪽)를 따르고, 차이를 분명히 보여 주며, 결제 주기·세금·추가 비용을 숨기지 않는 것이 핵심이다.

핵심 화면:

- 플랜 카드(가격·핵심 차이·CTA)
- 월간·연간 전환 토글
- 기능 비교표
- 추가 옵션·사용량 계산기
- 엔터프라이즈 문의
- FAQ(결제·환불·해지)
- 고객 로고·보안 인증

핵심 흐름:

- 가격 페이지 → 결제 주기 선택 → 플랜 비교 → 시작하기
- 비교표 펼치기 → 차이만 보기 → 플랜 선택
- 사용량 입력(좌석 수·트래픽) → 예상 금액 확인
- 엔터프라이즈 → 문의 폼 → 영업 연락

UX 요점과 근거:

- 무료 플랜은 왼쪽, 표준·인기 플랜은 가운데, 엔터프라이즈는 오른쪽이나 별도 탭에 둔다. — Smashing Magazine 분석은 사용자들이 무료 플랜을 왼쪽, 엔터프라이즈를 오른쪽이나 별도 탭, '가장 인기' 플랜을 가운데에서 찾을 것으로 기대한다고 정리한다.
- 플랜 카드에는 차이를 만드는 몇 가지 기능만 두고, 전체 기능 비교표는 아래로 내린다. — Smashing은 Contentful처럼 상단에 세 플랜과 핵심 차이만 보여 주고 전체 비교표는 그 아래에 두는 사례를 들며, 모든 기능을 강조하려다 플랜이 비슷해 보이게 되는 문제를 지적한다.
- 플랜이 5개 이하라면 미리 고정된 비교표를 쓰고, 긴 표는 머리 행을 고정하거나 '차이만 보기'를 제공한다. — NN/g는 5개 이하 선택지에는 정적 비교표가 잘 맞고 멤버십 등급·가격 패키지가 대표 사례라고 하며, Best Buy의 '차이 강조' 스위치를 좋은 예로 든다.
- 복잡한 가격이라도 대표적인 시나리오의 가격을 보여 준다. — NN/g는 B2B 가격이 복잡하더라도 현실적인 시나리오의 대표 가격을 보여 줘야 한다고 한다.
- 가격을 '문의하세요' 뒤에 숨기지 않는다. — NN/g는 사용자가 판매 담당자와 대화하기보다 스스로 정보를 찾기를 선호한다며, 가격 문의를 기대하지 말라고 한다.
- 연간 결제가 기본이면 그 사실과 월 환산 기준을 분명히 적고, 세금·추가 요금을 결제 전에 보여 준다. — Smashing은 Notion이 연간 결제를 기본으로 보여 주고 가입 시 월간으로 바꾸게 하는 사례를 든다.

접근성에서 걸리는 곳:

- 월간·연간 토글은 현재 선택이 텍스트로 드러나는 라디오 그룹·세그먼트로 만들고, 바뀐 가격을 상태 메시지로 알린다
- 비교표의 체크 아이콘에 '포함'·'미포함' 텍스트를 준다
- 추천 플랜 강조를 색 테두리뿐 아니라 '가장 인기' 텍스트로도 표시
- 가격 숫자와 통화·주기('월 10달러, 연간 결제')가 함께 읽히게 한다

관련 UI 패턴: 가격표, CTA 설계, 다크 패턴: 가짜 긴급성·희소성·숨은 비용, 다크 패턴: 해지 방해·숨은 구독, 소셜 프루프, 데이터 테이블

참고할 실제 서비스:

- [Linear — Pricing — 플랜 카드와 상세 비교표를 깔끔하게 분리](https://linear.app/pricing)
- [Notion — Pricing — 연간 기본 표시와 역할별 플랜 설명](https://www.notion.com/pricing)
- [Stripe — Pricing — 사용량 기반 수수료를 단순한 문장으로 제시](https://stripe.com/pricing)
- [Vercel — Pricing — 사용량·좌석 혼합 가격과 FAQ](https://vercel.com/pricing)
- [Figma — Pricing — 좌석 유형별 가격과 교육용 플랜 안내](https://www.figma.com/pricing/)
- [Fathom Analytics — Pricing — 페이지뷰 하나만으로 가격이 정해지는 단순 구조](https://usefathom.com/pricing)
- [Basecamp — Pricing — 플랜 수를 최소로 줄인 가격 페이지](https://basecamp.com/pricing)
- [Slack — Pricing — 플랜별 기능 차이를 비교표로 정리](https://slack.com/pricing)

이 유형의 화면을 더 볼 수 있는 곳:

- [Pricing Pages](https://www.pricingpages.design)
- [SaaSFrame — Pricing page](https://www.saasframe.io/categories/pricing-page)
- [SaaS Interface — Pricing](https://saasinterface.com/pages/pricing/)
- [SaaSUI — Pricing](https://www.saasui.design/pattern/pricing)

근거 출처:

- [Designing Effective Pricing Plans UX (Smashing Magazine)](https://www.smashingmagazine.com/2022/07/designing-better-pricing-page/)
- [Comparison Tables for Products, Services, and Features (NN/g)](https://www.nngroup.com/articles/comparison-tables/)
- [B2B vs. B2C Websites: Key UX Differences (NN/g)](https://www.nngroup.com/articles/b2b-vs-b2c/)
- [State the Price to Give B2B Sites a Competitive Advantage (NN/g)](https://www.nngroup.com/articles/show-price/)

### 기업 소개 사이트

Corporate / about-us site

회사가 누구이고 무엇을 하며 어떤 가치를 지키는지 알리는 사이트로, 고객·구직자·투자자·기자가 각자 다른 목적으로 찾아온다. 사용자는 회사 자료를 제3자 리뷰와 비교해 판단하므로, 마케팅 문구보다 분명하고 투명한 사실과 대상별로 정리된 정보가 중요하다.

핵심 화면:

- 회사 소개(미션·연혁·리더십)
- 제품·사업 개요
- 보도자료·뉴스룸
- 투자자 정보(IR)
- 지속가능성·사회공헌
- 채용 링크
- 연락처·오시는 길
- 브랜드 자료(로고·가이드)

핵심 흐름:

- 회사 소개 → 요약 읽기 → 리더십·연혁
- 기자: 뉴스룸 → 최신 보도자료 → 홍보 담당자 연락처
- 투자자: IR → 실적 요약 → 공시 자료 다운로드
- 구직자: 소개 → 문화·가치 → 채용 사이트

UX 요점과 근거:

- 회사 소개 첫머리에 무엇을 하는 회사인지 짧은 요약을 둔다. — NN/g는 'About Us' 상위 페이지에서 회사 이야기를 요약해 들려주라고 한다. 신뢰가 생긴 사람이 조직과 사이트에 더 열린 태도를 보인다.
- 분명하고 진솔하며 투명하게 쓴다. — NN/g 연구에서 사용자들은 회사 자료를 제3자 리뷰와 비교해 회사에 대한 판단을 내리고, 그 판단으로 거래나 지원 여부를 정했다.
- 보도자료 영역에는 홍보 담당자 이름과 전화번호를 바로 찾을 수 있게 둔다. — NN/g 기자 대상 연구 3건에서 기자들은 마감에 쫓기며 검색을 많이 쓰고, 홍보 담당자 연락처가 없는 사이트에 짜증을 냈다.
- IR 페이지는 개인 투자자를 위한 간단한 재무 요약과 회사의 투자 관점 설명을 담는다. — NN/g는 개인 투자자가 지나치게 복잡한 IR 사이트에 위축되며, 개인·기관 투자자 모두 회사 자신의 이야기와 투자 비전을 원한다고 한다.
- IR·PR·채용·회사 소개를 대상별 영역으로 나눠 상단 내비게이션에서 바로 가게 한다. — NN/g는 IR을 PR·채용·회사 소개와 함께 기업 사이트의 '4대 표준 구성 요소'로 본다.

접근성에서 걸리는 곳:

- 보도자료·IR PDF는 태그된 접근 가능한 PDF로 내거나 HTML 본문을 함께 제공한다
- 연혁 타임라인은 시각 장식과 별도로 순서 있는 목록 구조를 갖춘다
- 리더십 사진에 이름·직책을 대체 텍스트로 준다
- 스크롤 연출이 있으면 모션 감소 설정을 따른다

관련 UI 패턴: 정보구조 설계(카드 소팅·트리 테스트), 메가 메뉴, 시각적 위계, 소셜 프루프, F 패턴·텍스트 스캔 패턴

참고할 실제 서비스:

- [LEGO — About us — 브랜드 이야기·책임 경영·뉴스를 대상별로 나눈 구조](https://www.lego.com/en-us/aboutus)
- [Nike — About — 기업 소개와 IR·임팩트 보고서 연결](https://about.nike.com/)
- [Apple Newsroom — 보도자료·이미지 자료를 깔끔하게 정리한 뉴스룸](https://www.apple.com/newsroom/)
- [우아한형제들 — 회사 소개와 문화·채용을 함께 보여 주는 국내 사례](https://www.woowahan.com/)
- [Basecamp — About — 짧고 솔직한 문장으로 쓴 회사 소개](https://basecamp.com/about)
- [GitLab Handbook — 회사 운영 방식을 공개 문서로 둔 투명성의 극단적 사례](https://handbook.gitlab.com)
- [Wikimedia Foundation — 비영리 단체의 미션·재무·보고서 구성](https://wikimediafoundation.org/)
- [IBM Design — 기업 디자인 조직의 원칙·자료 소개](https://www.ibm.com/design/)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — About page](https://www.saasframe.io/categories/about-page)
- [SiteInspire](https://www.siteinspire.com/)

근거 출처:

- [Great Summaries on ‘About Us’ Pages Engage Users and Build Trust (NN/g)](https://www.nngroup.com/articles/about-us-summaries/)
- ['About Us' Information on Corporate Websites (NN/g)](https://www.nngroup.com/articles/about-us-information-on-websites/)
- [Press Area Usability (NN/g)](https://www.nngroup.com/articles/press-area-usability/)
- [Investor Relations (IR) on Corporate Websites (NN/g)](https://www.nngroup.com/articles/investor-relations-ir/)

### 포트폴리오

Portfolio site

개인이나 스튜디오가 작업을 보여 주고 일을 얻기 위한 사이트다. 읽는 사람(채용 담당자·고객)은 바쁘고 빠르게 스캔하므로, 개성 있는 연출보다 '이 사람이 무엇을 잘하고 어떤 역할을 했는가'가 몇 초 안에 드러나는 구성과 빠른 로딩이 중요하다.

핵심 화면:

- 첫 화면(이름·전문 분야 한 줄)
- 작업 목록(썸네일 그리드)
- 프로젝트 상세(케이스 스터디)
- 소개·이력
- 연락처
- 이력서 다운로드

핵심 흐름:

- 첫 화면 → 전문 분야 파악 → 대표 작업 2~3개 열람 → 연락
- 프로젝트 상세 → 역할·과정·결과 스캔 → 다음 프로젝트
- 소개 → 이력서 다운로드

UX 요점과 근거:

- 포트폴리오는 무엇을 전문으로 하고 어떤 강점·과정을 가졌는지 보여 주도록 구성한다. — NN/g는 'designer'라는 말이 넓은 역할을 뜻하므로, 포트폴리오가 주인의 전문 분야·강점·과정을 보여 줘야 한다고 설명한다.
- 프로젝트마다 내 역할과 직접 맡은 부분, 함께 일한 팀을 분명히 적는다. — NN/g의 UX 리서처 포트폴리오 10가지 권고에 포함된 내용이다. 채용 담당자는 결국 이 사람이 더할 가치를 판단한다.
- 빠르게 스캔하는 독자를 전제로, 프로젝트마다 가장 의미 있는 발견이나 결과 한두 가지를 앞에 둔다. — NN/g는 온라인 주의 지속 시간이 짧으므로 스캔하는 독자가 '왜 중요한가'에 바로 답을 얻게 쓰라고 한다.
- 맥락을 모르는 독자를 위해 쉬운 말로 프로젝트 배경을 설명한다. — NN/g는 대부분의 독자가 작업 맥락을 모르므로 포트폴리오에서 평이한 언어가 특히 중요하다고 한다.
- 화려한 WebGL·스크롤 연출을 쓰더라도 콘텐츠를 볼 수 있는 가벼운 경로를 남긴다. — 연출 때문에 작업물이 늦게 뜨면 바쁜 독자는 떠난다 (업계 관행)

접근성에서 걸리는 곳:

- 썸네일 그리드는 링크 텍스트에 프로젝트 이름이 들어가게 한다
- 커서 따라다니기·스크롤 하이재킹 연출은 모션 감소 설정 시 끈다
- 케이스 스터디 이미지에 무엇을 보여 주는지 대체 텍스트를 쓴다
- 연락처는 이미지가 아닌 텍스트·mailto 링크로 둔다

관련 UI 패턴: 카드 UI, 시각적 위계, 모션 감소 대응, 심미적 사용성 효과, CTA 설계

참고할 실제 서비스:

- [Brittany Chiang — 경력·프로젝트를 한 페이지에 정리한 개발자 포트폴리오의 정석](https://brittanychiang.com/)
- [Rauno Freiberg — 인터랙션 실험을 작업물로 보여 주는 디자인 엔지니어 사이트](https://rauno.me/)
- [Paco Coursey — 글자만으로 단정하게 구성한 최소한의 포트폴리오](https://paco.me/)
- [Lynn Fisher — 매년 새로 디자인하는 개성 있는 개인 사이트](https://lynnandtonic.com/)
- [Bruno Simon — 3D 인터랙티브 연출형 포트폴리오(연출과 접근성의 트레이드오프 참고)](https://bruno-simon.com/)
- [Dennis Snellenberg — 모션이 강한 디자이너·개발자 포트폴리오](https://dennissnellenberg.com/)
- [Pentagram — 스튜디오 작업 아카이브의 필터·그리드 구성](https://www.pentagram.com/)
- [Josh W. Comeau — 글과 인터랙티브 예제로 전문성을 보여 주는 방식](https://www.joshwcomeau.com/)

이 유형의 화면을 더 볼 수 있는 곳:

- [Bestfolios](https://www.bestfolios.com)
- [Wall of Portfolios](https://www.wallofportfolios.in)
- [One Page Love — Portfolio](https://onepagelove.com/inspiration/portfolio)
- [Awwwards](https://www.awwwards.com/)

근거 출처:

- [5 Steps to Creating a UX-Design Portfolio (NN/g)](https://www.nngroup.com/articles/ux-design-portfolios/)
- [Portfolios for UX Researchers: Top 10 Recommendations (NN/g)](https://www.nngroup.com/articles/ux-researcher-portfolio/)

### 블로그·미디어

Blog / media site

글과 기사를 읽히고 다시 찾아오게 하는 사이트다. 대부분의 독자는 검색으로 개별 글에 바로 들어오므로, 글마다 저자·날짜·관련 글이 갖춰져야 하고, 긴 글은 요약·소제목·목차로 스캔하기 쉽게 만들어야 한다.

핵심 화면:

- 홈(최신·주요 기사)
- 기사 상세
- 카테고리·태그 목록
- 저자 페이지
- 검색
- 뉴스레터 구독
- 아카이브

핵심 흐름:

- 검색 유입 → 기사 → 목차로 필요한 절 → 관련 글
- 홈 → 요약 스캔 → 기사 → 공유
- 기사 끝 → 뉴스레터 구독
- 저자 이름 → 저자 페이지 → 다른 글

UX 요점과 근거:

- 글마다 저자 소개와 사진을 둔다. — NN/g 블로그 사용성 10대 실수 중 1·2번이다. 사진은 저자를 더 친근하게 만들고 신뢰를 높이며, 사람은 이름보다 얼굴을 잘 기억한다.
- 제목은 내용을 알 수 있게 쓰고, 링크 문구는 어디로 가는지 말하게 한다. — NN/g 블로그 10대 실수 중 3·4번이다. '여기', '이것' 같은 링크 문구는 스캔하는 독자에게 정보를 주지 않는다.
- 인기 글을 묻히지 않게 따로 모으고, 달력만으로 탐색하게 하지 않는다. — NN/g 블로그 10대 실수 중 5·6번이다. 주제별 탐색 없이 날짜순만 있으면 오래된 좋은 글을 찾을 수 없다.
- 홈·목록에는 전문 대신 요약을 보여 준다. — NN/g는 여러 글의 요약을 보여 주는 편이 전문을 보여 주는 것보다 사용자를 더 끌어들인다고 한다. 전문은 독자 관심을 빨리 소진시킨다.
- 1,000단어가 넘는 글은 요약·글머리표·강조 상자·굵은 글씨·도움이 되는 그림으로 스캔하기 쉽게 만든다. — NN/g는 이런 기법이 긴 글의 이해와 몰입을 높인다고 한다. 웹 사용자는 필요한 정보를 찾느라 모든 단어를 읽지 않는다.
- 긴 글에는 상단 목차를 두되, 접히는 고정 목차는 잘 안 보일 수 있음을 감안한다. — NN/g 목차 가이드는 목차가 페이지 아래쪽 콘텐츠의 발견성을 높인다고 하면서도, 테스트에서 많은 사용자가 접힌 고정 목차를 알아차리지 못했다고 보고한다.

접근성에서 걸리는 곳:

- 기사 본문은 article·제목 계층(h1→h2→h3)을 지키고 건너뛰지 않는다
- 본문 폭은 한 줄 45~75자 수준으로 제한하고 200% 확대에서도 가로 스크롤 없이 읽히게 한다
- 광고·추천 위젯이 본문 읽기 순서를 끊지 않게 한다
- 이미지 캡션과 대체 텍스트를 구분해 쓴다

관련 UI 패턴: F 패턴·텍스트 스캔 패턴, 텍스트 크기 조절과 반응형 리플로, 무한 스크롤 vs 페이지네이션 vs 더보기, 카드 UI, 사이트 검색과 자동완성, UX 라이팅 원칙

참고할 실제 서비스:

- [The Verge — 강한 그리드와 개성 있는 기사 레이아웃의 테크 미디어](https://www.theverge.com/)
- [Rest of World — 읽기 편한 본문 폭과 지역별 분류](https://restofworld.org/)
- [The Pudding — 데이터 스크롤텔링 기사의 기준](https://pudding.cool/)
- [The Guardian — 섹션 색 체계와 기사 위계](https://www.theguardian.com/)
- [Josh W. Comeau — 인터랙티브 예제가 들어간 개인 기술 블로그](https://www.joshwcomeau.com/)
- [Vercel Blog — 제품 블로그의 카테고리·저자 표시](https://vercel.com/blog)
- [Smashing Magazine — 긴 기술 글의 목차·요약·저자 소개 구성](https://www.smashingmagazine.com)
- [Ghost — 구독·뉴스레터가 결합된 출판 플랫폼](https://ghost.org)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — Blog feed](https://www.saasframe.io/categories/blog-feed)
- [SaaSFrame — Blog template](https://www.saasframe.io/categories/blog-template)
- [Ghost Explore](https://explore.ghost.org/)
- [Nicelydone — Publishing](https://nicelydone.club/examples/apps/categories/publishing)

근거 출처:

- [Weblog Usability: The Top Ten Design Mistakes (NN/g)](https://www.nngroup.com/articles/weblog-usability-top-ten-mistakes/)
- [Corporate Blogs: Front Page Structure (NN/g)](https://www.nngroup.com/articles/corporate-blogs-front-page-structure/)
- [5 Formatting Techniques for Long-Form Content (NN/g)](https://www.nngroup.com/articles/formatting-long-form-content/)
- [Table of Contents: The Ultimate Design Guide (NN/g)](https://www.nngroup.com/articles/table-of-contents/)

### 문서(docs) 사이트

Documentation site

제품·라이브러리 사용법을 담은 문서 사이트다. 문서 종류(튜토리얼·방법 안내·레퍼런스·설명)를 나눈 정보구조, 왼쪽 내비게이션·본문·페이지 내 목차의 3단 레이아웃, 그리고 버전·검색·복사 가능한 코드가 핵심이다.

핵심 화면:

- 문서 홈(시작점 안내)
- 왼쪽 내비게이션 트리
- 문서 본문
- 페이지 내 목차(오른쪽)
- 검색(단축키 열기)
- 버전·언어 선택
- 이전·다음 페이지
- 피드백('도움이 됐나요?')

핵심 흐름:

- 문서 홈 → 시작하기 → 튜토리얼 따라 하기 → 다음 단계
- 검색(⌘K) → 결과 → 해당 절로 바로 이동
- 본문 → 페이지 내 목차로 절 이동 → 관련 레퍼런스 링크
- 페이지 끝 → 피드백 → 문서 수정 제안(GitHub 편집)

UX 요점과 근거:

- 튜토리얼·방법 안내·레퍼런스·설명을 구분해 쓰고 내비게이션도 그 구분을 따른다. — Diátaxis는 문서에 네 가지 필요에 대응하는 네 종류가 있으며 각각 다르게 써야 한다고 설명한다. 레퍼런스는 해석 없이 정확하고 완전해야 한다.
- 페이지 내 링크(목차)는 콘텐츠 구조가 분명할 때 쓴다. — NN/g는 사용자가 페이지 내 링크에 점점 익숙해졌지만, 도입 전에 콘텐츠 구조를 신중히 검토하라고 한다.
- 검색과 함께 탐색 가능한 내비게이션을 유지한다. — NN/g는 검색을 내비게이션보다 앞세우면 사용자가 질의를 만들고 약한 검색을 견디는 데 인지 부담을 진다고 한다.
- 코드 예시는 복사해 바로 쓸 수 있게, 줄 길이와 생략 표시 규칙을 지킨다. — Google 개발자 문서 스타일 가이드는 코드 줄을 80자에서 감싸고 생략을 언어별 주석으로 표시하라고 한다.
- 도움말은 검색하기 쉽고 사용자 작업에 맞춰 구체적 단계를 담는다. — NN/g 10번째 휴리스틱(도움말과 문서)의 정의다.

접근성에서 걸리는 곳:

- 건너뛰기 링크로 내비게이션 트리를 지나 본문으로 바로 가게 한다
- 내비게이션 트리의 현재 페이지에 aria-current를 준다
- 코드 블록 복사 버튼에 이름과 완료 알림
- 다크 모드에서도 코드 구문 강조 대비를 지킨다

관련 UI 패턴: 내비게이션 레일·사이드바(적응형 내비), 사이트 검색과 자동완성, 커맨드 팔레트(⌘K), 브레드크럼, 정보구조 설계(카드 소팅·트리 테스트), 다크 모드와 테마

참고할 실제 서비스:

- [Stripe Docs — 3단 레이아웃과 개념·레퍼런스 연결](https://docs.stripe.com)
- [MDN Web Docs — 방대한 레퍼런스의 일관된 페이지 구조와 브라우저 호환성 표](https://developer.mozilla.org)
- [React Docs — 학습(Learn)과 레퍼런스(Reference)를 분리한 구조와 인터랙티브 예제](https://react.dev)
- [Tailwind CSS Docs — 빠른 검색과 클래스 레퍼런스 표](https://tailwindcss.com/docs)
- [Svelte Docs — 튜토리얼과 문서를 함께 운영하는 구성](https://svelte.dev/docs)
- [Astro Docs — 다국어 커뮤니티 번역과 문서 기여 흐름](https://docs.astro.build)
- [Docusaurus — 버전·다국어를 지원하는 문서 사이트 생성기](https://docusaurus.io)
- [Starlight — 접근성을 기본으로 둔 문서 테마](https://starlight.astro.build)

이 유형의 화면을 더 볼 수 있는 곳:

- [Beautiful Docs](https://github.com/matheusfelipeog/beautiful-docs)
- [SaaS Interface — Documentation & support](https://saasinterface.com/pages/documentation-support/)

근거 출처:

- [Start here: Diátaxis in five minutes](https://diataxis.fr/start-here/)
- [Table of Contents: The Ultimate Design Guide (NN/g)](https://www.nngroup.com/articles/table-of-contents/)
- [Search Is Not Enough: Synergy Between Navigation and Search (NN/g)](https://www.nngroup.com/articles/search-not-enough/)
- [Code samples | Google developer documentation style guide](https://developers.google.com/style/code-samples)
- [Help and Documentation (Usability Heuristic #10) (NN/g)](https://www.nngroup.com/articles/help-and-documentation/)

### 헬프센터·FAQ

Help center / FAQ

사용자가 스스로 문제를 해결하도록 돕는 도움말 모음과 자주 묻는 질문이다. 질문은 사용자가 실제로 묻는 말과 낱말로 쓰고, 검색과 카테고리 탐색을 함께 제공하며, 답을 못 찾았을 때 사람에게 연결되는 경로를 남겨야 한다.

핵심 화면:

- 헬프센터 홈(검색 + 주요 주제)
- 카테고리 목록
- 도움말 문서
- FAQ 페이지
- 검색 결과
- 문의하기(채팅·메일·전화)
- 서비스 상태 페이지 링크
- '도움이 됐나요?' 피드백

핵심 흐름:

- 헬프센터 → 검색 → 문서 → 해결 → 피드백
- 카테고리 → 하위 주제 → 문서 → 관련 문서
- FAQ 질문 목록 → 점프 링크 → 답변
- 답 못 찾음 → 문의하기 → 채팅·메일

UX 요점과 근거:

- FAQ 질문은 사용자가 실제로 연락해 오는 걱정을 그들의 낱말로 쓴다. — NN/g는 FAQ 질문이 사람들이 실제로 문의하는 관심사를 반영하고 대부분 방문자의 어휘와 표현을 따라야 한다고 한다.
- 검색만으로 대신하지 않는다. — NN/g는 검색이 FAQ의 대안으로 자주 시도되지만 사이트와 사용자의 어휘가 서로 엇갈리기 때문에 검색만으로는 부족하다고 한다.
- 질문 목록에서 답변으로 가는 점프 링크를 두고, 질문은 제목으로 묶어 스캔하기 쉽게 한다. — NN/g의 FAQ 해부 글은 점프 링크와 제목으로 질문을 나눈 개선을 좋은 예로, 밑줄 없는 진한 파란 링크와 맨 아래 위로 가기 링크 부재를 나쁜 예로 든다.
- 답변은 마케팅 문구가 아니라 사실대로 솔직하게 쓰고, 필요하면 권위 있는 외부 자료로 연결한다. — NN/g는 답이 사실적이고 솔직한지, 마케팅 과장처럼 보이는지를 점검하라고 하며, 신중한 외부 링크가 신뢰와 유지 비용 모두에 도움이 된다고 한다.
- 문의 채널은 '채팅'처럼 분명한 이름으로 문의 페이지에 둔다. — NN/g 고객 지원 채팅 지침은 문의 페이지에 '채팅'이라는 링크를 두고 모호한 이름 뒤에 숨기지 말라고 한다.

접근성에서 걸리는 곳:

- 펼치는 FAQ(아코디언)는 button과 aria-expanded로 만든다
- 질문은 제목 요소로 두어 스크린리더가 질문 단위로 이동하게 한다
- 링크는 밑줄 등 색 외 단서로 구분한다(NN/g FAQ 해부 글의 지적)
- 검색 결과 개수를 상태 메시지로 알린다

관련 UI 패턴: 사이트 검색과 자동완성, 점진적 공개, 정보구조 설계(카드 소팅·트리 테스트), UX 라이팅 원칙, 빈 상태

참고할 실제 서비스:

- [GOV.UK — 쉬운 말과 일관된 안내 페이지 구조의 정부 서비스 정보](https://www.gov.uk/)
- [Stripe Support — 검색 중심 헬프센터와 주제별 분류](https://support.stripe.com)
- [Apple Support — 기기별 진입과 단계별 도움말 문서](https://support.apple.com)
- [Notion Help Center — 기능별 가이드와 영상이 섞인 도움말](https://www.notion.com/help)
- [Slack Help Center — 작업 중심 문서 제목과 관련 문서 연결](https://slack.com/help)
- [Airbnb Help Centre — 게스트·호스트 역할별로 나뉜 도움말](https://www.airbnb.com/help)
- [토스 고객센터 — 국내 금융 서비스 FAQ와 문의 연결](https://support.toss.im)
- [Mailchimp Help — 스타일 가이드를 따르는 일관된 도움말 문장](https://mailchimp.com/help/)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaS Interface — Documentation & support](https://saasinterface.com/pages/documentation-support/)
- [Nicelydone — Customer service](https://nicelydone.club/examples/apps/categories/customer-service)

근거 출처:

- [FAQs Still Deliver Great Value (NN/g)](https://www.nngroup.com/articles/faqs-deliver-value/)
- [An FAQ’s User Experience Deconstructed (NN/g)](https://www.nngroup.com/articles/faq-ux-deconstructed/)
- [The User Experience of Customer-Service Chat: 20 Guidelines (NN/g)](https://www.nngroup.com/articles/chat-ux/)

### 채용 사이트

Careers / job site

회사가 사람을 뽑기 위해 문화·일하는 방식·채용 공고를 보여 주는 사이트다. 구직자는 회사 자료를 외부 리뷰와 비교해 판단하므로 진솔한 정보가 필요하고, 공고 검색·필터와 부담 없는 지원 폼, 마감된 공고 처리까지가 설계 범위다.

핵심 화면:

- 채용 홈(문화·가치·복지)
- 팀·직군 소개
- 공고 목록(검색·필터)
- 공고 상세
- 지원 폼
- 지원 완료·진행 상태
- 채용 과정 안내
- FAQ

핵심 흐름:

- 채용 홈 → 문화 확인 → 공고 목록 → 직군·지역 필터 → 공고 상세 → 지원
- 검색 엔진 유입 → 공고 상세 → 지원
- 지원 폼 → 이력서 업로드 → 확인 → 제출 → 완료 안내
- 지원 후 → 진행 상태 확인

UX 요점과 근거:

- 회사 소개를 진솔하고 투명하게 쓴다. 구직자는 외부 리뷰와 비교한다. — NN/g 'About Us' 연구에서 사용자들은 일자리를 찾을 때 회사 자료와 제3자 리뷰를 비교해 회사에 대한 판단을 내렸다.
- 공고에 구조화 데이터(JobPosting)를 넣고, 마감된 공고는 즉시 내리거나 만료 처리한다. — Google 검색 문서는 더 이상 지원받지 않는 공고를 정해진 방법으로 만료하지 않으면 수동 조치를 받을 수 있다고 경고한다. 원격 근무는 jobLocationType TELECOMMUTE로 표시한다.
- 지원 전에 계정 생성을 요구하지 않는다. — NN/g는 앱이나 정보를 쓰기 전에 가입·로그인을 요구하면 상호성 원칙에 어긋나고 상호작용 비용이 높다며, 사용성 테스트에서 이보다 더 사용자를 짜증 나게 하는 경우를 드물게 봤다고 한다.
- 지원 폼은 한 열로 짧게, 꼭 필요한 정보만 묻는다. — NN/g 웹 폼 권고는 한 열 배치와 불필요한 선택 항목 제거를 권한다.
- 공고 목록 필터는 여러 값을 함께 고를 수 있게 하고, 적용한 필터를 계속 보여 준다. — Baymard 벤치마크에서 사이트의 14%는 한 범주에서 여러 값을 고를 수 없었고, 20%는 적용한 필터를 계속 보여 주지 않았다(이커머스 기준이지만 목록 필터 전반에 해당).

접근성에서 걸리는 곳:

- 이력서 업로드는 '파일 선택' 버튼과 오류 안내를 갖춘다(GOV.UK File upload)
- 지원 폼 세션 만료가 있으면 경고·연장(WCAG 2.2.1)
- 필터 결과 개수 변화를 상태 메시지로 알린다
- 직원 인터뷰 영상에 자막을 단다

관련 UI 패턴: 패싯 필터와 정렬, 폼 레이블과 입력 필드, 접근 가능한 폼과 인증, 소셜 프루프, 카드 UI

참고할 실제 서비스:

- [Netflix Jobs — 문화 메모(Culture)와 공고 검색을 잇는 채용 사이트](https://jobs.netflix.com/)
- [Stripe Careers — 팀·지역별 공고 필터와 일하는 방식 소개](https://stripe.com/jobs)
- [Linear Careers — 작은 팀의 가치와 일하는 방식을 짧게 정리](https://linear.app/careers)
- [토스 채용 — 직군별 공고와 팀 인터뷰 콘텐츠](https://toss.im/career)
- [당근 채용 — 직무·팀 소개와 채용 절차 안내](https://about.daangn.com/jobs/)
- [우아한형제들 — 회사 문화와 채용을 함께 보여 주는 국내 사례](https://www.woowahan.com/)
- [GitLab Jobs — 전원 원격 회사의 채용 과정·보상 원칙 공개](https://about.gitlab.com/jobs/)
- [Spotify — Life at Spotify — 브랜드 톤을 살린 문화 중심 채용 사이트](https://www.lifeatspotify.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — Careers page](https://www.saasframe.io/categories/careers-page)
- [Nicelydone — Recruiting](https://nicelydone.club/examples/apps/categories/recruiting)

근거 출처:

- ['About Us' Information on Corporate Websites (NN/g)](https://www.nngroup.com/articles/about-us-information-on-websites/)
- [Job Posting structured data | Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/job-posting)
- [Login Walls Stop Users in Their Tracks (NN/g)](https://www.nngroup.com/articles/login-walls/)
- [Website Forms Usability: Top 10 Recommendations (NN/g)](https://www.nngroup.com/articles/web-form-design/)
- [What Is an Ecommerce Filter? UI Best Practices (Baymard)](https://baymard.com/blog/ecommerce-filter-ui)

### 이벤트·컨퍼런스 사이트

Event / conference site

행사 정보를 알리고 등록·티켓 구매로 이끄는 사이트다. 날짜·장소·시간대처럼 실수하면 안 되는 정보를 정확히 보여 주고, 일정표를 쉽게 스캔하게 하며, 등록 단계에서 접근성 요청을 받는 등 행사 자체의 접근성까지 고려해야 한다.

핵심 화면:

- 메인(날짜·장소·CTA)
- 연사 목록·상세
- 일정표(트랙·시간대)
- 티켓·등록
- 장소·오시는 길·숙박
- 후원사
- 지난 행사 영상
- 행동 강령·접근성 안내

핵심 흐름:

- 메인 → 날짜·장소 확인 → 티켓 선택 → 등록 → 확인 메일·캘린더 추가
- 일정표 → 트랙 필터 → 관심 세션 저장
- 연사 → 세션 → 일정표 위치
- 행사 후 → 영상·슬라이드 다시 보기

UX 요점과 근거:

- 등록 폼에 필요한 접근성 지원을 묻는 질문을 넣는다. — W3C 'Making Events Accessible'은 회의 등록 폼에 질문을 넣어 참가자가 구체적 요청을 하게 하라고 한다.
- 슬라이드·자료를 미리 접근 가능한 디지털 형식으로 제공하고, 행사 웹사이트는 WCAG AA를 지킨다. — W3C는 디지털 자료를 미리 주면 별도 인쇄 대체 형식이 대개 필요 없으며, 컨퍼런스 웹사이트 같은 HTML 자료는 최소 WCAG AA를 충족해야 한다고 한다.
- 발표에는 실시간 자막을 제공하고, 녹화본에도 자막과 시각 정보 설명을 남긴다. — W3C는 전문 속기사가 실시간 자막을 입력하는 사례와 발표자가 슬라이드의 중요한 시각 정보를 말로 설명하는 사례를 든다.
- 행사 일시는 UTC 오프셋이 포함된 시간대로 명시하고, 취소·연기·온라인 전환 상태를 구조화 데이터로 갱신한다. — Google 이벤트 구조화 데이터 문서는 시간대를 UTC/GMT 오프셋으로 지정하라고 하며, eventStatus에 EventCancelled·EventRescheduled 같은 값을 쓰는 예를 든다.
- 여러 나라 참가자가 있는 온라인 행사는 사용자 시간대로 바꿔 보여 주고 도시 이름으로 시간대를 고르게 한다. — NN/g는 시간대를 자동으로 잡아 주고 도시·국가로 검색하게 하며, 서머타임 변화를 반영하라고 한다.

접근성에서 걸리는 곳:

- 일정표는 시각 그리드와 별도로 시간순 목록·표 구조를 제공한다
- 실시간 자막·녹화 자막(W3C Making Events Accessible)
- 카운트다운·자동 회전 연사 슬라이더는 멈출 수 있게 한다(WCAG 2.2.2)
- 티켓 구매 세션 시간 제한은 경고·연장(WCAG 2.2.1)

관련 UI 패턴: 랜딩 페이지 구조, CTA 설계, 패싯 필터와 정렬, 체크아웃·결제 흐름, 다크 패턴: 가짜 긴급성·희소성·숨은 비용, 모션 감소 대응

참고할 실제 서비스:

- [Config by Figma — 제품 컨퍼런스의 연사·일정·온라인 시청 구성](https://config.figma.com/)
- [SmashingConf — 도시별 행사와 워크숍 일정표](https://smashingconf.com/)
- [Web Summit — 대규모 행사 티켓 단계와 연사 목록](https://websummit.com/)
- [SXSW — 여러 분야·장소에 걸친 복합 일정 탐색](https://www.sxsw.com/)
- [OFFF Barcelona — 디자인 페스티벌다운 강한 비주얼 연출](https://www.offf.barcelona/)
- [Vercel Ship — 제품 발표 행사와 온라인 시청을 결합한 페이지](https://vercel.com/ship)
- [Stripe Sessions — 기업 컨퍼런스의 세션·등록 흐름](https://stripe.com/sessions)
- [GitHub Universe — 개발자 컨퍼런스의 트랙·세션 카탈로그](https://githubuniverse.com)
- [if(kakao) — 국내 기술 컨퍼런스의 세션 목록과 영상 아카이브](https://if.kakao.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [One Page Love — Event](https://onepagelove.com/inspiration/event)
- [One Page Love — Conference](https://onepagelove.com/inspiration/conference)
- [Nicelydone — Events](https://nicelydone.club/examples/apps/categories/events)

근거 출처:

- [Making Events Accessible | W3C WAI](https://www.w3.org/WAI/teach-advocate/accessible-presentations/)
- [Event structured data | Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/event)
- [It’s Time We Addressed Time-Zone Selectors (NN/g)](https://www.nngroup.com/articles/time-zone-selectors/)

### 온보딩·가입 흐름

Onboarding & sign-up flow

방문자가 계정을 만들고 제품의 첫 가치를 경험하기까지의 흐름이다. 가입 장벽을 낮추고(계정 없이 둘러보기, 최소 입력, 소셜 로그인), 긴 튜토리얼 대신 맥락에 맞는 도움과 빈 상태 안내로 첫 작업을 끝내게 하는 것이 핵심이다.

핵심 화면:

- 가입(이메일·소셜·패스키)
- 로그인
- 이메일 확인
- 초기 설정(역할·목적 질문)
- 팀 초대
- 첫 화면 빈 상태(시작 안내)
- 체크리스트·진행 표시
- 비밀번호 재설정

핵심 흐름:

- 랜딩 → 가입(소셜 또는 이메일) → 이메일 확인 → 목적 질문 1~3개 → 첫 프로젝트
- 빈 상태 → 템플릿·샘플 데이터 → 첫 작업 완료
- 팀 초대 → 링크·이메일 → 초대받은 사람 가입
- 비밀번호 분실 → 재설정 링크 → 새 비밀번호 → 로그인

UX 요점과 근거:

- 서비스를 쓰는 데 계정이 꼭 필요하지 않다면 계정을 만들게 하지 않는다. — GOV.UK Create accounts 패턴은 계정 없이 쓸 수 있는 서비스라면 계정을 만들지 말고, 사용자가 데이터를 자주 보거나 고쳐야 할 때만 계정을 제공하라고 한다.
- 가입 폼은 이메일·비밀번호 정도로 최소화하고, 비밀번호를 보이게 할 수 있게 하며, 확인용 중복 입력란을 두지 않는다. — NN/g 모바일 가입·로그인 체크리스트는 생년월일 같은 불필요한 정보를 묻지 말고, 비밀번호 표시·조건 미리 알리기·강도 표시를 권하며, 비밀번호·이메일 두 번 입력을 피하라고 한다.
- 비밀번호 기억·퍼즐 같은 인지 기능 테스트에만 기대지 않는 인증 방법을 둔다(붙여넣기·비밀번호 관리자 허용, 패스키, 이메일 링크). — WCAG 3.3.8(AA)은 인증 단계에서 인지 기능 테스트를 요구하지 말거나, 다른 방법이나 도움 수단을 제공하라고 한다.
- 긴 튜토리얼은 가능하면 건너뛰고, 쓰면서 배우게 한다. — NN/g 연구에서 카드 넘기기식 튜토리얼은 과제 수행을 개선하지 못했고, 대부분의 모바일 앱은 인터페이스를 쓰면서 배울 수 있어야 한다.
- 미리 밀어 넣는 설명(push) 대신 사용자가 그 기능을 쓰려는 순간 맥락에 맞는 도움(pull)을 준다. — NN/g는 튜토리얼이 사용자를 방해하고 과제 수행을 반드시 개선하지 않으며 금방 잊힌다고 한다. 맥락 도움은 이 문제를 피하지만 방해하지 않는 호출 방식이 필요하다.
- 첫 화면 빈 상태에서 시스템 상태를 알리고 핵심 작업으로 바로 가는 길을 준다. — NN/g 빈 상태 3원칙은 빈 상태로 시스템 상태 알리기, 학습 단서 주기, 핵심 작업으로 가는 직접 경로 제공하기다.

접근성에서 걸리는 곳:

- 비밀번호·인증 코드 필드에 붙여넣기와 자동 완성(autocomplete) 허용(WCAG 3.3.8)
- 오류는 필드 옆과 상단 요약에 함께 표시하고 요약에서 필드로 링크
- 이메일 확인 코드 입력은 한 칸 입력 + autocomplete=one-time-code
- 단계 진행 표시를 텍스트('3단계 중 2단계')로도 제공

관련 UI 패턴: 로그인·회원가입, 온보딩, 빈 상태, 접근 가능한 폼과 인증, 마찰 줄이기: 게스트 체크아웃·자동완성·스마트 기본값, 단계형 폼(한 페이지 한 질문), 인라인 검증

참고할 실제 서비스:

- [Linear — 가입 직후 팀·첫 이슈로 이어지는 짧은 온보딩](https://linear.app)
- [Notion — 목적 질문으로 템플릿을 추천하는 초기 설정](https://www.notion.com)
- [Slack — 워크스페이스 생성과 팀 초대 흐름](https://slack.com)
- [Duolingo — 가입 전에 첫 레슨부터 해 보게 하는 흐름](https://www.duolingo.com)
- [Clerk — 가입·로그인 UI 컴포넌트의 기본값(소셜·패스키·이메일 코드)](https://clerk.com)
- [GOV.UK One Login — 정부 서비스 공통 로그인의 단계별 안내](https://www.sign-in.service.gov.uk)
- [Vercel — Sign up — Git 공급자 로그인으로 바로 시작하는 개발자 가입](https://vercel.com/signup)
- [Figma — 역할 질문 뒤 첫 파일로 이어지는 온보딩](https://www.figma.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — User onboarding](https://www.saasframe.io/categories/user-onboarding)
- [SaaSFrame — Sign up flow](https://www.saasframe.io/categories/sign-up-flow)
- [SaaS Interface — Onboarding](https://saasinterface.com/pages/onboarding/)
- [SaaS Interface — Sign up](https://saasinterface.com/pages/sign-up/)
- [User Onboard](https://www.useronboard.com)
- [Page Flows — Web](https://pageflows.com/web/)

근거 출처:

- [Create accounts | GOV.UK Design System](https://design-system.service.gov.uk/patterns/create-accounts/)
- [A Checklist for Registration and Login Forms on Mobile (NN/g)](https://www.nngroup.com/articles/checklist-registration-login/)
- [Understanding SC 3.3.8: Accessible Authentication (Minimum) | W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)
- [Mobile-App Onboarding: An Analysis of Components and Techniques (NN/g)](https://www.nngroup.com/articles/mobile-app-onboarding/)
- [Onboarding Tutorials vs. Contextual Help (NN/g)](https://www.nngroup.com/articles/onboarding-tutorials/)
- [Designing Empty States in Complex Applications: 3 Guidelines (NN/g)](https://www.nngroup.com/articles/empty-state-interface-design/)

### 설정 화면

Settings screen

계정·알림·보안·결제·팀 같은 선택 사항을 바꾸는 화면이다. 좋은 기본값으로 설정할 일을 줄이고, 자주 바꾸지 않는 것만 설정으로 모으며, 바꾼 값이 언제 적용되는지(즉시인지 저장 후인지)를 일관되게 보여 주는 것이 핵심이다.

핵심 화면:

- 설정 내비게이션(분류)
- 계정·프로필
- 알림 설정
- 보안(비밀번호·2단계 인증·세션)
- 결제·플랜
- 팀·멤버·권한
- 연동·API
- 위험 영역(계정 삭제)

핵심 흐름:

- 설정 열기(⌘, 또는 메뉴) → 분류 선택 → 값 변경 → 적용 확인
- 알림 → 채널별(메일·푸시) 켜기·끄기 → 즉시 적용
- 보안 → 2단계 인증 켜기 → 코드 확인 → 복구 코드 저장
- 위험 영역 → 계정 삭제 → 결과 설명 → 확인 입력 → 삭제

UX 요점과 근거:

- 가장 많은 사람에게 가장 좋은 경험이 되는 기본값을 주고, 설정 개수를 최소로 줄인다. — Apple HIG 설정 지침의 첫 두 원칙이다. 설정이 너무 많으면 앱이 덜 친근하게 느껴지고 원하는 설정을 찾기 어려워진다.
- 다른 방법으로 알아낼 수 있는 정보를 설정으로 묻지 않고, 시스템 전역 설정(접근성 등)을 앱 안에 중복하지 않는다. — Apple HIG는 연결된 장치를 자동으로 감지하라는 예와 함께, 사람들이 시스템 설정 앱으로 전역 옵션을 관리하길 기대한다고 한다.
- 기본값을 신중히 고른다. 대부분은 바꾸지 않는다. — NN/g는 검색 결과 첫 항목 클릭률이 관련도로 설명되는 것보다 훨씬 높고, 1·2위를 바꿔도 첫 항목이 34% 클릭됐다는 Cornell 연구를 들어 사람들이 기본값을 고수한다고 설명한다.
- 토글 스위치는 누르는 즉시 적용하고 저장 버튼을 따로 요구하지 않는다. — NN/g 토글 지침은 토글이 즉시 효과를 내야 하며 저장·제출을 눌러야 적용되면 안 된다고 하고, 중립적이지 않은 짧은 레이블을 쓰라고 한다.
- 한 폼 안에서 즉시 적용(자동 저장)과 저장 버튼 방식을 섞지 않는다. — Primer 저장 패턴은 한 폼에서 두 방식을 섞지 말고, 여러 폼이 있는 페이지에서도 섞지 않는 편이 좋다고 한다. 저장하지 않은 변경이 있으면 떠나기 전에 경고할 수 있다.
- 사용자가 익숙한 위치·단축키(⌘,)로 설정을 열게 한다. — Apple HIG는 물리 키보드가 연결되면 사람들이 Command-Comma로 앱 설정을 연다고 한다.

접근성에서 걸리는 곳:

- 토글은 role=switch와 현재 상태를 갖추고, 레이블이 켜짐 상태의 의미를 말하게 한다
- 설정 저장 결과·오류는 상태 메시지로 알린다(WCAG 4.1.3)
- 위험 영역 버튼은 색뿐 아니라 문구로 위험을 알린다
- 설정 분류 내비게이션의 현재 항목에 aria-current를 준다

관련 UI 패턴: 설정 화면, 폼 레이블과 입력 필드, 마이크로카피: 버튼·힌트·확인 문구, 알림: 토스트·배너·인라인, 다크 모드와 테마, 다크 패턴: 해지 방해·숨은 구독

참고할 실제 서비스:

- [GitHub — 왼쪽 분류 내비게이션과 '위험 영역'을 구분한 설정](https://github.com)
- [Linear — 개인·워크스페이스 설정을 나눈 구조와 즉시 적용 토글](https://linear.app)
- [Slack — 채널별·전역 알림 설정의 계층](https://slack.com)
- [Vercel — 프로젝트 설정의 섹션별 저장 버튼 패턴](https://vercel.com)
- [Stripe Dashboard — 팀·권한·API 키·웹훅 설정 화면](https://stripe.com/payments)
- [Discord — 사용자·앱 설정을 전체 화면 분류로 보여 주는 방식](https://discord.com)
- [Raycast — 확장별 설정과 단축키 지정 화면](https://www.raycast.com)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — Settings](https://www.saasframe.io/categories/settings)
- [SaaS Interface — Settings](https://saasinterface.com/pages/settings/)
- [SaaSUI — Settings](https://www.saasui.design/pattern/settings)

근거 출처:

- [Settings | Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/settings)
- [The Power of Defaults (NN/g)](https://www.nngroup.com/articles/the-power-of-defaults/)
- [Toggle-Switch Guidelines (NN/g)](https://www.nngroup.com/articles/toggle-switch-guidelines/)
- [Saving | Primer](https://primer.style/product/ui-patterns/saving)

### 검색 결과 화면

Search results page

사용자가 입력한 질의에 맞는 결과를 보여 주고, 결과를 좁히거나 질의를 고쳐 원하는 것을 찾게 하는 화면이다. 자동완성으로 질의 작성을 돕고, 결과를 필터·정렬로 다듬게 하며, 결과가 없을 때도 다음에 할 일을 제시하는 것이 핵심이다.

핵심 화면:

- 검색창(자동완성 제안)
- 결과 목록
- 필터·패싯 패널
- 정렬 선택
- 적용된 필터 칩
- 결과 없음 화면
- 결과 미리보기
- 페이지네이션·더보기

핵심 흐름:

- 검색어 입력 → 자동완성 선택 → 결과 → 필터 → 항목 열기
- 결과 → 정렬 변경 → 비교 → 뒤로 → 같은 위치로 복귀
- 결과 없음 → 철자 제안·관련 검색어 → 다시 검색
- 필터 여러 개 선택 → 적용 → 칩으로 확인 → 일부 해제

UX 요점과 근거:

- 결과가 없을 때 그 사실을 분명히 알리고, 앞으로 나아갈 길(철자 수정·관련 검색어·범위 넓히기)을 제시하며, 사용자를 조롱하지 않는다. — NN/g '결과 없음' 페이지 3원칙이다.
- 검색어는 입력창에 그대로 남겨 쉽게 고쳐 다시 검색하게 한다. — Baymard는 검색창 모범 사례로 질의를 입력창에 유지해 다시 시작하지 않고 고치게 하라고 한다. Baymard는 사이트의 56%가 사용자의 검색 요구를 충분히 지원하지 못한다고 보고한다.
- 자동완성 제안은 질의 텍스트와 시각적으로 구분하고, 필요하면 범위·썸네일·카테고리를 함께 보여 준다. — NN/g는 유용한 검색 제안이 관련 결과로 이어지고 질의 텍스트와 시각적으로 구분된다고 정리한다.
- 여러 필터를 고를 사용자가 많다면 고를 때마다 결과를 새로 고치지 말고 한 번에 적용(batch)하게 한다. — NN/g는 결과 페이지가 너무 일찍 새로 고쳐지거나 위치가 바뀌면 필터 과정이 방해된다며, 사용자 의도와 사이트 속도에 따라 일괄 적용과 즉시 적용을 고르라고 한다.
- 한 필터 범주에서 여러 값을 고르게 하고, 적용한 필터를 계속 보이게 한다. — Baymard 벤치마크에서 사이트의 14%가 다중 선택을 막았고 20%가 적용한 필터를 계속 보여 주지 않았다.
- 검색 범위를 제한하는 기능(scoped search)은 기본 범위를 분명히 보여 주고, 신중히 쓴다. — NN/g는 범위 제한 검색이 더 빠르고 정확할 수 있지만 사용자가 범위를 못 보거나 오해하거나 잊는다고 경고한다.
- 오타·모호한 검색어·사이트와 다른 용어도 찾아 주도록 질의를 보정한다. — NN/g는 오타·철자 오류·모호한 용어·사이트 용어와 맞지 않는 낱말을 허용하도록 질의를 보정하면 사이트 검색 정확도가 좋아진다고 한다.

접근성에서 걸리는 곳:

- 자동완성은 ARIA 콤보박스 패턴(화살표로 제안 이동, Enter 선택, Esc 닫기)
- 결과 개수·필터 적용 결과를 상태 메시지로 알린다(WCAG 4.1.3)
- 필터 적용 후 포커스를 잃지 않게 하고, 결과 영역으로 건너뛰는 링크를 둔다
- 검색어 강조는 굵기 등 색 외 단서를 함께 쓴다

관련 UI 패턴: 사이트 검색과 자동완성, 패싯 필터와 정렬, 무한 스크롤 vs 페이지네이션 vs 더보기, 빈 상태, 카드 UI, 지각 성능 기법(낙관적 UI·프리페치)

참고할 실제 서비스:

- [Google Search — 자동완성·철자 제안·결과 유형 혼합의 기준](https://www.google.com)
- [Algolia — 즉시 검색(instant search)과 패싯 UI 구현 사례](https://www.algolia.com)
- [Airbnb — 지도·필터·목록을 함께 쓰는 검색 결과](https://www.airbnb.com)
- [Booking.com — 많은 필터와 정렬을 다루는 결과 화면](https://www.booking.com)
- [Kagi — 광고 없는 검색 결과와 사이트 순위 조정](https://kagi.com)
- [Pagefind — 정적 사이트용 검색 UI와 결과 하이라이트](https://pagefind.app)
- [Meilisearch — 오타를 허용하는 검색 엔진과 데모 UI](https://www.meilisearch.com)
- [무신사 MUSINSA — 국내 커머스 검색의 필터 칩·정렬 구성](https://www.musinsa.com/)

이 유형의 화면을 더 볼 수 있는 곳:

- [SaaSFrame — Search pattern](https://www.saasframe.io/patterns/search)
- [SaaSUI — Search](https://www.saasui.design/pattern/search)
- [Baymard — Ecommerce Design Examples](https://baymard.com/ecommerce-design-examples)
- [Nicelydone — Search engine](https://nicelydone.club/examples/apps/categories/search-engine)

근거 출처:

- [3 Guidelines for Search Engine "No Results" Pages (NN/g)](https://www.nngroup.com/articles/search-no-results-serp/)
- [Search Bar UI: Definition & UX Design Inspiration (Baymard)](https://baymard.com/blog/search-bar-ui)
- [Site Search Suggestions (NN/g)](https://www.nngroup.com/articles/site-search-suggestions/)
- [User Intent Affects Filter Design (NN/g)](https://www.nngroup.com/articles/applying-filters/)
- [What Is an Ecommerce Filter? UI Best Practices (Baymard)](https://baymard.com/blog/ecommerce-filter-ui)
- [Scoped Search: Dangerous, but Sometimes Useful (NN/g)](https://www.nngroup.com/articles/scoped-search/)
- [7 Ways to Improve Your Website’s or Intranet’s Built-In Search Engine (NN/g)](https://www.nngroup.com/articles/internal-website-search/)
