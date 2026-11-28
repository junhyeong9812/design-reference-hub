# 논문·연구

"왜 그렇게 설계하는가"의 근거가 되는 연구를 모은 목록입니다. 항목마다 핵심 발견과 UI 설계에 주는 시사점을 적었습니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `papers.html`을 엽니다.

전체 345개 항목이 아래 13개 유형으로 나뉘어 있습니다.

- HCI 고전·법칙: 20개
- AI·대화형 인터페이스: 43개
- 지각·심미·첫인상: 30개
- 디자인 시스템·협업: 16개
- 타이포·가독성: 28개
- 모바일·터치: 32개
- 접근성: 59개
- 폼·내비게이션·검색: 26개
- 성능·대기 지각: 13개
- 모션: 16개
- 다크 패턴·윤리: 25개
- 반응형·적응형: 8개
- 평가 방법·지표: 29개

## HCI 고전·법칙 (20개)

### [The information capacity of the human motor system in controlling the amplitude of movement](https://doi.org/10.1037/h0055392)

Paul M. Fitts · 1954 · Journal of Experimental Psychology 47(6)

분류: 논문

목표물까지 이동 시간은 거리에 비례하고 목표 크기에 반비례하는 로그 관계(난이도 지수 ID)를 따른다.

UI 설계에 주는 시사점: 자주 누르는 버튼은 크게, 커서·손가락이 있는 곳 가까이 두고 화면 가장자리·모서리를 활용하라.

### [On the rate of gain of information](https://doi.org/10.1080/17470215208416600)

W. E. Hick · 1952 · Quarterly Journal of Experimental Psychology 4(1)

분류: 논문

선택 반응 시간은 대안 수의 로그에 비례해 증가한다(힉의 법칙).

UI 설계에 주는 시사점: 한 번에 보여주는 선택지를 줄이고 묶어서(범주화) 결정 시간을 줄여라.

### [Stimulus information as a determinant of reaction time](https://doi.org/10.1037/h0056940)

Ray Hyman · 1953 · Journal of Experimental Psychology 45(3)

분류: 논문

반응 시간은 선택지 개수 자체보다 자극이 전달하는 정보량(확률·빈도 반영)에 선형 비례한다.

UI 설계에 주는 시사점: 자주 쓰는 선택지를 눈에 띄게·앞에 두어 예측 가능성을 높이면 선택이 빨라진다.

### [The magical number seven, plus or minus two: Some limits on our capacity for processing information](https://doi.org/10.1037/h0043158)

George A. Miller · 1956 · Psychological Review 63(2)

분류: 논문

절대 판단과 즉시 기억의 용량에는 약 7±2라는 한계가 있으며, 청킹으로 이를 확장할 수 있다.

UI 설계에 주는 시사점: 사용자가 기억해야 할 정보를 줄이고 덩어리(청크)로 묶어 제시하라 — 단 메뉴 항목 수를 7개로 제한하라는 뜻은 아니다.

### [The magical number 4 in short-term memory: A reconsideration of mental storage capacity](https://doi.org/10.1017/S0140525X01003922)

Nelson Cowan · 2001 · Behavioral and Brain Sciences 24(1)

분류: 논문

청킹을 통제하면 작업 기억의 실제 용량은 약 4개 청크 수준이다.

UI 설계에 주는 시사점: 단계마다 사용자가 동시에 붙들어야 하는 항목을 3~4개 이하로 유지하고 나머지는 화면에 보이게 하라(재인>회상).

### [Response time in man-computer conversational transactions](https://doi.org/10.1145/1476589.1476628)

Robert B. Miller · 1968 · AFIPS Fall Joint Computer Conference 1968

분류: 논문 / 공개 열람(추정)

대화형 시스템에서 응답 시간의 심리적 허용 한계(0.1초·2초·10초 등)를 과제 유형별로 제시한 고전.

UI 설계에 주는 시사점: 즉각 반응해야 할 조작(클릭 피드백)은 0.1초 안에, 그 이상 걸리면 진행 상태를 보여라.

### [The keystroke-level model for user performance time with interactive systems](https://doi.org/10.1145/358886.358895)

Stuart K. Card, Thomas P. Moran, Allen Newell · 1980 · Communications of the ACM 23(7)

분류: 논문 / 공개 열람(추정)

키 입력·포인팅·손 이동·정신 준비 등 기본 연산의 시간 합으로 숙련자의 작업 시간을 예측할 수 있다(KLM).

UI 설계에 주는 시사점: 대안 설계를 사용자 테스트 전에 KLM으로 조작 단계 수·시간을 비교해 효율적인 흐름을 고르라.

### [The GOMS family of user interface analysis techniques: Comparison and contrast](https://doi.org/10.1145/235833.236054)

Bonnie E. John, David E. Kieras · 1996 · ACM Transactions on Computer-Human Interaction 3(4)

분류: 논문 / 공개 열람(추정)

KLM·CMN-GOMS·NGOMSL·CPM-GOMS 등 GOMS 계열 기법을 비교하고 적용 조건을 정리했다.

UI 설계에 주는 시사점: 반복적·숙련 과업(업무 도구 등)의 효율 개선 시 GOMS 분석으로 병목 단계를 정량적으로 찾으라.

### [Direct manipulation: A step beyond programming languages](https://doi.org/10.1109/MC.1983.1654471)

Ben Shneiderman · 1983 · IEEE Computer 16(8)

분류: 논문

객체의 지속적 시각 표현, 명령어 대신 물리적 조작, 즉각적·가역적 피드백이 직접 조작 인터페이스의 핵심이다.

UI 설계에 주는 시사점: 대상은 늘 보이게, 조작 결과는 즉시 보이게, 모든 조작은 되돌릴 수 있게 설계하라.

### [Direct manipulation interfaces](https://doi.org/10.1207/s15327051hci0104_2)

Edwin L. Hutchins, James D. Hollan, Donald A. Norman · 1985 · Human–Computer Interaction 1(4)

분류: 논문

직접 조작감은 실행의 간극(gulf of execution)과 평가의 간극(gulf of evaluation)을 줄이는 데서 나온다.

UI 설계에 주는 시사점: 사용자의 의도→조작, 시스템 상태→해석 사이의 간극을 줄이도록 조작 대상과 상태를 명시적으로 보여라.

### [Design rules based on analyses of human error](https://doi.org/10.1145/2163.358092)

Donald A. Norman · 1983 · Communications of the ACM 26(4)

분류: 논문

사용자 오류를 실수(slip)와 착오(mistake)로 구분하고, 모드 오류 등 오류 유형별 설계 원칙을 제시했다.

UI 설계에 주는 시사점: 모드를 최소화하고 위험한 조작은 확인·되돌리기를 제공해 실수가 피해로 이어지지 않게 하라.

### [Affordance, conventions, and design](https://doi.org/10.1145/301153.301168)

Donald A. Norman · 1999 · interactions 6(3)

분류: 논문

화면 UI에서 중요한 것은 실제 어포던스가 아니라 '지각된 어포던스'와 문화적 관례이며, 이를 혼동하면 안 된다고 정리했다.

UI 설계에 주는 시사점: 버튼·링크 등은 관례적 시각 단서(형태·밑줄·그림자)로 '누를 수 있음'을 분명히 신호하라.

### [Technology affordances](https://doi.org/10.1145/108844.108856)

William W. Gaver · 1991 · CHI 1991

분류: 논문 / 공개 열람(추정)

어포던스를 지각 가능 여부에 따라 지각된·숨겨진·거짓 어포던스로 구분하고 순차적·중첩 어포던스 개념을 제시했다.

UI 설계에 주는 시사점: 조작 가능한 요소는 보이게(숨겨진 어포던스 제거), 조작 불가한 요소는 조작 가능해 보이지 않게(거짓 어포던스 제거) 하라.

### [Beyond Fitts' law: Models for trajectory-based HCI tasks](https://doi.org/10.1145/258549.258760)

Johnny Accot, Shumin Zhai · 1997 · CHI 1997

분류: 논문 / 공개 열람(추정)

좁은 통로를 따라 이동하는 과제의 시간은 경로 길이/폭에 비례한다(스티어링 법칙).

UI 설계에 주는 시사점: 계단식 하위 메뉴처럼 좁은 경로를 따라가야 하는 UI는 통로를 넓히거나 지연 닫힘으로 경로 이탈을 허용하라.

### [Fitts' law as a research and design tool in human-computer interaction](https://doi.org/10.1207/s15327051hci0701_3)

I. Scott MacKenzie · 1992 · Human–Computer Interaction 7(1)

분류: 논문

Shannon 공식 등 피츠 법칙의 HCI 적용 방법을 정리해 포인팅 장치·UI 비교의 표준 도구로 만들었다.

UI 설계에 주는 시사점: 타깃 크기·거리 설계 결정을 피츠 법칙으로 정량 비교하라.

### [Towards a standard for pointing device evaluation, perspectives on 27 years of Fitts' law research in HCI](https://doi.org/10.1016/j.ijhcs.2004.09.001)

R. William Soukoreff, I. Scott MacKenzie · 2004 · International Journal of Human-Computer Studies 61(6)

분류: 논문

유효 폭·처리량(throughput) 기반의 피츠 법칙 평가 표준(ISO 9241-9 정합)을 제안했다.

UI 설계에 주는 시사점: 입력 장치·타깃 설계 실험은 처리량 지표로 보고해 결과를 비교 가능하게 하라.

### [Cognitive load during problem solving: Effects on learning](https://doi.org/10.1207/s15516709cog1202_4)

John Sweller · 1988 · Cognitive Science 12(2)

분류: 논문

문제 해결 중 과도한 인지 부하는 학습(스키마 형성)을 방해한다는 인지 부하 이론의 출발점.

UI 설계에 주는 시사점: 불필요한 장식·정보를 걷어내고 한 화면에서 처리해야 할 정보량을 줄여 외재적 인지 부하를 낮춰라.

### [When choice is demotivating: Can one desire too much of a good thing?](https://doi.org/10.1037/0022-3514.79.6.995)

Sheena S. Iyengar, Mark R. Lepper · 2000 · Journal of Personality and Social Psychology 79(6)

분류: 논문

선택지가 많은 조건(24종)보다 적은 조건(6종)에서 실제 구매·참여율과 만족도가 더 높았다(선택 과부하).

UI 설계에 주는 시사점: 선택지를 무작정 늘리지 말고 추천·필터·기본값으로 고려 대상을 좁혀 주라.

### [Do defaults save lives?](https://doi.org/10.1126/science.1091721)

Eric J. Johnson, Daniel Goldstein · 2003 · Science 302(5649)

분류: 논문

장기 기증 동의 방식이 옵트아웃(기본 동의)인 국가는 옵트인 국가보다 동의율이 극적으로 높았다 — 기본값의 강력한 효과.

UI 설계에 주는 시사점: 기본값은 사용자에게 가장 이로운 선택으로 설정하라(기본값을 사업자 이익 쪽으로 두는 것은 다크 패턴이 된다).

### [First Principles of Interaction Design (Revised & Expanded)](https://asktog.com/atc/principles-of-interaction-design/)

Bruce Tognazzini · 2014 · AskTog

분류: 표준·기술문서 / 공개 열람(추정)

예측(Anticipation)·자율성·일관성·기본값·발견 가능성·피츠 법칙·지연 감소·작업 보호 등 19가지 인터랙션 설계 원칙을 정리했다.

UI 설계에 주는 시사점: 설계 리뷰 체크리스트로 활용하되, 특히 '사용자 작업을 절대 잃지 않게(Protect Users' Work)'를 기본 요건으로 두라.


## AI·대화형 인터페이스 (43개)

### [Principles of mixed-initiative user interfaces](https://doi.org/10.1145/302979.303030)

Eric Horvitz · 1999 · CHI 1999

분류: 논문 / 공개 열람(추정)

자동화 서비스와 직접 조작을 결합할 때 불확실성·비용·편익을 고려해 개입 시점과 방식을 정하는 12가지 원칙을 제시했다.

UI 설계에 주는 시사점: 자동 기능은 확신이 낮을 때 묻고, 쉽게 무시·수정할 수 있게 하며, 개입 비용이 이익보다 클 때는 끼어들지 마라.

### [Guidelines for human-AI interaction](https://doi.org/10.1145/3290605.3300233)

Saleema Amershi 외 · 2019 · CHI 2019

분류: 논문

Microsoft 연구진이 20년 연구를 종합해 처음·상호작용 중·오류 시·시간 경과 4단계의 18개 인간-AI 상호작용 가이드라인을 만들고 검증했다.

UI 설계에 주는 시사점: AI 기능은 '무엇을 할 수 있고 얼마나 잘하는지'를 알리고, 오류 시 쉽게 무시·수정·되돌릴 수 있게 하라.

### [Trust in automation: Designing for appropriate reliance](https://doi.org/10.1518/hfes.46.1.50_30392)

John D. Lee, Katrina A. See · 2004 · Human Factors 46(1)

분류: 논문

자동화 신뢰는 성능·과정·목적 정보에 기반하며, 목표는 신뢰 극대화가 아니라 실제 능력에 맞는 '적정 신뢰'다.

UI 설계에 주는 시사점: AI 결과에 신뢰도·근거를 표시해 과신과 불신을 모두 줄여라.

### [Humans and automation: Use, misuse, disuse, abuse](https://doi.org/10.1518/001872097778543886)

Raja Parasuraman, Victor Riley · 1997 · Human Factors 39(2)

분류: 논문

자동화에 대한 과의존(misuse)·불사용(disuse)·설계자 남용(abuse)의 원인과 대책을 정리했다.

UI 설계에 주는 시사점: 자동화 실패 가능성을 사용자에게 알리고 사람이 개입할 수 있는 지점을 남겨라.

### [Questioning the AI: Informing design practices for explainable AI user experiences](https://doi.org/10.1145/3313831.3376590)

Q. Vera Liao, Daniel Gruen, Sarah Miller · 2020 · CHI 2020

분류: 논문

XAI 실무자 인터뷰로 사용자 질문(왜/왜 아닌가/만약에 등) 기반의 설명 요구 질문 목록(question bank)을 제시했다.

UI 설계에 주는 시사점: 설명 UI는 기술적 방법이 아니라 사용자가 실제로 묻는 질문(왜 이 결과인가 등)에서 출발해 설계하라.

### [Re-examining whether, why, and how human-AI interaction is uniquely difficult to design](https://doi.org/10.1145/3313831.3376301)

Qian Yang 외 · 2020 · CHI 2020

분류: 논문

AI는 능력의 불확실성과 출력 복잡성 때문에 기존 UX 프로세스(프로토타이핑 등)로 설계하기 어렵다.

UI 설계에 주는 시사점: AI 기능 프로토타입은 실제 모델 출력(오류 포함)으로 테스트하라 — 이상적 목업만으로는 부족하다.

### [Will you accept an imperfect AI? Exploring designs for adjusting end-user expectations of AI systems](https://doi.org/10.1145/3290605.3300641)

Rafal Kocielnik, Saleema Amershi, Paul N. Bennett · 2019 · CHI 2019

분류: 논문

정확도 안내·예시 등 기대 조정 설계가 불완전한 AI에 대한 수용도와 만족을 높였다.

UI 설계에 주는 시사점: AI 기능 첫 사용 시 정확도·한계를 미리 알려 기대치를 맞춰라.

### [Does the whole exceed its parts? The effect of AI explanations on complementary team performance](https://doi.org/10.1145/3411764.3445717)

Gagan Bansal 외 · 2021 · CHI 2021

분류: 논문

AI 설명은 AI가 틀린 경우에도 사람의 수용을 늘려, 인간-AI 팀 성능을 기대만큼 높이지 못했다.

UI 설계에 주는 시사점: 설명을 붙인다고 신뢰가 '적정'해지지 않는다 — 불확실성 표시와 사람의 독립 판단 단계를 함께 설계하라.

### [To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making](https://doi.org/10.1145/3449287)

Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos · 2021 · Proceedings of the ACM on HCI 5 (CSCW 2021)

분류: 논문

AI 추천을 보기 전 먼저 스스로 판단하게 하는 등 '인지 강제 기능'이 과의존을 줄였지만 사용자 선호는 낮았다.

UI 설계에 주는 시사점: 고위험 판단에는 AI 답을 보기 전 사용자의 판단을 먼저 받는 단계를 고려하라.

### [Explanations can reduce overreliance on AI systems during decision-making](https://doi.org/10.1145/3579605)

Helena Vasconcelos 외 · 2023 · Proceedings of the ACM on HCI 7 (CSCW 2023)

분류: 논문

설명이 검증 비용을 줄여줄 때(과제가 어렵고 설명이 쉬울 때) 과의존이 감소했다.

UI 설계에 주는 시사점: AI 결과를 사용자가 쉽게 검증할 수 있게 근거·출처를 확인하기 쉬운 형태로 보여라.

### [Manipulating and measuring model interpretability](https://doi.org/10.1145/3411764.3445315)

Forough Poursabzi-Sangdeh 외 · 2021 · CHI 2021

분류: 논문

투명한(해석 가능한) 모델은 사용자의 예측 시뮬레이션을 돕지만 모델 오류 탐지에는 오히려 방해가 될 수 있었다(정보 과부하).

UI 설계에 주는 시사점: 설명 정보는 많을수록 좋은 것이 아니다 — 핵심 근거만 간결하게 보여라.

### [On human predictions with explanations and predictions of machine learning models: A case study on deception detection](https://doi.org/10.1145/3287560.3287590)

Vivian Lai, Chenhao Tan · 2019 · ACM FAT* 2019

분류: 논문

기계 예측과 설명을 함께 보여주면 사람의 정확도는 높아졌지만, 사람이 기계를 과도하게 따르는 경향도 커졌다.

UI 설계에 주는 시사점: AI 제안을 기본 선택으로 미리 적용하지 말고 사람의 확인을 받아라.

### ["Hello AI": Uncovering the onboarding needs of medical practitioners for human-AI collaborative decision-making](https://doi.org/10.1145/3359206)

Carrie J. Cai 외 · 2019 · Proceedings of the ACM on HCI 3 (CSCW 2019)

분류: 논문 / 공개 열람(추정)

전문가들은 AI 사용 전 능력·한계·설계 목적·작동 관점 등 '파트너 정보'를 알고 싶어 했다.

UI 설계에 주는 시사점: AI 도구 온보딩에 강점·약점·학습 데이터 범위를 설명하라.

### [Human-centered artificial intelligence: Reliable, safe & trustworthy](https://doi.org/10.1080/10447318.2020.1741118)

Ben Shneiderman · 2020 · International Journal of Human–Computer Interaction 36(6)

분류: 논문

높은 자동화와 높은 인간 통제는 양자택일이 아니며, 둘을 동시에 달성하는 2차원 HCAI 프레임워크를 제안했다.

UI 설계에 주는 시사점: AI 자동화 기능에도 미리보기·승인·되돌리기 같은 인간 통제 장치를 함께 설계하라.

### ["Like having a really bad PA": The gulf between user expectation and experience of conversational agents](https://doi.org/10.1145/2858036.2858288)

Ewa Luger, Abigail Sellen · 2016 · CHI 2016

분류: 논문

음성 비서 사용자는 높은 기대와 실제 능력 간 큰 간극을 경험했고 단순 작업으로 사용을 축소했다.

UI 설계에 주는 시사점: 대화형 인터페이스는 할 수 있는 일을 구체적으로 알려 과도한 기대를 막아라.

### ["What can I help you with?": Infrequent users' experiences of intelligent personal assistants](https://doi.org/10.1145/3098279.3098539)

Benjamin R. Cowan 외 · 2017 · MobileHCI 2017

분류: 논문

드물게 쓰는 사용자는 음성 비서의 기능 파악 어려움·공공장소에서의 사회적 민망함·신뢰 부족을 겪었다.

UI 설계에 주는 시사점: 음성 UI에는 기능 발견을 돕는 예시 명령과 화면 대체 수단을 제공하라.

### [Voice interfaces in everyday life](https://doi.org/10.1145/3173574.3174214)

Martin Porcheron 외 · 2018 · CHI 2018

분류: 논문

가정 내 음성 비서 사용은 대화라기보다 다른 활동 사이에 끼워 넣는 짧은 명령 형태였다.

UI 설계에 주는 시사점: 음성 명령은 짧고 독립적인 요청 단위로 설계하라.

### [Resilient chatbots: Repair strategy preferences for conversational breakdowns](https://doi.org/10.1145/3290605.3300484)

Zahra Ashktorab 외 · 2019 · CHI 2019

분류: 논문

대화 실패 시 사용자는 선택지 제시·키워드 확인 등 명시적 복구 전략을 선호했다.

UI 설계에 주는 시사점: 챗봇이 이해 못 했을 때는 '다시 말씀해 주세요' 대신 가능한 선택지를 제시하라.

### [Chatbots and the new world of HCI](https://doi.org/10.1145/3085558)

Asbjørn Følstad, Petter Bae Brandtzæg · 2017 · interactions 24(4)

분류: 논문

챗봇 시대에는 화면 요소 설계보다 대화 흐름·서비스 설계가 HCI의 핵심 대상이 된다고 주장했다.

UI 설계에 주는 시사점: 대화형 UI에서는 화면 대신 대화 흐름·오류 복구·전환 시점을 설계 대상으로 삼아라.

### [Why Johnny can't prompt: How non-AI experts try (and fail) to design LLM prompts](https://doi.org/10.1145/3544548.3581388)

J.D. Zamfirescu-Pereira 외 · 2023 · CHI 2023

분류: 논문

비전문가는 LLM 프롬프트를 사람과의 대화처럼 작성하고, 체계적 시험 없이 과일반화하는 경향을 보였다.

UI 설계에 주는 시사점: 빈 프롬프트 창 대신 예시·템플릿·단계적 가이드를 제공하라.

### [Bridging the gulf of envisioning: Cognitive challenges in prompt based interactions with LLMs](https://doi.org/10.1145/3613904.3642754)

Hari Subramonyam 외 · 2024 · CHI 2024

분류: 논문

사용자가 LLM에 원하는 결과를 '구상하고 표현하는' 단계에서 능력·지시·결과 예측의 간극을 겪는다.

UI 설계에 주는 시사점: 생성형 AI UI는 결과 예시·가능 범위·편집 가능한 중간 산출물을 보여 구상 간극을 줄여라.

### [Design principles for generative AI applications](https://doi.org/10.1145/3613904.3642466)

Justin D. Weisz 외 · 2024 · CHI 2024

분류: 논문

IBM 연구진이 생성형 AI 앱의 6가지 설계 원칙(책임 있는 설계, 생성 다양성, 불완전성 설계, 공동 창작, 탐색 지원, 적절한 신뢰 등)을 제시했다.

UI 설계에 주는 시사점: 여러 결과 후보를 보여주고 생성물의 불완전함을 표시하며 쉽게 다듬을 수 있게 하라.

### [The metacognitive demands and opportunities of generative AI](https://doi.org/10.1145/3613904.3642902)

Lev Tankelevitch 외 · 2024 · CHI 2024

분류: 논문

생성형 AI 사용은 목표 설정·결과 평가·의존 판단 등 높은 메타인지 부담을 요구한다.

UI 설계에 주는 시사점: AI UI에 계획·점검을 돕는 장치(목표 명료화 질문, 결과 검증 체크리스트)를 넣어라.

### [The impact of generative AI on critical thinking: Self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers](https://doi.org/10.1145/3706598.3713778)

Hao-Ping (Hank) Lee 외 · 2025 · CHI 2025

분류: 논문

지식근로자 319명 조사에서 AI에 대한 신뢰가 높을수록 비판적 사고 노력이 줄고, 자기 확신이 높을수록 늘었다.

UI 설계에 주는 시사점: AI 결과를 검토·수정하도록 유도하는 UI(근거 확인, 차이 강조)를 제공하라.

### ["I'm not sure, but...": Examining the impact of large language models' uncertainty expression on user reliance and trust](https://doi.org/10.1145/3630106.3658941)

Sunnie S. Y. Kim 외 · 2024 · ACM FAccT 2024

분류: 논문

LLM이 1인칭 불확실성 표현('확실하지 않지만')을 쓰면 사용자의 과의존이 줄고 정확도가 높아졌다.

UI 설계에 주는 시사점: AI가 확신이 낮을 때는 자연어로 불확실성을 표현하게 하라.

### [What large language models know and what people think they know](https://doi.org/10.1038/s42256-024-00976-7)

Mark Steyvers 외 · 2025 · Nature Machine Intelligence 7

분류: 논문

사람들은 LLM 답변의 정확도를 과대평가했고, 설명이 길수록 더 확신했으나 실제 정확도와는 무관했다.

UI 설계에 주는 시사점: 답변 길이로 신뢰를 유도하지 말고 모델의 실제 확신도를 표시하라.

### [Co-writing with opinionated language models affects users' views](https://doi.org/10.1145/3544548.3581196)

Maurice Jakesch 외 · 2023 · CHI 2023

분류: 논문

특정 의견으로 편향된 글쓰기 AI 자동완성을 쓴 사용자는 글뿐 아니라 이후 태도도 그 방향으로 바뀌었다.

UI 설계에 주는 시사점: AI 자동완성·제안은 사용자의 의견을 바꿀 수 있으므로 편향을 점검하고 제안임을 분명히 표시하라.

### [CoAuthor: Designing a human-AI collaborative writing dataset for exploring language model capabilities](https://doi.org/10.1145/3491102.3502030)

Mina Lee, Percy Liang, Qian Yang · 2022 · CHI 2022

분류: 논문

GPT-3와 사람의 공동 글쓰기 1,445회 기록을 데이터셋으로 공개해 제안 수용·수정 패턴을 분석했다.

UI 설계에 주는 시사점: AI 제안은 쉽게 수락·거절·부분 편집할 수 있게 하라.

### [Expectation vs. experience: Evaluating the usability of code generation tools powered by large language models](https://doi.org/10.1145/3491101.3519665)

Priyan Vaithilingam, Tianyi Zhang, Elena L. Glassman · 2022 · CHI 2022 Extended Abstracts

분류: 논문

Copilot은 과제 시간을 줄이지 못했지만 출발점을 제공해 선호되었고, 생성 코드의 이해·검증이 어려웠다.

UI 설계에 주는 시사점: AI 생성물은 검증하기 쉬운 단위로 쪼개 제시하라.

### [Reading between the lines: Modeling user behavior and costs in AI-assisted programming](https://doi.org/10.1145/3613904.3641936)

Hussein Mozannar 외 · 2024 · CHI 2024

분류: 논문

Copilot 사용 시간의 상당 부분이 제안을 검토·확인하는 데 쓰였다(CUPS 분류).

UI 설계에 주는 시사점: AI 제안의 검토 비용을 줄이도록 제안 빈도·길이·표시 방식을 조절하라.

### [Experimental evidence on the productivity effects of generative artificial intelligence](https://doi.org/10.1126/science.adh2586)

Shakked Noy, Whitney Zhang · 2023 · Science 381(6654)

분류: 논문

ChatGPT를 쓴 전문 글쓰기 과제에서 소요 시간이 40% 줄고 품질이 18% 올랐으며, 능력 낮은 사람의 이득이 컸다.

UI 설계에 주는 시사점: 생성형 AI는 초안 생성 단계에 배치하고 사람이 편집하는 흐름으로 설계하라.

### [Generative AI at work](https://doi.org/10.1093/qje/qjae044)

Erik Brynjolfsson, Danielle Li, Lindsey Raymond · 2025 · The Quarterly Journal of Economics 140(2)

분류: 논문

고객 상담원 5,000여 명에서 AI 보조 도입 시 생산성이 평균 14% 올랐고 초보자 이득이 가장 컸다.

UI 설계에 주는 시사점: AI 제안은 숙련자의 모범 사례를 초보자에게 전달하는 방향으로 설계하라.

### [Navigating the jagged technological frontier: Field experimental evidence of the effects of AI on knowledge worker productivity and quality](https://doi.org/10.2139/ssrn.4573321)

Fabrizio Dell'Acqua 외 · 2023 · Harvard Business School Working Paper 24-013

분류: 연구 보고서 / 공개 열람(추정)

BCG 컨설턴트 실험에서 AI 능력 범위 안의 과제는 성과가 크게 올랐지만 범위 밖 과제에서는 정답률이 떨어졌다(들쭉날쭉한 경계, jagged frontier).

UI 설계에 주는 시사점: AI가 잘하는 과제와 못하는 과제의 경계를 UI에서 알려라.

### [People + AI Guidebook](https://pair.withgoogle.com/guidebook/)

Google PAIR · 2019 · Google

분류: 표준·기술문서 / 공개 열람(추정)

사용자 요구 정의, 데이터 수집, 멘탈 모델, 설명과 신뢰, 피드백과 통제, 오류와 우아한 실패 등 AI 제품 설계 방법을 정리했다(2021 개정).

UI 설계에 주는 시사점: AI 기능에 사용자 피드백 경로와 '우아한 실패' 대안을 반드시 설계하라.

### [Creating General User Models from Computer Use](https://doi.org/10.1145/3746059.3747722)

Omar Shaikh, Shardul Sapkota, Shan Rizvi, Eric Horvitz, Joon Sung Park, Diyi Yang, Michael S. Bernstein · 2025 · UIST 2025 — UIST 2025 Honorable Mention (uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

화면 스크린샷 같은 비정형 관찰로 사용자의 행동·지식·선호를 신뢰도가 붙은 자연어 명제로 쌓는 범용 사용자 모델(GUM) 구조를 제안했다.

UI 설계에 주는 시사점: 개인화·선제적 지원 기능을 설계할 때, 사용자 모델이 무엇을 추론했는지와 그 신뢰도를 사용자가 볼 수 있게 하는 방식을 함께 고민하라.

### [ImaginationVellum: Generative-AI Ideation Canvas with Spatial Prompts, Generative Strokes, and Ideation History](https://doi.org/10.1145/3746059.3747631)

Nicolai Marquardt, Asta Roseway, Hugo Romat, Payod Panda, Michel Pahud, Gonzalo Ramos, Steven M. Drucker, Andrew D. Wilson, Ken Hinckley, Nathalie Riche · 2025 · UIST 2025 — UIST 2025 Honorable Mention (uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

캔버스 전체를 프롬프트로 쓰는 생성형 AI 아이디어 스케치 도구 ImaginationVellum을 제안했다. 요소의 공간 배치·근접·구성이 생성 결과를 조종하며, 자유 획으로 생성 파라미터를 조절하는 Generative Strokes를 도입했다.

UI 설계에 주는 시사점: 텍스트 프롬프트 입력창 하나에 기대지 말고, 배치와 직접 조작으로 생성형 AI를 조종하는 인터페이스를 검토하라.

### [NeuroSync: Intent-Aware Code-Based Problem Solving via Direct LLM Understanding Modification](https://doi.org/10.1145/3746059.3747668)

Wenshuo Zhang, Leixian Shen, Shuchang Xu, Jindu Wang, Jian Zhao, Huamin Qu, Lin-Ping Yuan · 2025 · UIST 2025 — UIST 2025 Honorable Mention (uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

프로그래밍 경험이 적은 사용자가 LLM으로 코드를 만들 때 생기는 의도 불일치를 분석하고, 코드 생성 전에 LLM이 이해한 과제와 관계를 보여 주고 직접 고치게 하는 NeuroSync를 제안했다.

UI 설계에 주는 시사점: AI가 결과를 만들기 전에 자신이 이해한 계획을 사용자에게 보여 주고 수정할 수 있게 하면 여러 차례 되묻는 일을 줄일 수 있다.

### [Steering Semantic Data Processing With DocWrangler](https://doi.org/10.1145/3746059.3747625)

Shreya Shankar, Bhavya Chopra, Mawil Hasan, Stephen Lee, Bjoern Hartmann, Joseph Hellerstein, Aditya Parameswaran, Eugene Wu · 2025 · UIST 2025 — UIST 2025 Honorable Mention (uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

LLM 기반 의미적 데이터 처리 파이프라인을 만드는 혼합 주도형 IDE DocWrangler를 제안했다. 데이터 위 메모 기능 등으로 사용자·데이터·파이프라인 사이의 간극을 줄인다.

UI 설계에 주는 시사점: LLM 결과물을 검토하는 화면에는 결과 옆에서 바로 관찰을 메모하고 추적하는 기능을 넣어 사용자가 데이터를 이해하며 작업하게 하라.

### [Attribution Gradients: Incrementally Unfolding Citations for Critical Examination of Attributed AI Answers](https://doi.org/10.1145/3830398.3830624)

Hita Kambhamettu, Alyssa Hwang, Philippe Laban, Andrew Head · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

AI 답변 엔진의 인용 링크가 무엇을 담았는지 알기 어렵다는 문제에 대해, 근거 수·지지/반박 발췌·출처 링크·설명을 한곳에 모으고 2차 인용까지 그 자리에서 펼치는 attribution gradients를 제안했다. 실험에서 출처를 더 깊이 읽게 했다.

UI 설계에 주는 시사점: AI 답변의 인용은 링크 번호만 달지 말고, 그 출처가 어떤 근거를 담았는지 미리 보여 주고 제자리에서 펼쳐 볼 수 있게 하라.

### [A Text-Native Interface for Generative Video Authoring](https://doi.org/10.1145/3830398.3830715)

Bruce Liu, Mira Dontcheva, Ding Li · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

문서 하나에 글을 쓰는 것만으로 자산 정의·장면 구성·샷 생성·편집·오디오 추가까지 하는 텍스트 중심 생성형 영상 저작 도구 Doki를 만들었다. 10명 일주일 일지 연구에서 46편을 만들었고, 초안까지 빨라졌지만 모델 예측 가능성과 정밀 제어에는 한계가 보고됐다.

UI 설계에 주는 시사점: 전문 도구가 필요한 작업도 익숙한 글쓰기 형태로 감싸면 진입 장벽이 낮아진다. 다만 생성 결과의 예측 가능성과 세밀한 제어 수단을 함께 설계하라.

### [Sikuli](https://doi.org/10.1145/1622176.1622213)

Tom Yeh, Tsung-Hsiang Chang, Robert C. Miller · 2009 · UIST 2009 — UIST 2026 Lasting Impact Award (uist.acm.org/2026/awards)

분류: 논문

GUI 요소의 스크린샷으로 도움말을 검색하고 화면 패턴으로 마우스·키보드 동작을 자동화하는 Sikuli를 제안했다. 웹 기반 사용자 연구에서 스크린샷 검색은 배우기 쉽고 키워드보다 빨리 지정할 수 있었다.

UI 설계에 주는 시사점: 사용자가 이름을 모르는 UI 요소는 "보이는 모양"으로 찾게 하는 방법이 있다. 도움말과 자동화 도구에서 시각적 질의를 고려하라.

### [Object-Agent Twins (OATs): Expressive Micro-Agent Avatars for Inanimate Everyday Objects](https://doi.org/10.1145/3830398.3830595)

Daehwa Kim, Chris Harrison · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

주전자·밥그릇·쓰레기통 같은 사물에 센서 데이터로 움직이는 다마고치형 캐릭터를 붙이는 툴킷 OATs를 만들었다. 원시 상태값 대신 캐릭터로 사물 상태를 보여 준다.

UI 설계에 주는 시사점: 상태 알림을 숫자와 데이터로만 보여 주지 말고 성격이 있는 표현으로 바꾸면 사용자가 더 주의를 기울이고 이해할 수 있다.

### [스마트홈 대화형 인터페이스의 의인화 효과 : 음성-채팅 인터랙션 유형에 따른 실험 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002198018)

홍은지, 조광수, 최준호 · 2017 · 한국HCI학회 논문지 12no

분류: 논문

스마트홈 대화형 에이전트 실험에서 의인화 수준이 높고 음성으로 대화할 때 친밀도, 호감도, 이용 의도가 높았다. 채팅에서는 의인화 효과가 나타나지 않았고 음성에서만 나타났다.

UI 설계에 주는 시사점: 음성 에이전트는 성격과 말투를 설계할 가치가 있지만, 채팅형에서는 의인화에 공을 들여도 효과가 작을 수 있다.


## 지각·심미·첫인상 (30개)

### [To see or not to see: The need for attention to perceive changes in scenes](https://doi.org/10.1111/j.1467-9280.1997.tb00427.x)

Ronald A. Rensink, J. Kevin O'Regan, James J. Clark · 1997 · Psychological Science 8(5)

분류: 논문

장면 사이에 짧은 깜빡임이 끼면 사람들은 큰 변화조차 잘 알아차리지 못한다(변화맹).

UI 설계에 주는 시사점: 화면 일부가 바뀔 때(저장 완료·오류·장바구니 추가 등) 하이라이트·전환 효과로 변화를 명시적으로 알려라.

### [Gorillas in our midst: Sustained inattentional blindness for dynamic events](https://doi.org/10.1068/p281059)

Daniel J. Simons, Christopher F. Chabris · 1999 · Perception 28(9)

분류: 논문

다른 과제에 집중하면 시야 한가운데의 예상 밖 사건(고릴라)도 약 절반이 보지 못한다(무주의 맹시).

UI 설계에 주는 시사점: 중요한 알림을 사용자의 현재 과제 흐름(시선이 가는 위치) 안에 배치하라 — 주변부 배너는 놓치기 쉽다.

### [Untersuchungen zur Lehre von der Gestalt. II](https://doi.org/10.1007/BF00410640)

Max Wertheimer · 1923 · Psychologische Forschung 4

분류: 논문

근접·유사·연속·폐합 등 지각적 군집화 원리(게슈탈트 법칙)를 체계화한 고전.

UI 설계에 주는 시사점: 관련 요소는 가깝게·비슷하게, 무관한 요소는 간격으로 분리해 구조가 한눈에 읽히게 하라.

### [A century of Gestalt psychology in visual perception: I. Perceptual grouping and figure–ground organization](https://doi.org/10.1037/a0029333)

Johan Wagemans 외 · 2012 · Psychological Bulletin 138(6)

분류: 논문

100년간의 게슈탈트 지각 연구(군집화·전경-배경)를 현대 실험 근거로 재정리한 리뷰.

UI 설계에 주는 시사점: 간격·정렬·공통 영역(카드·배경색)을 의도적으로 써서 정보 그룹을 표현하라.

### [Rethinking perceptual organization: The role of uniform connectedness](https://doi.org/10.3758/BF03200760)

Stephen Palmer, Irvin Rock · 1994 · Psychonomic Bulletin & Review 1(1)

분류: 논문

같은 색·질감으로 연결된 영역(균일 연결성)이 근접·유사성보다 강력한 군집 원리임을 제시했다.

UI 설계에 주는 시사점: 관련 항목은 선·박스·배경색으로 연결하면 간격만으로 묶는 것보다 확실히 한 그룹으로 읽힌다.

### [A feature-integration theory of attention](https://doi.org/10.1016/0010-0285(80)90005-5)

Anne M. Treisman, Garry Gelade · 1980 · Cognitive Psychology 12(1)

분류: 논문

색·방향 같은 단일 특징은 병렬로 즉시 탐지(pop-out)되지만, 특징 결합 탐색은 직렬적이고 느리다.

UI 설계에 주는 시사점: 강조할 요소는 하나의 특징(색 또는 크기)으로 주변과 확연히 다르게 만들어라.

### [Guided Search 2.0: A revised model of visual search](https://doi.org/10.3758/BF03200774)

Jeremy M. Wolfe · 1994 · Psychonomic Bulletin & Review 1(2)

분류: 논문

상향식 현저성과 하향식 목표 정보를 합친 활성화 지도가 시각 탐색을 유도한다.

UI 설계에 주는 시사점: 사용자가 찾는 목표의 특징(아이콘 색·형태)을 일관되게 유지해 탐색을 '유도'하라.

### [Graphical perception: Theory, experimentation, and application to the development of graphical methods](https://doi.org/10.1080/01621459.1984.10478080)

William S. Cleveland, Robert McGill · 1984 · Journal of the American Statistical Association 79(387)

분류: 논문

공통 축 위치 > 길이 > 각도 > 면적 > 색 순으로 정량 판단 정확도가 높다.

UI 설계에 주는 시사점: 대시보드 수치 비교는 막대·점(위치·길이)으로 표현하고 파이·면적·색 농도는 보조로만 써라.

### [Attention web designers: You have 50 milliseconds to make a good first impression!](https://doi.org/10.1080/01449290500330448)

Gitte Lindgaard 외 · 2006 · Behaviour & Information Technology 25(2)

분류: 논문

웹페이지 시각 매력 판단은 50ms 노출만으로 형성되며 더 긴 노출의 판단과 높은 상관을 보인다.

UI 설계에 주는 시사점: 첫 화면의 시각적 완성도(정돈·대비·여백)에 투자하라 — 첫인상은 내용을 읽기 전에 결정된다.

### [Evaluating the consistency of immediate aesthetic perceptions of web pages](https://doi.org/10.1016/j.ijhcs.2006.06.009)

Noam Tractinsky 외 · 2006 · International Journal of Human-Computer Studies 64(11)

분류: 논문

500ms 노출의 심미 평가가 10초 노출 평가와 높은 일관성을 보여 즉각적 미적 판단의 안정성을 확인했다.

UI 설계에 주는 시사점: 랜딩 화면 시안은 짧은 노출 테스트(5초 테스트 등)로도 심미 인상을 신뢰성 있게 비교할 수 있다.

### [Apparent usability vs. inherent usability: Experimental analysis on the determinants of the apparent usability](https://doi.org/10.1145/223355.223680)

Masaaki Kurosu, Kaori Kashimura · 1995 · CHI 1995 Conference Companion

분류: 논문 / 공개 열람(추정)

ATM 화면 레이아웃 평가에서 '보이는 사용성'은 실제 사용성보다 심미성과 더 강하게 상관했다(심미성-사용성 효과의 시초, 일본).

UI 설계에 주는 시사점: 보기 좋은 디자인은 사용하기 쉬워 보이게 만든다 — 단, 실사용 테스트로 실제 사용성을 따로 확인하라.

### [Aesthetics and apparent usability: Empirically assessing cultural and methodological issues](https://doi.org/10.1145/258549.258626)

Noam Tractinsky · 1997 · CHI 1997

분류: 논문 / 공개 열람(추정)

Kurosu·Kashimura 연구를 이스라엘에서 재현해 심미성과 지각된 사용성의 상관이 오히려 더 강함을 보였다.

UI 설계에 주는 시사점: 심미성-사용성 효과는 문화권을 넘어 나타나므로 시각 품질을 사용성 설계의 일부로 다루라.

### [What is beautiful is usable](https://doi.org/10.1016/S0953-5438(00)00031-X)

Noam Tractinsky, Adi S. Katz, Dror Ikar · 2000 · Interacting with Computers 13(2)

분류: 논문

실제 사용 후에도 심미성 인식이 지각된 사용성·만족도에 영향을 주었다.

UI 설계에 주는 시사점: 미적 품질이 사용자의 관대함을 만든다는 점을 알되, 이것이 실제 사용성 결함을 가려 테스트 결과를 왜곡할 수 있음에 유의하라.

### [The interplay of beauty, goodness, and usability in interactive products](https://doi.org/10.1207/s15327051hci1904_2)

Marc Hassenzahl · 2004 · Human-Computer Interaction 19(4)

분류: 논문

아름다움(beauty)은 실용적 품질보다 쾌락적 품질(정체성 등)과 더 관련되며, '좋음'은 경험에 따라 변한다.

UI 설계에 주는 시사점: 심미성이 사용성을 자동 보장한다고 가정하지 말고 실용적·쾌락적 품질을 별도로 측정하라.

### [The influence of design aesthetics in usability testing: Effects on user performance and perceived usability](https://doi.org/10.1016/j.apergo.2009.09.002)

Andreas Sonderegger, Juergen Sauer · 2010 · Applied Ergonomics 41(3)

분류: 논문

같은 휴대폰 프로토타입의 미적 버전에서 지각된 사용성뿐 아니라 실제 수행 성과도 더 좋게 나왔다.

UI 설계에 주는 시사점: 사용성 테스트 시 프로토타입의 시각 완성도가 결과에 영향을 주므로 비교 대상 간 미적 수준을 맞춰라.

### [Experimental investigation on the effects of website aesthetics on user performance in different virtual tasks](https://doi.org/10.7717/peerj.6516)

Meinald T. Thielsch, Russell Haines, Leonie Flacke · 2019 · PeerJ 7

분류: 논문 / 공개 열람(추정)

웹사이트 심미성은 주관적 평가에는 강한 영향을, 실제 과제 수행에는 제한적·과제 의존적 영향을 보였다.

UI 설계에 주는 시사점: 심미 개선의 효과를 수행 지표(완료율·시간)로도 따로 검증하라.

### [Predicting users' first impressions of website aesthetics with a quantification of perceived visual complexity and colorfulness](https://doi.org/10.1145/2470654.2481281)

Katharina Reinecke 외 · 2013 · CHI 2013

분류: 논문

시각적 복잡도와 색채감을 계산 지표로 정량화해 첫인상 심미 평가를 예측했으며, 적당히 낮은 복잡도가 선호되었다.

UI 설계에 주는 시사점: 첫 화면은 요소 수·색 수를 줄여 복잡도를 낮추고, 대상 사용자층(나이·문화)에 맞춰 색채 강도를 조정하라.

### [Quantifying visual preferences around the world](https://doi.org/10.1145/2556288.2557052)

Katharina Reinecke, Krzysztof Z. Gajos · 2014 · CHI 2014

분류: 논문

약 4만 명 대상 온라인 실험에서 시각 선호(복잡도·색채)가 국가·연령·교육 수준에 따라 체계적으로 달랐다.

UI 설계에 주는 시사점: 글로벌 서비스는 지역·연령별 시각 선호 차이를 고려해 현지화 테스트를 하라.

### [The role of visual complexity and prototypicality regarding first impression of websites: Working towards understanding aesthetic judgments](https://doi.org/10.1016/j.ijhcs.2012.06.003)

Alexandre N. Tuch 외 · 2012 · International Journal of Human-Computer Studies 70(11)

분류: 논문

Google 연구진 참여 연구로, 낮은 시각 복잡도와 높은 전형성(장르다운 모습)을 가진 사이트가 17~50ms 노출만으로 더 매력적으로 평가되었다.

UI 설계에 주는 시사점: 해당 장르의 관례적 레이아웃(전형성)을 따르고 복잡도를 낮춰라 — 독창성은 관례 위에서 발휘하라.

### [Assessing dimensions of perceived visual aesthetics of web sites](https://doi.org/10.1016/j.ijhcs.2003.09.002)

Talia Lavie, Noam Tractinsky · 2004 · International Journal of Human-Computer Studies 60(3)

분류: 논문

웹 심미성은 '고전적 미(정돈·명료)'와 '표현적 미(창의·독창)'의 두 차원으로 구분된다.

UI 설계에 주는 시사점: 기능 중심 서비스는 고전적 미(질서·정렬·명료함)를 우선 확보하라.

### [Facets of visual aesthetics](https://doi.org/10.1016/j.ijhcs.2010.05.006)

Morten Moshagen, Meinald T. Thielsch · 2010 · International Journal of Human-Computer Studies 68(10)

분류: 논문

시각 심미성을 단순성·다양성·색채감·장인정신 4요인으로 측정하는 VisAWI 척도를 개발·검증했다.

UI 설계에 주는 시사점: 시각 디자인 개선 전후를 VisAWI 같은 검증된 척도로 측정하라.

### [Linking objective design factors with subjective aesthetics: An experimental study on how structure and color of websites affect the facets of users' visual aesthetic perception](https://doi.org/10.1016/j.chb.2015.02.056)

Mirjam Seckler, Klaus Opwis, Alexandre N. Tuch · 2015 · Computers in Human Behavior 49

분류: 논문

대칭·정돈된 구조와 색 조합 같은 객관적 디자인 요인이 심미 인식의 특정 측면에 체계적으로 영향을 준다.

UI 설계에 주는 시사점: 레이아웃 대칭·정렬과 조화로운 색 조합을 기본으로 삼아 '단순성' 인상을 확보하라.

### [Modelling interface aesthetics](https://doi.org/10.1016/S0020-0255(02)00404-8)

David Chek Ling Ngo, Lian Seng Teo, John G. Byrne · 2003 · Information Sciences 152

분류: 논문

균형·정렬·대칭·밀도 등 14개 레이아웃 미적 지표를 수식화해 화면 미적 품질을 계산했다.

UI 설계에 주는 시사점: 정렬 그리드·균형 잡힌 배치를 지키고 레이아웃 지표로 시안을 객관 비교하라.

### [Computation of interface aesthetics](https://doi.org/10.1145/2702123.2702575)

Aliaksei Miniukovich, Antonella De Angeli · 2015 · CHI 2015

분류: 논문

시각 혼잡·색 범위·대칭·그리드 품질 등 계산 지표로 웹·앱 화면의 미적 평가를 예측했다.

UI 설계에 주는 시사점: 시각 혼잡(clutter)을 줄이고 그리드 정렬을 지키는 것이 심미 점수 향상에 가장 직접적이다.

### [Learning visual importance for graphic designs and data visualizations](https://doi.org/10.1145/3126594.3126653)

Zoya Bylinskii 외 · 2017 · UIST 2017

분류: 논문

사람의 클릭·시선 데이터로 학습한 모델이 그래픽 디자인과 시각화에서 '중요해 보이는 영역'을 예측했다.

UI 설계에 주는 시사점: 핵심 메시지가 시각적 중요도 상위 영역에 위치하는지 현저성 예측 도구로 점검하라.

### [What do you see when you're surfing? Using eye tracking to predict salient regions of web pages](https://doi.org/10.1145/1518701.1518705)

Georg Buscher, Edward Cutrell, Meredith Ringel Morris · 2009 · CHI 2009

분류: 논문

20명·361개 페이지 시선 추적에서 상단·좌측과 큰 텍스트·이미지 영역에 주의가 집중되었고, 과제 유형에 따라 패턴이 달랐다.

UI 설계에 주는 시사점: 핵심 내용과 주요 행동 버튼을 상단·좌측 등 주의가 모이는 영역에 배치하라.

### [F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant (Even on Mobile)](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)

Kara Pernice · 2017 · Nielsen Norman Group

분류: 연구 보고서 / 공개 열람(추정)

NN/g 시선 추적 연구에서 서식이 없는 텍스트일수록 F자형 훑어보기가 데스크톱·모바일 모두에서 나타났다(2006년 원조사 갱신).

UI 설계에 주는 시사점: 핵심을 문단·제목 앞쪽에 두고 소제목·굵은 글씨·목록으로 훑어보기를 도와라.

### [How do users evaluate the credibility of Web sites? A study with over 2,500 participants](https://doi.org/10.1145/997078.997097)

B. J. Fogg 외 · 2003 · DUX 2003

분류: 논문

사용자는 웹 신뢰도를 판단할 때 '디자인 외관(design look)'을 가장 많이(46%) 언급했다.

UI 설계에 주는 시사점: 신뢰가 중요한 서비스(금융·의료)는 정돈된 시각 디자인·오류 없는 문구로 신뢰 단서를 확보하라.

### [Effects of color on emotions](https://doi.org/10.1037/0096-3445.123.4.394)

Patricia Valdez, Albert Mehrabian · 1994 · Journal of Experimental Psychology: General 123(4)

분류: 논문

색의 정서적 반응은 색상(hue)보다 명도·채도에 더 강하게 좌우된다(높은 명도=쾌, 높은 채도=각성).

UI 설계에 주는 시사점: 분위기 조절은 색상 선택보다 명도·채도 조정으로 하라 — 경고·주의엔 고채도, 차분한 배경엔 저채도.

### [HueRistic: Optimizing Lighting for Live Video Color Design](https://doi.org/10.1145/3830398.3830544)

Ticha Sethapakdi, Mackenzie Leake, Stephen DiVerdi · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

카메라와 프로그래머블 LED를 연동해 실시간 영상의 색 조화나 목표 색 재현을 위한 조명 설정을 폐루프 최적화로 찾는 HueRistic을 만들었다. 후보 설정을 비교하는 디자인 갤러리를 제공한다.

UI 설계에 주는 시사점: 파라미터가 많은 설정 화면에서는 시스템이 후보안을 만들고 사용자가 나란히 비교해 고르는 방식(디자인 갤러리)이 직접 조절보다 쉬울 수 있다.


## 디자인 시스템·협업 (16개)

### [Webzeitgeist: Design mining the web](https://doi.org/10.1145/2470654.2466420)

Ranjitha Kumar 외 · 2013 · CHI 2013

분류: 논문

10만여 웹페이지의 DOM·시각 특징을 대규모로 수집해 디자인 패턴을 질의·분석할 수 있는 플랫폼을 만들었다.

UI 설계에 주는 시사점: 디자인 결정 시 실제 웹 전반의 관례(대규모 패턴 데이터)를 참고해 전형성을 확인하라.

### [Design breakdowns: Designer-developer gaps in representing and interpreting interactive systems](https://doi.org/10.1145/2998181.2998190)

Nolwenn Maudet 외 · 2017 · CSCW 2017

분류: 논문

디자이너-개발자 협업에서 결함 상황·엣지 케이스·인터랙션 동작이 정적 시안으로 전달되지 않아 단절이 반복됐다.

UI 설계에 주는 시사점: 핸드오프에 빈 상태·오류·로딩·긴 텍스트 등 엣지 케이스와 인터랙션 명세를 포함하라.

### [Enact: Reducing designer–developer breakdowns when prototyping custom interactions](https://doi.org/10.1145/3310276)

Germán Leiva 외 · 2019 · ACM Transactions on Computer-Human Interaction 26(3)

분류: 논문

디자이너와 개발자가 공유하는 인터랙티브 프로토타이핑 도구가 커스텀 인터랙션 구현 시 단절을 줄였다.

UI 설계에 주는 시사점: 모션·제스처 같은 동작은 정적 시안 대신 동작하는 프로토타입이나 코드로 공유하라.

### [Data changes everything: Challenges and opportunities in data visualization design handoff](https://doi.org/10.1109/TVCG.2019.2934538)

Jagoda Walny 외 · 2020 · IEEE Transactions on Visualization and Computer Graphics 26(1)

분류: 논문

데이터 시각화 핸드오프에서 실제 데이터 특성(범위·누락·크기 변화)이 시안과 달라 디자인 의도가 깨졌다.

UI 설계에 주는 시사점: 시안은 실제(또는 극단) 데이터로 검증하고 데이터 규칙을 명세에 포함하라.

### [How designers design and program interactive behaviors](https://doi.org/10.1109/VLHCC.2008.4639081)

Brad Myers 외 · 2008 · IEEE VL/HCC 2008

분류: 논문

디자이너들은 인터랙티브 동작을 표현·전달하는 데 어려움을 겪고 코드 작성이나 개발자 의사소통에 의존했다.

UI 설계에 주는 시사점: 디자인 시스템에 상태·전환·동작 명세(인터랙션 토큰 포함)를 문서화하라.

### [Collaborative events and shared artefacts: Agile interaction designers and developers working toward common aims](https://doi.org/10.1109/AGILE.2011.45)

Judith M. Brown, Gitte Lindgaard, Robert Biddle · 2011 · AGILE Conference 2011

분류: 논문

애자일 팀에서 디자이너와 개발자는 스토리·스케치·와이어프레임 등 공유 산출물과 잦은 협업 이벤트로 공통 이해를 만들었다.

UI 설계에 주는 시사점: 디자이너-개발자 간 정기 리뷰와 공유 산출물(컴포넌트 라이브러리)을 협업의 중심에 두라.

### [Scaling UX with design systems](https://doi.org/10.1145/3352681)

Elizabeth F. Churchill · 2019 · interactions 26(5)

분류: 논문

디자인 시스템은 일관성과 효율을 주지만 거버넌스·조직 문화가 성공을 좌우한다고 논했다.

UI 설계에 주는 시사점: 디자인 시스템은 컴포넌트뿐 아니라 기여·변경 거버넌스까지 함께 설계하라.

### [Rico: A mobile app dataset for building data-driven design applications](https://doi.org/10.1145/3126594.3126651)

Biplab Deka 외 · 2017 · UIST 2017

분류: 논문

9,700여 개 안드로이드 앱의 7만 개 이상 화면과 상호작용을 수집한 데이터셋으로, 데이터 기반 디자인 도구를 연구할 수 있게 했다.

UI 설계에 주는 시사점: 디자인 패턴 결정 시 대규모 실제 앱 데이터(관례)를 참조하라.

### [Rewire: Interface design assistance from examples](https://doi.org/10.1145/3173574.3174078)

Amanda Swearngin 외 · 2018 · CHI 2018

분류: 논문

스크린샷 예시를 편집 가능한 벡터 디자인으로 변환해 예시 기반 디자인 작업을 도왔다.

UI 설계에 주는 시사점: 레퍼런스 화면을 디자인 시스템 컴포넌트로 재구성하는 흐름을 표준화하라.

### [Screen parsing: Towards reverse engineering of UI models from screenshots](https://doi.org/10.1145/3472749.3474763)

Jason Wu 외 · 2021 · UIST 2021

분류: 논문

스크린샷에서 UI 요소 간 계층 구조를 추론해 UI 모델을 재구성했다.

UI 설계에 주는 시사점: UI를 의미 있는 계층(컨테이너-컴포넌트)으로 구성해 도구·보조기술이 구조를 읽을 수 있게 하라.

### [Stylette: Styling the web with natural language](https://doi.org/10.1145/3491102.3501931)

Tae Soo Kim 외 · 2022 · CHI 2022

분류: 논문

자연어로 웹 스타일 변경을 요청하면 CSS 속성을 제안하는 도구가 비전문가의 스타일링 작업을 도왔다.

UI 설계에 주는 시사점: 디자인 토큰 이름을 자연어 의도(예: '강조', '조용한')와 연결되게 지어라.

### [Design Tokens Format Module 2025.10](https://www.designtokens.org/TR/2025.10/format/)

W3C Design Tokens Community Group · 2025 · W3C Community Group Report

분류: 표준·기술문서 / 공개 열람(추정)

색·치수·타이포 등 디자인 토큰을 도구 간에 교환하기 위한 JSON 형식(타입, 별칭 참조, 그룹)을 정의한 첫 안정판이다.

UI 설계에 주는 시사점: 디자인 토큰을 표준 형식으로 관리해 디자인 도구와 코드 사이 값을 단일 출처로 동기화하라.

### [Computational Scaffolding of Composition, Value, and Color for Disciplined Drawing](https://doi.org/10.1145/3746059.3747605)

Jiaju Ma, Chau Vu, Asya Lyubavina, Catherine Liu, Jingyi Li · 2025 · UIST 2025 — UIST 2025 Best Paper (공식 수상 목록: uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

참고 이미지를 따라 그리며 연습하는 디지털 아티스트를 위해, 구도·명도·색 세 단계로 나눠 계산 기반 안내와 즉시 피드백을 주는 도구 ArtKrit을 만들었다. 중급 아티스트 평가에서 각자의 작업 방식에 맞게 쓰이며 작업 중 성찰을 이끌었다.

UI 설계에 주는 시사점: 복잡한 창작 과제는 단계(구도→명도→색)로 나누고 단계마다 즉시 피드백을 주는 구조가 학습형 도구 설계에 도움이 된다.

### [Declarative Dragging](https://doi.org/10.1145/3830398.3830556)

Joshua Horowitz, Andrew Blinn, Jeffrey Heer · 2026 · UIST 2026 — UIST 2026 Best Paper (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

드래그 앤 드롭을 구현하려면 공간·시간·시각 동작을 복잡하게 관리해야 한다는 문제에 대해, 끌어서 도달할 수 있는 모델 상태만 선언하면 엔진이 렌더링 결과로부터 드래그 동작을 합성하는 declarative dragging(D2)을 제안했다.

UI 설계에 주는 시사점: 드래그 인터랙션은 좌표 계산보다 "어떤 상태로 갈 수 있는가"로 정의하면 구현이 단순해지고 조합하기 쉬워진다.

### [Collascope: Supporting Serendipitous Asset Exploration for Collage-Based Storytelling](https://doi.org/10.1145/3830398.3830573)

Jiayi Zhou, Longji Huang, Lvmin Zhang, Yun Wang, Zeyu Wang, Maneesh Agrawala, Huamin Qu, Anyi Rao · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

콜라주 스토리텔링을 위해 이야기 의도를 요소 그룹으로 구체화하고 개념·시각 차원별로 소재를 탐색하는 Collascope를 만들었다. 12명 대상 비교 실험에서 일반 검색보다 뜻밖의 발견을 도왔다.

UI 설계에 주는 시사점: 창작 도구의 소재 검색은 키워드·유사 이미지 검색 외에 색·형태 같은 차원별 탐색을 제공하면 탐색 폭이 넓어진다.

### [스크린 기반의 웹 & 앱 분야의 디자인 시스템과 인공지능 기반 디자인 소프트웨어 사례 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002466790)

이승재, 반영환 · 2019 · 한국디자인포럼 24no

분류: 논문

문헌조사로 웹·앱 디자인 시스템 구조를 스타일 가이드, 컴포넌트, 템플릿, 페이지의 4단계로 정리하고 단계별 AI 기반 디자인 소프트웨어 사례를 분석했다. AI 도구는 반복 작업을 돕는 보조 역할에 머물렀다.

UI 설계에 주는 시사점: AI 디자인 도구는 디자인 시스템의 어느 단계를 돕는지 구분해 도입한다.


## 타이포·가독성 (28개)

### [Does print size matter for reading? A review of findings from vision science and typography](https://doi.org/10.1167/11.5.8)

Gordon E. Legge, Charles A. Bigelow · 2011 · Journal of Vision 11(5)

분류: 논문 / 공개 열람(추정)

유창한 읽기가 가능한 글자 크기 범위(임계 글자 크기 이상)가 있으며, 일상 인쇄물 크기는 이 범위의 하단 근처에 맞춰져 있다.

UI 설계에 주는 시사점: 본문 글자는 임계 크기보다 넉넉하게(웹 기본 16px 이상) 두고 사용자가 확대할 수 있게 하라.

### [Psychophysics of reading—V. The role of contrast in normal vision](https://doi.org/10.1016/0042-6989(87)90028-9)

Gordon E. Legge, Gary S. Rubin, Andrew Luebker · 1987 · Vision Research 27(7)

분류: 논문

글자 대비가 일정 수준 아래로 떨어지면 읽기 속도가 급격히 감소한다.

UI 설계에 주는 시사점: 회색 위 회색 같은 저대비 본문을 피하고 WCAG 대비 기준(4.5:1) 이상을 확보하라.

### [Make it big! The effect of font size and line spacing on online readability](https://doi.org/10.1145/2858036.2858204)

Luz Rello, Martin Pielot, Mari-Carmen Marcos · 2016 · CHI 2016

분류: 논문

104명 시선 추적에서 18pt 이상 큰 글자는 가독성과 이해를 높였고, 행간 변화의 효과는 상대적으로 작았다.

UI 설계에 주는 시사점: 웹 본문 글자는 작게 두지 말고 충분히 크게(18~22px 수준 고려) 설정하라.

### [The influence of reading speed and line length on the effectiveness of reading from screen](https://doi.org/10.1006/ijhc.2001.0458)

Mary C. Dyson, Mark Haselgrove · 2001 · International Journal of Human-Computer Studies 54(4)

분류: 논문

화면 읽기에서 중간 행 길이(약 55자)가 빠르게 읽을 때와 보통 속도 모두에서 이해 효율이 좋았다.

UI 설계에 주는 시사점: 본문 행 길이는 약 50~75자로 제한하라(max-width 설정).

### [How physical text layout affects reading from screen](https://doi.org/10.1080/01449290410001715714)

Mary C. Dyson · 2004 · Behaviour & Information Technology 23(6)

분류: 논문

행 길이·여백·스크롤·페이지 방식 등 화면 텍스트 레이아웃 연구를 종합해, 긴 행이 빠르지만 선호는 중간 길이임을 정리했다.

UI 설계에 주는 시사점: 읽기 속도와 선호가 다를 수 있으므로 본문은 중간 행 길이를 기본으로 하라.

### [The influence of font type and line length on visual search and information retrieval in web pages](https://doi.org/10.1016/j.ijhcs.2005.08.015)

Jonathan Ling, Paul van Schaik · 2006 · International Journal of Human-Computer Studies 64(5)

분류: 논문

웹 페이지 탐색에서 긴 행 길이가 정보 검색을 다소 빠르게 했으나 글꼴(Arial/Times) 효과는 작았다.

UI 설계에 주는 시사점: 훑어보기 위주 목록과 정독 위주 본문의 행 길이를 목적에 따라 달리 설계하라.

### [Text legibility and the letter superiority effect](https://doi.org/10.1518/001872005775570998)

James E. Sheedy 외 · 2005 · Human Factors 47(4)

분류: 논문

개별 글자는 단어보다 더 작은 크기에서도 판독되며(글자 우위 효과), 글꼴·크기·ClearType 렌더링이 판독성에 영향을 준다.

UI 설계에 주는 시사점: 제품 코드·인증번호처럼 단어가 아닌 문자열은 더 큰 글자·명확한 글꼴로 표시하라.

### [Serifs and font legibility](https://doi.org/10.1016/j.visres.2005.06.013)

Aries Arditi, Jianna Cho · 2005 · Vision Research 45(23)

분류: 논문

세리프 유무는 판독성에 실질적 영향이 거의 없었고, 세리프로 인한 글자 간격 증가가 미세하게 기여했다.

UI 설계에 주는 시사점: 세리프/산세리프 논쟁보다 크기·간격·대비를 먼저 최적화하라.

### [Towards individuated reading experiences: Different fonts increase reading speed for different individuals](https://doi.org/10.1145/3502222)

Shaun Wallace 외 · 2022 · ACM Transactions on Computer-Human Interaction 29(4)

분류: 논문

Adobe·Google 등 참여 연구에서 글꼴에 따라 개인별 읽기 속도가 최대 35% 달랐고, 모두에게 최적인 단일 글꼴은 없었다.

UI 설계에 주는 시사점: 사용자가 글꼴·크기를 직접 고를 수 있는 읽기 설정(리더 모드)을 제공하라.

### [Good fonts for dyslexia](https://doi.org/10.1145/2513383.2513447)

Luz Rello, Ricardo Baeza-Yates · 2013 · ASSETS 2013

분류: 논문

난독증 독자 48명 시선 추적에서 산세리프·고정폭·로만(비이탤릭) 글꼴이 읽기 성능을 높였고 이탤릭은 성능을 떨어뜨렸다.

UI 설계에 주는 시사점: 본문에 이탤릭 강조를 피하고 명료한 산세리프 글꼴을 기본으로 써라.

### [The effect of a specialized dyslexia font, OpenDyslexic, on reading rate and accuracy](https://doi.org/10.1007/s11881-016-0127-1)

Jessica J. Wery, Jennifer A. Diliberto · 2017 · Annals of Dyslexia 67

분류: 논문

난독증 학생에서 OpenDyslexic 글꼴은 Arial·Times 대비 읽기 속도·정확도를 개선하지 못했다.

UI 설계에 주는 시사점: '난독증 전용 글꼴'에 기대기보다 크기·간격·대비·쉬운 문장으로 접근성을 높여라.

### [Dyslexie font does not benefit reading in children with or without dyslexia](https://doi.org/10.1007/s11881-017-0154-6)

Sanne M. Kuster 외 · 2018 · Annals of Dyslexia 68

분류: 논문

Dyslexie 글꼴은 난독증 아동의 읽기 속도·정확도를 높이지 않았고, 효과는 넓은 글자 간격 때문일 가능성이 있었다.

UI 설계에 주는 시사점: 특수 글꼴 대신 자간·행간 조정 옵션을 제공하라.

### [Extra-large letter spacing improves reading in dyslexia](https://doi.org/10.1073/pnas.1205566109)

Marco Zorzi 외 · 2012 · PNAS 109(28)

분류: 논문 / 공개 열람(추정)

글자 간격을 넓히면 난독증 아동의 읽기 속도와 정확도가 향상되었다(밀집 효과 완화).

UI 설계에 주는 시사점: 텍스트 간격 사용자 조정(WCAG 1.4.12)을 허용하고, 레이아웃이 넓은 자간에서도 깨지지 않게 하라.

### [Good background colors for readers: A study of people with and without dyslexia](https://doi.org/10.1145/3132525.3132546)

Luz Rello, Jeffrey P. Bigham · 2017 · ASSETS 2017

분류: 논문

배경색이 가독성에 영향을 주었으며 크림·연복숭아·연주황 등 따뜻한 배경이 읽기 성능을 높였다.

UI 설계에 주는 시사점: 순백 대신 은은한 배경색 옵션을 제공하고, 대비 기준은 유지하라.

### [Positive display polarity is advantageous for both younger and older adults](https://doi.org/10.1080/00140139.2013.790485)

Cosima Piepenbrock 외 · 2013 · Ergonomics 56(7)

분류: 논문

청년·고령자 모두 어두운 글자/밝은 배경(양극성) 화면에서 시력·교정 과제 수행이 더 좋았다.

UI 설계에 주는 시사점: 장문 읽기 기본 테마는 라이트 모드로 하고, 다크 모드는 선택지로 제공하라.

### [Smaller pupil size and better proofreading performance with positive than with negative polarity displays](https://doi.org/10.1080/00140139.2014.948496)

Cosima Piepenbrock, Susanne Mayr, Axel Buchner · 2014 · Ergonomics 57(11)

분류: 논문

밝은 배경 화면은 동공을 수축시켜 초점 심도를 높이며, 작은 글자일수록 교정 성능 이점이 컸다.

UI 설계에 주는 시사점: 작은 글자를 다크 모드에서 쓰는 것을 피하고, 다크 모드에선 글자 크기·굵기를 키워라.

### [Text–background polarity affects performance irrespective of ambient illumination and colour contrast](https://doi.org/10.1080/00140130701306413)

Axel Buchner, Nina Baumgartner · 2007 · Ergonomics 50(7)

분류: 논문

주변 조명·색 대비와 무관하게 밝은 배경 위 어두운 글자가 읽기 수행에 유리했다.

UI 설계에 주는 시사점: 주변이 어두운 환경을 가정해도 본문 가독성은 라이트 모드가 기본적으로 유리함을 고려하라.

### [User interfaces in dark mode during daytime – improved productivity or just cool-looking?](https://doi.org/10.1007/978-3-030-49282-3_13)

Lasse Apalnes Pedersen 외 · 2020 · HCII 2020 (LNCS)

분류: 논문

주간 사용 조건에서 다크 모드는 라이트 모드 대비 생산성 향상을 보이지 않았다.

UI 설계에 주는 시사점: 다크 모드를 생산성 기능으로 내세우지 말고 사용자 선호 옵션으로 제공하라.

### [Effects of ambient illumination, contrast polarity, and letter size on text legibility under glance-like reading](https://doi.org/10.1016/j.apergo.2016.11.001)

Jonathan Dobres, Nadine Chahine, Bryan Reimer · 2017 · Applied Ergonomics 60

분류: 논문

짧게 훑어 읽는 조건에서 어두운 환경에선 다크 모드가, 밝은 환경에선 라이트 모드가 유리했고 글자 크기 효과가 가장 컸다.

UI 설계에 주는 시사점: 운전·야간용 화면처럼 흘끗 보는 UI는 주변 밝기에 맞춰 테마를 자동 전환하고 글자를 크게 하라.

### [Effects of dark mode on visual fatigue and acuity in optical see-through head-mounted displays](https://doi.org/10.1145/3357251.3357584)

Kangsoo Kim 외 · 2019 · SUI 2019

분류: 논문

광학 투과형 HMD에서는 다크 모드가 시력과 시각 피로 측면에서 라이트 모드보다 유리했다.

UI 설계에 주는 시사점: 디스플레이 특성(투과형 AR 등)에 따라 최적 극성이 달라지므로 기기별로 테마를 검증하라.

### [The impact of web page text-background colour combinations on readability, retention, aesthetics and behavioural intention](https://doi.org/10.1080/01449290410001669932)

Richard H. Hall, Patrick Hanna · 2004 · Behaviour & Information Technology 23(3)

분류: 논문

대비가 높은 텍스트-배경 조합이 가독성을 높였고, 선호 색 조합은 미적 평가와 구매 의도에 영향을 주었다.

UI 설계에 주는 시사점: 브랜드 색을 쓰더라도 본문 텍스트는 고대비 조합을 유지하라.

### [To scroll or not to scroll: Scrolling, working memory capacity, and comprehending complex texts](https://doi.org/10.1177/0018720809352788)

Christopher A. Sanchez, Jennifer Wiley · 2009 · Human Factors 51(5)

분류: 논문

작업 기억 용량이 낮은 독자는 스크롤 방식보다 페이지 방식에서 복잡한 글의 이해도가 높았다.

UI 설계에 주는 시사점: 길고 복잡한 설명은 소단원·페이지로 나누고 현재 위치 단서를 제공하라.

### [고령사용자를 위한 웹 인터페이스에서의 가독성에 관한 연구-Typeface의 가독성을 중심으로-](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001069233)

이현주, 우서혜, 박은영, 서혜영, 백승철 · 2007 · 디자인학연구 20no

분류: 논문

웹 인터페이스의 한글 서체에 대해 고령자와 비고령자를 비교한 결과, 본문 서체 크기, 제목·본문 크기 대비, 선호 서체, 정렬 방식에서 만족도가 달랐다. 행간, 자간, 글줄 길이에 따른 차이는 나타나지 않았다.

UI 설계에 주는 시사점: 고령 사용자를 고려하면 본문 크기와 제목·본문 크기 대비부터 조정한다.

### [스마트폰 한글 타이포그래피가 고령자의 가독성에 미치는 영향](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002167407)

정성원 · 2016 · 한국콘텐츠학회 논문지 16no

분류: 논문

65세 이상 24명의 판독성 평가에서 나눔명조가 나눔고딕보다 우수했고, 11·12·13pt 가운데 13pt가 가장 좋았다. 자간과 행간 넓이는 가독성과 선호도에 영향을 주지 않았다.

UI 설계에 주는 시사점: 고령자용 스마트폰 화면은 글자 크기를 키우는 것이 자간·행간 조정보다 효과가 크다.

### [스마트폰에서의 글자 크기, 글꼴, 행간이 20~30대와 50~60대의 가독성에 미치는 영향](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002433763)

윤종찬, 하진영 · 2019 · 디지털콘텐츠학회논문지 20no

분류: 논문

20~30대와 50~60대 각 10명을 대상으로 9pt·12pt, 나눔명조·돋움체, 행간 100%·160%를 비교했다. 두 집단 모두 글자가 클수록, 행간이 넓을수록 가독성이 좋았고 글꼴은 거의 영향이 없었다.

UI 설계에 주는 시사점: 모바일 본문은 글꼴 선택보다 글자 크기와 행간을 먼저 넉넉하게 잡는다.

### [한글 글꼴의 세리프 및 네모틀 여부에 따른 친숙성과 선호도](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002794958)

이하은, 현주석 · 2021 · 감성과학 24no

분류: 논문

한글 팬그램으로 네모틀·탈네모틀, 세리프·산세리프 글꼴을 비교한 결과 네모틀 글꼴이 더 친숙하고 선호되었고, 세리프 여부에 따른 차이는 없었다.

UI 설계에 주는 시사점: 익숙함이 중요한 본문에는 네모틀 한글 글꼴이 무난하다.

### [전자책 본문 글꼴에 대한 선호도 조사 – ‘부리’와 ‘민부리’계열 글꼴을 중심으로 –](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002628521)

안마노, 김나연, 정지혜, 이영규, 곽정암, 윤재영 · 2020 · 한국HCI학회 논문지 15no

분류: 논문

48명이 태블릿에서 문학·비문학 8개 전자책 콘텐츠를 부리·민부리 글꼴로 비교한 결과, 콘텐츠의 성격과 글꼴 형태가 주는 인상이 맞물려 선호도가 달라졌다.

UI 설계에 주는 시사점: 본문 글꼴은 화면 가독성만으로 고르지 말고 콘텐츠 성격에 맞춘다.

### [다양한 색상과 글꼴에 대한 한글의 식별 및 선호 크기 분석](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001960731)

정기효 · 2015 · 대한산업공학회지 41no

분류: 논문

20대 40명을 대상으로 배경·글자 색 조합과 굴림·명조·고딕·바탕 글꼴별로 한글의 식별 크기와 선호 크기를 측정했다. 배경과 글자의 대비가 낮을수록 필요한 글자 크기가 커졌고, 굴림은 다른 글꼴보다 작은 크기에서도 식별되었다.

UI 설계에 주는 시사점: 명도 대비가 낮은 배색을 쓰면 글자 크기를 그만큼 키워야 한다.


## 모바일·터치 (32개)

### [Target size study for one-handed thumb use on small touchscreen devices](https://doi.org/10.1145/1152215.1152260)

Pekka Parhi, Amy K. Karlson, Benjamin B. Bederson · 2006 · MobileHCI 2006

분류: 논문

한 손 엄지 조작에서 단일 타깃은 9.2mm, 연속 타깃은 9.6mm 이상이면 오류율·속도가 크게 나빠지지 않았다.

UI 설계에 주는 시사점: 터치 타깃은 최소 약 9~10mm(≈44~48px)로 만들어라.

### [3-D finite-element models of human and monkey fingertips to investigate the mechanics of tactile sense](https://doi.org/10.1115/1.1613673)

Kiran Dandekar, Balasundar I. Raju, Mandayam A. Srinivasan · 2003 · Journal of Biomechanical Engineering 125(5)

분류: 논문

MIT Touch Lab의 손가락 끝 역학 모델 연구로, 성인 검지 끝 폭이 약 16~20mm라는 수치가 터치 타깃 근거로 널리 인용된다.

UI 설계에 주는 시사점: 손가락 접촉 면적을 고려해 타깃 크기뿐 아니라 타깃 간 간격도 확보하라.

### [Understanding touch](https://doi.org/10.1145/1978942.1979308)

Christian Holz, Patrick Baudisch · 2011 · CHI 2011

분류: 논문

터치 오차의 주원인은 '손가락 굵기'가 아니라 사용자가 각자 다르게 인식하는 접촉 지점(손가락 위쪽 윤곽 기준) 모델 차이였다.

UI 설계에 주는 시사점: 타깃 위에 손가락이 가리는 영역을 고려해 피드백(확대·툴팁)을 손가락 바깥에 보이게 하라.

### [The generalized perceived input point model and how to double touch accuracy by extracting fingerprints](https://doi.org/10.1145/1753326.1753413)

Christian Holz, Patrick Baudisch · 2010 · CHI 2010

분류: 논문

손가락 각도(롤·피치)와 사용자별 오프셋을 보정하면 터치 정확도를 두 배로 높일 수 있다.

UI 설계에 주는 시사점: 작은 타깃이 불가피하면 터치 오프셋 보정·근접 타깃 스냅을 적용하라.

### [100,000,000 taps: Analysis and improvement of touch performance in the large](https://doi.org/10.1145/2037373.2037395)

Niels Henze, Enrico Rukzio, Susanne Boll · 2011 · MobileHCI 2011

분류: 논문

앱스토어 게임으로 1억 회 이상 터치를 수집해 화면 위치별 체계적 오프셋과 작은 타깃의 오류율 급증을 밝혔다.

UI 설계에 주는 시사점: 화면 가장자리 타깃은 더 크게 만들고, 실사용 터치 로그로 타깃 크기를 조정하라.

### [FFitts law: Modeling finger touch with Fitts' law](https://doi.org/10.1145/2470654.2466180)

Xiaojun Bi, Yang Li, Shumin Zhai · 2013 · CHI 2013

분류: 논문

손가락 터치의 고유 부정확성을 반영해 피츠 법칙을 수정한 FFitts 모델이 터치 성능을 더 잘 예측했다.

UI 설계에 주는 시사점: 터치 UI는 마우스 기준 피츠 계산보다 넉넉한 타깃을 전제하라.

### [The performance of touch screen soft buttons](https://doi.org/10.1145/1518701.1518750)

Seungyon Claire Lee, Shumin Zhai · 2009 · CHI 2009

분류: 논문

소프트 버튼에서 청각·촉각 피드백이 작은 버튼의 입력 성능을 개선했다.

UI 설계에 주는 시사점: 작은 버튼·키보드에는 햅틱·소리 등 다중 감각 피드백을 제공하라.

### [Improving the accuracy of touch screens: An experimental evaluation of three strategies](https://doi.org/10.1145/57167.57171)

Richard L. Potter, Linda J. Weldon, Ben Shneiderman · 1988 · CHI 1988

분류: 논문 / 공개 열람(추정)

손가락을 뗄 때 선택하는 take-off 전략이 첫 접촉 선택보다 오류를 줄였다.

UI 설계에 주는 시사점: 터치 선택은 손을 뗄 때 확정하고, 누른 채 다른 곳으로 밀어 취소할 수 있게 하라.

### [Shift: A technique for operating pen-based interfaces using touch](https://doi.org/10.1145/1240624.1240727)

Daniel Vogel, Patrick Baudisch · 2007 · CHI 2007

분류: 논문

손가락에 가려진 영역을 화면 다른 곳에 콜아웃으로 보여주는 방식이 작은 타깃 터치 오류를 줄였다.

UI 설계에 주는 시사점: 작은 대상을 선택할 때 손가락에 가려지는 부분을 돋보기·콜아웃으로 보여라.

### [Modeling the functional area of the thumb on mobile touchscreen surfaces](https://doi.org/10.1145/2556288.2557354)

Joanna Bergstrom-Lehtovirta, Antti Oulasvirta · 2014 · CHI 2014

분류: 논문

손 크기·기기 크기·쥐는 위치로 엄지가 편하게 닿는 화면 영역을 예측하는 모델을 제시했다.

UI 설계에 주는 시사점: 주요 행동 버튼은 엄지가 닿는 화면 하단·중앙 영역에 두라.

### [Fingers' range and comfortable area for one-handed smartphone interaction beyond the touchscreen](https://doi.org/10.1145/3173574.3173605)

Huy Viet Le 외 · 2018 · CHI 2018

분류: 논문

한 손으로 쥘 때 각 손가락이 기기 앞·뒤·옆면에서 편하게 닿는 범위를 측정했다.

UI 설계에 주는 시사점: 대화면 기기에서 상단 모서리 버튼을 필수 동선에 두지 마라.

### [How do users really hold mobile devices?](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)

Steven Hoober · 2013 · UXmatters

분류: 연구 보고서 / 공개 열람(추정)

1,333건 현장 관찰에서 화면 조작 시 한 손 49%, 감싸 쥐기 36%, 양손 15%였고 사용자는 쥐는 방식을 수시로 바꿨다.

UI 설계에 주는 시사점: 한 가지 쥐는 법을 가정하지 말고, 엄지 사용(한 손) 시나리오에서도 핵심 조작이 가능하게 하라.

### [Touch behavior with different postures on soft smartphone keyboards](https://doi.org/10.1145/2371574.2371612)

Shiri Azenkot, Shumin Zhai · 2012 · MobileHCI 2012

분류: 논문

한 손 엄지·양손 엄지·검지 자세에 따라 소프트 키보드 터치 분포와 오프셋이 체계적으로 달랐다.

UI 설계에 주는 시사점: 키보드·밀집 버튼 영역은 자세별 오프셋을 고려해 히트 영역을 조정하라.

### [Investigating the effects of encumbrance on one- and two- handed interactions with mobile devices](https://doi.org/10.1145/2556288.2557312)

Alexander Ng, Stephen A. Brewster, John H. Williamson · 2014 · CHI 2014

분류: 논문

짐을 들고 있는 상황(encumbrance)에서 한 손·양손 조작의 정확도가 크게 떨어졌다.

UI 설계에 주는 시사점: 이동·짐을 든 상황을 고려해 핵심 흐름을 큰 타깃·적은 단계로 설계하라.

### [Interaction in 4-second bursts: The fragmented nature of attentional resources in mobile HCI](https://doi.org/10.1145/1054972.1055101)

Antti Oulasvirta 외 · 2005 · CHI 2005

분류: 논문

이동 중 모바일 사용 시 화면에 주의를 지속하는 시간은 약 4~8초 단위로 쪼개진다.

UI 설계에 주는 시사점: 모바일 과업은 짧은 단위로 끊어도 이어갈 수 있게 상태를 보존하고 단계를 짧게 하라.

### [Getting off the treadmill: Evaluating walking user interfaces for mobile devices in public spaces](https://doi.org/10.1145/1409240.1409253)

Shaun K. Kane, Jacob O. Wobbrock, Ian E. Smith · 2008 · MobileHCI 2008

분류: 논문

걷는 중에는 타깃 선택 성능이 떨어지며, 걷기 상태에 맞춰 버튼을 키우는 적응형 UI의 효과를 평가했다.

UI 설계에 주는 시사점: 이동 중 사용이 많은 앱은 타깃을 정지 상태 기준보다 더 크게 설계하라.

### [Experimental analysis of touch-screen gesture designs in mobile environments](https://doi.org/10.1145/1978942.1979000)

Andrew Bragdon 외 · 2011 · CHI 2011

분류: 논문

주의가 분산된 환경에서 베젤 기반 마크 제스처가 일반 소프트 버튼보다 빠르고 정확했다.

UI 설계에 주는 시사점: 눈을 떼고 쓰는 상황을 위해 화면 가장자리 기반 제스처 단축키를 보조로 제공하라.

### [User-defined gestures for surface computing](https://doi.org/10.1145/1518701.1518866)

Jacob O. Wobbrock, Meredith Ringel Morris, Andrew D. Wilson · 2009 · CHI 2009

분류: 논문

사용자에게 제스처를 직접 정의하게 하는 '도출(elicitation)' 연구로, 설계자가 만든 제스처와 사용자 기대가 자주 어긋남을 보였다.

UI 설계에 주는 시사점: 제스처는 설계자 직관이 아니라 사용자 도출 연구로 정하고, 항상 보이는 대체 수단을 함께 제공하라.

### [OctoPocus: A dynamic guide for learning gesture-based command sets](https://doi.org/10.1145/1449715.1449724)

Olivier Bau, Wendy E. Mackay · 2008 · UIST 2008

분류: 논문

제스처 도중 가능한 경로와 남은 동작을 실시간으로 보여주는 동적 가이드가 제스처 학습과 발견을 도왔다.

UI 설계에 주는 시사점: 숨은 제스처는 첫 사용 시 실시간 안내(코치마크·경로 미리보기)로 발견 가능하게 하라.

### [The limits of expert performance using hierarchic marking menus](https://doi.org/10.1145/169059.169426)

Gordon Kurtenbach, William Buxton · 1993 · INTERCHI 1993

분류: 논문 / 공개 열람(추정)

마킹 메뉴는 초보자에게 메뉴를 보여주고 숙련자는 보지 않고 제스처로 쓰게 하여 초보→전문가 전환을 자연스럽게 한다.

UI 설계에 주는 시사점: 같은 동작으로 초보는 '보고 선택', 숙련자는 '빠른 제스처'가 되도록 설계하라.

### [Age-related differences in performance with touchscreens compared to traditional mouse input](https://doi.org/10.1145/2470654.2470703)

Leah Findlater 외 · 2013 · CHI 2013

분류: 논문

터치스크린은 마우스 대비 고령자에게 더 큰 성능 이득을 주어 연령 간 격차를 줄였다.

UI 설계에 주는 시사점: 고령 사용자 대상 서비스에서 터치를 적극 활용하되 타깃을 크게, 간격을 넓게 하라.

### [Touch key design for target selection on a mobile phone](https://doi.org/10.1145/1409240.1409304)

Yong S. Park, Sung H. Han, Jaehyun Park, Youngseok Cho · 2008 · MobileHCI 2008

분류: 논문

한 손 엄지 입력에서 터치 키 크기(4·7·10mm 정사각형)와 화면 위치 25곳을 비교한 결과, 성공률·오류 수·누르기 편의성 기준으로 누르기 좋은 영역과 나쁜 영역이 나뉘었다. 터치 분포를 이용한 보정 알고리즘이 선택 성능을 통계적으로 높였다.

UI 설계에 주는 시사점: 엄지로 쓰는 모바일 화면에서는 버튼 크기만큼 위치도 중요하다. 자주 누르는 키는 엄지가 편하게 닿는 영역에 두고, 실제 터치가 몰리는 분포에 맞춰 터치 영역을 보정하라.

### [Touch key design for one-handed thumb interaction with a mobile phone: Effects of touch key size and touch key location](https://doi.org/10.1016/j.ergon.2009.08.002)

Yong S. Park, Sung H. Han · 2010 · International Journal of Industrial Ergonomics 40(1)

분류: 논문

한 손 엄지 조작에서 터치 키 크기와 위치가 미치는 영향을 다룬 후속 연구(제목 기준 — 초록은 출판사가 공개하지 않아 미확인).

UI 설계에 주는 시사점: 2008년 MobileHCI 연구의 저널 확장판으로, 엄지 조작용 키 크기와 배치를 정할 때 함께 참고하라(세부 수치는 원문 확인 필요).

### [One-handed thumb interaction of mobile devices from the input accuracy perspective](https://doi.org/10.1016/j.ergon.2010.08.001)

Yong S. Park, Sung H. Han · 2010 · International Journal of Industrial Ergonomics 40(6)

분류: 논문

한 손 엄지 조작을 입력 정확도 관점에서 분석한 연구(제목 기준 — 초록 미확인).

UI 설계에 주는 시사점: 엄지 입력의 정확도가 화면 위치에 따라 달라진다는 전제로 터치 대상 배치를 검토하라(세부 결과는 원문 확인 필요).

### [고령자의 특성을 반영한 패스트푸드점 키오스크 UI 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002463130)

홍승윤, 최종훈 · 2019 · 한국콘텐츠학회 논문지 19no

분류: 논문

맥도날드·롯데리아·버거킹 키오스크를 고령자에게 평가시킨 결과, 테두리 없는 버튼을 버튼으로 알아보지 못했고 레이아웃이 바뀌거나 시선 흐름이 복잡하면 오류가 났다. 가로형 내비게이션과 세로형 메뉴 배열, 같은 기능에 같은 색을 쓴 버튼이 오류가 적었다.

UI 설계에 주는 시사점: 고령자용 터치 화면은 테두리나 면이 있는 버튼, 이미지와 텍스트를 함께 쓴 버튼, 일관된 시선 흐름을 기본으로 한다.

### [패스트푸드점의 무인주문결제 키오스크 사용자 경험 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002494071)

황성원, 김현석 · 2019 · 디지털콘텐츠학회논문지 20no

분류: 논문

패스트푸드점 무인 주문 키오스크의 사용자 경험을 연령별로 비교한 결과, 연령이 높을수록 화면 이해와 습득 속도가 낮아 사용에 어려움을 겪었다.

UI 설계에 주는 시사점: 키오스크는 장년층까지 고려한 유니버설 디자인과 직관적인 화면 흐름으로 설계한다.

### [비대면 시대 고령자의 키오스크 사용자 경험 증대 연구-맥도날드 키오스크 중심으로-](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002746408)

하재현, 김승인 · 2021 · 디지털융복합연구 19no

분류: 논문

키오스크를 써 본 적 없는 60대 이상 8명의 참여 관찰과 11명 심층 인터뷰로 고령자의 페인 포인트를 인터페이스 요인과 심리 요인으로 나누어 정리하고 다섯 가지 개선안을 제시했다.

UI 설계에 주는 시사점: 고령자 키오스크 개선은 화면 요소와 함께 심리적 부담도 함께 다룬다.

### [모바일 헬스케어 애플리케이션의 UI 사용성이 테크노스트레스와 지속사용의도에 미치는 영향: 고령의 사용자를 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002718390)

차재혁 · 2021 · 디지털융복합연구 19no

분류: 논문

60세 이상 199명 조사에서 모바일 헬스케어 앱의 UI 사용성 4개 하위 요인이 모두 테크노스트레스에 유의한 영향을 주었고, 영향력은 콘텐츠, 프로세스, 디자인, 시스템 순이었다. 테크노스트레스는 지속사용의도를 낮췄다.

UI 설계에 주는 시사점: 고령자용 앱은 화면 꾸밈보다 콘텐츠의 이해 쉬움과 과업 흐름을 먼저 다듬는다.

### [고령화 세대의 스마트폰 사용자를 위한 GUI 디자인 융복합 가이드라인 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002016330)

전인규, 정진헌 · 2015 · 디지털융복합연구 13no

분류: 논문

65세 이상 101명을 조사해 스마트폰 GUI의 색상, 글자, 아이콘 요소에 대한 실버 세대용 디자인 가이드라인을 제시했다.

UI 설계에 주는 시사점: 고령자 대상 화면은 색, 글자, 아이콘을 실제 고령 사용자 응답으로 정한다.

### [모바일 뱅킹 앱의 ‘고령자 모드’ 사용자 경험 평가 - 60대 고령자를 중심으로 -](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003193472)

김승주, Seung Ju, 안지선, Ji Sun · 2025 · 일러스트레이션 포럼 26no

분류: 논문

60대 10명이 KB스타뱅킹과 토스의 고령자 모드를 SUS 설문과 심층 인터뷰로 평가한 결과, 두 앱 모두 명확한 용어와 버튼 크기·간격 조정이 필요했고 토스는 화면 전환을 줄여야 했다. 고령자의 멘탈 모델이 UX에 영향을 주었다.

UI 설계에 주는 시사점: 고령자 모드는 글자만 키우지 말고 용어, 버튼 간격, 화면 전환 수를 함께 줄인다.

### [스마트폰 전면에서 물리적 컨트롤(홈버튼)의 존재가 사용성과 사용자 경험에 미치는 영향](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002591579)

장순규, 윤재영 · 2020 · 디자인학연구 33no

분류: 논문

아이트래킹 실험에서 물리적 홈버튼과 촉각 피드백이 있는 스마트폰 유형이 가장 선호되었다. 트리거와 피드백이 명확하지 않은 유형은 시선, 사용성, 심리 모두에서 상대적으로 부정적이었다.

UI 설계에 주는 시사점: 제스처 중심 UI에서도 조작이 받아들여졌다는 피드백을 분명하게 준다.

### [모바일 웹에서 버튼 크기·비례·위치에 대한 GUI 디자인 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001532966)

송수진, 김세화, 성치경 · 2011 · 조형미디어학 14no

분류: 논문

모바일 웹사이트 27곳의 버튼 유형을 분류하고 65명에게 실험 자극을 조작하게 한 결과, 버튼 크기와 비례에 따라 터치 성공·실패가 유의하게 달랐다. 위치 효과는 일부 크기·비례 조건에서만 유의했다.

UI 설계에 주는 시사점: 터치 대상은 크기뿐 아니라 가로세로 비례도 함께 정한다.


## 접근성 (59개)

### [What frustrates screen reader users on the web: A study of 100 blind users](https://doi.org/10.1080/10447310709336964)

Jonathan Lazar 외 · 2007 · International Journal of Human-Computer Interaction 22(3)

분류: 논문

시각장애인 100명의 일지 연구에서 혼란스러운 페이지 구조, 접근 불가능한 폼, 대체텍스트 누락, 예기치 않은 팝업이 가장 큰 좌절 원인이었고 작업 시간의 30% 이상을 잃었다.

UI 설계에 주는 시사점: 제목 구조·폼 레이블·대체텍스트를 갖추고 예고 없는 팝업·포커스 이동을 없애라.

### [WebinSitu: A comparative analysis of blind and sighted browsing behavior](https://doi.org/10.1145/1296843.1296854)

Jeffrey P. Bigham 외 · 2007 · ASSETS 2007

분류: 논문

시각장애 사용자는 비시각장애인보다 페이지 탐색에 훨씬 오래 걸렸고 제목·건너뛰기 링크 등 구조 단서를 적극 활용했다.

UI 설계에 주는 시사점: 건너뛰기 링크와 의미 있는 제목 계층을 제공해 스크린리더 탐색 비용을 줄여라.

### [Guidelines are only half of the story: Accessibility problems encountered by blind users on the web](https://doi.org/10.1145/2207676.2207736)

Christopher Power 외 · 2012 · CHI 2012

분류: 논문

시각장애인이 겪은 문제 중 WCAG 2.0 성공 기준이 다루는 것은 약 절반뿐이었고, 지침을 지켜도 문제가 남았다.

UI 설계에 주는 시사점: 지침 준수 검사에 그치지 말고 실제 보조기술 사용자와 테스트하라.

### [The relationship between accessibility and usability of websites](https://doi.org/10.1145/1240624.1240688)

Helen Petrie, Omar Kheir · 2007 · CHI 2007

분류: 논문

시각장애인과 비장애인이 겪는 사용성 문제는 일부 겹치지만 상당 부분 서로 다르다.

UI 설계에 주는 시사점: 접근성 테스트와 일반 사용성 테스트를 모두 수행하라 — 하나가 다른 것을 대체하지 못한다.

### [The effects of "not knowing what you don't know" on web accessibility for blind web users](https://doi.org/10.1145/3132525.3132533)

Jeffrey P. Bigham, Irene Lin, Saiph Savage · 2017 · ASSETS 2017

분류: 논문

시각장애 사용자는 접근 불가한 콘텐츠의 존재 자체를 모르는 경우가 많아, 실패를 자신의 탓으로 돌리거나 정보를 놓쳤다.

UI 설계에 주는 시사점: 접근 불가 요소(이미지·차트)는 존재와 요지를 텍스트로 알려 '모르는 것'을 남기지 마라.

### [Rich representations of visual content for screen reader users](https://doi.org/10.1145/3173574.3173633)

Meredith Ringel Morris 외 · 2018 · CHI 2018

분류: 논문

단일 대체텍스트를 넘어 단계적·상호작용형 이미지 설명이 스크린리더 사용자의 이해를 높였다.

UI 설계에 주는 시사점: 복잡한 이미지·차트에는 짧은 대체텍스트와 함께 상세 설명(긴 설명·데이터 표)을 제공하라.

### ["It's almost like they're trying to hide it": How user-provided image descriptions have failed to make Twitter accessible](https://doi.org/10.1145/3308558.3313605)

Cole Gleason 외 · 2019 · The Web Conference (WWW) 2019

분류: 논문

트위터 이미지 설명 기능이 있어도 실제 대체텍스트가 달린 이미지는 0.1% 수준이었다.

UI 설계에 주는 시사점: 대체텍스트 입력을 옵션 뒤에 숨기지 말고 업로드 흐름에 자연스럽게 노출하라.

### [Slide Rule: Making mobile touch screens accessible to blind people using multi-touch interaction techniques](https://doi.org/10.1145/1414471.1414487)

Shaun K. Kane, Jeffrey P. Bigham, Jacob O. Wobbrock · 2008 · ASSETS 2008

분류: 논문

손가락으로 훑으면 읽어주고 다른 손가락으로 선택하는 멀티터치 기법이 시각장애인의 터치스크린 사용을 가능하게 했다(VoiceOver 계열 방식의 선구).

UI 설계에 주는 시사점: 모바일 UI는 스크린리더의 탐색·선택 제스처와 충돌하지 않도록 커스텀 제스처를 최소화하라.

### [Usable gestures for blind people: Understanding preference and performance](https://doi.org/10.1145/1978942.1979001)

Shaun K. Kane, Jacob O. Wobbrock, Richard E. Ladner · 2011 · CHI 2011

분류: 논문

시각장애인은 화면 모서리·가장자리를 활용한 제스처와 물리적 기준점이 있는 제스처를 선호했다.

UI 설계에 주는 시사점: 제스처 조작은 화면 가장자리 같은 기준점을 활용하고 정밀한 위치 지정을 요구하지 마라.

### [How people with low vision access computing devices: Understanding challenges and opportunities](https://doi.org/10.1145/2982142.2982168)

Sarit Felicia Anais Szpiro 외 · 2016 · ASSETS 2016

분류: 논문

저시력자는 확대·고대비 등 여러 보조 도구를 조합해 쓰지만 확대 시 맥락 상실과 잦은 패닝으로 큰 피로를 겪었다.

UI 설계에 주는 시사점: 200~400% 확대 시에도 레이아웃이 한 열로 리플로우되고 맥락을 잃지 않게 반응형으로 설계하라.

### [Ability-based design: Concept, principles and examples](https://doi.org/10.1145/1952383.1952384)

Jacob O. Wobbrock 외 · 2011 · ACM Transactions on Accessible Computing 3(3)

분류: 논문

장애를 사용자에게 맞추게 하지 말고 시스템이 사용자의 능력에 적응해야 한다는 능력 기반 설계 원칙 7가지를 제시했다.

UI 설계에 주는 시사점: 사용자가 할 수 있는 것에 맞춰 입력 방식·크기·속도를 조정 가능하게 설계하라.

### [Improving the performance of motor-impaired users with automatically-generated, ability-based interfaces](https://doi.org/10.1145/1357054.1357250)

Krzysztof Z. Gajos, Jacob O. Wobbrock, Daniel S. Weld · 2008 · CHI 2008

분류: 논문

운동 능력 측정에 맞춰 자동 생성한 UI(SUPPLE++)가 운동장애 사용자의 속도를 26% 높이고 오류를 73% 줄였다.

UI 설계에 주는 시사점: 운동장애 사용자를 위해 타깃 크기·배치를 개인화할 수 있는 옵션을 제공하라.

### [Possible implications of aging for interface designers](https://doi.org/10.1016/S0953-5438(99)00021-1)

Dan Hawthorn · 2000 · Interacting with Computers 12(5)

분류: 논문

노화에 따른 시각·청각·운동·인지 변화를 정리하고 각각 인터페이스 설계에서 고려할 점을 제시했다.

UI 설계에 주는 시사점: 고령 사용자를 위해 큰 글자·높은 대비·느린 시간 제한·단순한 탐색 구조를 기본으로 하라.

### [Factors predicting the use of technology: Findings from the Center for Research and Education on Aging and Technology Enhancement (CREATE)](https://doi.org/10.1037/0882-7974.21.2.333)

Sara J. Czaja 외 · 2006 · Psychology and Aging 21(2)

분류: 논문

1,204명 조사에서 고령자는 기술 사용이 적었고, 컴퓨터 불안·자기효능감·인지 능력이 사용을 예측했다.

UI 설계에 주는 시사점: 고령 사용자 온보딩에서 불안을 낮추는 안내·되돌리기·도움말을 제공하라.

### [Worldwide prevalence of red-green color deficiency](https://doi.org/10.1364/JOSAA.29.000313)

Jennifer Birch · 2012 · Journal of the Optical Society of America A 29(3)

분류: 논문

적록 색각 이상은 유럽계 남성 약 8%, 여성 약 0.4%이며 인종·지역에 따라 유병률이 다르다.

UI 설계에 주는 시사점: 정보를 색만으로 구분하지 말고 아이콘·텍스트·패턴을 함께 써라(WCAG 1.4.1).

### [Computerized simulation of color appearance for dichromats](https://doi.org/10.1364/JOSAA.14.002647)

Hans Brettel, Françoise Viénot, John D. Mollon · 1997 · Journal of the Optical Society of America A 14(10)

분류: 논문

이색형 색각자가 보는 색을 시뮬레이션하는 알고리즘을 제안했으며 다수 색각 시뮬레이터의 기반이 되었다.

UI 설계에 주는 시사점: 디자인 검수 단계에서 색각 이상 시뮬레이터로 화면을 확인하라.

### [A physiologically-based model for simulation of color vision deficiency](https://doi.org/10.1109/TVCG.2009.113)

Gustavo M. Machado, Manuel M. Oliveira, Leandro A. F. Fernandes · 2009 · IEEE Transactions on Visualization and Computer Graphics 15(6)

분류: 논문

이상 삼색형과 이색형을 통합 시뮬레이션하는 생리학 기반 모델을 제시했다(Chrome DevTools 등에 사용).

UI 설계에 주는 시사점: 차트·상태 색상 팔레트는 색각 시뮬레이션으로 구분 가능성을 검증하라.

### [Progress on website accessibility?](https://doi.org/10.1145/2435215.2435217)

Vicki L. Hanson, John T. Richards · 2013 · ACM Transactions on the Web 7(1)

분류: 논문

14년간 웹사이트 접근성 변화를 추적한 결과, 일부 개선이 있었지만 개발 관행 변화로 새로운 장벽이 계속 생겼다.

UI 설계에 주는 시사점: 접근성은 일회성 감사가 아니라 개발 프로세스의 지속 검사 항목으로 두라.

### [Benchmarking web accessibility evaluation tools: Measuring the harm of sole reliance on automated tests](https://doi.org/10.1145/2461121.2461124)

Markel Vigo, Justin Brown, Vivienne Conway · 2013 · W4A 2013

분류: 논문

자동 접근성 검사 도구들은 성공 기준의 일부만 다루며 도구 간 결과도 크게 달랐다.

UI 설계에 주는 시사점: 자동 검사기는 1차 필터로만 쓰고 수동 검사·보조기술 테스트를 병행하라.

### [Epidemiology as a framework for large-scale mobile application accessibility assessment](https://doi.org/10.1145/3132525.3132547)

Anne Spencer Ross 외 · 2017 · ASSETS 2017

분류: 논문

약 100개 안드로이드 앱 분석에서 레이블 없는 버튼·작은 터치 타깃 등 접근성 결함이 광범위하게 나타났다.

UI 설계에 주는 시사점: 아이콘 버튼마다 접근 가능한 이름을 붙이고 터치 타깃 최소 크기를 지켜라.

### [Accessibility issues in Android apps: State of affairs, sentiments, and ways forward](https://doi.org/10.1145/3377811.3380392)

Abdulaziz Alshayban, Iftekhar Ahmed, Sam Malek · 2020 · ICSE 2020

분류: 논문

1,000여 개 안드로이드 앱에서 접근성 문제가 흔했고, 개발자들은 접근성 지식과 인식이 부족했다.

UI 설계에 주는 시사점: 디자인 시스템 컴포넌트 단계에서 접근성을 내장해 개별 개발자 지식에 의존하지 마라.

### [Screen Recognition: Creating accessibility metadata for mobile applications from pixels](https://doi.org/10.1145/3411764.3445186)

Xiaoyi Zhang 외 · 2021 · CHI 2021

분류: 논문

화면 픽셀에서 UI 요소를 인식해 접근성 메타데이터를 자동 생성, 접근 불가 앱을 스크린리더로 사용할 수 있게 했다(Apple, CHI 최우수 논문).

UI 설계에 주는 시사점: AI 보정에 기대지 말고 처음부터 네이티브 컴포넌트와 접근성 속성을 정확히 지정하라.

### [Unblind your apps: Predicting natural-language labels for mobile GUI components by deep learning](https://doi.org/10.1145/3377811.3380327)

Jieshan Chen 외 · 2020 · ICSE 2020

분류: 논문

안드로이드 앱 이미지 버튼의 상당수가 콘텐츠 레이블이 없었으며, 딥러닝으로 레이블을 예측하는 방법을 제시했다.

UI 설계에 주는 시사점: 아이콘 전용 버튼에는 반드시 의미를 설명하는 레이블을 지정하라.

### [Towards complete icon labeling in mobile applications](https://doi.org/10.1145/3491102.3502073)

Jieshan Chen 외 · 2022 · CHI 2022

분류: 논문

모바일 앱 아이콘 다수가 레이블 없이 쓰이며, 맥락 정보를 활용해 아이콘 레이블을 자동 생성하는 방법을 제시했다.

UI 설계에 주는 시사점: 관례적이지 않은 아이콘은 텍스트 레이블을 병기하고 접근성 이름을 지정하라.

### [Caption Crawler: Enabling reusable alternative text descriptions using reverse image search](https://doi.org/10.1145/3173574.3174092)

Darren Guinness, Edward Cutrell, Meredith Ringel Morris · 2018 · CHI 2018

분류: 논문

같은 이미지가 다른 곳에서 가진 대체텍스트를 역이미지 검색으로 재활용해 누락된 설명을 보완했다.

UI 설계에 주는 시사점: CMS에서 이미지 재사용 시 대체텍스트도 함께 저장·재사용되게 설계하라.

### [The promise and pitfalls of web accessibility overlays for blind and low vision users](https://doi.org/10.1145/3663548.3675650)

Tlamelo Makati, Garreth W. Tigwell, Kristen Shinohara · 2024 · ASSETS 2024

분류: 논문

시각장애·저시력 사용자 조사·인터뷰에서 접근성 오버레이는 약속한 접근성 개선을 대부분 제공하지 못했고, 오버레이의 스크린리더 모드가 사용자 스크린리더와 충돌했다.

UI 설계에 주는 시사점: 접근성 오버레이 위젯에 의존하지 말고 소스 코드 자체를 접근 가능하게 고쳐라.

### [The WebAIM Million (2026)](https://webaim.org/projects/million/)

WebAIM · 2026 · WebAIM (Utah State University)

분류: 연구 보고서 / 공개 열람(추정)

상위 100만 홈페이지 중 95.9%에서 WCAG 실패가 자동 검출되었고(평균 56.1개), 저대비 텍스트(83.9%)·대체텍스트 누락(53.1%)·폼 레이블 누락(51%)이 가장 흔했다.

UI 설계에 주는 시사점: 대비·대체텍스트·폼 레이블·링크/버튼 이름 같은 '흔한 6대 오류'부터 먼저 없애라.

### [Screen Reader User Survey #10 Results](https://webaim.org/projects/screenreadersurvey10/)

WebAIM · 2024 · WebAIM (Utah State University)

분류: 연구 보고서 / 공개 열람(추정)

1,539명 응답에서 71.6%가 긴 페이지를 제목(heading)으로 먼저 탐색했고, CAPTCHA가 가장 문제가 되는 요소로 꼽혔다.

UI 설계에 주는 시사점: 의미 있는 제목 계층을 세우고 CAPTCHA를 피하거나 접근 가능한 대안을 제공하라.

### [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)

W3C (Accessibility Guidelines Working Group) · 2023 · W3C Recommendation (2023-10 최초, 2024-12 개정판)

분류: 표준·기술문서 / 공개 열람(추정)

WCAG 2.1에 포커스 가림 방지, 드래그 대체, 타깃 크기(최소 24×24 CSS px), 일관된 도움말, 중복 입력 방지, 접근 가능한 인증 등 9개 기준을 추가했다.

UI 설계에 주는 시사점: AA 수준을 기본 목표로 삼고, 특히 2.2 신규 기준(타깃 크기·드래그 대체·인지 퍼즐 없는 인증)을 디자인 단계에서 반영하라.

### [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/)

W3C (COGA Task Force) · 2021 · W3C Working Group Note

분류: 표준·기술문서 / 공개 열람(추정)

인지·학습 장애 사용자를 위한 8대 목표(무엇인지 이해, 찾기 쉬움, 명확한 콘텐츠, 실수 방지·복구, 집중 지원, 기억 의존 제거, 도움 제공, 개인화)와 디자인 패턴을 제시했다.

UI 설계에 주는 시사점: 절차가 기억에 의존하지 않게 하고, 쉬운 언어·실수 복구·도움 경로를 모든 핵심 흐름에 넣어라.

### [JIS X 8341-3:2016 高齢者・障害者等配慮設計指針—情報通信における機器，ソフトウェア及びサービス—第3部：ウェブコンテンツ](https://waic.jp/docs/jis2016/)

日本産業標準調査会 (JISC) / 解説: ウェブアクセシビリティ基盤委員会 (WAIC) · 2016 · 日本産業規格

분류: 표준·기술문서 / 공개 열람(추정)

일본의 웹 접근성 국가 표준으로, WCAG 2.0과 일치(ISO/IEC 40500:2012 동등)하도록 개정되었다.

UI 설계에 주는 시사점: 일본 시장 서비스는 JIS X 8341-3 AA 준수를 목표로 하고 WAIC 시험 가이드를 따르라.

### [2025 디지털정보격차 실태조사 보고서](https://www.nia.or.kr/site/nia_kor/ex/bbs/List.do?cbIdx=81623)

한국지능정보사회진흥원(NIA)·과학기술정보통신부 · 2026 · 한국지능정보사회진흥원

분류: 연구 보고서 / 공개 열람(추정)

장애인·고령층·저소득층·농어민 등 디지털 취약계층의 디지털 접근·역량·활용 수준을 일반 국민 대비로 매년 측정하며, 특히 고령층의 역량·활용 격차가 크게 나타난다.

UI 설계에 주는 시사점: 국내 서비스는 고령층을 핵심 사용자로 상정해 큰 글자·단순 흐름·대면 대체 경로를 제공하라.

### [Inclusive Design (Inclusive Design Toolkit)](https://inclusive.microsoft.design/)

Microsoft · 2016 · Microsoft Design

분류: 연구 보고서 / 공개 열람(추정)

장애를 개인 속성이 아닌 사람과 환경의 '불일치'로 보고, 영구·일시·상황적 제약의 스펙트럼을 함께 고려하는 방법론(‘Solve for one, extend to many’)을 제시했다.

UI 설계에 주는 시사점: 한 손 사용·밝은 햇빛·소음 같은 상황적 제약을 영구 장애와 같은 설계 문제로 다뤄라.

### [Sonic Stage: Automatically Generating Interactive Spatial Soundscapes to Facilitate Dialogue Video Comprehension for Blind Viewers](https://doi.org/10.1145/3830398.3830486)

Shuchang Xu, Xiaofu Jin, Gaurav Jain, Wenshuo Zhang, Huamin Qu, Brian A. Smith, Yukang Yan · 2026 · UIST 2026 — UIST 2026 Best Paper (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

대사가 많은 장면에서 화면 해설이 인물 행동을 빠뜨리는 문제를 풀기 위해, 대사 공간화·장면 속 효과음·상호작용형 해설로 대화 영상을 입체 음향으로 바꾸는 Sonic Stage를 만들었다. 시각장애 시청자 12명 평가에서 이해를 크게 도왔다.

UI 설계에 주는 시사점: 시각 정보를 소리로 옮길 때는 설명 문장만이 아니라 공간 음향과 효과음으로도 전달할 수 있다. 사용자가 필요할 때 세부 설명을 요청하게 하라.

### [ArtScape: Detecting, Characterizing, and Interactively Exploring Urban Art at Scale Using Vision Language Models](https://doi.org/10.1145/3830398.3830557)

Lucy Jiang, Jared Hwang, Jon E. Froehlich · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

거리 파노라마 이미지에서 VLM으로 벽화·모자이크·조각·그래피티를 찾아 설명하는 5단계 파이프라인(micro-F1 0.83)과 이를 보고·검색·필터·투어하는 도구 ArtScape를 만들고, 시각장애 사용자를 포함한 12명과 평가했다.

UI 설계에 주는 시사점: 지도·탐색형 서비스에서도 시각 콘텐츠에 자동 생성 설명을 붙이면 시각장애 사용자가 같은 정보를 탐색할 수 있다.

### [VisPhoto: Photography for People with Visual Impairments via Post-Production of Omnidirectional Camera Imaging](https://doi.org/10.1145/3597638.3608422)

Naoki Hirabayashi, Masakazu Iwamura, Zheng Cheng, Kazunori Minatani, Koichi Kise · 2023 · ASSETS 2023 — SIGACCESS Best Paper Award 2023 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

카메라를 대상에 맞추기 어려운 시각장애인을 위해 셔터를 누르면 전방위 영상을 찍고 나중에 원하는 영역을 잘라 사진으로 만드는 VisPhoto를 제안했다. 시각장애인 24명 촬영과 비장애인 20명 평가를 거쳤다.

UI 설계에 주는 시사점: 정확한 조준을 요구하는 조작은 "일단 넓게 받고 나중에 고르는" 방식으로 바꾸면 접근성이 높아질 수 있다.

### [Watch Your Language: Using Smartwatches to Support Communication](https://doi.org/10.1145/3597638.3608379)

Humphrey Curtis, Timothy Neate · 2023 · ASSETS 2023 — SIGACCESS Best Student Paper Award 2023 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

실어증 커뮤니티와 참여형 디자인으로 눈에 덜 띄는 보완대체의사소통(AAC) 스마트워치 앱 두 가지(공개 대화용 Watch Out, 개인 인지 보조용 Watch In)를 만들고 평가했다.

UI 설계에 주는 시사점: 보조 기술은 기능뿐 아니라 남의 눈에 띄는 정도와 미관도 사용 여부를 좌우한다. 사용자 커뮤니티와 함께 디자인하라.

### [Engaging with Children's Artwork in Mixed Visual-Ability Families](https://doi.org/10.1145/3663548.3675613)

Arnavi Chheda-Kothary, Jacob O. Wobbrock, Jon E. Froehlich · 2024 · ASSETS 2024 — SIGACCESS Best Paper Award 2024 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

시각장애·저시력 가족 구성원이 자녀의 그림을 어떻게 접하는지 두 연구로 살핀 결과, 그림 감상을 유대의 기회로 여기고 다른 비시각적 표현보다 아이의 설명을 선호했다. AI 설명은 부정확함이 있어도 대화를 돕는다고 느꼈다.

UI 설계에 주는 시사점: AI 이미지 설명은 정답을 대신하는 것보다 사람 사이 대화를 여는 보조 수단으로 설계할 때 더 받아들여질 수 있다.

### [WheelPoser: Sparse-IMU Based Body Pose Estimation for Wheelchair Users](https://doi.org/10.1145/3663548.3675638)

Yunzhi Li, Vimal Mollyn, Kuang Yuan, Patrick Carrington · 2024 · ASSETS 2024 — SIGACCESS Best Student Paper Award 2024 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

휠체어와 몸에 IMU 4개만 달아 휠체어 사용자의 자세를 실시간 추정하는 WheelPoser를 만들었다. 평균 관절 각도 오차 14.30°, 위치 오차 6.74cm로 비슷한 희소 IMU 시스템보다 3배 이상 정확했다.

UI 설계에 주는 시사점: 동작 인식·피트니스·VR 기능을 설계할 때 휠체어 사용자처럼 기본 가정에서 빠진 사용자를 처음부터 포함하라.

### [“As Someone Who is Disabled, I am so thankful for Sex Work”: Alternative Approaches to Access Among Disabled Sex-Workers](https://doi.org/10.1145/3663547.3746375)

Jay Rodolitz, Vaughn Hamilton, Madiha Tabassum, Ada Lerner, Megan Hofmann · 2025 · ASSETS 2025 — SIGACCESS Best Paper Award 2025 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

장애가 있는 성 노동자 12명 인터뷰로, 적대적 이해관계자가 있는 환경에서 장애인이 접근 전략을 만드는 방식을 "접근의 체계(systems of access)" 틀로 분석했다.

UI 설계에 주는 시사점: 접근성은 기술적 편의 기능만이 아니라 사용자가 처한 사회적 위험까지 포함한다. 취약한 사용자층을 위한 설계에서는 피해 감소 관점을 고려하라.

### [NeuroBridge: Using Generative AI to Bridge Cross-neurotype Communication Differences through Neurotypical Perspective-taking](https://doi.org/10.1145/3663547.3746337)

Rukhshan Haroon, Kyle Wigdor, Katie Yang, Nicole Toumanios, Eileen T Crehan, Fahad Dogar · 2025 · ASSETS 2025 — SIGACCESS Best Student Paper Award 2025 (sigaccess.org/awards)

분류: 논문 / 공개 열람(추정)

자폐인의 직설적·문자 그대로의 소통 방식을 흉내 내는 AI 캐릭터와 네 가지 대화 시나리오로, 비자폐인이 피드백을 받으며 서로 다른 소통 방식을 이해하게 돕는 NeuroBridge를 만들었다.

UI 설계에 주는 시사점: 소통 문제를 한쪽(소수자)의 적응 문제로만 보지 말고, 다수 쪽이 차이를 이해하도록 돕는 도구도 설계할 수 있다.

### [국내 중앙행정기관 웹사이트의 접근성과 사용성 평가 및 개선방안 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001356912)

문태은, 문형남 · 2009 · 대한경영학회지 22no

분류: 논문

중앙행정기관 웹사이트의 전문가 접근성 평가 평균은 81.7점이었고, 대체 텍스트를 100% 지킨 기관은 11곳뿐이었다. 키보드만으로 조작하기가 가장 미흡했다. 지침을 잘 지킨 사이트는 장애인과 비장애인 모두에게 사용성도 높았다.

UI 설계에 주는 시사점: 접근성 지침 준수를 사용성 개선과 따로 보지 말고, 대체 텍스트와 키보드 조작부터 점검한다.

### [장애인의 웹 접근성 향상을 위한 웹사이트 설계](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001758640)

이원경, 서은경 · 2013 · 정보관리학회지 30no

분류: 논문

공공기관·도서관 웹사이트 15곳을 42개 항목 체크리스트로 평가한 결과, 중요도가 높은 요건조차 지켜지지 않는 곳이 많았다. 콘텐츠 구성, 소리, 색, 키보드, 마우스, 이미지, 텍스트, 코드 등 9개 분야의 설계 지침을 제안했다.

UI 설계에 주는 시사점: 접근성 요건에 중요도를 매겨 우선순위가 높은 항목부터 설계 단계에서 반영한다.

### [소셜 네트워크 사이트의 웹 접근성 평가](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001404416)

한혁수, 김초이 · 2009 · 감성과학 12no

분류: 논문

평가 도구 KADO-WAH 2.0과 WCAG 2.0을 기준으로 페이스북과 싸이월드의 웹 접근성을 평가해 준수 현황과 개선 방향을 정리했다.

UI 설계에 주는 시사점: 참여형 서비스도 노인·장애인이 쓸 수 있는지 자동 도구와 지침으로 함께 점검한다.

### [모바일 웹과 모바일 앱에 대한 접근성 연구 - 국내 포털서비스를 중심으로-](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002470811)

박은주, 임한규 · 2019 · 디지털콘텐츠학회논문지 20no

분류: 논문

같은 포털 서비스라도 모바일 웹과 모바일 앱의 접근성 준수 수준이 달랐고, 정부 실태조사 대상인 모바일 앱이 모바일 웹보다 접근성이 더 나았다.

UI 설계에 주는 시사점: 앱만 점검하고 모바일 웹을 빼먹지 않는다. 같은 기능은 플랫폼별로 따로 검사한다.

### [사용자 평가를 통한 모바일 애플리케이션 접근성 지침의 개정 방향](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001888686)

문현주, 김석일 · 2014 · 재활복지 18no

분류: 논문

5개 모바일 앱을 사용자 평가한 결과, 당시 모바일 애플리케이션 접근성 지침을 지킨 앱에서도 장애인 사용자가 접근하지 못하는 문제가 나왔다. 키보드 접근성, 컨트롤 크기, 레이블, 시간 제한 항목을 지침에 더해야 한다고 제안했다.

UI 설계에 주는 시사점: 지침 체크리스트 통과만으로 끝내지 말고 실제 보조기술 사용자 평가를 함께 한다.

### [시각장애인의 스마트 폰 이용에 따른 모바일 접근성 현황 분석](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001960361)

김경식, 송병섭, Byung Seop · 2014 · 시각장애연구 30no

분류: 논문

시각장애인의 스마트폰 모바일 접근성 현황과 한국·미국·일본의 법·제도를 비교하고, 권고를 넘어선 법적 강제성과 제조사·개발자의 인식 전환이 필요하다고 주장했다.

UI 설계에 주는 시사점: 모바일 접근성은 권고가 아니라 출시 기준으로 다룬다.

### [청각장애인 모바일 접근성 향상을 위한 공공 앱 사용성 평가와 정책적 함의](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003215995)

강정현, Jeong-Hyun, 사희수, Hee-Soo, 조민우, Min-Woo, 황동욱, Dong-Wook, 정동훈, Dong-Hun · 2025 · 정보화정책 32no

분류: 논문

청각장애인 40명이 공공 앱 이어줌·이어줌 수어를 평가한 결과 사용성은 중간 수준이었고, 오류 감지와 회복, UI 직관성, 수어 아바타의 감정 표현, 자막 설정의 복잡성이 문제로 나왔다. 이를 고친 프로토타입은 모든 측정 변인에서 유의하게 나아졌다.

UI 설계에 주는 시사점: 청각장애 사용자를 위한 화면은 오류 회복 흐름과 자막·수어 설정을 단순하게 설계하고, 개선안을 같은 사용자에게 다시 검증한다.

### [스크린리더(Screen Reader) 사용자 관점에서의 메타버스 플랫폼 접근성 실태 분석](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002943596)

최진, 김주성, 가현욱 · 2023 · 디지털콘텐츠학회논문지 24no

분류: 논문

ZEPETO와 Roblox를 스크린리더 사용자 관점에서 분석한 결과 접근성 지침 준수율은 23.1%였다. 실제 디지털 콘텐츠는 스크린리더로 거의 접근할 수 없었다.

UI 설계에 주는 시사점: 3D·가상 공간 서비스도 설정 화면과 콘텐츠에 스크린리더용 대체 정보를 설계 단계에서 넣는다.

### [스크린리더를 사용하는 시각장애인의 한국어 합성음 청취속도 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001806089)

이희연, 홍기형 · 2013 · 말소리와 음성과학 5no

분류: 논문

시각장애인 5명을 대상으로 한국어 TTS 속도별 회상 정확도를 측정했다. 속도가 느릴수록 정확도가 높아지는 경향이 있었고, 문장 친숙도가 청취 속도에 영향을 주었다.

UI 설계에 주는 시사점: 익숙한 문장일수록 빠른 속도에서도 잘 알아들으므로, 화면 레이블은 익숙하고 일관된 표현으로 쓴다.

### [포용적 디자인 이론을 적용한 시각장애인용 모바일 앱의 사용성 향상에 관한 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003385737)

푸퓌잇딴진, 김희현 · 2026 · 디지털예술공학멀티미디어논문지 13no

분류: 논문

포용적 디자인 이론을 시각장애인용 모바일 앱 설계에 적용하는 관점을 정리하고, 전통적인 접근성 중심 설계의 한계를 짚은 뒤 사용성 평가 기준을 도출해 사용자 평가를 했다. 포용적 디자인 기반 앱이 종합 사용성을 높일 것이라는 가설을 제시한다.

UI 설계에 주는 시사점: 스크린리더 지원 여부만 보지 말고 시각장애 사용자가 설계 과정에 참여하도록 한다.

### [색각 이상자의 전자문서 접근성](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001127308)

장영건 · 2004 · 정보화정책 11no

분류: 논문

국내 색각 이상자는 100만 명이 넘을 것으로 추정되지만 전자문서 저작자가 이를 고려하는 경우는 거의 없었다. 진단·보정 방식과 저작 단계의 점검 도구로 이루어진 보조기술 프레임워크를 제안했다.

UI 설계에 주는 시사점: 문서와 화면을 만들 때 색각 이상 시뮬레이션으로 점검하는 단계를 작업 흐름에 넣는다.

### [색각이상자들을 위한 색변환 모바일 앱(App) UI/UX 디자인 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002232690)

주광명, Kwang Myoung, 김헌 · 2017 · 한국디자인문화학회지 23no

분류: 논문

국내 색각 이상은 남성의 5.9%, 여성의 0.4%로 알려져 있다. 기존 색변환 앱의 문제를 분석해 색각 이상자용 색변환 앱의 UI/UX 가이드라인을 제시하고, 시제품을 전문가 사용성 테스트를 거쳐 출시했다.

UI 설계에 주는 시사점: 색각 이상자를 위한 도구는 진단 정확도보다 일상에서 바로 쓰기 쉬운 흐름이 먼저다.

### [색각이상자를 위한 색채변환기술의 배색모델 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001879562)

김하나, 이지호, 이지영 · 2014 · 한국색채학회논문집 28no

분류: 논문

색각 이상 유형별 웹 컬러 팔레트 DB를 만들고, 색상 대비 대신 명도와 채도 대비를 쓰는 배색 모델을 색 변환 기준으로 제안했다.

UI 설계에 주는 시사점: 상태와 범주를 색상 차이에만 맡기지 말고 명도·채도 대비를 함께 벌린다.

### [색각 이상자를 고려한 내비게이션 앱 인터페이스의 컬러유니버설디자인 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002834968)

장초, 윤향화, 유우종, woo jong · 2022 · 디지털콘텐츠학회논문지 23no

분류: 논문

사용자가 많은 국내 내비게이션 앱 4개를 색각 이상 시뮬레이션으로 분석한 결과, 경로와 출발·도착 아이콘의 구분이 가장 어려웠고 배경과도 혼동될 수 있었다. 컬러 유니버설 디자인 조건을 제시했다.

UI 설계에 주는 시사점: 지도·경로 UI는 색만으로 경로와 지점을 구분하지 말고 모양·테두리·명도 대비를 더한다.

### [2025 웹 접근성 실태조사 보고서](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?cbIdx=99873&bcIdx=29170&parentSeq=29170)

한국지능정보사회진흥원(NIA) 디지털접근성팀 · 2026 · 한국지능정보사회진흥원 통계·실태조사

분류: 연구 보고서 / 공개 열람(추정)

8개 업종 사업체 웹사이트 1,000개를 국가표준 KS X OT0003 「한국형 웹 콘텐츠 접근성 지침 2.2」 검사 항목으로 전문가가 진단했다. 2025년 전체 평균은 70.4점으로 2024년보다 3.7점 올랐다. 원칙별로는 견고성이 99.9점으로 가장 높고 인식의 용이성이 60.8점으로 가장 낮았다. 항목별로는 적절한 대체 텍스트 17.1점, 반복 영역 건너뛰기 33.2점, 초점 이동과 표시 44.5점, 제목 제공 55.3점, 키보드 사용 보장 57.1점, 레이블 제공 63.9점, 텍스트 콘텐츠 명도 대비 65.2점이 낮았다.

UI 설계에 주는 시사점: 국내 사이트에서 가장 자주 빠지는 것은 대체 텍스트, 건너뛰기 링크, 초점 표시, 키보드 조작, 폼 레이블, 명도 대비다. 이 여섯 가지를 출시 전 점검 목록 맨 앞에 둔다.

### [2024년 웹 접근성 실태조사](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?cbIdx=99873&bcIdx=27835&parentSeq=27835)

한국지능정보사회진흥원(NIA) 디지털접근성팀 · 2025 · 한국지능정보사회진흥원 통계·실태조사

분류: 연구 보고서 / 공개 열람(추정)

민간 웹사이트 접근성을 업종·종사자 규모·조직 형태·매출 규모별로 조사한 연례 보고서다. 목차에 조사 기준, 점수 배점, 항목별 결과, 시사점, 조사 가이드가 들어 있다. 세부 수치는 이 페이지에서 확인하지 않았다(미확인). 2025년 보고서에 따르면 2024년 평균은 2025년(70.4점)보다 3.7점 낮았다.

UI 설계에 주는 시사점: 연도별 보고서를 이어 보면 어떤 항목이 꾸준히 낮은지 알 수 있다.

### [ウェブアクセシビリティ導入ガイドブック](https://www.digital.go.jp/resources/introduction-to-web-accessibility-guidebook)

デジタル庁 · 2025 · デジタル庁 資料 (デジタル社会推進標準ガイドライン Informative 문서)

분류: 표준·기술문서 / 공개 열람(추정)

웹 접근성을 처음 맡은 공무원과 사업자를 위한 입문 안내서다. JIS X 8341-3:2016 이후 새로 생긴 과제(스마트폰 대응 등)를 다루고, 디지털청 내부 업무에서 쌓인 실제 사례와 그림을 쓴다. 2024년 3월판에 「4.3 스마트폰 접근성」이 추가되었고, 2025년 10월 16일 디지털 사회 추진 표준 가이드라인에 Informative 문서로 편입되었다.

UI 설계에 주는 시사점: 발주·검수 담당자와 개발사가 같은 기준으로 이야기할 때 쓰기 좋은 입문서다. JIS X 8341-3 早見表(엑셀)도 함께 받을 수 있다.

### [freeeアクセシビリティー・ガイドライン](https://a11y-guidelines.freee.co.jp/)

freee株式会社 · 2026 · freee 공개 문서 (Ver. 202611.0)

분류: 표준·기술문서 / 공개 열람(추정)

마크업과 구현, 로그인·세션, 입력 장치, 텍스트, 이미지, 아이콘, 링크, 폼, 동적 콘텐츠, 음성·영상 콘텐츠로 나눈 사내 접근성 가이드라인을 공개한다. WCAG 2.1 달성 기준·axe DevTools 규칙과의 대응표, 키보드·NVDA·VoiceOver·TalkBack으로 점검하는 방법, 점검용 스프레드시트를 함께 제공한다.

UI 설계에 주는 시사점: 회사 자체 접근성 체크리스트를 만들 때 항목 구성과 점검 방법을 그대로 참고할 수 있다.


## 폼·내비게이션·검색 (26개)

### [Designing usable web forms: Empirical evaluation of web form improvement guidelines](https://doi.org/10.1145/2556288.2557265)

Mirjam Seckler 외 · 2014 · CHI 2014

분류: 논문

20개 웹 폼 가이드라인을 적용한 폼이 실제 사이트 원본보다 오류·제출 시도·시선 고정을 줄이고 만족도를 높였다.

UI 설계에 주는 시사점: 필수 항목 표시, 입력 형식 예시, 레이블 위 배치, 인라인 오류 등 검증된 폼 가이드라인을 적용하라.

### [Usable error message presentation in the World Wide Web: Do not show errors right away](https://doi.org/10.1016/j.intcom.2007.01.003)

Javier A. Bargas-Avila 외 · 2007 · Interacting with Computers 19(3)

분류: 논문

입력 도중 즉시 팝업 오류를 띄우는 방식보다 제출 후 해당 필드 옆에 오류를 한꺼번에 보여주는 방식이 더 효과적이었다.

UI 설계에 주는 시사점: 타이핑 중 오류로 방해하지 말고, 필드를 떠나거나 제출할 때 해당 필드 옆에 명확한 오류를 보여라.

### [Label placement in forms](https://www.uxmatters.com/mt/archives/2006/07/label-placement-in-forms.php)

Matteo Penzo · 2006 · UXmatters

분류: 연구 보고서 / 공개 열람(추정)

시선 추적에서 입력란 위 레이블이 시선 이동(약 50ms)과 완료 시간 면에서 가장 효율적이었고, 왼쪽 정렬 측면 레이블이 가장 느렸다(소규모·단순 폼 한계).

UI 설계에 주는 시사점: 대부분의 폼은 레이블을 입력란 위에 두라.

### [Helping respondents get it right the first time: The influence of words, symbols, and graphics in web surveys](https://doi.org/10.1093/poq/nfl039)

Leah Melani Christian, Don A. Dillman, Jolene D. Smyth · 2007 · Public Opinion Quarterly 71(1)

분류: 논문

날짜 입력란의 크기·기호(MM/YYYY)·레이블 문구가 응답자가 올바른 형식으로 입력하는 비율을 크게 바꿨다.

UI 설계에 주는 시사점: 입력란 길이를 예상 값 길이에 맞추고 형식 힌트를 입력란 가까이에 보여라.

### [How good are humans at solving CAPTCHAs? A large scale evaluation](https://doi.org/10.1109/SP.2010.31)

Elie Bursztein 외 · 2010 · IEEE Symposium on Security and Privacy 2010

분류: 논문

대규모 평가에서 사람의 CAPTCHA 정답 일치율이 낮았고 오디오 CAPTCHA는 특히 어려웠다.

UI 설계에 주는 시사점: CAPTCHA를 기본 수단으로 쓰지 말고 위험 기반 인증 등 사용자 부담 없는 대안을 써라.

### [Cart Abandonment Rate Statistics](https://baymard.com/lists/cart-abandonment-rate)

Baymard Institute · 2026 · Baymard Institute

분류: 연구 보고서 / 공개 열람(추정)

50개 연구 평균 장바구니 이탈률은 70.22%이며, 추가 비용(40%)·회원가입 강요(18%)·복잡한 결제(17%) 등이 주요 이탈 사유였다.

UI 설계에 주는 시사점: 총비용을 초기에 공개하고 비회원 결제를 기본 제공하며 결제 폼 항목 수를 줄여라.

### [Hamburger menus and hidden navigation hurt UX metrics](https://www.nngroup.com/articles/hamburger-menus/)

Kara Pernice, Raluca Budiu · 2016 · Nielsen Norman Group

분류: 연구 보고서 / 공개 열람(추정)

179명·6개 사이트 실험에서 숨긴(햄버거) 내비게이션은 보이는 내비게이션보다 사용 빈도·발견 가능성이 낮고(발견 가능성 20%+ 감소) 과제 시간이 늘었다.

UI 설계에 주는 시사점: 데스크톱에서는 주요 메뉴를 노출하고, 모바일에서도 핵심 항목은 탭바 등으로 보이게 하라.

### [Infinite scrolling is not for every website](https://www.nngroup.com/articles/infinite-scrolling/)

Hoa Loranger · 2014 · Nielsen Norman Group

분류: 연구 보고서 / 공개 열람(추정)

무한 스크롤은 흐르는 피드형 콘텐츠에 적합하지만 목표 지향 탐색·비교·재방문에는 페이지네이션이 낫다.

UI 설계에 주는 시사점: 검색 결과·상품 목록처럼 찾고 비교하는 화면은 페이지네이션 또는 '더 보기'를 쓰고 위치를 보존하라.

### [Split menus: Effectively using selection frequency to organize menus](https://doi.org/10.1145/174630.174632)

Andrew Sears, Ben Shneiderman · 1994 · ACM Transactions on Computer-Human Interaction 1(1)

분류: 논문

자주 쓰는 항목 몇 개를 메뉴 상단에 분리 배치한 스플릿 메뉴가 선택 시간을 줄였다.

UI 설계에 주는 시사점: 자주 쓰는 항목(최근·즐겨찾기)을 메뉴 상단에 분리해 보여라 — 단, 위치가 계속 바뀌지 않게 하라.

### [An empirical comparison of pie vs. linear menus](https://doi.org/10.1145/57167.57182)

Jack Callahan 외 · 1988 · CHI 1988

분류: 논문 / 공개 열람(추정)

원형(파이) 메뉴는 선형 메뉴보다 선택 시간이 짧고 오류가 적었다 — 모든 항목이 같은 거리에 있기 때문.

UI 설계에 주는 시사점: 소수 항목의 빠른 선택(컨텍스트 메뉴·게임 등)에는 방사형 배치를 고려하라.

### [The depth/breadth trade-off in the design of menu-driven user interfaces](https://doi.org/10.1016/S0020-7373(84)80018-8)

John I. Kiger · 1984 · International Journal of Man-Machine Studies 20(2)

분류: 논문

깊은 계층(2개×6단계)보다 넓고 얕은 메뉴 구조(8×8 등)가 더 빠르고 오류가 적었다.

UI 설계에 주는 시사점: 메뉴 계층은 깊게 쌓기보다 넓고 얕게(2~3단계) 설계하라.

### [Selection from alphabetic and numeric menu trees using a touch screen: Breadth, depth, and width](https://doi.org/10.1145/317456.317470)

Thomas K. Landauer, D. W. Nachbar · 1985 · CHI 1985

분류: 논문 / 공개 열람(추정)

터치스크린 메뉴에서 단계당 선택지가 많고 단계가 적을수록(넓고 얕게) 전체 선택 시간이 짧았다.

UI 설계에 주는 시사점: 정렬된 목록이라면 한 화면에 더 많은 선택지를 보여주고 단계를 줄여라.

### [Modeling information navigation: Implications for information architecture](https://doi.org/10.1207/s15327051hci1903_2)

Craig S. Miller, Roger W. Remington · 2004 · Human-Computer Interaction 19(3)

분류: 논문

정보 냄새가 약하면 깊은 구조보다 넓은 구조가 유리하며, 레이블 품질이 최적 구조를 좌우한다.

UI 설계에 주는 시사점: 메뉴 레이블을 사용자가 결과를 예측할 수 있는 명확한 단어로 짓는 것이 구조 깊이보다 중요하다.

### [Information foraging](https://doi.org/10.1037/0033-295X.106.4.643)

Peter Pirolli, Stuart Card · 1999 · Psychological Review 106(4)

분류: 논문

사람은 정보 탐색에서 동물의 먹이 찾기처럼 '정보 냄새'를 따라 비용 대비 이득을 최적화한다.

UI 설계에 주는 시사점: 링크·버튼 문구가 목적지 내용을 강하게 암시하도록(정보 냄새) 작성하라.

### [Using information scent to model user information needs and actions on the Web](https://doi.org/10.1145/365024.365325)

Ed H. Chi 외 · 2001 · CHI 2001

분류: 논문

링크 주변 텍스트의 정보 냄새로 사용자의 웹 탐색 경로를 예측·시뮬레이션할 수 있었다.

UI 설계에 주는 시사점: '여기를 클릭'·'더 보기' 대신 목적지를 설명하는 링크 텍스트를 써라.

### [Real life, real users, and real needs: A study and analysis of user queries on the web](https://doi.org/10.1016/S0306-4573(99)00056-4)

Bernard J. Jansen, Amanda Spink, Tefko Saracevic · 2000 · Information Processing & Management 36(2)

분류: 논문

실제 웹 검색 질의는 평균 2단어 남짓으로 짧고, 고급 검색 기능·불리언 연산자는 거의 쓰이지 않았다.

UI 설계에 주는 시사점: 검색은 짧은 질의를 전제로 자동완성·오타 교정·결과 내 필터를 제공하라.

### [Faceted metadata for image search and browsing](https://doi.org/10.1145/642611.642681)

Ka-Ping Yee 외 · 2003 · CHI 2003

분류: 논문

패싯(다면 분류) 메타데이터 기반 인터페이스가 기본 키워드 검색보다 탐색적 검색에서 선호되고 효과적이었다.

UI 설계에 주는 시사점: 상품·문서 목록에는 결과 수가 표시된 패싯 필터를 제공하라.

### [Clustering versus faceted categories for information exploration](https://doi.org/10.1145/1121949.1121983)

Marti A. Hearst · 2006 · Communications of the ACM 49(4)

분류: 논문

자동 클러스터링보다 사람이 정의한 일관된 패싯 범주가 탐색 인터페이스에 더 이해하기 쉽다.

UI 설계에 주는 시사점: 필터 범주는 알고리즘 군집보다 일관되고 예측 가능한 패싯으로 설계하라.

### [Eye-tracking analysis of user behavior in WWW search](https://doi.org/10.1145/1008992.1009079)

Laura A. Granka, Thorsten Joachims, Geri Gay · 2004 · SIGIR 2004

분류: 논문

검색 결과에서 사용자는 1~2위 결과에 시선과 클릭이 집중되고 아래로 갈수록 급격히 감소했다.

UI 설계에 주는 시사점: 가장 관련 높은 결과·핵심 정보를 목록 최상단에 두라.

### [Accurately interpreting clickthrough data as implicit feedback](https://doi.org/10.1145/1076034.1076063)

Thorsten Joachims 외 · 2005 · SIGIR 2005

분류: 논문

사용자 클릭은 순위 위치에 강하게 편향되어(신뢰 편향), 클릭을 절대 관련성 신호로 해석하면 안 된다.

UI 설계에 주는 시사점: 목록 클릭 지표를 해석할 때 위치 편향을 보정하라.

### [In Google we trust: Users' decisions on rank, position, and relevance](https://doi.org/10.1111/j.1083-6101.2007.00351.x)

Bing Pan 외 · 2007 · Journal of Computer-Mediated Communication 12(3)

분류: 논문

결과 순서를 바꿔도 사용자는 상위에 놓인 결과를 더 클릭해, 관련성보다 순위를 신뢰했다.

UI 설계에 주는 시사점: 목록 상단 배치는 사용자 행동을 강하게 좌우하므로 정렬 기준을 투명하게 표시하라.

### [What are you looking for? An eye-tracking study of information usage in web search](https://doi.org/10.1145/1240624.1240690)

Edward Cutrell, Zhiwei Guan · 2007 · CHI 2007

분류: 논문

검색 결과 스니펫을 길게 하면 정보형 과제 성능은 좋아지고 탐색형(특정 사이트 찾기) 과제 성능은 나빠졌다.

UI 설계에 주는 시사점: 결과 요약 길이를 과제 유형에 맞게 조절하라 — 탐색형은 짧게, 정보형은 충분히.

### [How the design of YouTube influences user sense of agency](https://doi.org/10.1145/3411764.3445467)

Kai Lukoff 외 · 2021 · CHI 2021

분류: 논문

추천·자동재생 등은 주체감을 낮추고, 재생목록·검색·검색 기록 같은 기능은 주체감을 높였다.

UI 설계에 주는 시사점: 자동재생·무한 피드에는 끄는 옵션과 중단 지점을 제공해 사용자의 통제감을 지켜라.

### [Web page design](https://doi.org/10.1145/274644.274649)

Kevin Larson, Mary Czerwinski · 1998 · CHI 98

분류: 논문 / 공개 열람(추정)

웹사이트 구조의 깊이와 폭을 바꿔 검색 성능을 비교한 결과, 깊이가 늘면 검색 성능이 나빠졌지만 가장 넓고 얕은 구조보다 깊이와 폭이 중간인 구조가 전체적으로 더 좋았다.

UI 설계에 주는 시사점: 메뉴와 정보 구조는 무조건 얕고 넓게 만들기보다, 각 단계의 레이블이 다음 내용을 잘 예측하게 하면서 중간 정도의 깊이로 설계하라.

### [Using eye-tracking to evaluate label alignment in online forms](https://doi.org/10.1145/1463160.1463217)

Subhrajit Das, Tom McEwan, Donna Douglas · 2008 · NordiCHI 2008

분류: 논문 / 공개 열람(추정)

영국 대학 교육을 받은 소규모 사용자 표본으로 온라인 폼 레이블 위치를 시선 추적한 결과, Wroblewski의 권고와 달리 (여러 열 폼에서는) 오른쪽 정렬 레이블이 권장된다는 결과가 나왔다.

UI 설계에 주는 시사점: 레이블 정렬에 대한 일반 권고도 폼 구조(열 수)에 따라 결과가 달라질 수 있다. 표본이 작은 연구이므로 자기 폼에서 직접 테스트해 확인하라.

### [핀테크 서비스의 UX 라이팅 유형이 사용자 만족감에 미치는 영향: 격식체와 전문용어 사용 여부를 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002982955)

한지수, 이정민, 신효림, 오창훈 · 2023 · 문화기술의 융합 9no

분류: 논문

핀테크 서비스 문구를 격식체 여부와 금융 전문용어 여부로 나눈 2x2 실험에서, 전문용어를 쓰지 않을 때 간결성·심리적 안정감·완벽성이 더 높았다. 격식체 자체의 주효과는 없었다.

UI 설계에 주는 시사점: 금융 화면 문구는 존댓말 수준보다 전문용어를 풀어 쓰는 것이 먼저다.


## 성능·대기 지각 (13개)

### [Response times: The 3 important limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

Jakob Nielsen · 1993 · Nielsen Norman Group

분류: 연구 보고서 / 공개 열람(추정)

0.1초(즉각 반응), 1초(사고 흐름 유지), 10초(주의 유지)의 세 가지 응답 시간 한계를 제시했다.

UI 설계에 주는 시사점: 1초 넘는 작업엔 진행 표시, 10초 넘는 작업엔 진행률·남은 시간과 취소를 제공하라.

### [The information visualizer, an information workspace](https://doi.org/10.1145/108844.108874)

Stuart K. Card, George G. Robertson, Jock D. Mackinlay · 1991 · CHI 1991

분류: 논문 / 공개 열람(추정)

지각 처리(약 0.1초)·즉시 반응(약 1초)·단위 과업(약 10초)이라는 인간 시간 상수를 인터페이스 설계 기준으로 제시했다.

UI 설계에 주는 시사점: 애니메이션·피드백은 0.1초 지각 주기, 대화형 응답은 1초 이내를 목표로 하라.

### [Response time and display rate in human performance with computers](https://doi.org/10.1145/2514.2517)

Ben Shneiderman · 1984 · ACM Computing Surveys 16(3)

분류: 논문 / 공개 열람(추정)

응답 시간·표시 속도가 사용자 생산성·오류율·만족도에 미치는 영향을 종합하고, 응답 시간 변동성 역시 해롭다고 정리했다.

UI 설계에 주는 시사점: 평균 속도뿐 아니라 응답 시간의 일관성(변동 최소화)을 확보하라.

### [The importance of percent-done progress indicators for computer-human interfaces](https://doi.org/10.1145/317456.317459)

Brad A. Myers · 1985 · CHI 1985

분류: 논문 / 공개 열람(추정)

진행률 표시가 있으면 사용자는 대기를 더 잘 견디고 시스템을 더 선호했다.

UI 설계에 주는 시사점: 수 초 이상 걸리는 작업에는 진행률 표시를 제공하라.

### [Rethinking the progress bar](https://doi.org/10.1145/1294211.1294231)

Chris Harrison 외 · 2007 · UIST 2007

분류: 논문

같은 실제 시간이라도 끝으로 갈수록 빨라지는 진행 막대가 더 짧게 느껴졌고, 중간 정체는 가장 길게 느껴졌다.

UI 설계에 주는 시사점: 진행 막대는 후반에 정체되지 않게 하고, 가능하면 끝부분이 빨라지게 진행률을 배분하라.

### [Faster progress bars: Manipulating perceived duration with visual augmentations](https://doi.org/10.1145/1753326.1753556)

Chris Harrison, Zhiquan Yeo, Scott E. Hudson · 2010 · CHI 2010

분류: 논문

역방향으로 가속하는 리브(물결) 애니메이션이 있는 진행 막대가 체감 시간을 약 11% 줄였다.

UI 설계에 주는 시사점: 진행 막대에 반대 방향으로 흐르는 미묘한 애니메이션을 더해 체감 대기를 줄여라.

### [The effect of skeleton screens: Users' perception of speed and ease of navigation](https://doi.org/10.1145/3232078.3232086)

Thomas Mejtoft, Arvid Långström, Ulrik Söderström · 2018 · ECCE 2018

분류: 논문

가상 뉴스 사이트 실험에서 스켈레톤 화면이 스피너보다 체감 속도와 탐색 용이성 평가가 높았다(소규모 표본).

UI 설계에 주는 시사점: 콘텐츠 구조가 예측 가능한 화면은 스피너 대신 실제 레이아웃과 일치하는 스켈레톤을 보여라.

### [A study on tolerable waiting time: How long are Web users willing to wait?](https://doi.org/10.1080/01449290410001669914)

Fiona Fui-Hoon Nah · 2004 · Behaviour & Information Technology 23(3)

분류: 논문

피드백 없이 링크 대기 시 사용자의 허용 대기 시간은 약 2초 수준이었고, 피드백이 있으면 더 오래 기다렸다.

UI 설계에 주는 시사점: 2초 이상 걸릴 수 있는 전환에는 즉시 피드백(로딩 표시)을 제공하라.

### [Web site delays: How tolerant are users?](https://doi.org/10.17705/1jais.00044)

Dennis F. Galletta 외 · 2004 · Journal of the Association for Information Systems 5(1)

분류: 논문 / 공개 열람(추정)

지연이 길어질수록 수행·태도·재방문 의도가 떨어졌으며, 약 4초 이후 부정적 효과가 뚜렷해졌다.

UI 설계에 주는 시사점: 페이지 응답을 수 초 이내로 유지하고 성능을 비즈니스 지표로 관리하라.

### [Impact of response latency on user behavior in web search](https://doi.org/10.1145/2600428.2609627)

Ioannis Arapakis, Xiao Bai, B. Barla Cambazoglu · 2014 · SIGIR 2014

분류: 논문

검색 지연이 약 500ms를 넘으면 사용자가 지연을 인지하기 시작했고, 지연이 클릭 행동을 감소시켰다.

UI 설계에 주는 시사점: 핵심 상호작용(검색·필터) 응답은 수백 ms 이내로 최적화하라.

### [Milliseconds make millions: A study on how improvements in mobile site speed positively affect a brand's bottom line](https://www.deloitte.com/ie/en/services/consulting/research/milliseconds-make-millions.html)

Deloitte Ireland (Google 의뢰) · 2020 · Deloitte / Google

분류: 연구 보고서 / 공개 열람(추정)

모바일 사이트 속도 0.1초 개선만으로 리테일 전환율 8.4%, 여행 전환율 10.1%가 상승했다.

UI 설계에 주는 시사점: 성능 예산(Core Web Vitals 등)을 정해 디자인 결정(이미지·폰트·스크립트)마다 속도 비용을 따져라.

### [서비스 이용 목적에 따른 로딩 마이크로인터랙션 방식의 사용자 인식 비교 : 프로그레스바, 스피너, 스켈레톤 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003258636)

김다운, 최종훈 · 2025 · 아시아태평양융합연구교류논문지 11no

분류: 논문

서비스 목적(정보형·학습형·엔터형)에 따라 로딩 방식 선호가 달랐다. 정보형에서는 스켈레톤, 학습형과 엔터형에서는 프로그레스바가 긍정적으로 평가되었고, 가장 흔히 쓰는 스피너는 정보형과 학습형에서 낮게 평가되었다.

UI 설계에 주는 시사점: 로딩 표시는 습관적으로 스피너를 쓰지 말고 서비스 목적에 맞춰 스켈레톤이나 프로그레스바를 고른다.

### [목적형 지연 인터랙션에 대한 사용자 경험 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002843393)

유혜수, 윤재영 · 2022 · 디자인학연구 35no

분류: 논문

비디오, 채팅, 뱅킹, 길 안내 앱의 의도적 지연 상황을 실험한 결과, 지연 정도에 따라 정확성·신뢰성·유용성 등 평가가 유의하게 달랐다(p<.001). 채팅을 뺀 세 앱에서는 6초 지연이 가장 높은 점수를 받았다.

UI 설계에 주는 시사점: 분석·탐색처럼 사용자가 수고를 기대하는 작업은 처리 과정을 보여 주는 짧은 지연이 신뢰를 높일 수 있다. 채팅처럼 즉시성이 중요한 기능에는 쓰지 않는다.


## 모션 (16개)

### [Animation: From cartoons to the user interface](https://doi.org/10.1145/168642.168647)

Bay-Wei Chang, David Ungar · 1993 · UIST 1993

분류: 논문 / 공개 열람(추정)

만화 애니메이션 원리(견고함·과장·강화)를 UI에 적용해 객체의 연속성을 전달하는 방법을 제시했다.

UI 설계에 주는 시사점: 화면 전환·객체 이동에 연속적 모션을 써서 무엇이 어디로 갔는지 보여라.

### [Applying cartoon animation techniques to graphical user interfaces](https://doi.org/10.1145/502907.502909)

Bruce H. Thomas, Paul Calder · 2001 · ACM Transactions on Computer-Human Interaction 8(3)

분류: 논문

예비 동작·슬로인/아웃 같은 애니메이션 기법이 직접 조작 피드백의 이해를 돕는다.

UI 설계에 주는 시사점: 모션에 이징(ease-in/out)을 적용해 자연스럽고 예측 가능한 움직임을 만들어라.

### [Animation: Can it facilitate?](https://doi.org/10.1006/ijhc.2002.1017)

Barbara Tversky, Julie Bauer Morrison, Mireille Betrancourt · 2002 · International Journal of Human-Computer Studies 57(4)

분류: 논문

애니메이션이 정적 그림보다 학습에 유리하다는 증거는 대부분 정보량 불일치 등 혼입 변인 때문이었다.

UI 설계에 주는 시사점: 장식적 애니메이션을 피하고, 변화·인과를 설명할 때만 모션을 쓰되 사용자가 제어하게 하라.

### [Does animation help users build mental maps of spatial information?](https://doi.org/10.1109/INFVIS.1999.801854)

Benjamin B. Bederson, Angela Boltman · 1999 · IEEE InfoVis 1999

분류: 논문

시점 이동 애니메이션은 공간 구조 학습(정보 위치 기억)을 도왔지만 과제 속도를 높이지는 않았다.

UI 설계에 주는 시사점: 줌·패닝·계층 이동에 짧은 전환 애니메이션을 넣어 공간적 맥락을 유지하라.

### [Does animation in user interfaces improve decision making?](https://doi.org/10.1145/238386.238396)

Cleotilde Gonzalez · 1996 · CHI 1996

분류: 논문 / 공개 열람(추정)

부드러운 전환과 상호작용형 애니메이션이 의사결정 과제 수행을 개선했다.

UI 설계에 주는 시사점: 상태 전환은 순간 이동 대신 부드러운 전환으로 보여라.

### [Animated transitions in statistical data graphics](https://doi.org/10.1109/TVCG.2007.70539)

Jeffrey Heer, George Robertson · 2007 · IEEE Transactions on Visualization and Computer Graphics 13(6)

분류: 논문

잘 설계된 애니메이션 전환(단계적 변화)은 차트 간 변화의 그래프 지각을 크게 개선했다.

UI 설계에 주는 시사점: 차트 갱신 시 데이터 요소가 연속적으로 변하도록 단계적 전환을 써라.

### [Effectiveness of animation in trend visualization](https://doi.org/10.1109/TVCG.2008.125)

George Robertson 외 · 2008 · IEEE Transactions on Visualization and Computer Graphics 14(6)

분류: 논문

Gapminder식 추세 애니메이션은 즐겁지만 분석 과제에서는 정적 스몰 멀티플(small multiples)보다 느리고 정확도가 낮았다.

UI 설계에 주는 시사점: 분석용 화면은 애니메이션 대신 정적 비교 뷰를 기본으로 하고, 애니메이션은 발표용으로 써라.

### [Animated UI transitions and perception of time: A user study on animated effects on a mobile screen](https://doi.org/10.1145/1753326.1753527)

Jussi Huhtala 외 · 2010 · CHI 2010

분류: 논문

모바일 화면 전환 애니메이션 종류에 따라 같은 대기 시간이 더 짧게 지각되었다.

UI 설계에 주는 시사점: 로딩이 필요한 화면 전환에는 체감 시간을 줄이는 전환 애니메이션을 설계하라.

### [The not-so-staggering effect of staggered animated transitions on visual tracking](https://doi.org/10.1109/TVCG.2014.2346424)

Fanny Chevalier, Pierre Dragicevic, Steven Franconeri · 2014 · IEEE Transactions on Visualization and Computer Graphics 20(12)

분류: 논문

여러 객체를 시차를 두고 움직이는 스태거 전환은 기대와 달리 객체 추적 정확도를 크게 높이지 못했다.

UI 설계에 주는 시사점: 많은 요소의 동시 이동은 피하고, 스태거 효과를 장식 이상으로 기대하지 마라.

### [Moticons: Detection, distraction and task](https://doi.org/10.1016/S1071-5819(03)00021-1)

Lyn Bartram, Colin Ware, Tom Calvert · 2003 · International Journal of Human-Computer Studies 58(5)

분류: 논문

움직이는 아이콘은 주변 시야에서 색·형태보다 잘 탐지되지만 그만큼 주의를 분산시킨다.

UI 설계에 주는 시사점: 모션은 정말 주의가 필요한 알림에만 쓰고, 지속적인 움직임(루프 애니메이션)은 피하라.

### [Photic- and pattern-induced seizures: A review for the Epilepsy Foundation of America Working Group](https://doi.org/10.1111/j.1528-1167.2005.31405.x)

Robert S. Fisher 외 · 2005 · Epilepsia 46(9)

분류: 논문

초당 약 3회 이상의 섬광, 적색 섬광, 고대비 줄무늬 패턴이 광과민성 발작을 유발할 수 있음을 정리했다.

UI 설계에 주는 시사점: 초당 3회 이상 번쩍이는 콘텐츠를 만들지 마라(WCAG 2.3.1).

### [Visual vertigo syndrome: Clinical and posturography findings](https://doi.org/10.1136/jnnp.59.5.472)

A. M. Bronstein · 1995 · Journal of Neurology, Neurosurgery & Psychiatry 59(5)

분류: 논문

전정 장애 환자 일부는 움직이는 시각 자극·복잡한 시각 환경에서 어지럼증이 악화되는 '시각적 현훈'을 겪는다.

UI 설계에 주는 시사점: 큰 면적의 패럴랙스·확대·회전 모션을 줄이고 prefers-reduced-motion을 존중하라.

### [Designing safer web animation for motion sensitivity](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity/)

Val Head · 2015 · A List Apart

분류: 연구 보고서 / 공개 열람(추정)

과장된 패럴랙스, 스크롤재킹, 스크롤과 다른 방향의 움직임, 화면 전체 전환, 멈출 수 없는 캐러셀이 전정 장애 사용자에게 증상을 유발할 수 있다.

UI 설계에 주는 시사점: 큰 이동 모션에는 모션을 줄인 대안(페이드 등)을 제공하고 자동 재생 모션은 멈출 수 있게 하라.

### [Showing user interface adaptivity by animated transitions](https://doi.org/10.1145/1996461.1996501)

Charles-Eric Dessart, Vivian Genaro Motti, Jean Vanderdonckt · 2011 · EICS 2011

분류: 논문 / 공개 열람(추정)

인터페이스가 상황에 맞게 바뀔 때 사용자가 겪는 혼란을 줄이기 위해, 바뀌기 전과 후를 잇는 애니메이션 전환 시나리오를 정의하는 문법(속성 변경·위젯 교체·크기 조정 등)과 편집 도구를 제안했다.

UI 설계에 주는 시사점: UI가 자동으로 재배치되거나 바뀔 때는 갑자기 바꾸지 말고 무엇이 어디로 갔는지 보여 주는 전환 애니메이션을 써서 변화를 이해시켜라.

### [Squidgets: Sketch-based Widget Design for Scene Manipulation](https://doi.org/10.1145/3746059.3747690)

Joonho Kim, Fanny Chevalier, Karan Singh · 2025 · UIST 2025 — UIST 2025 Honorable Mention (uist.acm.org/2025/awards)

분류: 논문 / 공개 열람(추정)

사람이 장면 위에 그린 획을 해석해 장면 매개변수를 직접 조작하는 스케치 기반 UI 프레임워크 squidgets를 Maya에 구현하고 통제 실험으로 평가했다.

UI 설계에 주는 시사점: 도구 UI에서는 슬라이더·숫자 입력 대신 대상 위에 직접 그리는 조작이 더 자연스러울 수 있다. 직접 조작 손잡이를 대상의 시각적 형태에서 끌어내라.

### [Micro-Edits: Computational Support for Fine-Scale Edits in Film](https://doi.org/10.1145/3830398.3830545)

Nhan (Nathan) Tran, Hijung Valentina Shin, Abe Davis, Mackenzie Leake · 2026 · UIST 2026 — UIST 2026 Honorable Mention (uist.acm.org/2026/awards)

분류: 논문 / 공개 열람(추정)

영화 편집에서 침묵의 길이나 반응 샷 같은 미세 편집(micro-edits)을 전문 편집자 조사로 구조화하고 수학적으로 정식화해, 이를 계산으로 지원하는 도구를 제안했다.

UI 설계에 주는 시사점: 타이밍과 시선 유도처럼 작은 조정이 큰 차이를 만드는 작업은, 높은 수준의 목표를 낮은 수준 조정으로 바꿔 주는 도구 지원이 효과적이다.


## 다크 패턴·윤리 (25개)

### [Dark patterns at scale: Findings from a crawl of 11K shopping websites](https://doi.org/10.1145/3359183)

Arunesh Mathur 외 · 2019 · Proceedings of the ACM on HCI 3 (CSCW 2019)

분류: 논문 / 공개 열람(추정)

11,000개 쇼핑몰 크롤링으로 15유형 1,818개 다크 패턴(가짜 긴급성·희소성, 몰래 담기 등)을 발견했고, 일부 제3자 업체가 이를 판매하고 있었다.

UI 설계에 주는 시사점: 카운트다운·재고 부족 표시는 사실일 때만 쓰고, 장바구니에 몰래 상품을 담지 마라.

### [The dark (patterns) side of UX design](https://doi.org/10.1145/3173574.3174108)

Colin M. Gray 외 · 2018 · CHI 2018

분류: 논문

실무자 수집 사례로 다크 패턴을 성가심(nagging)·방해·은폐·간섭·강제 행동의 5가지 전략으로 분류했다.

UI 설계에 주는 시사점: 설계 리뷰에 5대 다크 패턴 전략 체크리스트를 포함하라.

### [What makes a dark pattern... dark? Design attributes, normative considerations, and measurement methods](https://doi.org/10.1145/3411764.3445610)

Arunesh Mathur, Jonathan Mayer, Mihir Kshirsagar · 2021 · CHI 2021

분류: 논문

다크 패턴을 선택 구조 수정·정보 흐름 조작 속성으로 정리하고, 개인 복지·집단 복지·자율성 측면의 규범적 기준을 제시했다.

UI 설계에 주는 시사점: '사용자가 충분히 알았다면 이 선택을 했을까?'를 기준으로 설계를 점검하라.

### [UI dark patterns and where to find them: A study on mobile applications and user perception](https://doi.org/10.1145/3313831.3376600)

Linda Di Geronimo 외 · 2020 · CHI 2020

분류: 논문

인기 모바일 앱 240개 중 95%에 하나 이상의 다크 패턴이 있었고, 사용자 대부분은 이를 알아채지 못했다.

UI 설계에 주는 시사점: 앱 출시 전 다크 패턴 감사를 수행하라 — 사용자가 못 알아챈다고 문제가 없는 것이 아니다.

### [Dark patterns after the GDPR: Scraping consent pop-ups and demonstrating their influence](https://doi.org/10.1145/3313831.3376321)

Midas Nouwens 외 · 2020 · CHI 2020

분류: 논문

영국 상위 1만 사이트 중 GDPR 최소 요건을 충족한 동의 팝업은 11.8%뿐이었고, 첫 화면에 '모두 거부'를 없애면 동의율이 22~23%p 늘었다.

UI 설계에 주는 시사점: 쿠키 동의에서 '모두 거부'를 '모두 수락'과 같은 층위·같은 무게로 제공하라.

### [(Un)informed consent: Studying GDPR consent notices in the field](https://doi.org/10.1145/3319535.3354212)

Christine Utz 외 · 2019 · ACM CCS 2019

분류: 논문

8만 명 이상 현장 실험에서 동의 배너의 위치·선택지·넛지가 동의율을 크게 바꿨다(하단 좌측 배치 시 상호작용 증가, 미리 체크된 옵션이 동의 증가).

UI 설계에 주는 시사점: 동의 UI에서 미리 체크된 옵션을 쓰지 말고, 선택지의 시각적 무게를 동등하게 하라.

### [Multiple purposes, multiple problems: A user study of consent dialogs after GDPR](https://doi.org/10.2478/popets-2020-0037)

Dominique Machuletz, Rainer Böhme · 2020 · Proceedings on Privacy Enhancing Technologies 2020(2)

분류: 논문 / 공개 열람(추정)

'모두 선택' 버튼을 강조하면 사용자가 원래 의도보다 많은 목적에 동의하고 후회했다.

UI 설계에 주는 시사점: 동의 목적별로 명확한 선택을 제공하고 '모두 동의' 버튼을 시각적으로 우대하지 마라.

### [Shining a light on dark patterns](https://doi.org/10.1093/jla/laaa006)

Jamie Luguri, Lior Jacob Strahilevitz · 2021 · Journal of Legal Analysis 13(1)

분류: 논문 / 공개 열람(추정)

미국 성인 대상 실험에서 약한 다크 패턴만으로도 원치 않는 서비스 가입률이 두 배, 강한 다크 패턴은 네 배 가까이 늘었고, 교육 수준이 낮을수록 더 취약했다.

UI 설계에 주는 시사점: 해지·거부 경로를 가입 경로만큼 쉽게 만들어라.

### [Tales from the dark side: Privacy dark strategies and privacy dark patterns](https://doi.org/10.1515/popets-2016-0038)

Christoph Bösch 외 · 2016 · Proceedings on Privacy Enhancing Technologies 2016(4)

분류: 논문 / 공개 열람(추정)

프라이버시 디자인 전략을 뒤집어 개인정보를 과다 수집하는 '프라이버시 다크 전략'과 패턴을 체계화했다.

UI 설계에 주는 시사점: 기본 설정을 최소 수집·비공개로 두는 프라이버시 친화 기본값을 써라.

### ["I am definitely manipulated, even when I am aware of it. It's ridiculous!" - Dark patterns from the end-user perspective](https://doi.org/10.1145/3461778.3462086)

Kerstin Bongard-Blanchy 외 · 2021 · DIS 2021

분류: 논문

사용자는 다크 패턴을 알아보더라도 그 영향을 피하지 못했으며, 인지가 곧 보호가 되지 않았다.

UI 설계에 주는 시사점: 사용자 경계심에 책임을 떠넘기지 말고 설계 단계에서 조작 요소를 제거하라.

### [About engaging and governing strategies: A thematic analysis of dark patterns in social networking services](https://doi.org/10.1145/3544548.3580695)

Thomas Mildner 외 · 2023 · CHI 2023

분류: 논문

SNS의 다크 패턴을 참여 유도 전략(무한 스크롤·알림 등)과 통제 전략(설정 은폐 등)으로 분석했다.

UI 설계에 주는 시사점: 참여 지표 최적화 기능(자동재생·푸시 알림)에 사용자가 쉽게 끌 수 있는 통제 장치를 함께 제공하라.

### [Towards understanding the dark patterns that steal our attention](https://doi.org/10.1145/3491101.3519829)

Alberto Monge Roffarello, Luigi De Russis · 2022 · CHI 2022 Extended Abstracts

분류: 논문

무한 스크롤·자동재생·변동 보상 등 주의를 빼앗는 '주의 다크 패턴'을 분류했다.

UI 설계에 주는 시사점: 피드형 서비스에는 자연스러운 정지 지점과 사용 시간 안내를 제공하라.

### [An ontology of dark patterns knowledge: Foundations, definitions, and a pathway for shared knowledge-building](https://doi.org/10.1145/3613904.3642436)

Colin M. Gray 외 · 2024 · CHI 2024

분류: 논문

학계·규제 문헌의 다크 패턴 분류 10개를 통합해 고·중·저 수준 64개 유형의 공통 온톨로지를 제시했다.

UI 설계에 주는 시사점: 팀의 설계 리뷰·규제 대응에 공통 다크 패턴 용어 체계를 사용하라.

### [Dark patterns: Past, present, and future](https://doi.org/10.1145/3400899.3400901)

Arvind Narayanan 외 · 2020 · ACM Queue 18(2)

분류: 논문 / 공개 열람(추정)

다크 패턴의 역사(설득 디자인·그로스 해킹)와 A/B 테스트가 이를 증폭시키는 구조를 설명했다.

UI 설계에 주는 시사점: A/B 테스트 성공 지표에 사용자 후회·해지·신뢰 같은 장기 지표를 함께 넣어라.

### Bringing Dark Patterns to Light

U.S. Federal Trade Commission · 2022 · FTC Staff Report

분류: 연구 보고서 / 공개 열람(추정) / 링크 확인 불가

FTC가 숨은 비용·해지 방해·은폐된 광고·개인정보 공유 유도 등 다크 패턴 실태와 법적 문제를 정리했다.

UI 설계에 주는 시사점: 가격 총액을 처음부터 표시하고 해지 경로를 가입만큼 쉽게 만드는 것을 법적 기본 요건으로 보라.

### [Dark commercial patterns](https://doi.org/10.1787/44f5e846-en)

OECD · 2022 · OECD Digital Economy Papers No. 336

분류: 연구 보고서 / 공개 열람(추정)

다크 커머셜 패턴의 정의·분류·소비자 피해 증거와 각국 규제 동향을 종합했다.

UI 설계에 주는 시사점: 해외 서비스는 각국 소비자 보호법상 다크 패턴 규제를 고려해 UI를 설계하라.

### [A behavior model for persuasive design](https://doi.org/10.1145/1541948.1541999)

B. J. Fogg · 2009 · Persuasive 2009

분류: 논문

행동은 동기·능력·트리거(trigger)가 동시에 있을 때 일어난다(Fogg 행동 모델).

UI 설계에 주는 시사점: 원하는 행동을 쉽게(능력↑) 만들고 적절한 시점에 트리거를 주되, 사용자 이익에 반하는 설득에는 쓰지 마라.

### [Behavioural study on unfair commercial practices in the digital environment: dark patterns and manipulative personalisation : final report](https://doi.org/10.2838/859030)

European Commission, Directorate-General for Justice and Consumers · 2022 · Publications Office of the European Union (DOI 메타데이터는 doi.org 기준 — Crossref 등록 DOI 아님)

분류: 연구 보고서 / 공개 열람(추정)

EU 집행위원회가 디지털 환경의 불공정 상거래 관행, 특히 다크 패턴과 조작적 개인화를 다룬 행동 연구 최종 보고서(세부 수치는 원문 확인 필요).

UI 설계에 주는 시사점: EU 시장 서비스는 다크 패턴이 규제 관점에서 어떻게 정의·평가되는지 이 보고서를 기준 자료로 확인하라.

### [사용자 속성에 따른 다크 패턴(Dark Patterns) 인지 및 평가 연구](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002942884)

정은선, 윤재영 · 2023 · 한국HCI학회 논문지 18no

분류: 논문

국내 인터넷 사용자의 성별, 세대, 인터넷 능력에 따라 다크 패턴 평가를 비교한 결과, 인터넷 능력이 높은 집단이 모든 항목에서 높은 점수를 보였다. 위험 인식이 높을수록 인지율이 높았고, 인지할수록 불쾌감이 컸다.

UI 설계에 주는 시사점: 능숙한 사용자가 많은 서비스일수록 다크 패턴은 더 빨리 들키고 서비스 평가를 깎는다.

### [모바일 쇼핑 앱 다크 패턴 디자인이 사용자 경험에 미치는 영향 : 조절 초점 성향별 감정 반응을 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003030100)

이지혜, Ji-hye, 윤재영 · 2023 · 한국HCI학회 논문지 18no

분류: 논문

모바일 쇼핑 다크 패턴 유형에 따라 사용자 경험에 유의한 차이가 있었고, 조절 초점 성향에 따른 차이는 기만감에서만 나타났다. 인터뷰에서 IT 업계 종사자들은 다크 패턴을 만들면서 윤리적 갈등을 겪는다고 답했다.

UI 설계에 주는 시사점: 전환율 지표와 함께 사용자가 느끼는 기만감을 측정해 다크 패턴 도입을 판단한다.

### [사용자의 행동을 유도하고 방해하는 다크 패턴 UX디자인에 관한 리뷰 분석](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002835505)

신민아, Min A, 윤재영 · 2022 · 커뮤니케이션디자인학연구 79pp

분류: 논문

Fogg 행동 모델로 다크 패턴 전략을 분석한 결과, 다크 패턴은 동기·능력·트리거를 이용해 행동을 유도하거나 방해했다. 중요한 정보를 숨기거나 어렵게 보여 주는 전략은 사용자가 알아채기 어렵고, 과업 자체를 어렵게 하거나 불필요한 추가 과업을 시키는 전략은 악의적으로 인식될 수 있다고 정리했다.

UI 설계에 주는 시사점: 해지·거절 흐름에 추가 단계를 넣거나 정보를 숨기는지 설계 리뷰에서 점검한다.

### [사용자 기만 디자인이 사용자 경험과 재구매 의도에 미치는 영향](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002619766)

강하영, 윤재영 · 2020 · 디자인학연구 33no

분류: 논문

사용자 100명이 디지털 음원 서비스의 해지·환불 프로토타입을 수행한 실험에서, 다크 패턴 유형에 따라 과업 수행과 경험이 달랐고 그 차이가 재구매 의도에 유의한 영향을 주었다.

UI 설계에 주는 시사점: 해지·환불 과정의 경험이 재구매 결정에 이어지므로, 해지 흐름도 핵심 사용자 여정으로 설계한다.

### [구독 해지 과정의 복잡성 정도에 따른 사용자 경험 연구 - 다크 패턴 디자인 인지 과정을 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002962278)

조보민, 오선영, 이지영, 김은지, 윤재영 · 2023 · 디자인학연구 36no

분류: 논문

국내 50개 구독 서비스의 해지 과정을 7가지 유형으로 나누고 프로토타입 실험을 한 결과, 해지 과정이 복잡할수록 다크 패턴 인지와 불쾌감이 커졌고 재구독 의사와 기업 이미지에 부정적 영향을 주었다. 사용자는 불쾌함을 느끼는 지점에서 다크 패턴을 알아챘다.

UI 설계에 주는 시사점: 구독 해지는 가입만큼 짧게 만든다. 붙잡기 화면을 넣더라도 불쾌감이 생기지 않는 범위를 테스트로 확인한다.

### [국내 금융환경 및 제도 차이에 따른 모바일 뱅킹 내 다크 패턴 비교 분석 : 시중은행 vs. 인터넷전문은행](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003095916)

조성진, 김지은 · 2024 · 한국HCI학회 논문지 19no

분류: 논문

시중은행 4곳과 인터넷전문은행 3곳의 모바일 뱅킹 앱을 5개 과업으로 분석한 결과, 규제가 약한 회원 탈퇴와 혜택·이벤트 과업에서 다크 패턴이 많이 발견되었다. 정보 제한·비대칭 정보와 반복 팝업으로 인지 부담을 높이는 사례가 나왔다.

UI 설계에 주는 시사점: 금융 앱은 탈퇴와 이벤트 화면을 규제 밖이라고 방치하지 말고 같은 기준으로 리뷰한다.

### [다크 UX 라이팅 유형이 사용자 경험에 미치는 영향 - 버티컬 커머스를 중심으로 -](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003009817)

문정원, Jung Won, 윤재영 · 2023 · 디자인융복합연구(구.인포디자인이슈) 22no

분류: 논문

버티컬 커머스 사례에서 다크 UX 라이팅을 손실자극형, 은밀접근형, 희소강조형, 정보과장형, 조건숨김형 5가지로 유형화했고, 유형별로 기만감, 클릭 의도, 호감도, 신뢰도, 지속사용의도에 차이가 있었다.

UI 설계에 주는 시사점: 문구 리뷰에서 손실을 자극하거나 조건을 숨기는 표현을 찾아낸다.


## 반응형·적응형 (8개)

### [A comparison of static, adaptive, and adaptable menus](https://doi.org/10.1145/985692.985704)

Leah Findlater, Joanna McGrenere · 2004 · CHI 2004

분류: 논문

사용자가 직접 바꾸는 적응 가능(adaptable) 메뉴가 시스템이 자동으로 바꾸는 적응형 메뉴보다 선호되고 빨랐다.

UI 설계에 주는 시사점: 메뉴를 자동 재배치하기보다 사용자가 직접 맞춤 설정하게 하라.

### [Exploring the design space for adaptive graphical user interfaces](https://doi.org/10.1145/1133265.1133306)

Krzysztof Z. Gajos 외 · 2006 · AVI 2006

분류: 논문

적응형 UI는 예측 정확도가 높고 적응이 기존 위치를 바꾸지 않을 때만 이득이 있었다.

UI 설계에 주는 시사점: 자동 적응은 원래 위치를 유지한 채 추가(예: 최근 항목 영역)하는 방식으로 하라.

### [SUPPLE: Automatically generating user interfaces](https://doi.org/10.1145/964442.964461)

Krzysztof Gajos, Daniel S. Weld · 2004 · IUI 2004

분류: 논문

기기 제약과 사용 패턴을 비용 함수로 최적화해 화면 크기별 UI를 자동 생성했다.

UI 설계에 주는 시사점: 컴포넌트를 화면 크기·입력 방식에 따라 다른 형태로 렌더링할 수 있게 설계하라.

### [Benefits and costs of adaptive user interfaces](https://doi.org/10.1016/j.ijhcs.2010.01.004)

Talia Lavie, Joachim Meyer · 2010 · International Journal of Human-Computer Studies 68(8)

분류: 논문

적응형 UI의 이득은 과제 친숙도와 상황에 따라 다르며, 익숙한 과제에서 과도한 적응은 오히려 해로웠다.

UI 설계에 주는 시사점: 익숙한 루틴 작업에는 UI를 바꾸지 말고, 낯선·고부하 상황에서만 적응을 적용하라.

### [Design space and evaluation challenges of adaptive graphical user interfaces](https://doi.org/10.1609/aimag.v30i4.2268)

Leah Findlater, Krzysztof Z. Gajos · 2009 · AI Magazine 30(4)

분류: 논문 / 공개 열람(추정)

적응형 UI의 정확도·예측 가능성·빈도·통제권 등의 설계 공간과 평가 시 주의점을 정리했다.

UI 설계에 주는 시사점: 적응 기능에는 예측 가능성과 사용자 통제(끄기)를 반드시 포함하라.

### [Adapting user interfaces with model-based reinforcement learning](https://doi.org/10.1145/3411764.3445497)

Kashyap Todi 외 · 2021 · CHI 2021

분류: 논문

강화학습으로 적응의 장기 이득과 재학습 비용을 함께 계획하자 메뉴 적응이 더 안정적이었다.

UI 설계에 주는 시사점: 개인화 UI는 단기 클릭 예측이 아니라 사용자의 재학습 비용까지 고려해 적응 빈도를 정하라.

### [Responsive design and development: Methods, technologies and current issues](https://doi.org/10.1007/978-3-642-39200-9_47)

Michael Nebeling, Moira C. Norrie · 2013 · ICWE 2013 (LNCS)

분류: 논문

반응형 웹 디자인의 방법(유동 그리드·미디어 쿼리)과 기술, 미해결 과제를 정리했다.

UI 설계에 주는 시사점: 레이아웃을 고정 폭이 아닌 콘텐츠 기준 브레이크포인트와 유동 그리드로 설계하라.

### [Metrics for the evaluation of news site content layout in large-screen contexts](https://doi.org/10.1145/1978942.1979164)

Michael Nebeling, Fabrice Matulic, Moira C. Norrie · 2011 · CHI 2011

분류: 논문

와이드스크린 해상도별로 뉴스 사이트가 브라우저 화면을 어떻게 쓰는지 측정한 결과, 화면이 커질수록 페이지 요소 배치가 따라 늘어나지 않아 빈 공간과 불필요한 스크롤이 늘었다. 이를 바탕으로 기기별 레이아웃 품질 지표를 제안했다.

UI 설계에 주는 시사점: 큰 화면에서도 콘텐츠 영역이 고정 폭에 머무르면 공간이 낭비된다. 큰 뷰포트용 레이아웃(다단, 최대 폭과 여백 조정)을 따로 설계하고 지표로 점검하라.


## 평가 방법·지표 (29개)

### [Heuristic evaluation of user interfaces](https://doi.org/10.1145/97243.97281)

Jakob Nielsen, Rolf Molich · 1990 · CHI 1990

분류: 논문 / 공개 열람(추정)

소수 평가자가 휴리스틱 목록으로 인터페이스를 검사하는 저비용 평가법을 제안했으며, 3~5명 평가자를 합치면 대부분의 문제를 찾았다.

UI 설계에 주는 시사점: 개발 초기에 3~5명이 독립적으로 휴리스틱 평가를 하고 결과를 합쳐라.

### [Enhancing the explanatory power of usability heuristics](https://doi.org/10.1145/191666.191729)

Jakob Nielsen · 1994 · CHI 1994

분류: 논문

249개 사용성 문제를 요인 분석해 오늘날 널리 쓰이는 10가지 사용성 휴리스틱의 근거를 마련했다.

UI 설계에 주는 시사점: 시스템 상태 가시성·오류 예방·재인>회상 등 10대 휴리스틱을 리뷰 기준으로 써라.

### [A mathematical model of the finding of usability problems](https://doi.org/10.1145/169059.169166)

Jakob Nielsen, Thomas K. Landauer · 1993 · INTERCHI 1993

분류: 논문 / 공개 열람(추정)

사용자 수에 따른 문제 발견 비율을 모델링해 소규모 반복 테스트의 효율을 보였다('5명 사용자' 주장의 근거).

UI 설계에 주는 시사점: 큰 테스트 한 번보다 5명 내외의 작은 테스트를 여러 번 반복하라.

### [Why you only need to test with 5 users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)

Jakob Nielsen · 2000 · Nielsen Norman Group

분류: 연구 보고서 / 공개 열람(추정)

5명의 사용자로 약 85%의 사용성 문제를 찾을 수 있으므로 작은 테스트를 반복하는 것이 효율적이라고 주장했다.

UI 설계에 주는 시사점: 정성 테스트는 5명 단위로 자주 돌리되, 사용자 집단이 다르면 집단별로 따로 테스트하라.

### [Refining the test phase of usability evaluation: How many subjects is enough?](https://doi.org/10.1177/001872089203400407)

Robert A. Virzi · 1992 · Human Factors 34(4)

분류: 논문

4~5명의 참가자로 약 80%의 사용성 문제를 찾을 수 있었고, 심각한 문제일수록 초기에 발견되었다.

UI 설계에 주는 시사점: 초기 테스트에서는 소수 참가자로 심각한 문제를 먼저 찾아 고쳐라.

### [Beyond the five-user assumption: Benefits of increased sample sizes in usability testing](https://doi.org/10.3758/BF03195514)

Laura Faulkner · 2003 · Behavior Research Methods, Instruments, & Computers 35(3)

분류: 논문

5명 표본은 조합에 따라 발견율이 55%까지 떨어질 수 있었고, 10명·20명이 되면 발견율의 하한이 크게 높아졌다.

UI 설계에 주는 시사점: 중요한 출시 전 검증이나 정량 비교에는 5명보다 큰 표본을 써라.

### [Testing web sites: Five users is nowhere near enough](https://doi.org/10.1145/634067.634236)

Jared Spool, Will Schroeder · 2001 · CHI 2001 Extended Abstracts

분류: 논문

대형 웹사이트 테스트에서 5명은 문제의 일부(약 35%)만 찾았고 새 사용자마다 새 문제가 계속 나왔다.

UI 설계에 주는 시사점: 복잡한 대형 서비스는 과업 범위가 넓으므로 테스트 횟수·참가자를 늘려라.

### [Comparative usability evaluation](https://doi.org/10.1080/0144929032000173951)

Rolf Molich 외 · 2004 · Behaviour & Information Technology 23(1)

분류: 논문

9개 팀이 같은 사이트를 평가했을 때 보고된 문제의 75%가 한 팀에서만 발견되어 평가 결과의 재현성이 낮았다(CUE 연구).

UI 설계에 주는 시사점: 사용성 평가 결과는 하나의 표본으로 보고, 핵심 결정은 여러 방법·평가자로 교차 검증하라.

### [The evaluator effect: A chilling fact about usability evaluation methods](https://doi.org/10.1207/S15327590IJHC1304_05)

Morten Hertzum, Niels Ebbe Jacobsen · 2001 · International Journal of Human-Computer Interaction 13(4)

분류: 논문

같은 방법을 써도 평가자마다 찾는 문제가 크게 달랐다(평가자 효과).

UI 설계에 주는 시사점: 휴리스틱 평가는 여러 평가자가 독립적으로 수행해 결과를 합쳐라.

### [Damaged merchandise? A review of experiments that compare usability evaluation methods](https://doi.org/10.1207/s15327051hci1303_2)

Wayne D. Gray, Marilyn C. Salzman · 1998 · Human-Computer Interaction 13(3)

분류: 논문

사용성 평가 방법 비교 실험 다수가 타당성 문제를 안고 있어 결론을 신뢰하기 어렵다고 지적했다.

UI 설계에 주는 시사점: 평가 방법 선택 근거를 비판적으로 보고, 방법의 한계를 결과 보고에 명시하라.

### [Cognitive walkthroughs: A method for theory-based evaluation of user interfaces](https://doi.org/10.1016/0020-7373(92)90039-N)

Peter G. Polson 외 · 1992 · International Journal of Man-Machine Studies 36(5)

분류: 논문

탐색적 학습 이론에 근거해 초보 사용자가 각 단계에서 올바른 행동을 알아챌 수 있는지 검토하는 인지적 워크스루 방법을 제시했다.

UI 설계에 주는 시사점: 처음 쓰는 사용자 흐름(온보딩·가입)은 단계마다 '다음 행동이 보이는가'를 워크스루로 점검하라.

### [Usability evaluation considered harmful (some of the time)](https://doi.org/10.1145/1357054.1357074)

Saul Greenberg, Bill Buxton · 2008 · CHI 2008

분류: 논문

초기 아이디어 단계에서 성급한 사용성 평가는 혁신적 설계를 죽일 수 있다고 경고했다.

UI 설계에 주는 시사점: 탐색 단계에는 스케치·다수 대안 비교를 하고, 사용성 평가는 방향이 정해진 뒤 적용하라.

### [SUS: A 'quick and dirty' usability scale](https://doi.org/10.1201/9781498710411-35)

John Brooke · 1996 · Usability Evaluation in Industry (Taylor & Francis)

분류: 논문

10문항 5점 척도로 전반적 사용성을 측정하는 시스템 사용성 척도(SUS)를 제안했다.

UI 설계에 주는 시사점: 사용성 개선 전후·경쟁 제품 비교에 SUS로 표준화된 점수를 측정하라.

### [An empirical evaluation of the System Usability Scale](https://doi.org/10.1080/10447310802205776)

Aaron Bangor, Philip T. Kortum, James T. Miller · 2008 · International Journal of Human-Computer Interaction 24(6)

분류: 논문

10년간 2,300여 건 SUS 데이터 분석으로 신뢰도(α≈0.91)를 확인하고 점수 해석 기준(형용사 척도)을 제시했다.

UI 설계에 주는 시사점: SUS 점수는 평균 약 68점을 기준으로 해석하라.

### [The factor structure of the System Usability Scale](https://doi.org/10.1007/978-3-642-02806-9_12)

James R. Lewis, Jeff Sauro · 2009 · HCD 2009 (LNCS)

분류: 논문

SUS가 사용성과 학습 용이성의 두 요인으로 구성될 수 있음을 보였다.

UI 설계에 주는 시사점: SUS의 학습 용이성 문항(4·10번)을 따로 보아 온보딩 문제를 진단하라.

### [When designing usability questionnaires, does it hurt to be positive?](https://doi.org/10.1145/1978942.1979266)

Jeff Sauro, James R. Lewis · 2011 · CHI 2011

분류: 논문

긍정·부정 문항을 섞은 SUS와 모두 긍정 문항인 버전의 점수 차이는 없었고, 혼합 문항은 응답·코딩 오류를 유발했다.

UI 설계에 주는 시사점: 자체 설문을 만들 때는 모두 긍정 문항으로 구성해 응답 오류를 줄여라.

### [The usability metric for user experience](https://doi.org/10.1016/j.intcom.2010.04.004)

Kraig Finstad · 2010 · Interacting with Computers 22(5)

분류: 논문

ISO 9241-11 사용성 정의에 맞춘 4문항 UMUX 척도가 SUS와 높은 상관을 보였다.

UI 설계에 주는 시사점: 설문 부담을 줄여야 할 때는 UMUX(-Lite) 같은 짧은 척도를 써라.

### [Construction and evaluation of a user experience questionnaire](https://doi.org/10.1007/978-3-540-89350-9_6)

Bettina Laugwitz, Theo Held, Martin Schrepp · 2008 · USAB 2008 (LNCS)

분류: 논문

매력도·명료성·효율성·신뢰성·자극성·참신성 6개 척도의 사용자 경험 설문(UEQ)을 개발·검증했다.

UI 설계에 주는 시사점: 사용성 외에 참신성·자극성 같은 쾌락적 품질도 UEQ로 측정하라.

### [AttrakDiff: Ein Fragebogen zur Messung wahrgenommener hedonischer und pragmatischer Qualität](https://doi.org/10.1007/978-3-322-80058-9_19)

Marc Hassenzahl, Michael Burmester, Franz Koller · 2003 · Mensch & Computer 2003

분류: 논문

제품의 실용적 품질과 쾌락적 품질(자극·정체성)을 구분해 측정하는 AttrakDiff 설문을 제안했다(독일).

UI 설계에 주는 시사점: 제품 매력도 평가 시 실용성과 쾌락성을 분리해 측정하라.

### [User experience - a research agenda](https://doi.org/10.1080/01449290500330331)

Marc Hassenzahl, Noam Tractinsky · 2006 · Behaviour & Information Technology 25(2)

분류: 논문

UX를 도구적 사용성을 넘어 정서·경험·쾌락적 측면을 포함하는 개념으로 정리한 연구 의제.

UI 설계에 주는 시사점: 사용성 지표 외에 감정·만족·의미 같은 경험 지표도 설계 목표로 정의하라.

### [Development of NASA-TLX (Task Load Index): Results of empirical and theoretical research](https://doi.org/10.1016/S0166-4115(08)62386-9)

Sandra G. Hart, Lowell E. Staveland · 1988 · Advances in Psychology 52 (Human Mental Workload)

분류: 논문

정신·신체·시간 부담, 수행, 노력, 좌절의 6개 하위 척도로 작업 부하를 측정하는 NASA-TLX를 개발했다.

UI 설계에 주는 시사점: 복잡한 업무 도구는 과제 후 NASA-TLX로 인지 부하를 측정해 개선 효과를 확인하라.

### [Perceived usefulness, perceived ease of use, and user acceptance of information technology](https://doi.org/10.2307/249008)

Fred D. Davis · 1989 · MIS Quarterly 13(3)

분류: 논문

지각된 유용성과 지각된 사용 용이성이 기술 수용 의도를 예측한다(기술 수용 모델, TAM).

UI 설계에 주는 시사점: 새 기능 도입 시 '쓰기 쉬움'뿐 아니라 '쓸모 있음'을 먼저 분명히 전달하라.

### [Current practice in measuring usability: Challenges to usability studies and research](https://doi.org/10.1016/j.ijhcs.2005.06.002)

Kasper Hornbæk · 2006 · International Journal of Human-Computer Studies 64(2)

분류: 논문

180편 연구 분석에서 사용성 측정이 효과·효율·만족을 충분히 다루지 못하고 측정 간 관계도 무시되는 문제를 지적했다.

UI 설계에 주는 시사점: 사용성 평가에 효과(성공률)·효율(시간)·만족(설문)을 모두 포함하라.

### [Measuring the user experience on a large scale: User-centered metrics for web applications](https://doi.org/10.1145/1753326.1753687)

Kerry Rodden, Hilary Hutchinson, Xin Fu · 2010 · CHI 2010

분류: 논문

Google이 만족(Happiness)·참여(Engagement)·채택(Adoption)·유지(Retention)·과업 성공(Task success)의 HEART 프레임워크와 목표-신호-지표(GSM) 과정을 제시했다.

UI 설계에 주는 시사점: UX 지표는 HEART 중 제품 목표에 맞는 항목을 골라 목표→신호→지표 순으로 정의하라.

### [Controlled experiments on the web: Survey and practical guide](https://doi.org/10.1007/s10618-008-0114-1)

Ron Kohavi 외 · 2009 · Data Mining and Knowledge Discovery 18

분류: 논문

Microsoft의 온라인 A/B 테스트 경험을 바탕으로 실험 설계·통계적 함정·조직 문화에 관한 실무 지침을 제시했다.

UI 설계에 주는 시사점: 디자인 변경의 효과는 의견이 아니라 충분한 표본의 A/B 테스트로 판단하라.

### [Crowdsourcing user studies with Mechanical Turk](https://doi.org/10.1145/1357054.1357127)

Aniket Kittur, Ed H. Chi, Bongwon Suh · 2008 · CHI 2008

분류: 논문

크라우드소싱 사용자 연구는 저비용·고속이지만 검증 가능한 질문을 넣어야 응답 품질이 확보되었다.

UI 설계에 주는 시사점: 온라인 비대면 사용자 조사에는 주의 확인 문항과 검증 가능한 질문을 포함하라.

### [Aalto Interface Metrics (AIM): A service and codebase for computational GUI evaluation](https://doi.org/10.1145/3266037.3266087)

Antti Oulasvirta 외 · 2018 · UIST 2018 Adjunct

분류: 논문

시각 혼잡도·색 지각·현저성·학습 용이성 등 계산 지표로 GUI를 자동 평가하는 서비스를 공개했다.

UI 설계에 주는 시사점: 시안 단계에서 계산형 평가 지표로 복잡도·현저성을 빠르게 점검하라.

### [Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts (ISO 9241-11:2018)](https://www.iso.org/standard/63500.html)

ISO · 2018 · International Organization for Standardization

분류: 표준·기술문서

사용성을 '특정 사용 맥락에서 특정 사용자가 목표를 효과적·효율적·만족스럽게 달성하는 정도'로 정의한 국제 표준.

UI 설계에 주는 시사점: 사용성 목표를 정할 때 사용자·목표·사용 맥락을 명시하고 효과·효율·만족으로 측정하라.

### [키오스크 서비스 실패: 시니어들의 부정적인 키오스크 이용 경험을 중심으로](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART002747341)

김효정 · 2021 · 소비자학연구 32no

분류: 논문

50~70대 시니어를 심층 면담해 키오스크 서비스 실패 경험을 근거이론으로 분석했다. 대응 방식에 따라 노력형, 답보형, 표출형의 세 집단이 나타났다.

UI 설계에 주는 시사점: 같은 실패를 겪어도 반응이 사용자 유형마다 다르므로, 실패 지점마다 도움을 받을 경로를 둔다.
