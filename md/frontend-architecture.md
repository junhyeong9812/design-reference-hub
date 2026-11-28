# 프레임워크별 패턴·아키텍처

프레임워크마다 권장하는 짜는 법과, 프론트엔드 시스템을 나누고 백엔드와 잇는 설계 패턴을 모은 목록입니다. 프레임워크 항목의 배지는 읽은 공식 문서의 버전입니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `frontend-architecture.html`을 엽니다.

전체 237개 항목이 아래 24개 유형으로 나뉘어 있습니다.

- React: 15개
- Next.js: 14개
- Remix·React Router: 9개
- Vue: 12개
- Nuxt: 7개
- Angular: 13개
- Svelte·SvelteKit: 10개
- Solid: 9개
- Astro: 6개
- Qwik: 4개
- 웹 컴포넌트·Lit: 8개
- HTML 중심(HTMX 등): 4개
- React Native: 5개
- Flutter: 5개
- SwiftUI: 5개
- Jetpack Compose: 7개
- 프레임워크 선택: 6개
- API 경계: 18개
- 인증·보안 구조: 15개
- 코드 구조·모듈 경계: 14개
- 대규모 분할: 14개
- 데이터 흐름 구조: 16개
- 배포·운영 구조: 14개
- 설계 결정·품질: 7개

## React (15개)

### 컴포넌트 순수성

Keeping Components Pure

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

React는 모든 컴포넌트를 같은 입력(props, state, context)에 같은 JSX를 돌려주는 순수 함수로 가정한다. 렌더링 도중 바깥 변수나 객체를 바꾸지 않아야 서버 렌더링, 렌더링 건너뛰기, 렌더링 중단 후 재시작 같은 기능이 안전하게 동작한다.

언제 쓰나: 모든 컴포넌트에 적용한다. 화면을 바꾸는 부수 효과는 이벤트 핸들러에 두고, 맞는 이벤트가 없을 때만 마지막 수단으로 useEffect를 쓴다.

구현 요령:

- 렌더링 중에는 계산만 한다: function Recipe({ drinkers }) { return <li>{drinkers}컵</li>; }
- 렌더링 안에서 새로 만든 배열·객체를 바꾸는 지역 변경(local mutation)은 괜찮다: const cups = []; cups.push(<Cup key={i} />);
- 개발 중에는 Strict Mode로 감싸 컴포넌트 함수를 두 번 호출해 비순수 코드를 찾는다: <React.StrictMode><App /></React.StrictMode>
- 화면을 바꿔야 하면 변수에 쓰지 말고 set 함수로 state를 바꾼다.

주의할 점:

- 렌더링 중 컴포넌트 밖에 선언한 변수를 읽고 쓰면(let guest = 0; guest++) 호출할 때마다 결과가 달라진다.
- props, state, context를 직접 변경하면 React가 변경을 감지하지 못하고 렌더링 결과를 예측할 수 없게 된다.
- 컴포넌트가 특정 렌더링 순서에 기대면 안 된다. React는 렌더링 순서를 보장하지 않는다.

예시:

- [Keeping Components Pure — 학습 페이지와 연습 문제](https://react.dev/learn/keeping-components-pure)

출처:

- [Keeping Components Pure](https://react.dev/learn/keeping-components-pure)

### 상태 구조화 원칙

Choosing the State Structure

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

state를 어떻게 나누고 묶느냐에 따라 수정과 디버깅의 난이도가 달라진다. react.dev는 함께 바뀌는 값은 묶고, 서로 모순될 수 있는 값·중복 값·다른 값에서 계산할 수 있는 값은 state에 두지 말라고 권한다.

언제 쓰나: 컴포넌트에 state를 추가하거나, state 두 개를 항상 같이 갱신하고 있거나, 갱신 코드가 복잡해질 때 점검한다.

구현 요령:

- 항상 같이 바뀌는 값은 하나로 묶는다: const [position, setPosition] = useState({ x: 0, y: 0 });
- '불가능한 상태'를 만드는 불리언 여러 개 대신 상태 하나로 표현한다: const [status, setStatus] = useState('typing'); // 'sending' | 'sent'
- 렌더링 중 계산할 수 있는 값은 state로 두지 않는다: const fullName = firstName + ' ' + lastName;
- 선택 같은 UI는 객체 대신 ID를 state에 둔다: const [selectedId, setSelectedId] = useState(0);
- 깊게 중첩된 트리는 id로 참조하는 중첩 없는 구조로 바꾼다.

주의할 점:

- props를 state에 복사하면(useState(props.color)) 부모가 값을 바꿔도 반영되지 않는다. 갱신을 일부러 막을 때만 initialColor처럼 이름을 붙여 쓴다.
- 객체 state는 일부 필드만 갱신할 수 없다. setPosition({ x: 100 })은 y를 지운다. ...position으로 복사하거나 state를 나눈다.

예시:

- [Choosing the State Structure — 연습 문제(장바구니, 선택 유지)](https://react.dev/learn/choosing-the-state-structure)

출처:

- [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure)

### Effect가 필요 없는 경우

You Might Not Need an Effect

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

Effect는 React 바깥 시스템(브라우저 API, 네트워크, React가 아닌 위젯)과 동기화하기 위한 탈출구다. props나 state에서 값을 계산하거나 사용자 이벤트를 처리하는 데 Effect를 쓰면 렌더링이 한 번 더 돌고 코드가 따라가기 어려워진다.

언제 쓰나: useEffect를 쓰기 전에 '바깥 시스템이 관여하는가'를 묻는다. 아니면 렌더링 중 계산, useMemo, key, 이벤트 핸들러 중 하나로 바꾼다. 외부 스토어 구독은 useSyncExternalStore를, 정리(cleanup)가 있는 바깥 시스템 동기화는 Effect를 쓴다.

구현 요령:

- 파생 값은 렌더링 중 계산한다: const visibleTodos = getFilteredTodos(todos, filter);
- 무거운 계산은 Effect 대신 useMemo로 캐시한다: const visibleTodos = useMemo(() => getFilteredTodos(todos, filter), [todos, filter]);
- prop이 바뀔 때 전체 state를 초기화하려면 key를 바꾼다: <Profile userId={userId} key={userId} />
- 사용자가 한 행동에서 생기는 일(POST 요청, 알림)은 이벤트 핸들러에 둔다: function handleBuyClick() { post('/api/buy'); }
- Effect로 데이터를 가져오면 경쟁 상태를 막는 정리 함수를 넣는다: let ignore = false; ... return () => { ignore = true; };
- Effect 안에서 최신 값만 읽고 재실행 원인은 되면 안 되는 로직은 useEffectEvent로 뗀다: const onConnected = useEffectEvent(() => showNotification('Connected!', theme));

주의할 점:

- Effect 안에서 곧바로 setState를 부르는 연쇄 계산은 렌더링 과정을 처음부터 다시 돌린다.
- 부모에게 변경을 알리려고 Effect에서 onChange를 부르면 갱신이 두 번 일어난다. 같은 이벤트 안에서 둘 다 갱신하거나 state를 끌어올린다.
- useEffectEvent를 불필요해 보이는 의존성을 빼는 데 쓰면 버그를 숨긴다. 값이 바뀌면 다시 돌아야 하는 Effect는 의존성으로 둔다.

예시:

- [You Might Not Need an Effect — 연습 문제(폼 제출, 계산 캐시)](https://react.dev/learn/you-might-not-need-an-effect)

출처:

- [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)
- [useEffectEvent](https://react.dev/reference/react/useEffectEvent)
- [Separating Events from Effects](https://react.dev/learn/separating-events-from-effects)

### 커스텀 훅

Custom Hooks

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

커스텀 훅은 상태가 있는 로직을 컴포넌트끼리 재사용하는 수단이다. 훅은 상태 자체가 아니라 상태를 다루는 로직을 공유하므로, 같은 훅을 쓰는 컴포넌트마다 독립된 state를 가진다.

언제 쓰나: 여러 컴포넌트가 같은 Effect·구독·계산 로직을 반복할 때 뽑아낸다. useMount처럼 생명주기를 감싸기만 하는 범용 훅은 만들지 않고, useOnlineStatus·useChatRoom처럼 구체적인 용도에 맞춘다.

구현 요령:

- 이름은 use + 대문자로 시작한다: function useOnlineStatus() { const [isOnline, setIsOnline] = useState(true); ... return isOnline; }
- 반응형 값을 다른 훅에 넘기면 매 렌더링마다 최신 값으로 다시 실행된다: useChatRoom({ roomId, serverUrl });
- 훅이 받은 이벤트 핸들러는 Effect Event로 감싸 재연결을 피한다: const onMessage = useEffectEvent(onReceiveMessage);
- 훅 안의 코드도 컴포넌트처럼 순수해야 한다.

주의할 점:

- 훅을 쓰지 않는 함수에 use 접두사를 붙이면 린터 규칙과 독자 모두를 헷갈리게 한다. 훅을 호출하지 않으면 일반 함수로 둔다.
- 커스텀 훅이 state를 공유한다고 오해하기 쉽다. 컴포넌트 간에 같은 데이터를 공유하려면 state를 끌어올리거나 context를 쓴다.

예시:

- [Reusing Logic with Custom Hooks — useCounter, useInterval 연습](https://react.dev/learn/reusing-logic-with-custom-hooks)

출처:

- [Reusing Logic with Custom Hooks](https://react.dev/learn/reusing-logic-with-custom-hooks)

### Context 사용 기준

When to Use Context

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

Context는 부모가 아래 트리 전체에 값을 제공하는 수단이다. react.dev는 props를 몇 단계 넘긴다는 이유만으로 context를 쓰지 말고, 먼저 props를 그대로 넘기거나 children으로 JSX를 넘겨 중간 단계를 줄여 보라고 권한다.

언제 쓰나: 테마, 현재 로그인 사용자, 라우팅 정보처럼 트리 여러 곳의 먼 컴포넌트가 같은 값을 읽을 때 쓴다. reducer와 결합해 앱 상단 상태를 먼 컴포넌트에서 바꾸게 할 때도 쓴다.

구현 요령:

- 만들기: export const ThemeContext = createContext('light');
- 읽기: const theme = useContext(ThemeContext); 또는 const theme = use(ThemeContext);
- React 19부터 Provider 없이 제공한다: <ThemeContext value={theme}>{children}</ThemeContext>
- context를 쓰기 전에 children으로 중간 계층을 걷어낸다: <Layout><Posts posts={posts} /></Layout>
- 복잡한 상태는 reducer + context 조합으로 먼 컴포넌트에 dispatch를 넘긴다.

주의할 점:

- 데이터 흐름을 숨기므로 남용하면 어떤 컴포넌트가 어떤 값에 기대는지 보기 어렵다.
- use(context)와 useContext는 호출한 컴포넌트 자신이 렌더링한 Provider가 아니라 그 위의 가장 가까운 Provider를 찾는다.

예시:

- [Passing Data Deeply with Context — prop drilling을 context로 바꾸는 연습](https://react.dev/learn/passing-data-deeply-with-context)

출처:

- [Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context)
- [use](https://react.dev/reference/react/use)

### ref 사용 기준

Referencing Values with Refs

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

ref는 렌더링에 쓰이지 않는 값을 리렌더링 없이 기억하는 탈출구다. current를 바꿔도 리렌더링이 일어나지 않으므로 타이머 ID, DOM 노드, 외부 객체처럼 화면 출력과 무관한 값에 쓴다.

언제 쓰나: 타이머·인터벌 ID 저장, DOM 요소 조작(포커스, 스크롤, 크기 측정), JSX 계산에 필요 없는 객체 보관에 쓴다. 화면에 보여야 하는 값은 state에 둔다.

구현 요령:

- 값 보관: const intervalRef = useRef(null); intervalRef.current = setInterval(...);
- DOM 접근: const inputRef = useRef(null); <input ref={inputRef} />; inputRef.current.focus();
- ref 읽기·쓰기는 이벤트 핸들러나 Effect 안에서 한다.
- React 19.3부터 Fragment에도 ref를 붙일 수 있다(Fragment Refs가 안정판으로 들어왔다).

주의할 점:

- 렌더링 중 ref.current를 읽거나 쓰면 컴포넌트 동작을 예측하기 어려워진다.
- ref를 state 대신 쓰면 값이 바뀌어도 화면이 갱신되지 않는다.

예시:

- [Referencing Values with Refs — 스톱워치 예제](https://react.dev/learn/referencing-values-with-refs)
- [Manipulating the DOM with Refs](https://react.dev/learn/manipulating-the-dom-with-refs)

출처:

- [Referencing Values with Refs](https://react.dev/learn/referencing-values-with-refs)
- [React 19.3 릴리스 글](https://react.dev/blog/2026/09/09/react-19-3)

### key로 상태 초기화

Resetting State with a Key

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

React는 state를 JSX가 아니라 UI 트리의 위치에 연결해 기억한다. 같은 위치에 같은 컴포넌트가 렌더링되면 state가 유지되므로, 다른 대상으로 바뀔 때 state를 비우려면 key를 바꿔 React가 새 컴포넌트로 보게 만든다.

언제 쓰나: 채팅 상대·편집 대상 레코드가 바뀔 때 입력값과 내부 state를 통째로 초기화해야 하는 경우에 쓴다.

구현 요령:

- 대상 ID를 key로 준다: <Chat key={contact.id} contact={contact} />
- 폼 초기화: <EditContact key={selectedId} initialData={contact} />
- 일부 state만 바꿔야 하면 Effect 대신 렌더링 중 이전 prop과 비교해 갱신한다.

주의할 점:

- 컴포넌트 함수 안에 다른 컴포넌트 함수를 정의하면 렌더링마다 새 컴포넌트가 생겨 state가 매번 초기화된다. 컴포넌트는 항상 최상위에 선언한다.
- 조건문 안팎의 같은 JSX 태그는 트리에서 같은 위치이므로 state가 유지된다. 위치가 같으면 key로 구분한다.

예시:

- [Preserving and Resetting State — 상세 폼 초기화 연습](https://react.dev/learn/preserving-and-resetting-state)

출처:

- [Preserving and Resetting State](https://react.dev/learn/preserving-and-resetting-state)

### Suspense와 transition

Suspense and Transitions

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

Suspense는 자식이 로딩을 끝낼 때까지 폴백을 보여 주는 바운더리이고, transition은 갱신을 급하지 않은 것으로 표시해 이미 보이는 내용을 폴백으로 가리지 않게 한다. Suspense를 지원하는 라우터는 내비게이션을 기본적으로 transition으로 감싼다.

언제 쓰나: 데이터·코드·이미지 로딩 중 보여 줄 자리를 정할 때 Suspense를 쓰고, 탭 전환이나 검색처럼 이전 화면을 잠시 유지해도 되는 갱신에는 startTransition이나 useDeferredValue를 쓴다.

구현 요령:

- 바운더리: <Suspense fallback={<Loading />}><Albums /></Suspense>
- 중첩 바운더리로 단계적으로 드러낸다: <Suspense fallback={<BigSpinner />}><Biography /><Suspense fallback={<AlbumsGlimmer />}><Albums /></Suspense></Suspense>
- 급하지 않은 갱신: const [isPending, startTransition] = useTransition(); startTransition(() => setTab(next));
- transition 안에서 부르는 콜백 prop은 action이라는 이름을 붙이는 것이 관례다: <TabButton action={() => setTab('posts')} />
- 입력값이 아닌 결과 목록을 늦추려면: const deferredQuery = useDeferredValue(query);

주의할 점:

- Effect나 이벤트 핸들러 안에서 가져온 데이터는 Suspense가 감지하지 않는다. Suspense를 지원하는 프레임워크나 use(promise)로 읽어야 한다.
- 텍스트 입력의 state 갱신을 transition에 넣으면 입력이 즉시 반영되지 않는다.
- await 뒤의 setState는 transition으로 표시되지 않는다. 다시 startTransition으로 감싼다.

예시:

- [Suspense — 중첩 바운더리, 이전 내용 유지 예제](https://react.dev/reference/react/Suspense)
- [useTransition — Suspense 지원 라우터 만들기](https://react.dev/reference/react/useTransition)

출처:

- [<Suspense>](https://react.dev/reference/react/Suspense)
- [useTransition](https://react.dev/reference/react/useTransition)

### Actions: useActionState와 useOptimistic

Actions with useActionState and useOptimistic

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

React 19의 Action은 transition 안에서 실행되는 함수로, 비동기 변경 작업의 대기 상태·결과·오류를 컴포넌트 state로 다룬다. useActionState는 Action의 결과를 state로 쌓고, useOptimistic는 Action이 진행되는 동안만 예상 결과를 먼저 보여 준다.

언제 쓰나: 폼 제출, 좋아요, 장바구니 담기처럼 서버 응답을 기다리는 변경에 쓴다. 응답 전에 결과를 미리 보여 줘도 되는 경우에만 낙관적 UI를 쓴다.

구현 요령:

- const [state, dispatchAction, isPending] = useActionState(reducerAction, initialState);
- 폼과 연결: <form action={dispatchAction}>...</form>
- 낙관적 값: const [optimisticLiked, setOptimisticLiked] = useOptimistic(liked);
- 목록에 미리 추가할 때는 reducer로 pending 표시를 붙인다: useOptimistic(todos, (state, newTodo) => [...state, { ...newTodo, pending: true }]);
- set 함수는 Action 안(또는 action prop)에서 부른다: startTransition(async () => { setOptimisticLiked(true); await save(); });

주의할 점:

- Action 밖에서 낙관적 set 함수를 부르면 경고가 뜨고 낙관적 값이 잠깐만 보였다 사라진다.
- 변경 요청을 중단해도 서버 쪽 변경은 되돌아가지 않는다. useActionState가 기본으로 중단하지 않는 이유다.
- useActionState는 여러 dispatch를 순서대로 처리하므로 각 호출은 이전 결과를 받는다.

예시:

- [useOptimistic — 낙관적 삭제와 오류 복구](https://react.dev/reference/react/useOptimistic)
- [useActionState — 검증 오류 표시와 폼 값 유지](https://react.dev/reference/react/useActionState)

출처:

- [useOptimistic](https://react.dev/reference/react/useOptimistic)
- [useActionState](https://react.dev/reference/react/useActionState)

### use로 Promise와 Context 읽기

Reading Resources with use

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

use는 렌더링 중 Promise나 context를 읽는 API다. 다른 훅과 달리 조건문과 반복문 안에서 부를 수 있고, Promise가 끝나지 않았으면 가장 가까운 Suspense 바운더리를 활성화한다.

언제 쓰나: 서버 컴포넌트에서 만든 Promise를 클라이언트 컴포넌트로 넘겨 스트리밍할 때, 조건에 따라 context를 읽을 때 쓴다. 19.3부터는 use(browser())로 브라우저에서만 렌더링할 컴포넌트를 표시한다.

구현 요령:

- 서버에서 Promise를 만들고 넘긴다: <Suspense fallback={<p>...</p>}><Message messagePromise={messagePromise} /></Suspense>
- 클라이언트에서 읽는다: const message = use(messagePromise);
- 조건부 context: if (show) { const theme = use(ThemeContext); }
- 브라우저 전용 컴포넌트: use(browser('This component requires browser APIs.'));
- Promise 거부는 에러 바운더리로 보여 주거나 promise.catch로 대체 값을 준다.

주의할 점:

- 렌더링 중에 만든 Promise는 렌더링마다 새로 생겨 폴백이 반복된다. 캐시, Suspense 지원 프레임워크, 서버 컴포넌트가 만든 Promise를 넘긴다.
- promise.status나 promise.value를 직접 읽어 use를 건너뛰지 않는다. Suspense 최적화와 DevTools 기능이 깨진다.
- 서버 컴포넌트에서는 use(context)를 쓸 수 없다.

예시:

- [use — 서버에서 클라이언트로 데이터 스트리밍 예제](https://react.dev/reference/react/use)

출처:

- [use](https://react.dev/reference/react/use)

### 서버 컴포넌트와 'use client' 경계

Server Components and the 'use client' Boundary

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

서버 컴포넌트는 번들링 전에 클라이언트와 분리된 환경에서 미리 렌더링되는 컴포넌트로, async 함수로 만들어 렌더링 중 await할 수 있다. 'use client'는 클라이언트 모듈 그래프가 시작되는 경계를 표시하며, 서버 컴포넌트를 표시하는 지시어는 따로 없다.

언제 쓰나: 데이터 조회, 비밀 값 사용, 클라이언트로 보내는 JS 줄이기에는 서버 컴포넌트를 쓰고, state·이벤트 핸들러·브라우저 API가 필요한 부분만 'use client' 파일로 뺀다.

구현 요령:

- async 서버 컴포넌트: async function Page({ id }) { const note = await db.notes.get(id); return <Note note={note} />; }
- 클라이언트 경계는 파일 맨 위, import보다 앞에 둔다: 'use client';
- 서버 컴포넌트에서 클라이언트 컴포넌트로 넘기는 props는 직렬화할 수 있는 값이어야 한다.
- 서버 컴포넌트를 children으로 클라이언트 컴포넌트 안에 끼워 넣는다: <Modal><Cart /></Modal>

주의할 점:

- 'use server'를 서버 컴포넌트 표시로 오해하기 쉽다. 'use server'는 서버 함수용이다.
- 'use client' 모듈이 import하는 모듈과 직접 렌더링하는 컴포넌트는 모두 클라이언트 번들에 들어간다.
- 서버 컴포넌트를 구현하는 번들러·프레임워크 API는 19.x 마이너 사이에 바뀔 수 있으니 프레임워크를 만든다면 React 버전을 고정한다.

예시:

- ['use client' — 상호작용과 서드파티 라이브러리 사용 예제](https://react.dev/reference/rsc/use-client)

출처:

- [Server Components](https://react.dev/reference/rsc/server-components)
- ['use client'](https://react.dev/reference/rsc/use-client)

### 서버 함수

Server Functions

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

서버 함수는 클라이언트 컴포넌트가 호출하지만 서버에서 실행되는 async 함수로, 'use server' 지시어로 표시한다. 폼의 action prop이나 useActionState와 연결하면 JS가 로드되기 전에도 폼이 제출되는 점진적 향상을 얻는다.

언제 쓰나: DB 쓰기처럼 서버에서만 해야 하는 변경 작업에 쓴다. 조회 전용 데이터는 서버 컴포넌트에서 직접 가져오는 편이 낫다.

구현 요령:

- 서버 컴포넌트 안에 정의: async function createNote() { 'use server'; await db.notes.create(); }
- 별도 파일로 두고 클라이언트에서 import: // actions.js 맨 위에 'use server';
- 폼에 연결: <form action={updateName}><input name="name" /></form>
- 대기·결과 state와 함께: const [state, formAction] = useActionState(requestUsername, null);

주의할 점:

- 서버 함수는 앱 UI를 거치지 않고 직접 호출될 수 있는 네트워크 엔드포인트다. 함수마다 인증·권한을 확인한다.
- 인자와 반환값은 직렬화할 수 있어야 한다.

예시:

- [Server Functions — useActionState로 점진적 향상 지원](https://react.dev/reference/rsc/server-functions)

출처:

- [Server Functions](https://react.dev/reference/rsc/server-functions)

### React Compiler와 수동 메모이제이션

React Compiler and Manual Memoization

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

React Compiler는 React 규칙을 이해하고 빌드 시점에 메모이제이션을 자동으로 넣는 도구로, 2025년 10월 1.0이 나왔다. 대부분의 경우 직접 쓴 useMemo·useCallback·React.memo만큼 또는 그보다 정밀하게 메모이제이션한다.

언제 쓰나: 새 코드는 컴파일러에 메모이제이션을 맡기고, Effect 의존성으로 쓰는 값처럼 정밀한 제어가 필요한 곳에만 useMemo·useCallback을 쓴다. 기존 코드의 수동 메모이제이션은 그대로 두거나 테스트하고 지운다.

구현 요령:

- 컴파일러는 일반 JavaScript에도 동작하므로 코드를 고쳐 쓸 필요가 없다.
- Effect가 의미 없이 다시 실행되는 것을 막아야 할 때만 남긴다: const options = useMemo(() => ({ serverUrl, roomId }), [serverUrl, roomId]);
- 컴포넌트를 순수하게 유지하는 것이 컴파일러가 제대로 동작하는 전제다(Rules of React).

주의할 점:

- 수동 메모이제이션은 화살표 함수 하나로 쉽게 깨진다: useCallback으로 감싼 handleClick을 () => handleClick(item)로 넘기면 매번 새 함수가 된다.
- 기존 메모이제이션을 지우면 컴파일 결과가 달라질 수 있다.

예시:

- [React Compiler 소개 — 도입 전후 비교](https://react.dev/learn/react-compiler/introduction)

출처:

- [Introduction to React Compiler](https://react.dev/learn/react-compiler/introduction)

### 에러 바운더리

Error Boundaries

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

렌더링 중 오류가 나면 React는 기본적으로 UI 전체를 화면에서 지운다. 에러 바운더리는 그 아래 트리가 실패했을 때 대체 UI를 보여 주는 컴포넌트로, 현재도 클래스 컴포넌트의 getDerivedStateFromError로 만든다.

언제 쓰나: 페이지·위젯 단위로 실패가 앱 전체로 번지지 않게 감쌀 때 쓴다. 프레임워크(Next.js의 error.js, React Router의 ErrorBoundary)가 있으면 그 규약을 쓴다.

구현 요령:

- static getDerivedStateFromError(error) { return { hasError: true }; }
- 로그는 componentDidCatch(error, info)에서 info.componentStack과 함께 보낸다.
- 감싸기: <ErrorBoundary fallback={<p>Something went wrong</p>}><Profile /></ErrorBoundary>
- useTransition의 startTransition 안에서 던진 오류는 에러 바운더리가 잡는다.

주의할 점:

- 이벤트 핸들러, setTimeout 같은 비동기 코드, 서버 렌더링, 바운더리 자신의 오류는 잡지 않는다. 이벤트 오류는 직접 잡아 state에 담는다.
- 에러 바운더리를 폼 검증 오류 표시용 제어 흐름으로 쓰지 않는다.

예시:

- [Component — Error Boundary로 렌더링 오류 잡기](https://react.dev/reference/react/Component)

출처:

- [Component (Catching rendering errors with an Error Boundary)](https://react.dev/reference/react/Component)
- [useTransition — 에러 바운더리로 오류 보여 주기](https://react.dev/reference/react/useTransition)

### ViewTransition과 Activity

ViewTransition and Activity

분류: React 19.3 문서 기준 (react.dev, 2026-11 열람)

React 19.3에서 <ViewTransition>이 안정판이 되어, transition으로 표시된 갱신이나 Suspense가 내용을 드러낼 때 브라우저 View Transition API로 진입·퇴장·이동 애니메이션을 준다. <Activity>는 UI를 숨겼다가 내부 state와 DOM을 유지한 채 다시 보여 준다.

언제 쓰나: 화면 전환 애니메이션을 CSS로 정의하고 싶을 때 ViewTransition을, 탭이나 사이드바를 닫았다 열 때 입력 내용을 유지하거나 곧 보일 화면을 미리 렌더링할 때 Activity를 쓴다.

구현 요령:

- 애니메이션 대상 감싸기: {isShowing && (<ViewTransition><Item /></ViewTransition>)}
- 방향별 애니메이션: startTransition(() => { addTransitionType('next'); setSlide(n + 1); });
- 숨김 유지: <Activity mode={isVisible ? 'visible' : 'hidden'}><Sidebar /></Activity>
- 숨긴 Activity에서 미리 가져오는 데이터는 use 등 Suspense를 활성화하는 방식으로 읽는다.

주의할 점:

- transition으로 표시하지 않은 급한 갱신은 애니메이션되지 않는다.
- ViewTransition은 현재 DOM에서만 동작하고 React Native 지원은 진행 중이다.
- Activity는 Effect 안에서 가져오는 데이터를 미리 렌더링하지 않는다.

예시:

- [React 19.3 릴리스 글 — ViewTransition 예제](https://react.dev/blog/2026/09/09/react-19-3)
- [<Activity> — 숨긴 컴포넌트 state 복원](https://react.dev/reference/react/Activity)

출처:

- [React 19.3](https://react.dev/blog/2026/09/09/react-19-3)
- [<Activity>](https://react.dev/reference/react/Activity)


## Next.js (14개)

### 레이아웃과 중첩 라우트

Layouts and Nested Routes (App Router)

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

App Router는 폴더가 URL 세그먼트를, page·layout 같은 특수 파일이 그 세그먼트의 UI를 정하는 파일 시스템 라우팅이다. 레이아웃은 여러 페이지가 공유하는 UI로, 내비게이션 중에도 state를 유지하고 다시 렌더링되지 않는다.

언제 쓰나: 여러 페이지가 공유하는 헤더·사이드바·탭은 해당 세그먼트의 layout으로 올린다. 루트 layout은 필수이며 <html>과 <body>를 포함한다.

구현 요령:

- 페이지: app/blog/page.tsx 에서 export default function Page() { ... }
- 레이아웃은 children을 받는다: export default function BlogLayout({ children }) { return <section>{children}</section>; }
- 동적 세그먼트는 대괄호 폴더로 만든다: app/blog/[slug]/page.tsx
- URL에 영향을 주지 않는 묶음은 Route Group으로 나눈다: app/(marketing)/about/page.tsx

주의할 점:

- 서버 컴포넌트 page에서 searchParams를 쓰면 요청이 있어야 읽을 수 있으므로 동적 렌더링이 된다.
- 레이아웃 최상단에서 동적 params를 await하면 그 레이아웃 전체를 프리렌더링할 수 없다(아래 'PPR' 항목 참고).

예시:

- [Layouts and Pages](https://nextjs.org/docs/app/getting-started/layouts-and-pages)

출처:

- [Layouts and Pages](https://nextjs.org/docs/app/getting-started/layouts-and-pages)
- [Route Groups](https://nextjs.org/docs/app/api-reference/file-conventions/route-groups)

### 서버/클라이언트 컴포넌트 경계 긋기

Drawing the Server and Client Component Boundary

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

App Router에서 컴포넌트는 기본이 서버 컴포넌트이고, state·이벤트 핸들러·브라우저 API·커스텀 훅이 필요한 곳만 'use client'로 클라이언트 컴포넌트가 된다. 'use client'를 붙인 파일이 import하고 직접 렌더링하는 모든 것이 클라이언트 번들에 들어가므로 경계를 잎(leaf) 쪽으로 내릴수록 JS가 줄어든다.

언제 쓰나: 레이아웃 대부분이 정적이고 검색창 하나만 상호작용한다면 검색창 파일에만 'use client'를 붙인다. context provider도 children만 감싸도록 트리 깊숙이 둔다.

구현 요령:

- 상호작용 부분만 클라이언트로: // search.tsx 맨 위 'use client'
- 서버에서 가져온 데이터를 props로 넘긴다: <LikeButton likes={post.likes} />
- 서버 컴포넌트를 클라이언트 컴포넌트의 children 슬롯에 넣는다: <Modal><Cart /></Modal>
- provider는 Client Component로 만들고 layout에서 {children}만 감싼다: <ThemeProvider>{children}</ThemeProvider>
- 'use client'가 없는 서드파티 컴포넌트는 'use client' 파일로 한 번 감싸 다시 export한다.

주의할 점:

- 레이아웃 전체를 'use client'로 표시하면 정적인 부분까지 클라이언트로 보내게 된다.
- 클라이언트 컴포넌트에 넘기는 props는 React가 직렬화할 수 있어야 한다.
- context는 서버 컴포넌트에서 지원되지 않는다.

예시:

- [Server and Client Components — 끼워 넣기 예제](https://nextjs.org/docs/app/getting-started/server-and-client-components)

출처:

- [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components)

### Cache Components와 'use cache'

Cache Components and the 'use cache' Directive

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Next.js 16의 권장 모델(Cache Components)에서는 fetch를 포함한 데이터 조회가 기본으로 캐시되지 않고 요청 때 실행되며, 캐시할 것은 'use cache'로 직접 표시한다. 같은 렌더링 트리 안의 동일한 fetch 요청은 기본으로 메모이제이션되므로 데이터를 쓰는 컴포넌트에서 바로 가져와도 된다.

언제 쓰나: 여러 사용자에게 같아도 되는 데이터·UI에 'use cache'를 붙이고, 요청마다 새로워야 하는 데이터는 캐시하지 않고 Suspense로 감싸 스트리밍한다. Cache Components를 켜지 않은 기존 앱은 별도 문서(Caching, Previous Model)를 따른다.

구현 요령:

- 설정: const nextConfig = { cacheComponents: true, partialPrefetching: true };
- 데이터 단위 캐시: export async function getUsers() { 'use cache'; cacheLife('hours'); return db.query(...); }
- UI 단위 캐시: export default async function Page() { 'use cache'; ... }
- 인자와 바깥 스코프에서 잡은 값이 자동으로 캐시 키가 된다.
- 쿠키·헤더에 따라 달라지는 값은 'use cache: private'를 쓰거나, 런타임 값을 꺼내 캐시 함수의 인자로 넘긴다.

주의할 점:

- 캐시 지시어마다 cacheLife를 함께 쓰라고 권한다. 없으면 암묵적인 default 프로필이 적용된다.
- Math.random(), Date.now() 같은 값은 명시적으로 처리해야 한다. 요청마다 다르게 하려면 connection()을 먼저 부르고 Suspense로 감싼다.
- Next.js 15 이전 글에서 말하는 'fetch 기본 캐시' 설명은 이 모델과 다르다.

예시:

- [Caching — 정적·캐시·스트리밍을 한 페이지에 섞는 예제](https://nextjs.org/docs/app/getting-started/caching)

출처:

- [Caching](https://nextjs.org/docs/app/getting-started/caching)
- [Fetching Data](https://nextjs.org/docs/app/getting-started/fetching-data)

### Partial Prerendering과 정적 셸

Partial Prerendering and the Static Shell

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Cache Components를 켜면 빌드 때 라우트의 정적 부분과 캐시된 부분, Suspense 폴백이 정적 셸(HTML + RSC Payload)로 만들어지고 나머지는 요청 때 스트리밍된다. 이 방식이 Partial Prerendering(PPR)이며 Cache Components의 기본 동작이다.

언제 쓰나: 한 페이지에 정적인 내비게이션·상품 정보와 사용자별 장바구니·추천이 섞인 커머스 페이지처럼, 대부분은 CDN에서 바로 주고 일부만 요청 때 그려야 할 때 맞는다.

구현 요령:

- 비동기 작업을 트리 아래로 내릴수록 정적 셸이 커진다.
- 레이아웃에서 params를 await하지 말고 Promise를 아래로 넘긴다: <SlugHeading params={params} />
- 런타임 API(cookies, headers, searchParams)를 읽는 컴포넌트는 Suspense로 감싼다: <Suspense fallback={…}><UserPrefs /></Suspense>
- 개발 오버레이의 blocking-route 안내가 고칠 곳과 방법(캐시, Suspense로 옮기기)을 알려 준다.

주의할 점:

- Suspense로 감쌌다고 동적 렌더링이 되는 것은 아니다. 동기 작업만 하는 컴포넌트는 프리렌더링 때 끝난다.
- 일부 봇은 스트리밍된 메타데이터를 처리하지 못해 Next.js가 그 경우 셸 없이 동적으로 렌더링한다.

예시:

- [Caching — Maximizing the static shell](https://nextjs.org/docs/app/getting-started/caching)

출처:

- [Caching (Prerendering, Maximizing the static shell)](https://nextjs.org/docs/app/getting-started/caching)

### 재검증: cacheLife·cacheTag·updateTag

Revalidating Cached Data

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

캐시한 데이터를 새로 고치는 방법은 시간 기준(cacheLife)과 요청 기준(cacheTag로 태그를 달고 updateTag·revalidateTag로 무효화) 두 가지다. updateTag는 사용자가 자기 변경을 바로 보게 하고, revalidateTag(tag, 'max')는 오래된 값을 주면서 뒤에서 새로 만든다.

언제 쓰나: 글 수정 직후 작성자가 결과를 바로 봐야 하면 Server Action에서 updateTag를, 약간의 지연이 괜찮은 배경 갱신이나 Route Handler(웹훅)에서는 revalidateTag를 쓴다.

구현 요령:

- 프로필 지정: cacheLife('hours') // default 프로필은 stale 5m, revalidate 15m, expire never
- 태그 달기: 'use cache'; cacheTag('posts');
- 즉시 만료(Server Action 전용): updateTag('posts');
- stale-while-revalidate: revalidateTag('posts', 'max');
- 경로 단위: revalidatePath('/blog');

주의할 점:

- seconds 프로필, revalidate: 0, expire 5분 미만은 '짧은 캐시'로 보고 프리렌더링에서 빠져 동적이 된다.
- refresh()는 클라이언트 라우터만 새로 고치고 태그된 데이터는 재검증하지 않는다.

예시:

- [Revalidating — updateTag와 revalidateTag 비교표](https://nextjs.org/docs/app/getting-started/revalidating)

출처:

- [Revalidating](https://nextjs.org/docs/app/getting-started/revalidating)
- [Mutating Data](https://nextjs.org/docs/app/getting-started/mutating-data)

### Server Actions로 데이터 변경

Mutating Data with Server Actions

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Server Action은 폼 제출과 변경 작업에 쓰는 서버 함수로, 폼의 action이나 버튼의 formAction에 넘기면 자동으로 transition 안에서 실행된다. 액션이 끝나면 갱신된 UI와 데이터를 한 번의 서버 왕복으로 돌려받는다.

언제 쓰나: DB 쓰기, 쿠키 설정, 변경 뒤 리다이렉트가 필요한 작업에 쓴다. 외부 클라이언트가 부르는 공개 API는 Route Handler가 맞다.

구현 요령:

- 파일 단위 정의: // app/actions.ts 맨 위 'use server'; export async function createPost(formData: FormData) { ... }
- 폼 연결: <form action={createPost}><input name="title" /><button type="submit">Create</button></form>
- 대기 상태: const [state, action, pending] = useActionState(createPost, initialState);
- 변경 후 처리: updateTag('posts'); redirect('/posts'); // redirect는 예외를 던지므로 뒤 코드는 실행되지 않는다
- 예상 가능한 오류(검증 실패)는 던지지 말고 반환값으로 돌려준다: return { message: 'Failed to create post' };

주의할 점:

- Server Function은 UI를 거치지 않는 직접 POST 요청으로도 호출된다. 함수마다 인증과 권한을 확인한다.
- 클라이언트는 Server Function을 한 번에 하나씩 보내고 기다리므로 조회용으로 쓰면 느려진다.
- 클라이언트 컴포넌트 안에서는 Server Function을 정의할 수 없고 'use server' 파일에서 import한다.

예시:

- [Forms — Server Actions로 폼 만들기](https://nextjs.org/docs/app/guides/forms)

출처:

- [Mutating Data](https://nextjs.org/docs/app/getting-started/mutating-data)
- [Error Handling](https://nextjs.org/docs/app/getting-started/error-handling)

### Route Handlers

Route Handlers

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Route Handler는 app 디렉터리의 route.ts 파일에서 웹 표준 Request·Response로 HTTP 메서드별 처리기를 만드는 기능이다. 레이아웃이나 클라이언트 내비게이션에 참여하지 않는 가장 낮은 수준의 라우팅 수단이다.

언제 쓰나: 웹훅 수신, 모바일 앱·외부 서비스용 API, 파일 다운로드처럼 HTML이 아닌 응답이 필요할 때 쓴다. 자기 앱 UI의 폼 변경은 Server Action이 더 간단하다.

구현 요령:

- export async function GET(request: Request) { return Response.json({ ok: true }); }
- 지원 메서드: GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS
- API 경로는 페이지와 다른 세그먼트에 둔다: app/api/route.ts
- Cache Components에서 GET 결과를 캐시하려면 'use cache'를 헬퍼 함수로 빼서 부른다.

주의할 점:

- 같은 세그먼트에 page.js와 route.js를 함께 둘 수 없다.
- GET 외 메서드는 캐시되지 않는다. 같은 파일의 GET이 캐시돼도 마찬가지다.
- 'use cache'는 Route Handler 본문에 직접 쓸 수 없다.

예시:

- [Route Handlers](https://nextjs.org/docs/app/getting-started/route-handlers)

출처:

- [Route Handlers](https://nextjs.org/docs/app/getting-started/route-handlers)

### Proxy (구 Middleware)

Proxy (formerly Middleware)

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Next.js 16부터 Middleware의 이름이 Proxy로 바뀌었고 기능은 같다. 요청이 끝나기 전에 실행되어 리라이트, 리다이렉트, 헤더 수정, 직접 응답을 할 수 있다.

언제 쓰나: A/B 테스트용 리라이트, 요청 속성에 따른 리다이렉트, 일부 경로의 헤더 수정에 쓴다. 단순 리다이렉트는 next.config의 redirects를 먼저 쓴다.

구현 요령:

- 프로젝트 루트(또는 src)에 proxy.ts 하나: export function proxy(request: NextRequest) { return NextResponse.redirect(new URL('/home', request.url)); }
- 실행 경로 제한: export const config = { matcher: '/about/:path*' };
- 파일은 하나지만 로직은 모듈로 나눠 import한다.

주의할 점:

- 느린 데이터 조회용이 아니다. 권한 기반 리다이렉트 같은 낙관적 확인에만 쓰고, 실제 권한 확인은 데이터 접근 계층에서 다시 한다.
- 'use cache', 'use server' 지시어와 fetch의 cache·next.revalidate 옵션은 Proxy에서 효과가 없다.

예시:

- [Proxy](https://nextjs.org/docs/app/getting-started/proxy)

출처:

- [Proxy](https://nextjs.org/docs/app/getting-started/proxy)

### 병렬 라우트와 인터셉트 라우트

Parallel and Intercepting Routes

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

병렬 라우트는 @folder 슬롯으로 한 레이아웃에 여러 페이지를 동시에 렌더링하고, 인터셉트 라우트는 (.)·(..) 규약으로 다른 경로를 현재 레이아웃 안에 띄우면서 URL만 바꾼다. 둘을 함께 쓰면 공유 가능한 URL을 가진 모달을 만든다.

언제 쓰나: 대시보드의 독립된 패널, 조건부 라우트(권한별 화면), 피드에서 사진을 모달로 열되 새로고침하면 전체 페이지로 보여 줘야 하는 경우에 쓴다.

구현 요령:

- 슬롯 정의: app/@analytics/page.tsx, app/@team/page.tsx → layout({ children, analytics, team })
- 슬롯이 URL과 맞지 않을 때를 위한 대체 화면: app/@analytics/default.tsx
- 같은 레벨 가로채기: app/feed/(.)photo/[id]/page.tsx
- 모달 슬롯: app/@modal/(..)photo/[id]/page.tsx // @modal은 세그먼트가 아니므로 (..) 기준에서 빠진다

주의할 점:

- 새로고침(하드 내비게이션) 때 URL과 맞지 않는 슬롯은 default.js가 없으면 404가 된다. children도 암묵적 슬롯이라 default.js가 필요할 수 있다.
- 조건부 라우트에서 두 슬롯은 레이아웃이 어느 쪽을 반환하든 서버에서 모두 렌더링되고 데이터 조회도 실행된다.

예시:

- [Parallel Routes — Modals 예제](https://nextjs.org/docs/app/api-reference/file-conventions/parallel-routes)
- [Intercepting Routes](https://nextjs.org/docs/app/api-reference/file-conventions/intercepting-routes)

출처:

- [Parallel Routes](https://nextjs.org/docs/app/api-reference/file-conventions/parallel-routes)
- [Intercepting Routes](https://nextjs.org/docs/app/api-reference/file-conventions/intercepting-routes)

### 스트리밍: loading.js와 Suspense

Streaming with loading.js and Suspense

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

느린 데이터 요청이 있으면 라우트 전체가 그 요청을 기다리므로, 페이지를 조각으로 나눠 준비된 것부터 보낸다. loading.js는 같은 폴더의 page 전체를 Suspense로 감싸고, <Suspense>는 컴포넌트 단위로 더 잘게 스트리밍한다.

언제 쓰나: 세그먼트 단위로 바로 보여 줄 로딩 화면이 필요하면 loading.js를, 일부 컴포넌트만 늦게 와도 되면 그 데이터 접근 가까이에 <Suspense>를 둔다.

구현 요령:

- 세그먼트 로딩 UI: app/blog/loading.tsx 에서 export default function Loading() { return <Skeleton />; }
- 컴포넌트 단위: <Suspense fallback={<BlogListSkeleton />}><BlogList /></Suspense>
- 로딩 화면은 무엇이 오고 있는지 알 수 있게 의미 있게(스켈레톤, 표지 이미지) 만든다.

주의할 점:

- layout이 쿠키·헤더·캐시되지 않은 fetch에 접근하면 같은 세그먼트의 loading.js로 대체되지 않고 내비게이션을 막는다. 그 접근을 Suspense로 감싸거나 page로 옮긴다.
- 봇과 크롤러에는 스트리밍하지 않고 완성된 페이지를 보낸다.

예시:

- [loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)

출처:

- [Fetching Data (Streaming)](https://nextjs.org/docs/app/getting-started/fetching-data)
- [loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)

### 에러 처리: 예상된 오류와 error.js

Error Handling: Expected Errors and error.js

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Next.js는 오류를 정상 동작 중 생길 수 있는 예상된 오류와 버그인 예상 못 한 예외로 나눈다. 예상된 오류는 반환값으로 다뤄 UI에 보여 주고, 예외는 던져서 가장 가까운 error.js 바운더리가 잡게 한다.

언제 쓰나: 폼 검증 실패·요청 실패는 useActionState의 state로, 없는 리소스는 notFound()와 not-found.js로, 버그성 예외는 세그먼트별 error.tsx와 루트의 global-error.tsx로 처리한다.

구현 요령:

- 예상된 오류 반환: if (!res.ok) return { message: 'Failed to create post' };
- 세그먼트 바운더리: app/dashboard/error.tsx // 'use client' 컴포넌트를 export
- 없는 데이터: if (!post) notFound();
- 컴포넌트 단위 복구는 catchError 함수로 만든 바운더리로 감싼다.

주의할 점:

- Server Function의 예상된 오류를 try/catch와 throw로 다루지 않는다. 반환값으로 모델링한다.
- error.js는 이벤트 핸들러와 비동기 코드의 오류를 잡지 않는다. 직접 잡아 state에 담는다.

예시:

- [Error Handling](https://nextjs.org/docs/app/getting-started/error-handling)

출처:

- [Error Handling](https://nextjs.org/docs/app/getting-started/error-handling)

### 이미지·폰트 최적화

Image and Font Optimization

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

next/image의 <Image>는 기기별 크기 조정과 WebP 같은 최신 형식 제공, 레이아웃 이동 방지, 뷰포트 진입 시 지연 로딩을 해 준다. next/font는 Google Fonts를 포함한 폰트 파일을 배포 도메인에서 직접 호스팅해 레이아웃 이동 없이 불러온다.

언제 쓰나: 콘텐츠 이미지는 거의 모두 <Image>로, 사이트 전체 폰트는 루트 레이아웃에서 next/font로 불러온다.

구현 요령:

- 정적 import로 크기 자동 추출: import profile from './profile.png'; <Image src={profile} alt="Picture of the author" />
- 원격 이미지는 src에 URL을 주고 next.config의 remotePatterns로 허용 도메인을 정한다.
- 폰트: const inter = Inter({ subsets: ['latin'] }); <html className={inter.className}>
- 가능하면 가변 폰트를 쓰고, 아니면 weight를 지정한다.

주의할 점:

- 동적 import()로 이미지 경로를 만들 때 접두사에 맞는 모든 파일이 번들에 들어가므로 경로를 최대한 구체적으로 쓴다.
- 폰트는 사용한 컴포넌트에만 적용된다. 앱 전체에 적용하려면 루트 레이아웃에 둔다.

예시:

- [Image Optimization](https://nextjs.org/docs/app/getting-started/images)
- [Font Optimization](https://nextjs.org/docs/app/getting-started/fonts)

출처:

- [Image Optimization](https://nextjs.org/docs/app/getting-started/images)
- [Font Optimization](https://nextjs.org/docs/app/getting-started/fonts)

### 환경 변수와 비밀 값 경계

Environment Variables and the Secret Boundary

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

NEXT_PUBLIC_ 접두사가 없는 환경 변수는 Node.js 환경에서만 읽히고 브라우저로 가지 않는다. NEXT_PUBLIC_ 변수는 next build 때 JS 번들에 값이 그대로 박히므로 빌드 뒤에는 바뀌지 않는다.

언제 쓰나: API 키·DB 비밀번호는 접두사 없이 서버 코드에서만 읽고, 분석 ID처럼 공개돼도 되는 값만 NEXT_PUBLIC_으로 둔다.

구현 요령:

- 공개 값: NEXT_PUBLIC_ANALYTICS_ID=abcdefghijk → setupAnalyticsService(process.env.NEXT_PUBLIC_ANALYTICS_ID)
- 서버 전용 모듈 표시: import 'server-only';
- process.env는 데이터 접근 계층(DAL)에서만 읽게 모은다.
- 실행 환경마다 다른 공개 값이 필요하면 빌드 상수 대신 런타임에 값을 주는 API를 만든다.

주의할 점:

- Docker 이미지 하나를 여러 환경에 배포하면 NEXT_PUBLIC_ 값은 빌드한 환경의 값으로 고정된다.
- process.env[name] 같은 동적 조회는 인라인되지 않는다.
- .env 파일은 커밋하지 않는다(create-next-app 기본 .gitignore에 들어 있다).

예시:

- [Environment Variables](https://nextjs.org/docs/app/guides/environment-variables)

출처:

- [How to use environment variables in Next.js](https://nextjs.org/docs/app/guides/environment-variables)

### 데이터 접근 계층(DAL)

Data Access Layer

분류: Next.js 16.4 문서 기준 (doc-version 16.4.6, Cache Components 모델)

Next.js 보안 가이드는 새 프로젝트에 데이터를 언제 어떻게 가져올지 통제하는 내부 라이브러리인 데이터 접근 계층(DAL)을 두라고 권한다. DAL은 서버에서만 실행되고, 권한을 확인하며, 필요한 필드만 담은 DTO를 돌려준다.

언제 쓰나: 서버 컴포넌트와 Server Action이 DB에 직접 접근할 수 있는 구조에서, 권한 확인 누락과 민감 필드 노출을 한곳에서 막고 싶을 때 쓴다. 기존 REST·GraphQL API가 있으면 그 API를 계속 부르는 Zero Trust 방식도 가능하다.

구현 요령:

- DAL 모듈 맨 위: import 'server-only';
- 조회 함수에서 권한 확인 후 최소 필드만 반환: export async function getProfileDTO(slug) { const user = await getCurrentUser(); ... return { username: canSeeUsername(user) ? data.username : null }; }
- 한 프로젝트에서는 데이터 조회 방식 하나를 골라 섞지 않는다.
- 실수로 객체가 클라이언트로 넘어가지 않게 experimental_taintObjectReference로 표시할 수 있다.

주의할 점:

- 컴포넌트에서 DB를 직접 조회하는 방식은 프로토타입·학습용이다. 그 경우 클라이언트 컴포넌트로 넘기기 전에 데이터를 걸러야 한다.
- Proxy의 낙관적 확인만 믿고 DAL의 권한 확인을 빼면 안 된다.

예시:

- [Data Security — Data Access Layer 예제](https://nextjs.org/docs/app/guides/data-security)

출처:

- [How to think about data security in Next.js](https://nextjs.org/docs/app/guides/data-security)


## Remix·React Router (9개)

### loader와 clientLoader

Data Loading with loader and clientLoader

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

프레임워크 모드의 라우트 모듈은 loader(서버)나 clientLoader(브라우저)에서 데이터를 가져와 loaderData prop으로 컴포넌트에 준다. loader 코드는 클라이언트 번들에서 빠지므로 서버 전용 API를 안전하게 쓸 수 있다.

언제 쓰나: SSR 페이지 데이터는 loader로, 브라우저에서만 가져올 데이터나 클라이언트 캐시를 거쳐야 하는 경우는 clientLoader로, 빌드 때 만들 페이지는 프리렌더링 설정과 loader로 처리한다.

구현 요령:

- export async function loader({ params }: Route.LoaderArgs) { return await db.getProduct(params.pid); }
- export default function Product({ loaderData }: Route.ComponentProps) { return <h1>{loaderData.name}</h1>; }
- 브라우저 전용: export async function clientLoader({ params }) { const res = await fetch(`/api/products/${params.pid}`); return res.json(); }
- 하이드레이션 때도 clientLoader를 실행하려면 clientLoader.hydrate = true as const; 와 HydrateFallback을 둔다.

주의할 점:

- 매칭된 loader는 병렬로 실행되고 개별로도 호출되므로 부모 loader에서 한 인증 확인이 자식 loader를 보호하지 않는다. 보호가 필요한 loader·action마다 확인하거나 서버 미들웨어로 막는다.
- loader는 React가 서버 컴포넌트 props로 허용하는 직렬화 가능한 타입(Promise, Map, Set, Date 등)을 돌려준다.

예시:

- [Data Loading](https://reactrouter.com/start/framework/data-loading)

출처:

- [Data Loading](https://reactrouter.com/start/framework/data-loading)

### action과 자동 재검증

Actions and Automatic Revalidation

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

데이터 변경은 라우트의 action에서 하고, action이 끝나면 페이지의 모든 loader 데이터가 자동으로 재검증되어 별도 코드 없이 UI가 서버와 맞춰진다. action은 서버에서만, clientAction은 브라우저에서만 실행된다.

언제 쓰나: 생성·수정·삭제 같은 변경 작업 전반에 쓴다. 재검증 비용이 큰 라우트는 shouldRevalidate나 defaultShouldRevalidate로 범위를 줄인다.

구현 요령:

- export async function action({ request }: Route.ActionArgs) { const formData = await request.formData(); return await db.updateProject(formData); }
- 선언적 호출: <Form method="post" action="/projects/123">...</Form>
- 명령형 호출: const submit = useSubmit(); submit(formData, { method: 'post' });
- 내비게이션 없이 호출: <fetcher.Form method="post">...</fetcher.Form>
- 검증 오류는 400으로 돌려준다: return data({ errors }, { status: 400 });

주의할 점:

- 2xx가 아닌 상태 코드를 돌려주면 재검증 동작이 달라진다. 검증 실패는 400으로 돌려 UI에서 fetcher.data나 actionData로 보여 준다.
- <Form>과 useSubmit은 내비게이션을 일으켜 브라우저 기록에 항목을 추가한다.

예시:

- [Actions](https://reactrouter.com/start/framework/actions)
- [Form Validation](https://reactrouter.com/how-to/form-validation)

출처:

- [Actions](https://reactrouter.com/start/framework/actions)
- [Form Validation](https://reactrouter.com/how-to/form-validation)

### 중첩 라우트와 레이아웃 라우트

Nested Routes and Layout Routes

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

자식 라우트는 부모 라우트 컴포넌트의 <Outlet />에 렌더링된다. layout()으로 만든 레이아웃 라우트는 URL 세그먼트를 더하지 않고 중첩만 만들고, index 라우트는 부모 URL에서 기본 자식으로 렌더링된다.

언제 쓰나: 화면을 URL 계층에 맞춰 나누고 공유 UI(마케팅 레이아웃, 프로젝트 레이아웃)를 한 번만 정의할 때 쓴다. 라우트마다 loader·action·ErrorBoundary를 따로 둘 수 있어 데이터와 오류도 계층별로 나뉜다.

구현 요령:

- 라우트 설정(app/routes.ts): layout('./marketing/layout.tsx', [index('./marketing/home.tsx'), route('contact', './marketing/contact.tsx')])
- 부모 컴포넌트: import { Outlet } from 'react-router'; return <main><Outlet /></main>;
- 경로 접두사 묶기: ...prefix('projects', [index('./projects/home.tsx')])

주의할 점:

- 레이아웃 라우트는 URL에 아무것도 더하지 않으므로, URL 구조와 레이아웃 구조를 같은 것으로 착각하지 않는다.

예시:

- [Routing](https://reactrouter.com/start/framework/routing)

출처:

- [Routing](https://reactrouter.com/start/framework/routing)

### Form 대 fetcher 고르기

Form vs. Fetcher

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

React Router 문서는 변경 API를 고르는 첫 기준으로 'URL이 바뀌어야 하는가'를 든다. 새 레코드를 만들고 그 페이지로 가거나 상세 페이지에서 삭제하는 경우는 <Form>과 useNavigation을, 목록 안에서 한 필드를 고치거나 콤보박스 데이터를 불러오는 경우는 useFetcher를 쓴다.

언제 쓰나: 뒤로 가기 버튼이 이전 화면으로 돌아가야 하는 맥락 전환이면 Form, 현재 화면에 머무는 작은 상호작용이면 fetcher를 쓴다. fetcher는 각자 독립된 state를 가져 여러 개가 동시에 동작한다.

구현 요령:

- 내비게이션 쪽: <Form method="post">, 결과는 actionData prop, 진행 상태는 useNavigation().state
- fetcher 쪽: const fetcher = useFetcher(); <fetcher.Form method="post" action="/todos">
- fetcher 상태와 데이터: fetcher.state, fetcher.data, fetcher.formData
- 입력하면서 검색: onChange={(e) => fetcher.submit(e.currentTarget.form)}

주의할 점:

- 목록 항목 삭제처럼 화면에 머물러야 할 작업을 <Form>으로 하면 불필요한 기록 항목이 생긴다.

예시:

- [Using Fetchers — 콤보박스와 낙관적 UI](https://reactrouter.com/how-to/fetchers)

출처:

- [Form vs. fetcher](https://reactrouter.com/explanation/form-vs-fetcher)
- [Using Fetchers](https://reactrouter.com/how-to/fetchers)

### 점진적 향상

Progressive Enhancement

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

프레임워크 모드는 기본이 SSR이어서 <Link>는 <a href>로, <Form>은 일반 HTML 폼으로 렌더링되고 JS가 로드되면 클라이언트 라우팅과 제출 처리로 바뀐다. 문서는 '모든 사용자는 JS가 로드되기 전까지 JS가 꺼진 상태'라는 말로 이 접근을 설명한다.

언제 쓰나: 느린 네트워크, JS 로딩 실패, 첫 로딩 중 상호작용에서도 기능이 동작해야 하는 폼·링크 중심 화면에 맞는다.

구현 요령:

- 링크: <Link to="/account">Account</Link> // JS 전에는 <a href="/account">
- 폼: <Form method="post" action="/add-to-cart"><button name="productId" value="123">Add</button></Form>
- JS가 로드된 뒤에만 쓰는 대기 UI를 같은 코드에 덧붙인다: const navigation = useNavigation();
- URL과 HTML 기능에 기대면 클라이언트 state 관리가 줄어든다.

주의할 점:

- onClick 핸들러에만 기능을 넣으면 JS 로드 전에는 동작하지 않는다.

예시:

- [Progressive Enhancement](https://reactrouter.com/explanation/progressive-enhancement)

출처:

- [Progressive Enhancement](https://reactrouter.com/explanation/progressive-enhancement)

### 대기 UI와 낙관적 UI

Pending and Optimistic UI

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

내비게이션이나 action 제출 직후 UI는 바로 대기 상태나 낙관적 상태로 반응해야 하고, 이것은 애플리케이션 코드가 맡는다. useNavigation으로 전역 대기 상태를, fetcher.formData로 서버 응답 전의 다음 상태를 그린다.

언제 쓰나: 다음 페이지 loader를 기다리는 동안의 전역 표시, 버튼별 진행 표시, 할 일 완료 체크처럼 폼 내용만으로 결과를 알 수 있는 변경에 쓴다.

구현 요령:

- 전역: const navigation = useNavigation(); const isNavigating = Boolean(navigation.location);
- 버튼별: const busy = fetcher.state !== 'idle';
- 낙관적 값: const title = fetcher.formData ? fetcher.formData.get('title') : loaderData.title;
- 링크 활성·대기 표시: <NavLink to="/home">{({ isPending }) => <span>Home {isPending && <Spinner />}</span>}</NavLink>

주의할 점:

- 서버 응답으로만 알 수 있는 값(생성된 ID 등)을 낙관적으로 꾸며 내지 않는다.

예시:

- [Pending UI](https://reactrouter.com/start/framework/pending-ui)

출처:

- [Pending UI](https://reactrouter.com/start/framework/pending-ui)
- [Using Fetchers (Optimistic UI)](https://reactrouter.com/how-to/fetchers)

### 미들웨어와 context

Middleware

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

미들웨어는 매칭된 경로의 Response를 만들기 전후에 실행되는 코드로, 부모에서 자식 방향으로 내려갔다 다시 올라오는 체인을 이룬다. 인증, 로깅, 오류 처리, 데이터 전처리를 loader마다 반복하지 않고 공통으로 처리한다.

언제 쓰나: 보호 구역 전체의 세션 확인, 요청 시간 기록, 캐시 헤더 설정에 쓴다. 서버 미들웨어는 문서 요청과 .data 요청에, 클라이언트 미들웨어는 모든 클라이언트 내비게이션에 실행된다.

구현 요령:

- 타입 있는 context: const userContext = createContext<User | null>(null);
- 라우트에서 내보내기: export const middleware: Route.MiddlewareFunction[] = [authMiddleware];
- 미들웨어 안에서 값 설정: context.set(userContext, user);
- loader에서 읽기: const user = context.get(userContext);

주의할 점:

- 하이드레이션 뒤에는 loader가 없는 클라이언트 내비게이션에서 서버 미들웨어가 실행되지 않는다. 매 내비게이션마다 필요하면 따로 설정한다.
- 서버 미들웨어에서 Response 본문을 건드리지 않는다. 상태와 헤더 읽기, 헤더 설정만 한다.

예시:

- [Middleware](https://reactrouter.com/how-to/middleware)

출처:

- [Middleware](https://reactrouter.com/how-to/middleware)
- [Data Loading (Authentication and Authorization)](https://reactrouter.com/start/framework/data-loading)

### 에러 바운더리와 throw data

Route Error Boundaries

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

라우트 모듈은 loader, action, 컴포넌트, meta 등에서 난 오류를 자동으로 잡아 가장 가까운 ErrorBoundary를 렌더링한다. 모든 앱은 최소한 루트 에러 바운더리를 두어야 한다.

언제 쓰나: 버그성 오류 표시와, loader가 렌더링에 필요한 데이터를 찾지 못한 404 같은 경우에 쓴다. 폼 검증 오류 표시와 오류 보고에는 쓰지 않는다.

구현 요령:

- 루트 바운더리: export function ErrorBoundary({ error }: Route.ErrorBoundaryProps) { if (isRouteErrorResponse(error)) { return <h1>{error.status} {error.statusText}</h1>; } ... }
- 의도적 404: throw data('Record Not Found', { status: 404 });
- 중첩 라우트마다 ErrorBoundary를 두면 오류가 난 영역만 대체된다.

주의할 점:

- 에러 바운더리를 렌더링시키려고 일부러 오류를 던지는 제어 흐름은 권하지 않는다(404 같은 예외는 throw data).
- 검증 오류는 action에서 반환하고 컴포넌트에서 보여 준다.

예시:

- [Error Boundaries](https://reactrouter.com/how-to/error-boundary)

출처:

- [Error Boundaries](https://reactrouter.com/how-to/error-boundary)

### 상태를 URL·쿠키·서버에 두기

State Management in React Router

분류: React Router 8 문서 기준 (프레임워크 모드, npm 최신 8.5.2)

React Router 문서는 React 앱의 '상태 관리' 대부분이 서버 데이터를 클라이언트에 캐시하는 일이라고 보고, loader·action·폼과 자동 재검증이 그 일을 대신한다고 설명한다. 그래서 네트워크 관련 상태를 React state로 따로 들고 있으면 안티패턴이 되기 쉽다.

언제 쓰나: loader 데이터, 제출 대기 상태, 내비게이션 상태를 직접 state로 관리하고 있을 때 걷어낸다. 목록·상세 보기 전환 같은 값은 URL 검색 파라미터에, 사이드바 열림 같은 영속 UI 상태는 쿠키에 두는 것을 검토한다.

구현 요령:

- 네트워크 상태는 라우터 것을 쓴다: useNavigation(), useFetcher(), loaderData, actionData
- 검색 파라미터를 HTML 폼으로 바꾼다: <Form><button name="view" value="list">List</button></Form>
- 브라우저 캐시는 loader 응답의 Cache-Control 헤더로 활용한다.

주의할 점:

- useState와 URL을 Effect로 동기화하면 두 곳의 값이 서로 달라질 수 있다. URL을 직접 읽고 쓴다.
- Redux·TanStack Query가 필요한 경우가 아예 없다는 뜻은 아니다. 문서도 '특정 상황에선 정당하다'고 적는다.

예시:

- [State Management](https://reactrouter.com/explanation/state-management)

출처:

- [State Management](https://reactrouter.com/explanation/state-management)
- [Practical React Query (TkDodo) — 클라이언트 상태와 서버 상태](https://tkdodo.eu/blog/practical-react-query)


## Vue (12개)

### Composition API와 컴포저블

Composables

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

컴포저블은 Composition API로 상태가 있는 로직을 감싸 재사용하는 함수다. 믹스인과 달리 어떤 값이 어디서 왔는지 드러나고, 컴포저블을 부르는 컴포넌트마다 독립된 state를 가진다.

언제 쓰나: 마우스 위치 추적, 비동기 데이터 상태, 이벤트 리스너 등록처럼 여러 컴포넌트가 반복하는 로직을 뽑을 때, 그리고 큰 컴포넌트의 코드를 관심사별로 나눌 때 쓴다. 컴포넌트 간 공유 state가 필요하면 상태 관리(Pinia)를 쓴다.

구현 요령:

- 이름은 use로 시작하는 camelCase: export function useMouse() { const x = ref(0); ... return { x, y } }
- ref·getter 인자도 받게 toValue로 풀어 쓴다: watchEffect(() => { fetch(toValue(url)) })
- 여러 ref를 담은 평범한 객체를 반환해 구조 분해해도 반응성이 유지되게 한다: const { x, y } = useMouse()
- 부수 효과는 onUnmounted에서 정리하고, SSR에서는 DOM 관련 작업을 onMounted에 둔다.
- <script setup>이나 setup()에서 동기적으로 호출한다.

주의할 점:

- reactive 객체를 반환하면 컴포넌트에서 구조 분해할 때 반응성이 끊긴다.
- await 뒤에 컴포저블을 부르면 활성 컴포넌트 인스턴스를 잃는다. 예외는 <script setup>으로, 컴파일러가 await 뒤 컨텍스트를 복원한다.

예시:

- [Composables — 마우스 추적, 비동기 상태 예제](https://vuejs.org/guide/reusability/composables)

출처:

- [Composables](https://vuejs.org/guide/reusability/composables)
- [Composition API FAQ](https://vuejs.org/guide/extras/composition-api-faq)

### ref 대 reactive

ref() vs. reactive()

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

reactive()는 객체 타입만 담을 수 있고, 객체 전체를 바꾸거나 속성을 구조 분해하면 반응성이 끊긴다. 이런 제약 때문에 Vue 문서는 반응형 state를 선언하는 기본 API로 ref()를 권한다.

언제 쓰나: 원시 값과 교체될 수 있는 객체는 ref로 선언한다. 한 번 만들고 속성만 바꾸는 묶음 객체에는 reactive도 쓸 수 있지만, 일관성을 위해 ref를 기본으로 둔다.

구현 요령:

- const count = ref(0); count.value++
- 템플릿 최상위 ref는 자동으로 풀린다: <button @click="count++">{{ count }}</button>
- 깊은 반응성이 기본이다: const obj = ref({ nested: { count: 0 } }); obj.value.nested.count++
- DOM 갱신 뒤를 기다리려면: await nextTick()

주의할 점:

- let state = reactive({ count: 0 }); state = reactive({ count: 1 })처럼 바꾸면 처음 참조와 연결이 끊긴다.
- const { count } = state 또는 함수 인자로 state.count를 넘기면 원시 값만 복사되어 반응성이 사라진다.
- 배열·Map 안의 ref는 자동으로 풀리지 않는다(.value 필요).

예시:

- [Reactivity Fundamentals](https://vuejs.org/guide/essentials/reactivity-fundamentals)

출처:

- [Reactivity Fundamentals (Limitations of reactive())](https://vuejs.org/guide/essentials/reactivity-fundamentals)

### props 구조 분해와 반응성

Reactive Props Destructure

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

Vue 반응성은 속성 접근으로 의존성을 추적하므로, 3.5 전에는 defineProps 결과를 구조 분해하면 반응성이 끊겼다. 3.5부터 <script setup>에서 구조 분해한 props는 컴파일러가 props.foo 접근으로 바꿔 반응성을 유지하고, 기본값도 구조 분해 문법으로 줄 수 있다.

언제 쓰나: Vue 3.5 이상 <script setup>에서는 구조 분해를 써도 된다. 구조 분해한 prop을 함수나 watch에 넘길 때만 getter로 감싸야 한다.

구현 요령:

- const { foo = 'hello' } = defineProps<{ foo?: string }>()
- watch에 넘길 때는 getter로: watch(() => foo, (v) => { ... })
- 컴포저블에 넘길 때도 getter로: useComposable(() => foo)

주의할 점:

- watch(foo, ...)처럼 구조 분해한 값을 그대로 넘기면 값 하나만 넘어가 변경을 추적하지 못한다(컴파일러가 이런 경우를 잡아 경고한다).
- 3.5 미만 버전 프로젝트에서 같은 코드를 쓰면 한 번만 실행되는 버그가 생긴다.

예시:

- [Props — Reactive Props Destructure](https://vuejs.org/guide/components/props)

출처:

- [Props](https://vuejs.org/guide/components/props)
- [<script setup> — Reactive Props Destructure](https://vuejs.org/api/sfc-script-setup)

### props는 아래로, 이벤트는 위로

One-Way Data Flow: Props Down, Events Up

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

모든 props는 부모에서 자식으로만 흐르는 단방향 바인딩이라 자식이 props를 바꾸면 Vue가 경고한다. 자식은 emit으로 이벤트를 올려 보내고 부모가 자기 state를 바꾼다.

언제 쓰나: 모든 부모-자식 통신의 기본값이다. 컴포넌트 이벤트는 버블링되지 않으므로 형제나 먼 컴포넌트 사이에는 provide/inject나 상태 관리를 쓴다.

구현 요령:

- props 선언: const props = defineProps<{ title: string }>()
- 이벤트 선언과 발생: const emit = defineEmits<{ change: [id: number] }>(); emit('change', 1)
- 부모에서 수신: <BlogPost @change="onChange" />
- prop을 초깃값으로만 쓰려면 로컬 ref로 복사: const counter = ref(props.initialCounter)
- prop을 가공해 쓰려면 computed: const normalizedSize = computed(() => props.size.trim().toLowerCase())

주의할 점:

- props.foo = 'bar'는 읽기 전용 경고를 낸다.
- 객체·배열 prop의 내부를 자식이 바꾸는 것은 막히지 않지만 데이터 흐름을 추적하기 어려워진다. 부모에 이벤트를 보내 바꾸게 한다.
- emits에 click 같은 네이티브 이벤트 이름을 선언하면 그 컴포넌트에서는 네이티브 click을 더 이상 듣지 않는다.

예시:

- [Props — One-Way Data Flow](https://vuejs.org/guide/components/props)
- [Component Events](https://vuejs.org/guide/components/events)

출처:

- [Props](https://vuejs.org/guide/components/props)
- [Component Events](https://vuejs.org/guide/components/events)

### 컴포넌트 v-model과 defineModel

Component v-model with defineModel

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

컴포넌트의 v-model은 modelValue prop과 update:modelValue 이벤트 쌍의 줄임 문법이며, defineModel()은 이 쌍을 하나의 ref로 선언하게 해 준다. 인자를 붙여 한 컴포넌트에 v-model을 여러 개 둘 수 있다.

언제 쓰나: 입력 컴포넌트, 토글, 날짜 선택기처럼 부모와 값을 양방향으로 맞춰야 하는 폼 컴포넌트에 쓴다.

구현 요령:

- 자식: const model = defineModel(); <input v-model="model" />
- 인자: const title = defineModel('title'); 부모에서 <MyComponent v-model:title="bookTitle" />
- 여러 개: <UserName v-model:first-name="first" v-model:last-name="last" />
- 수식어 처리: const [model, modifiers] = defineModel({ set(value) { return modifiers.capitalize ? ... : value } })

주의할 점:

- defineModel에 default를 주고 부모가 값을 넘기지 않으면 부모 ref는 undefined인데 자식은 기본값 1을 가져 부모와 자식의 값이 서로 달라진다.
- 객체·배열 기본값은 함수로 감싸야 인스턴스끼리 공유되지 않는다.

예시:

- [Component v-model](https://vuejs.org/guide/components/v-model)

출처:

- [Component v-model](https://vuejs.org/guide/components/v-model)

### provide/inject

Provide / Inject

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

provide/inject는 조상 컴포넌트가 깊이와 상관없이 후손에게 값을 주는 의존성 주입 수단으로, prop drilling을 없앤다. 반응형 값을 제공할 때는 변경 로직을 제공자 쪽에 두라고 권한다.

언제 쓰나: 테마, 현재 사용자, 폼 그룹과 필드처럼 한 서브트리 안에서 공유하는 값에 쓴다. 앱 전체 상태는 Pinia가 낫다.

구현 요령:

- 제공: provide('location', { location, updateLocation })
- 주입: const { location, updateLocation } = inject('location')
- 기본값: const value = inject('message', 'default value')
- 후손이 바꾸지 못하게: provide('read-only-count', readonly(count))
- 이름 충돌을 피하려면 Symbol 키를 별도 파일에서 export한다: export const myInjectionKey = Symbol()

주의할 점:

- 후손 컴포넌트가 주입받은 state를 직접 바꾸면 변경 지점이 흩어진다. 변경 함수를 함께 제공한다.
- 문자열 키를 많이 쓰는 대형 앱이나 라이브러리에서는 키 충돌이 생긴다.

예시:

- [Provide / Inject](https://vuejs.org/guide/components/provide-inject)

출처:

- [Provide / Inject](https://vuejs.org/guide/components/provide-inject)

### 슬롯 패턴

Slots, Scoped Slots and Renderless Components

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

슬롯은 부모가 자식의 정해진 자리에 템플릿 조각을 넣게 하는 수단이다. 스코프 슬롯은 자식의 데이터를 슬롯 props로 부모에게 넘겨, 로직은 자식이 갖고 마크업은 부모가 정하는 구조(렌더리스 컴포넌트)를 만든다.

언제 쓰나: 카드·레이아웃처럼 틀만 정하는 컴포넌트, 항목 렌더링을 사용자가 정하는 목록(Fancy List), 동작만 제공하는 렌더리스 컴포넌트에 쓴다. 로직 재사용만 목적이라면 컴포저블이 더 가볍다.

구현 요령:

- 기본·대체 내용: <slot>Submit</slot>
- 이름 있는 슬롯: <template #header><h1>Title</h1></template>
- 스코프 슬롯: 자식 <slot :item="item" /> / 부모 <template #default="{ item }">{{ item.name }}</template>
- 슬롯 유무로 조건부 렌더링: <div v-if="$slots.footer"><slot name="footer" /></div>

주의할 점:

- 슬롯 내용은 부모의 렌더링 범위에 속해서 자식의 <style scoped>가 적용되지 않는다. 부모에서 꾸미거나 자식에서 :deep()을 쓴다.
- 렌더리스 컴포넌트는 인스턴스를 더 만들므로, 같은 일을 컴포저블로 할 수 있으면 그쪽이 낫다.

예시:

- [Slots — Fancy List 예제](https://vuejs.org/guide/components/slots)

출처:

- [Slots](https://vuejs.org/guide/components/slots)

### <script setup>

<script setup>

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

<script setup>은 SFC에서 Composition API를 쓰는 컴파일 타임 문법으로, 최상위 바인딩이 그대로 템플릿에 노출되고 defineProps·defineEmits·defineModel 같은 매크로를 import 없이 쓴다. Vue 문서의 예제도 대부분 이 문법을 기준으로 한다.

언제 쓰나: 새 SFC는 기본으로 <script setup>을 쓴다. Vapor 모드도 <script setup>에서만 켤 수 있다.

구현 요령:

- <script setup lang="ts"> const msg = ref('Hello') </script> <template>{{ msg }}</template>
- 타입 기반 props: const props = defineProps<{ foo: string; bar?: number }>()
- 부모가 ref로 접근할 공개 API는 명시한다: defineExpose({ open })
- 최상위 await는 Suspense와 함께 써야 한다(Suspense는 아직 실험 기능).

주의할 점:

- defineProps() 인자 안에서는 <script setup>에 선언한 다른 변수를 참조할 수 없다(컴파일 때 바깥 스코프로 옮겨진다).
- withDefaults에서 객체·배열 기본값은 함수로 감싼다.

예시:

- [<script setup> API 문서](https://vuejs.org/api/sfc-script-setup)

출처:

- [<script setup>](https://vuejs.org/api/sfc-script-setup)

### computed 대 watch

Computed vs. Watchers

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

computed는 의존성이 바뀔 때만 다시 계산되고 결과를 캐시하는 파생 값이며, getter에 부수 효과를 넣지 말라고 권한다. watch·watchEffect는 상태 변화에 반응해 비동기 요청이나 DOM 조작 같은 부수 효과를 실행할 때 쓴다.

언제 쓰나: 화면에 보여 줄 값을 다른 state에서 계산하면 computed, 값이 바뀔 때 API를 부르거나 외부 시스템을 갱신해야 하면 watch를 쓴다.

구현 요령:

- const publishedBooksMessage = computed(() => author.books.length > 0 ? 'Yes' : 'No')
- 특정 소스 감시: watch(question, async (newQuestion) => { ... })
- 즉시 실행: watch(source, cb, { immediate: true })
- 정리 함수: watch(id, (newId) => { const controller = new AbortController(); onWatcherCleanup(() => controller.abort()) })
- DOM 갱신 뒤 실행: watch(source, cb, { flush: 'post' })

주의할 점:

- computed 값을 직접 바꾸지 않는다. 원본 state를 바꾼다.
- deep watch는 중첩된 모든 속성을 순회하므로 큰 데이터에서 비싸다.
- watchEffect는 동기 실행 구간에서만 의존성을 추적한다. 첫 await 뒤에 읽은 값은 추적되지 않는다.

예시:

- [Watchers](https://vuejs.org/guide/essentials/watchers)
- [Computed Properties](https://vuejs.org/guide/essentials/computed)

출처:

- [Computed Properties](https://vuejs.org/guide/essentials/computed)
- [Watchers](https://vuejs.org/guide/essentials/watchers)

### Pinia 스토어 설계

Designing Pinia Stores

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46) / Pinia 문서(npm 최신 4.1.0)

Pinia는 Vue 코어 팀이 관리하는 공식 권장 상태 관리 라이브러리이며 Vuex는 유지 보수 모드다. 스토어는 옵션 스토어(state·getters·actions)와 컴포저블처럼 쓰는 셋업 스토어 두 문법으로 만든다.

언제 쓰나: 여러 페이지가 공유하는 앱 전역 상태, DevTools 타임라인·HMR·SSR 지원이 필요한 경우에 쓴다. 한 서브트리 안의 공유는 provide/inject, 컴포넌트 로컬 상태는 ref로 충분하다.

구현 요령:

- 셋업 스토어: export const useCounterStore = defineStore('counter', () => { const count = ref(0); const doubleCount = computed(() => count.value * 2); function increment() { count.value++ } return { count, doubleCount, increment } })
- 반응성을 유지한 구조 분해: const { name, doubleCount } = storeToRefs(store)
- 액션은 스토어에서 바로 구조 분해해도 된다: const { increment } = store
- 다른 스토어 사용은 액션·getter 안에서: const user = useUserStore()

주의할 점:

- 셋업 스토어는 모든 state 속성을 반환해야 한다. 비공개 state를 두거나 readonly로 반환하면 SSR, DevTools, 플러그인이 깨진다.
- useRoute()나 앱 수준에서 provide된 값처럼 스토어에 속하지 않는 것은 반환하지 않는다.
- 두 스토어가 서로를 셋업 함수에서 직접 읽으면 무한 루프가 생긴다.

예시:

- [Pinia — Defining a Store](https://pinia.vuejs.org/core-concepts/)
- [Pinia — Composing Stores](https://pinia.vuejs.org/cookbook/composing-stores.html)

출처:

- [State Management (Vue)](https://vuejs.org/guide/scaling-up/state-management)
- [Pinia — Defining a Store](https://pinia.vuejs.org/core-concepts/)
- [Pinia — Composing Stores](https://pinia.vuejs.org/cookbook/composing-stores.html)

### 업데이트 최적화: props 안정성과 shallowRef

Props Stability and Shallow Reactivity

분류: Vue 3.5 문서 기준 (vuejs.org, npm 최신 3.5.46)

Vue에서 자식 컴포넌트는 받은 props 중 하나라도 바뀔 때만 갱신된다. 그래서 모든 항목에 공통 prop을 넘기는 대신 부모에서 항목별 결과를 계산해 넘기면 바뀐 항목만 갱신된다.

언제 쓰나: 긴 목록의 선택 상태처럼 하나의 값이 바뀔 때 모든 항목이 다시 렌더링될 때, 그리고 10만 개 넘는 속성을 읽는 큰 불변 데이터를 다룰 때 검토한다.

구현 요령:

- 항목별 결과를 넘긴다: <ListItem v-for="item in list" :id="item.id" :active="item.id === activeId" />
- 큰 불변 구조는 루트만 반응형으로: const shallowArray = shallowRef([...])
- shallowRef 갱신은 루트를 교체해서 한다: shallowArray.value = [...shallowArray.value, newObject]
- 한 번만 렌더링할 부분은 v-once, 조건부로 건너뛸 하위 트리는 v-memo를 쓴다.

주의할 점:

- shallowRef의 중첩 객체를 직접 바꾸면 갱신이 일어나지 않는다.
- 필요 없는 컴포넌트 추상화가 많으면 인스턴스 비용이 쌓인다.

예시:

- [Performance — Update Optimizations](https://vuejs.org/guide/best-practices/performance)

출처:

- [Performance](https://vuejs.org/guide/best-practices/performance)

### Vapor 모드 상태

Vapor Mode Status

분류: Vue 3.6 베타 릴리스 노트 기준 (2026-11 npm: latest 3.5.46, rc 3.6.0-rc.16)

Vapor 모드는 가상 DOM 없이 Vue 반응성 시스템을 직접 쓰는 SFC 컴파일 모드로, 기본 번들 크기를 줄이고 성능을 높이는 것이 목표다. Vue 3.6 베타에서 기능은 갖췄지만 아직 불안정으로 분류되며, 2026-11 현재 npm 최신 안정판은 3.5.46이고 3.6은 RC 단계다.

언제 쓰나: 릴리스 노트는 기존 앱의 성능에 민감한 일부 페이지를 Vapor로 만들거나, 작은 새 앱 전체를 Vapor로 만드는 경우를 권한다. 대형 프로덕션 앱 전체 전환은 아직 이르다.

구현 요령:

- <script setup vapor> ... </script> 로 켠다(<script setup> 전용).
- Vapor 전용 앱: createVaporApp(App).mount('#app') // 가상 DOM 런타임을 빼 기본 번들을 줄인다
- 기존 앱에 섞기: createApp(App).use(vaporInteropPlugin).mount('#app')
- 섞을 때는 한 모드만 쓰는 '영역'을 나누고 중첩을 피한다.

주의할 점:

- Vapor 전용 모드에서는 Suspense를 지원하지 않는다(VDOM Suspense 안에 Vapor 컴포넌트를 두는 것은 가능).
- 가상 DOM 기반 컴포넌트 라이브러리를 Vapor 안에서 쓰면 아직 매끄럽지 않은 부분이 있다고 릴리스 노트가 밝힌다.

예시:

- [Vue 3.6.0-beta.1 릴리스 노트 — About Vapor Mode](https://github.com/vuejs/core/releases/tag/v3.6.0-beta.1)

출처:

- [Vue 3.6.0-beta.1 릴리스 노트](https://github.com/vuejs/core/releases/tag/v3.6.0-beta.1)
- [Reactivity in Depth (Vapor Mode 언급)](https://vuejs.org/guide/extras/reactivity-in-depth)


## Nuxt (7개)

### 디렉터리 규약과 자동 임포트

Directory Structure and Auto-imports

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

Nuxt는 정해진 디렉터리 구조를 기준으로 app/components, app/composables, app/utils의 파일과 Vue·Nuxt API를 import 없이 쓰게 해 준다. 전역 선언과 달리 타입과 IDE 자동완성을 유지하고, 실제로 쓴 것만 프로덕션 코드에 넣는다.

언제 쓰나: Nuxt 프로젝트의 기본 방식이다. 출처를 분명히 하고 싶으면 #imports 별칭으로 명시적으로 import할 수 있고, 레이어를 쓰면 레이어별 컴포저블은 명시적으로 import한다.

구현 요령:

- app/composables/useFoo.ts에서 export한 함수는 어디서나 useFoo()로 쓴다.
- 명시적 import: import { ref, computed } from '#imports'
- 서버 쪽은 server/utils/의 export가 자동 임포트된다.
- 자동 임포트를 끄려면 nuxt.config에서 imports: { autoImport: false }

주의할 점:

- Nuxt·Vue 컴포저블은 플러그인, 라우트 미들웨어, setup 함수 안에서 동기적으로만 쓸 수 있다. await 뒤에 부르면 nuxtApp 인스턴스를 잃는다.
- 자동 임포트된 ref와 computed는 컴포넌트 템플릿에서 자동으로 풀리지 않는다(최상위 바인딩이 아니기 때문).

예시:

- [Auto-imports](https://nuxt.com/docs/4.x/guide/concepts/auto-imports)

출처:

- [Auto-imports](https://nuxt.com/docs/4.x/guide/concepts/auto-imports)

### useFetch·useAsyncData와 $fetch

useFetch, useAsyncData and $fetch

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

Nuxt 코드는 서버와 브라우저 양쪽에서 실행되므로 setup에서 $fetch만 쓰면 서버 렌더링 때 한 번, 하이드레이션 때 또 한 번 요청한다. useFetch와 useAsyncData는 서버에서 가져온 결과를 페이로드에 담아 클라이언트가 다시 요청하지 않게 하고, 내비게이션도 데이터가 올 때까지 기다리게 한다.

언제 쓰나: 컴포넌트의 초기 데이터는 useFetch(URL 하나) 또는 useAsyncData(CMS SDK처럼 자체 조회 계층이 있을 때)로, 버튼 클릭 같은 이벤트 기반 요청은 $fetch로 한다.

구현 요령:

- const { data, status, error, refresh } = await useFetch('/api/data')
- 자체 조회 함수: const { data } = await useAsyncData('users', () => myGetFunction('users'))
- 내비게이션을 막지 않으려면 lazy: const { status, data } = useLazyFetch('/api/posts')
- 이벤트 기반: async function submit() { await $fetch('/api/contact', { method: 'POST', body }) }
- 커스텀 컴포저블로 감쌀 때는 키를 직접 준다(자동 키는 호출 위치만 반영한다).

주의할 점:

- $fetch만 쓰면 요청 중복 제거와 내비게이션 대기가 없다.
- lazy 호출에 await를 붙이면 클라이언트 내비게이션에서는 기다리지 않고 바로 넘어간다. 기다리려면 lazy를 뺀다.
- 서버에서 useFetch는 클라이언트 헤더와 쿠키를 전달하므로 외부 API로 보낼 때 주의한다.

예시:

- [Data Fetching](https://nuxt.com/docs/4.x/getting-started/data-fetching)

출처:

- [Data Fetching](https://nuxt.com/docs/4.x/getting-started/data-fetching)

### useState로 SSR 안전한 공유 상태

SSR-friendly Shared State with useState

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

Nuxt의 useState는 서버 렌더링 결과를 하이드레이션 때 그대로 이어받고, 같은 키를 쓰는 모든 컴포넌트가 공유하는 ref 대체품이다. 값은 JSON으로 직렬화되므로 클래스·함수·심볼을 담으면 안 된다.

언제 쓰나: 간단한 전역 상태(카운터, 현재 테마, 로그인 정보 요약)에 쓴다. 액션·DevTools가 필요한 큰 상태는 Pinia 모듈을 쓴다.

구현 요령:

- 컴포저블로 감싼다: export const useCounter = () => useState('counter', () => 0)
- 초기화: const counter = useState('counter', () => Math.round(Math.random() * 1000))
- 전역 무효화: clearNuxtState()

주의할 점:

- <script setup>이나 setup() 밖에서 const state = ref()를 정의하면 서버에서 모든 요청이 그 상태를 공유해 사용자 데이터가 섞이고 메모리 누수가 생긴다.

예시:

- [State Management](https://nuxt.com/docs/4.x/getting-started/state-management)

출처:

- [State Management](https://nuxt.com/docs/4.x/getting-started/state-management)

### 서버 라우트(Nitro)

Server Routes with Nitro

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

Nuxt의 서버 부분은 Nitro 엔진으로 동작하며 server/ 디렉터리에 API 엔드포인트와 서버 미들웨어를 둔다. 핸들러는 텍스트, JSON, HTML, 스트림을 바로 반환할 수 있고 HMR과 자동 임포트를 지원한다.

언제 쓰나: 프론트엔드 전용 API, 외부 API 프록시, 비밀 키를 숨겨야 하는 호출을 같은 프로젝트에 둘 때 쓴다.

구현 요령:

- server/api/test.ts: export default defineEventHandler(async (event) => { return { hello: 'world' } })
- 페이지에서 호출: const { data } = await useFetch('/api/test')
- 경로 단위 프록시는 routeRules로: '/proxy/**': { proxy: 'https://api.example.com/**' }

주의할 점:

- nuxt generate로 완전 정적 배포하면 서버가 없어 서버 엔드포인트를 쓸 수 없다.
- server/ 미들웨어(Nitro)와 app/middleware의 라우트 미들웨어(Vue 쪽)는 이름만 비슷하고 다른 것이다.

예시:

- [Server](https://nuxt.com/docs/4.x/getting-started/server)

출처:

- [Server](https://nuxt.com/docs/4.x/getting-started/server)

### route rules로 렌더링 모드 섞기

Hybrid Rendering with Route Rules

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

routeRules는 경로 패턴마다 프리렌더링, SWR·ISR 캐시, 클라이언트 전용 렌더링, 리다이렉트, CORS 헤더를 다르게 정하는 설정이다. 콘텐츠는 정적으로, 관리자 영역은 앱처럼 동작해야 하는 사이트를 한 프로젝트로 만든다.

언제 쓰나: 홈과 블로그는 빌드 때 생성하거나 CDN에 캐시하고, 상품 페이지는 주기적으로 재생성하고, /admin은 브라우저에서만 렌더링해야 할 때 쓴다.

구현 요령:

- routeRules: { '/': { prerender: true } }
- '/products/**': { swr: 3600 } // 캐시된 응답을 주면서 뒤에서 재생성
- '/blog/**': { isr: true } // 지원 플랫폼(Netlify, Vercel)의 CDN에 다음 배포까지 캐시
- '/admin/**': { ssr: false }
- '/old-page': { redirect: '/new-page' }

주의할 점:

- isr의 CDN 캐시는 지원하는 플랫폼에서만 동작한다.
- ssr: false 경로에서는 HTML이 비어 있으므로 검색 노출이 필요한 페이지에 쓰지 않는다.

예시:

- [Rendering Modes — Hybrid Rendering](https://nuxt.com/docs/4.x/guide/concepts/rendering)

출처:

- [Rendering Modes](https://nuxt.com/docs/4.x/guide/concepts/rendering)
- [Server (Hybrid Rendering)](https://nuxt.com/docs/4.x/getting-started/server)

### 레이어

Layers

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

레이어는 컴포넌트, 컴포저블, 설정 같은 Nuxt 앱 일부를 다른 프로젝트가 확장해 쓰도록 묶는 수단이다. 프로젝트의 ~~/layers 디렉터리는 자동으로 레이어로 등록되고, 외부 레이어는 extends로 npm 패키지나 git 저장소에서 가져온다.

언제 쓰나: 여러 앱이 공유하는 디자인 시스템·인증 모듈·테마, 큰 앱을 기능별 레이어로 나누는 경우에 쓴다.

구현 요령:

- 로컬 레이어: ~~/layers/admin/ 아래에 app/, nuxt.config.ts를 둔다
- 외부 레이어: export default defineNuxtConfig({ extends: ['../base', '@my-themes/awesome', 'github:my-themes/awesome#v1'] })
- 레이어 별칭: #layers/test
- 우선순위: 프로젝트 > 자동 등록 레이어 > extends 순이며 extends에서는 앞 항목이 높다.

주의할 점:

- 레이어를 쓰면 각 레이어의 컴포저블은 자동 임포트에 기대지 말고 명시적으로 import하라고 문서가 권한다.
- 자동 등록 레이어는 알파벳 순서로 우선순위가 정해지므로 이름이나 extends로 순서를 관리한다.

예시:

- [Layers](https://nuxt.com/docs/4.x/getting-started/layers)

출처:

- [Layers](https://nuxt.com/docs/4.x/getting-started/layers)

### 라우트 미들웨어

Route Middleware

분류: Nuxt 4.x 문서 기준 (nuxt.com/docs/4.x, npm 최신 4.7.0)

라우트 미들웨어는 특정 경로로 이동하기 전에 실행되는 코드로, 페이지 안의 익명 미들웨어, app/middleware의 이름 있는 미들웨어, .global 접미사를 단 전역 미들웨어 세 종류가 있다. vue-router 가드와 달리 next()가 없고 반환값으로 리다이렉트·중단을 표현한다.

언제 쓰나: 로그인 확인, 권한별 리다이렉트, 분석 이벤트 기록처럼 내비게이션 전에 판단할 일에 쓴다. 서버 요청 단위 처리는 server/middleware를 쓴다.

구현 요령:

- app/middleware/auth.ts: export default defineNuxtRouteMiddleware((to, from) => { if (!isAuthenticated()) return navigateTo('/login') })
- 페이지에 적용: definePageMeta({ middleware: ['auth'] })
- 중단: return abortNavigation()
- 전역 미들웨어 순서는 파일명 알파벳 순이므로 01.setup.global.ts처럼 번호를 붙인다.

주의할 점:

- 파일명은 문자열로 정렬되므로 10.new.global.ts가 2.new.global.ts보다 먼저 실행된다. 01, 02처럼 자릿수를 맞춘다.
- 라우트 미들웨어는 Vue 쪽에서 실행되어 서버 API 요청을 보호하지 않는다. API 보호는 서버에서 따로 한다.

예시:

- [middleware 디렉터리](https://nuxt.com/docs/4.x/directory-structure/app/middleware)

출처:

- [middleware](https://nuxt.com/docs/4.x/directory-structure/app/middleware)


## Angular (13개)

### standalone 컴포넌트

Standalone Components

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

Angular 팀은 모든 새 코드에 NgModule 대신 standalone 컴포넌트를 쓰라고 권한다. 컴포넌트가 쓰는 다른 컴포넌트·디렉티브·파이프를 자기 imports에 직접 적어 의존 관계가 파일 하나에서 보인다.

언제 쓰나: 새 컴포넌트·디렉티브·파이프는 모두 standalone으로 만든다. NgModule 문서는 기존 코드를 이해하는 용도로 남아 있다.

구현 요령:

- @Component({ selector: 'user-profile', imports: [ProfilePhoto], template: `<profile-photo />` }) export class UserProfile {}
- 앱 부트스트랩: bootstrapApplication(App, appConfig)
- NgModule에 선언해야 하는 기존 컴포넌트는 standalone: false를 명시한다.
- @defer로 지연 로딩하려면 대상이 standalone이어야 한다.

주의할 점:

- standalone이 아닌 의존성은 @defer 블록 안에 있어도 즉시 로드된다.

예시:

- [NgModules 개요(기존 코드 이해용)](https://angular.dev/guide/ngmodules/overview)

출처:

- [NgModules overview](https://angular.dev/guide/ngmodules/overview)
- [Deferred loading with @defer](https://angular.dev/guide/templates/defer)

### signals와 computed

Signals and Computed Signals

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

signal은 값을 감싸고 그 값을 읽는 곳을 추적해 바뀌면 알리는 반응형 기본 요소다. computed는 다른 signal에서 값을 파생하며, 처음 읽을 때까지 계산하지 않고 결과를 캐시하며 의존성은 실행 중 실제로 읽은 signal로 동적으로 정해진다.

언제 쓰나: 컴포넌트 상태와 파생 값의 기본 도구로 쓴다. 다른 signal을 따라가면서도 사용자가 직접 바꿀 수 있어야 하는 값은 linkedSignal을 쓴다.

구현 요령:

- const count = signal(0); count.set(3); count.update(v => v + 1);
- const doubleCount = computed(() => count() * 2);
- 읽기 전용 노출: readonly count = this._count.asReadonly();
- 추적하지 않고 읽기: untracked(counter)
- 파생이면서 쓰기 가능: selectedOption = linkedSignal(() => this.shippingOptions()[0]);

주의할 점:

- readonly signal도 담긴 객체의 내부 변경까지 막지는 않는다.
- signal은 기본으로 Object.is로 같음을 비교하므로 객체를 제자리에서 바꾸면 알림이 가지 않는다. 새 객체로 교체하거나 equal 옵션을 준다.

예시:

- [Signals overview](https://angular.dev/guide/signals/overview)
- [linkedSignal](https://angular.dev/guide/signals/linked-signal)

출처:

- [Signals](https://angular.dev/guide/signals/overview)
- [Dependent state with linkedSignal](https://angular.dev/guide/signals/linked-signal)

### effect는 마지막 수단

Effects as a Last Resort

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

Angular 문서는 effect를 가장 마지막에 꺼낼 API로 규정하고 'effect가 좋은 상황은 없고 적절한 상황만 있다'고 적는다. signal에서 signal로 값을 옮기는 effect는 ExpressionChangedAfterItHasBeenChecked 오류, 순환 갱신, 불필요한 변경 감지를 부른다.

언제 쓰나: 로깅, localStorage 동기화, 차트·지도 같은 signal을 모르는 라이브러리 갱신처럼 바깥 시스템과 맞출 때만 쓴다. 파생 값은 computed, 파생이면서 직접 쓸 수 있는 값은 linkedSignal로 바꾼다.

구현 요령:

- 주입 컨텍스트(생성자 등)에서 만든다: constructor() { effect(() => { console.log(`count: ${this.count()}`); }); }
- 정리 함수: effect((onCleanup) => { const timer = setTimeout(...); onCleanup(() => clearTimeout(timer)); });
- DOM 읽기·쓰기는 afterRenderEffect를 쓰되, 가능하면 ResizeObserver·IntersectionObserver를 먼저 쓴다.

주의할 점:

- SSR에서는 콜백 실행 전에 컴포넌트가 하이드레이션됐다는 보장이 없어 DOM을 직접 다룰 때 주의한다.

예시:

- [Effects](https://angular.dev/guide/signals/effect)

출처:

- [Effects](https://angular.dev/guide/signals/effect)

### signals와 RxJS 역할 분담

Signals and RxJS Interop

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

signal은 동기적인 현재 값과 템플릿 바인딩에, RxJS Observable은 시간에 걸친 이벤트 흐름과 복잡한 비동기 조합에 맞는다. @angular/core/rxjs-interop의 toSignal·toObservable·rxResource가 둘 사이를 잇는다.

언제 쓰나: HttpClient·라우터 이벤트·WebSocket처럼 Observable로 오는 데이터는 toSignal로 템플릿에 바인딩하고, signal 변화를 debounce·switchMap 같은 연산자로 처리해야 하면 toObservable로 바꾼다.

구현 요령:

- counter = toSignal(this.counterObservable, { initialValue: 0 });
- query$ = toObservable(this.query); // 주입 컨텍스트에서 호출
- Observable 기반 비동기 데이터: rxResource({ params: () => this.id(), stream: ({ params }) => this.http.get(`/api/${params}`) })
- 컴포넌트 파괴 때 구독 해제: source$.pipe(takeUntilDestroyed())

주의할 점:

- toSignal은 구독을 만든다. 같은 Observable에 반복 호출하지 말고 반환된 signal을 재사용한다.
- toSignal에 초깃값을 주지 않으면 첫 값 전까지 undefined가 된다. 동기적으로 값을 내는 Observable이면 requireSync를 쓴다.

예시:

- [RxJS interop with Angular signals](https://angular.dev/ecosystem/rxjs-interop)

출처:

- [RxJS interop with Angular signals](https://angular.dev/ecosystem/rxjs-interop)

### resource와 httpResource

Async Reactivity with resource and httpResource

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

resource는 signal 기반 params가 바뀔 때마다 비동기 loader를 다시 실행하고 값·상태·오류를 signal로 내주는 API다. httpResource는 HttpClient를 감싼 버전으로 인터셉터를 포함한 Angular HTTP 스택을 거친다.

언제 쓰나: 선택한 ID에 따라 상세 데이터를 불러오는 경우처럼 '입력 signal → 비동기 결과'가 필요한 곳에 쓴다. 이전 요청은 abortSignal로 취소한다.

구현 요령:

- userResource = resource({ params: () => ({ id: userId() }), loader: ({ params, abortSignal }) => fetchUser(params, abortSignal) });
- 상태 확인: userResource.status(), userResource.value(), userResource.error(), userResource.isLoading()
- HTTP: user = httpResource(() => `/api/user/${this.userId()}`);
- 다시 불러오기: userResource.reload();

주의할 점:

- SSR 캐시용 id를 사용자별 데이터 resource에 주면 그 값이 HTML에 직렬화되어 캐시된 페이지로 다른 사용자에게 노출될 수 있다.
- 체인에서 params를 { companyId: undefined } 같은 객체로 감싸면 정의된 값으로 보아 loader가 실행된다. 체인 값은 그대로 넘긴다.

예시:

- [Async reactivity with resources](https://angular.dev/guide/signals/resource)

출처:

- [Async reactivity with resources](https://angular.dev/guide/signals/resource)

### 의존성 주입: inject()와 서비스

Dependency Injection with inject() and Services

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

Angular는 서비스를 의존성 주입(DI)으로 컴포넌트에 넘겨 로직과 데이터 접근을 컴포넌트 밖으로 뺀다. Angular 22 문서는 @Injectable({ providedIn: 'root' })의 줄임 문법인 @Service 데코레이터를 앱 전역 싱글톤 서비스에 권장하고, 주입은 inject() 함수로 한다.

언제 쓰나: 여러 컴포넌트가 쓰는 데이터 접근, 로깅, 상태 공유는 서비스로 만든다. 서브트리마다 다른 인스턴스가 필요하면 컴포넌트의 providers로 범위를 좁힌다.

구현 요령:

- @Service() export class AnalyticsLogger { trackEvent(name: string) { ... } }
- 주입: private logger = inject(AnalyticsLogger);
- 필드 초기화자, 생성자, 팩토리 같은 주입 컨텍스트 안에서만 inject()를 부른다.
- 지연 로딩 라우트에만 필요한 서비스는 라우트 providers나 지연 로딩 서비스로 번들을 나눈다.

주의할 점:

- 주입 컨텍스트 밖(이벤트 핸들러, setTimeout 콜백)에서 inject()를 부르면 오류가 난다.
- @Service는 최신 문서의 문법이므로 이전 버전 프로젝트에서는 @Injectable({ providedIn: 'root' })를 쓴다.

예시:

- [Creating and using services](https://angular.dev/guide/di/creating-and-using-services)

출처:

- [Dependency injection overview](https://angular.dev/guide/di/overview)
- [Creating and using services](https://angular.dev/guide/di/creating-and-using-services)

### 새 제어 흐름 @if·@for·@switch

Built-in Control Flow

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

Angular 템플릿의 내장 제어 흐름 블록은 *ngIf·*ngFor 디렉티브를 대체한다. @for는 track 식이 필수이며, 데이터와 DOM 노드의 관계를 유지해 최소한의 DOM 조작만 하게 한다.

언제 쓰나: 새 템플릿의 조건·반복·분기는 모두 블록 문법으로 쓴다. 목록이 비었을 때 화면은 @empty로 둔다.

구현 요령:

- @if (user.isLoggedIn) { <p>Welcome</p> } @else { <login-form /> }
- @for (item of items; track item.id) { <li>{{ item.name }}</li> } @empty { <li>No items</li> }
- 변하지 않는 정적 목록만 track $index를 쓴다.
- union 타입의 모든 경우를 다뤘는지 컴파일러가 확인하게: @switch (state) { ... @default never; }

주의할 점:

- track item처럼 객체 참조로 추적하면 데이터를 새로 받을 때마다 DOM을 다시 만든다. 고유 id를 쓴다.
- @for는 뷰 재사용을 우선해, 같은 참조의 객체에서 추적 속성이 바뀌면 뷰를 다시 만들지 않고 바인딩만 갱신한다(*ngFor와 다르다).

예시:

- [Control flow](https://angular.dev/guide/templates/control-flow)

출처:

- [Control flow](https://angular.dev/guide/templates/control-flow)

### @defer로 지연 로딩

Deferrable Views with @defer

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

@defer 블록은 안에 쓴 컴포넌트·디렉티브·파이프와 그 CSS를 별도 청크로 나눠, idle·viewport·interaction·hover 같은 트리거가 일어날 때 불러온다. @placeholder, @loading, @error 블록으로 단계별 화면을 정한다.

언제 쓰나: 첫 화면 아래의 무거운 위젯(댓글, 차트, 지도)이나 사용자가 상호작용해야 보이는 영역에 쓴다. 첫 화면에 보이는 컴포넌트는 지연하지 않는다.

구현 요령:

- @defer (on viewport) { <large-cmp /> } @placeholder { <div>Large component placeholder</div> }
- @defer (on idle(500)) { ... } @loading (minimum 500ms) { <spinner /> }
- 중첩 @defer는 트리거를 서로 다르게 줘 연쇄 요청을 막는다.
- SSR에서 본문도 렌더링하려면 incremental hydration과 hydrate 트리거를 쓴다.

주의할 점:

- 대상이 standalone이 아니거나 같은 파일의 @defer 바깥(또는 ViewChild 쿼리)에서 참조되면 즉시 로드된다.
- 첫 화면 뷰포트 안의 내용을 immediate·timer·viewport 트리거로 지연하면 CLS가 커진다.

예시:

- [Deferred loading with @defer](https://angular.dev/guide/templates/defer)

출처:

- [Deferred loading with @defer](https://angular.dev/guide/templates/defer)

### zoneless 변경 감지

Zoneless Change Detection

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

Angular v21부터 ZoneJS 없이 동작하는 zoneless가 기본이다. 변경 감지는 signal 갱신, markForCheck, 템플릿 이벤트 같은 명시적 알림으로 일어나므로 ZoneJS를 빌드에서 빼 번들을 줄인다.

언제 쓰나: 새 앱은 기본 설정을 그대로 쓰고, 기존 앱은 provideZoneChangeDetection으로 기본값을 덮어쓰지 않았는지 확인한 뒤 zone.js import를 지운다.

구현 요령:

- polyfills에서 'zone.js'와 'zone.js/testing'을 제거한다.
- 컴포넌트는 OnPush 호환으로 만든다(필수는 아니지만 권장): changeDetection: ChangeDetectionStrategy.OnPush
- SSR 직렬화 전에 끝나야 하는 비동기 작업은 PendingTasks로 알린다.
- v20에서 켜려면: bootstrapApplication(MyApp, { providers: [provideZonelessChangeDetection()] });

주의할 점:

- NgZone.onMicrotaskEmpty, onUnstable, onStable은 동작하지 않는다. NgZone.isStable은 항상 true이므로 조건으로 쓰지 않는다.
- TestBed도 zoneless가 기본이다. fixture.detectChanges() 강제 호출에 기대는 테스트는 실제 알림 누락을 가린다.

예시:

- [Angular without ZoneJS (Zoneless)](https://angular.dev/guide/zoneless)

출처:

- [Angular without ZoneJS (Zoneless)](https://angular.dev/guide/zoneless)

### 반응형 폼과 Signal Forms

Reactive Forms and Signal Forms

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

반응형 폼은 컴포넌트의 폼 모델(FormControl·FormGroup)이 source of truth이고, 템플릿 기반 폼은 템플릿이 source of truth다. Angular v21부터 @angular/forms/signals의 Signal Forms가 들어와, signal 모델에서 form()으로 필드 트리를 만들고 [formField]로 입력 요소와 연결한다.

언제 쓰나: 폼이 앱의 핵심이고 확장성·재사용·테스트가 중요하면 반응형 폼을 쓴다. signal로 만든 새 앱은 Signal Forms가 잘 맞고, 기존 반응형 폼 앱은 그대로 써도 된다고 문서가 밝힌다.

구현 요령:

- 반응형 폼: name = new FormControl(''); <input [formControl]="name" />
- 그룹: profileForm = new FormGroup({ firstName: new FormControl(''), lastName: new FormControl('') });
- Signal Forms: const loginModel = signal<LoginData>({ email: '', password: '' }); const loginForm = form(loginModel);
- Signal Forms 바인딩: <input type="email" [formField]="loginForm.email" /> // 컴포넌트 imports에 FormField 추가

주의할 점:

- 템플릿 기반 폼의 NgModel은 변경 감지를 한 번 더 일으킨다(입력 바인딩에서 값이 바뀌기 때문).
- Signal Forms는 v21 이상이 필요하다.

예시:

- [Signal Forms essentials](https://angular.dev/essentials/signal-forms)
- [Reactive forms](https://angular.dev/guide/forms/reactive-forms)

출처:

- [Forms overview](https://angular.dev/guide/forms/overview)
- [Forms with Angular Signals](https://angular.dev/guide/forms/signals/overview)
- [Reactive forms](https://angular.dev/guide/forms/reactive-forms)

### 함수형 HTTP 인터셉터

Functional HTTP Interceptors

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

HttpClient 인터셉터는 모든 요청과 응답 사이에 인증 헤더 추가, 로깅, 캐시 같은 공통 처리를 끼워 넣는다. Angular 문서는 함수형과 DI 기반 두 종류 중 동작이 더 예측 가능한 함수형 인터셉터를 권한다.

언제 쓰나: 토큰 헤더, 공통 오류 처리, 요청 시간 측정, 특정 요청만 캐시하기처럼 여러 서비스에 걸친 HTTP 처리에 쓴다.

구현 요령:

- export function authInterceptor(req: HttpRequest<unknown>, next: HttpHandlerFn) { const token = inject(AuthService).getAuthToken(); return next(req.clone({ headers: req.headers.append('X-Authentication-Token', token) })); }
- 등록: providers: [provideHttpClient(withInterceptors([loggingInterceptor, cachingInterceptor]))]
- 요청별 메타데이터: export const CACHING_ENABLED = new HttpContextToken<boolean>(() => true);
- 요청은 불변이므로 req.clone()으로 바꾼 사본을 넘긴다.

주의할 점:

- 인터셉터 순서는 등록 순서다. 인증·재시도·로깅 순서를 의도대로 둔다.

예시:

- [Interceptors](https://angular.dev/guide/http/interceptors)

출처:

- [Interceptors](https://angular.dev/guide/http/interceptors)

### input()·model() signal 입력

Signal Inputs and Model Inputs

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

input()은 부모가 넘긴 값을 읽기 전용 signal로 받고, model()은 부모와 양방향으로 맞춰지는 쓰기 가능한 입력이다. 입력 변환 함수는 항상 순수 함수여야 한다.

언제 쓰나: 컴포넌트 입력은 데코레이터 대신 signal 입력으로 선언한다. 체크박스·슬라이더처럼 값을 부모와 양방향으로 맞추는 컴포넌트에만 model()을 쓴다.

구현 요령:

- value = input(0); // 템플릿에서 value()
- 필수 입력: value = input.required<number>();
- 변환: disabled = input(false, { transform: booleanAttribute });
- 양방향: value = model(0); 부모에서 <custom-slider [(value)]="volume" />

주의할 점:

- 입력 별칭은 원래 이름 유지나 DOM 속성 충돌 회피 외에는 피하라고 문서가 권한다.
- 변환 함수에서 바깥 상태에 기대면 동작을 예측할 수 없다.

예시:

- [Accepting data with input properties](https://angular.dev/guide/components/inputs)

출처:

- [Accepting data with input properties](https://angular.dev/guide/components/inputs)

### @boundary 에러 바운더리 (developer preview)

Error Boundaries with @boundary

분류: Angular 22 문서 기준 (angular.dev, npm 최신 22.3.0)

@boundary와 @error 블록은 템플릿 일부에서 난 오류를 잡아 대체 화면을 보여 준다. 2026-11 문서 기준 developer preview 단계다.

언제 쓰나: 위젯 하나의 실패가 페이지 전체를 깨지 않게 하고 싶을 때 쓴다. 프로덕션 도입 전에는 preview API라는 점을 감안한다.

구현 요령:

- @boundary { <risky-widget /> } @error { <p>위젯을 불러오지 못했습니다</p> }
- @error 블록에서 오류 객체에 접근해 메시지를 보여 주거나 경계를 초기화할 수 있다.
- 잡힌 오류는 전역 ErrorHandler와 연동된다.

주의할 점:

- @error 블록 자체가 오류를 던지면 바깥 @boundary로 올라가거나 처리되지 않은 오류가 된다.
- developer preview API는 안정판 전에 바뀔 수 있다.

예시:

- [Error boundaries with @boundary](https://angular.dev/guide/templates/error-boundaries)

출처:

- [Error boundaries with @boundary](https://angular.dev/guide/templates/error-boundaries)


## Svelte·SvelteKit (10개)

### $state와 깊은 반응성

$state, Deep State and $state.raw

분류: Svelte 5.59 문서 기준 (svelte.dev)

Svelte 5의 $state rune은 반응형 상태를 선언하며, 배열이나 일반 객체를 넣으면 읽기·쓰기를 추적하는 깊은 반응형 proxy가 된다. 깊은 반응성이 필요 없는 큰 데이터는 $state.raw로 재할당만 추적하게 해 비용을 줄인다.

언제 쓰나: 컴포넌트 상태의 기본 도구다. 서버 응답처럼 통째로 교체하는 큰 배열·객체는 $state.raw, 외부 라이브러리나 structuredClone에 넘길 때는 $state.snapshot을 쓴다.

구현 요령:

- let count = $state(0);
- 깊은 상태: let todos = $state([{ done: false, text: 'add more todos' }]); todos[0].done = true;
- 클래스 필드: class Todo { done = $state(false); text = $state(''); }
- 재할당만 추적: let person = $state.raw({ name: 'Heraclitus', age: 49 }); person = { ...person, age: 50 };
- proxy 아닌 사본: console.log($state.snapshot(counter));

주의할 점:

- 반응형 값을 구조 분해하면 그 시점 값이 복사되어 더 이상 반응하지 않는다.
- 클래스 인스턴스는 proxy되지 않는다. 필드에 $state를 써야 한다.
- $state.raw 객체의 속성을 바꾸면 갱신이 일어나지 않는다.

예시:

- [$state](https://svelte.dev/docs/svelte/$state)

출처:

- [$state](https://svelte.dev/docs/svelte/$state)

### $derived로 파생 값

$derived

분류: Svelte 5.59 문서 기준 (svelte.dev)

$derived는 다른 상태에서 계산되는 값을 선언하며, 컴포넌트 코드는 생성 때 한 번만 실행되므로 이 rune 없이 계산한 값은 갱신되지 않는다. Svelte는 push-pull 반응성으로 변경을 즉시 알리되 파생 값은 읽힐 때 다시 계산하고, 결과가 같으면 아래쪽 갱신을 건너뛴다.

언제 쓰나: 화면에 보여 줄 계산 값 전부에 쓴다. 긴 계산은 $derived.by로 함수 본문에 쓴다. 5.25부터는 낙관적 UI처럼 파생 값을 잠시 덮어쓸 수도 있다.

구현 요령:

- let doubled = $derived(count * 2);
- 복잡한 계산: let total = $derived.by(() => { let total = 0; for (const n of numbers) total += n; return total; });
- 구조 분해해도 각 변수가 반응형이다: let { a, b } = $derived(stuff);

주의할 점:

- $derived 식 안에서 상태를 바꾸면(count++) Svelte가 막는다. 부수 효과 없이 쓴다.
- $derived 값은 proxy로 바뀌지 않는다. 깊은 반응성이 필요하면 원본 $state를 통해 바꾼다.

예시:

- [$derived](https://svelte.dev/docs/svelte/$derived)

출처:

- [$derived](https://svelte.dev/docs/svelte/$derived)

### $effect는 탈출구

$effect and When Not to Use It

분류: Svelte 5.59 문서 기준 (svelte.dev)

$effect는 상태가 바뀔 때 실행되는 함수로 브라우저에서만 돌며, 서드파티 라이브러리 호출, canvas 그리기, 네트워크 요청 같은 일에 쓴다. 문서는 $effect를 분석 로그나 직접 DOM 조작용 탈출구로 보고, 특히 상태 동기화에 쓰지 말라고 권한다.

언제 쓰나: 바깥 시스템과 맞출 때만 쓴다. 다른 상태에서 계산되는 값은 $derived로, 사용자 행동에 따른 일은 이벤트 핸들러로 옮긴다.

구현 요령:

- $effect(() => { const context = canvas.getContext('2d'); context.fillStyle = color; context.fillRect(0, 0, size, size); });
- 정리 함수 반환: $effect(() => { const interval = setInterval(tick, ms); return () => clearInterval(interval); });
- DOM 갱신 전에 실행: $effect.pre(() => { ... });
- 상태 동기화 대신: let doubled = $derived(count * 2);

주의할 점:

- await 뒤나 setTimeout 안에서 비동기로 읽은 값은 추적되지 않는다.
- effect 안에서 상태를 바꾸면 무한 갱신 순환이 생기기 쉽다.
- 객체를 읽으면 그 객체가 바뀔 때만 다시 실행되고 내부 속성 변경에는 반응하지 않는다.

예시:

- [$effect — When not to use $effect](https://svelte.dev/docs/svelte/$effect)

출처:

- [$effect](https://svelte.dev/docs/svelte/$effect)

### $props와 $bindable

$props and $bindable

분류: Svelte 5.59 문서 기준 (svelte.dev)

$props로 컴포넌트 입력을 받고, 구조 분해 문법으로 기본값·이름 바꾸기·나머지 props를 처리한다. 문서의 요약은 'props를 변경하지 말라'이며, 변경을 알리려면 콜백 prop을, 부모와 같은 객체를 공유하려면 $bindable을 쓴다.

언제 쓰나: 모든 컴포넌트 입력에 쓴다. 입력 컴포넌트처럼 부모와 값을 양방향으로 맞춰야 할 때만 $bindable을 쓴다.

구현 요령:

- let { adjective = 'happy' } = $props();
- 이름 바꾸기: let { super: trouper = 'lights are gonna find me' } = $props();
- 나머지: let { a, b, c, ...others } = $props();
- 양방향: let { value = $bindable() } = $props(); 부모에서 <FancyInput bind:value={message} />
- snippet prop(children 등)은 Snippet 타입으로 선언한다.

주의할 점:

- reactive proxy인 prop을 자식이 바꾸면 ownership_invalid_mutation 경고가 뜬다.
- $bindable이 아닌 prop의 기본값은 proxy가 아니어서 바꿔도 화면이 갱신되지 않는다.

예시:

- [$props](https://svelte.dev/docs/svelte/$props)

출처:

- [$props](https://svelte.dev/docs/svelte/$props)

### 스토어에서 runes로

From Stores to Runes (Universal Reactivity)

분류: Svelte 5.59 문서 기준 (svelte.dev)

Svelte 5 전에는 컴포넌트 간 반응형 상태와 로직 추출에 svelte/store를 썼지만, runes가 생긴 뒤 그 쓰임은 크게 줄었다. .svelte.js·.svelte.ts 파일에서는 컴포넌트 밖에서도 runes를 쓸 수 있어 공유 상태를 $state 객체로 만든다.

언제 쓰나: 새 코드의 로직 추출·공유 상태는 .svelte.js 모듈의 runes로 만든다. 복잡한 비동기 스트림을 다루거나 갱신·구독을 수동으로 제어해야 하면 스토어가 여전히 맞다.

구현 요령:

- // state.svelte.js: export const userState = $state({ name: 'name' });
- 사용: import { userState } from './state.svelte.js'; <p>User name: {userState.name}</p>
- 스토어를 쓸 때 특정 값만 반응하려면 $derived로 골라낸다.
- 컴포넌트 트리 범위 공유는 context를 쓴다: export const [getUserContext, setUserContext] = createContext<User>(); // 5.40+

주의할 점:

- 스토어는 전체 값을 알리므로 $user.name만 읽어도 다른 속성 변경에 다시 실행된다.
- SvelteKit에서 모듈 수준 $state를 서버에서 쓰면 요청끼리 공유된다. 서버 렌더링 상태는 context에 둔다.

예시:

- [Stores — When to use stores](https://svelte.dev/docs/svelte/stores)
- [Context](https://svelte.dev/docs/svelte/context)

출처:

- [Stores](https://svelte.dev/docs/svelte/stores)
- [Context](https://svelte.dev/docs/svelte/context)

### 스니펫과 {@render}

Snippets and Render Tags

분류: Svelte 5.59 문서 기준 (svelte.dev)

스니펫은 컴포넌트 안에서 재사용할 마크업 조각을 매개변수와 함께 선언하는 문법으로, Svelte 4의 슬롯을 대체한다. 컴포넌트에 prop으로 넘길 수 있고, 컴포넌트 태그 안의 내용은 암묵적인 children 스니펫이 된다.

언제 쓰나: 반복되는 마크업 조각, 표의 헤더·행 렌더링을 사용하는 쪽이 정하게 하는 컴포넌트, 레이아웃의 children 자리에 쓴다.

구현 요령:

- {#snippet figure(image)}<figure><img src={image.src} alt={image.caption} /></figure>{/snippet}
- 렌더링: {@render figure(image)}
- children 받기: let { children } = $props(); {@render children?.()}
- 모듈에서 export: <script module> export { add }; </script> // 5.5+

주의할 점:

- 컴포넌트 안에 내용을 넣으면서 children이라는 이름의 prop을 따로 둘 수 없다.
- rest 매개변수는 쓸 수 없다.

예시:

- [{#snippet ...}](https://svelte.dev/docs/svelte/snippet)

출처:

- [{#snippet ...}](https://svelte.dev/docs/svelte/snippet)

### SvelteKit load 함수

Loading Data with load

분류: SvelteKit 3.4 문서 기준 (svelte.dev/docs/kit)

+page.js의 load는 서버와 브라우저 양쪽에서 실행되는 universal load이고, +page.server.js의 load는 서버에서만 실행되어 DB와 비밀 값에 접근한다. 반환한 데이터는 페이지의 data prop으로 들어간다.

언제 쓰나: DB 조회, 비공개 API 키 사용, 쿠키 읽기는 서버 load로, 외부 공개 API 호출이나 직렬화할 수 없는 값(컴포넌트 등)을 돌려줘야 하는 경우는 universal load로 둔다. 레이아웃 데이터는 +layout.server.js에 둔다.

구현 요령:

- // +page.server.js: export async function load({ params }) { return { post: await db.getPost(params.slug) }; }
- // +page.svelte: let { data } = $props(); <h1>{data.post.title}</h1>
- universal: // +page.js export function load({ params }) { ... }
- 타입: /** @type {import('./$types').PageServerLoad} */

주의할 점:

- load 함수는 순수해야 한다. 스토어나 전역 상태에 쓰면 서버에서 다른 사용자에게 데이터가 샐 수 있다.
- ssr = false 페이지에서는 universal load가 브라우저에서만 실행된다.

예시:

- [Loading data](https://svelte.dev/docs/kit/load)

출처:

- [Loading data](https://svelte.dev/docs/kit/load)
- [State management (No side-effects in load)](https://svelte.dev/docs/kit/state-management)

### form actions와 use:enhance

Form Actions and Progressive Enhancement

분류: SvelteKit 3.4 문서 기준 (svelte.dev/docs/kit)

+page.server.js가 export하는 actions는 <form method="POST">로 서버에 데이터를 보내는 처리기이고, 클라이언트 JS 없이도 동작한다. use:enhance를 붙이면 전체 페이지를 새로 고치지 않고 브라우저 기본 동작을 흉내 내는 점진적 향상이 된다.

언제 쓰나: 로그인, 등록, 댓글처럼 HTML 폼으로 표현할 수 있는 변경에 쓴다. 문서는 실험적인 remote functions의 form이 같은 경우를 다루며 타입 안전성과 단일 왕복 변경을 더한다고 안내한다.

구현 요령:

- export const actions = { default: async (event) => { ... } };
- 이름 있는 액션: export const actions = { login: async () => {}, register: async () => {} }; <form method="POST" action="?/register">
- 검증 실패: return fail(400, { email, missing: true });
- 향상: import { enhance } from '$app/forms'; <form method="POST" use:enhance>

주의할 점:

- 기본 액션과 이름 있는 액션을 함께 둘 수 없다.
- use:enhance는 method="POST"이고 +page.server.js의 액션을 가리키는 폼에서만 동작한다.
- 액션은 항상 POST다. GET 요청에는 부수 효과를 두지 않는다.

예시:

- [Form actions](https://svelte.dev/docs/kit/form-actions)

출처:

- [Form actions](https://svelte.dev/docs/kit/form-actions)

### 서버 공유 상태 피하기와 URL 상태

State Management in SvelteKit

분류: SvelteKit 3.4 문서 기준 (svelte.dev/docs/kit)

서버와 클라이언트를 함께 쓰는 앱에서 서버 모듈의 변수는 접속한 모든 사용자가 공유하므로, 한 사용자의 데이터가 다른 사용자에게 보일 수 있다. SvelteKit 문서는 쿠키로 사용자를 인증하고 데이터는 DB에 두며, 앱 상태는 context로, 새로고침에도 남아야 하는 필터·정렬은 URL 검색 파라미터에 두라고 권한다.

언제 쓰나: 서버 렌더링을 하는 모든 SvelteKit 앱에서 지킨다. SSR을 끈 앱도 load의 부수 효과는 피하는 편이 코드를 이해하기 쉽다.

구현 요령:

- URL 상태: <a href="?sort=price&order=ascending">
- 컴포넌트 트리 공유: setContext('user', () => data.user) // 함수를 넘겨 반응성을 유지
- 폼 입력 같은 일시적 UI 상태는 snapshots로 내비게이션 사이에 보존한다.
- 내비게이션 뒤 다시 실행할 코드는 afterNavigate·beforeNavigate를 쓴다.

주의할 점:

- 서버 파일의 let user에 요청 데이터를 저장하면 다음 방문자가 그 값을 본다.
- 같은 컴포넌트가 재사용되는 내비게이션에서는 컴포넌트 state가 유지되므로 data가 바뀔 때 파생 값은 $derived로 계산한다.

예시:

- [State management](https://svelte.dev/docs/kit/state-management)

출처:

- [State management](https://svelte.dev/docs/kit/state-management)

### remote functions와 await 식 (실험)

Remote Functions and Await Expressions (Experimental)

분류: SvelteKit 3.4 문서 기준 (svelte.dev/docs/kit) / Svelte 5.59 문서 기준 (svelte.dev)

remote functions는 어디서나 호출하지만 항상 서버에서 실행되는 타입 안전한 함수로 query, form, command, prerender 네 종류가 있다. Svelte의 실험적 await 식과 함께 쓰면 컴포넌트 안에서 바로 데이터를 읽고 바꾼다. 둘 다 2026-11 문서 기준 실험 기능이다.

언제 쓰나: 새 프로젝트에서 load·actions 대신 써 볼 수 있지만, 문서가 '버그가 있을 수 있고 예고 없이 바뀔 수 있다'고 밝히므로 프로덕션 도입은 신중히 판단한다.

구현 요령:

- // data.remote.js: import { query } from '$app/server'; export const getPosts = query(async () => { ... });
- 컴포넌트에서: {#each await getPosts() as post}...{/each}
- 같은 인자의 query 호출은 요청 범위에서 중복 제거된다.
- 켜기: vite.config.js의 sveltekit({ experimental: { remoteFunctions: true }, compilerOptions: { experimental: { async: true } } })

주의할 점:

- 페이지 전체를 prerender하면 query를 쓸 수 없다. 정적 데이터는 prerender 함수를 쓴다.
- 연속된 await로 요청이 직렬화되면 await_waterfall 경고가 뜬다.

예시:

- [Remote functions](https://svelte.dev/docs/kit/remote-functions)
- [await expressions](https://svelte.dev/docs/svelte/await-expressions)

출처:

- [Remote functions](https://svelte.dev/docs/kit/remote-functions)
- [await](https://svelte.dev/docs/svelte/await-expressions)


## Solid (9개)

### 컴포넌트는 한 번 실행된다

Components Run Once and Tracking Scopes

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

Solid는 컴포넌트를 다시 실행하지 않는다. 컴포넌트 함수를 한 번 실행해 각 식이 읽은 반응형 값을 기록하고, 값이 바뀌면 그 값을 읽은 식만 다시 실행하는 세밀한 반응성(fine-grained reactivity)이 핵심이다.

언제 쓰나: Solid 코드 전체의 전제다. 반응형 읽기는 JSX 식, memo와 effect의 계산 함수 같은 tracking scope 안에서 해야 갱신된다. 컴포넌트 본문은 tracking scope가 아니다.

구현 요령:

- 읽기를 JSX 안으로 옮긴다: <span>{quantity()}</span>
- 계산은 함수로 감싸 JSX에서 부른다: const subtotal = () => price * quantity(); <p>{subtotal()}</p>
- 절대 따라가지 않을 값만 untrack으로 한 번 읽는다: const initial = untrack(quantity);
- 값을 바탕으로 수정 가능한 state가 필요하면: const [draft, setDraft] = createSignal(() => props.initial);
- 쓰기는 마이크로태스크에서 한꺼번에 반영된다. 테스트에서 즉시 반영하려면 flush()를 부른다.

주의할 점:

- 컴포넌트 본문에서 const total = quantity() * price처럼 읽으면 한 번만 계산되고 개발 모드에서 '업데이트되지 않는다'는 경고가 뜬다.
- 비동기 데이터에서 온 값을 untrack으로 읽으면 대기 중일 때 오류를 던지거나 이전 값을 얻는다.

예시:

- [Reactivity](https://docs.solidjs.com/concepts/reactivity)

출처:

- [Reactivity](https://docs.solidjs.com/concepts/reactivity)
- [Components and JSX](https://docs.solidjs.com/concepts/components-and-jsx)

### signal·memo·파생 함수

Signals, Memos and Derived Functions

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

createSignal은 getter와 setter를 돌려주는 값 하나짜리 반응형 기본 요소다. 파생 값의 기본은 평범한 함수이고, 여러 곳에서 읽거나 계산이 비싸거나 결과가 같을 때 아래쪽 갱신을 막고 싶으면 createMemo를 쓴다.

언제 쓰나: 대부분의 파생 값은 함수로 시작하고, 공유·비용·동일성 검사가 필요해지면 memo로 바꾼다. memo는 결과가 이전과 같으면 읽는 쪽에 알리지 않아 계산 사슬의 경계 역할을 한다.

구현 요령:

- const [quantity, setQuantity] = createSignal(1);
- 이전 값에 기대는 갱신은 updater로: setQuantity((q) => q + 1);
- const subtotal = createMemo(() => price * quantity());
- memo 함수는 async여도 된다: const product = createMemo(() => fetchProduct(props.id));

주의할 점:

- setQuantity(quantity() + 1)은 커밋된 값을 읽으므로 같은 턴에 다른 쓰기가 예약돼 있으면 충돌한다. updater를 쓴다.
- memo 함수 안에서 signal이나 store에 쓰면 개발 모드에서 REACTIVE_WRITE_IN_OWNED_SCOPE 오류가 난다. 쓰려던 값을 반환한다.

예시:

- [Reactivity — Try it: a shipping estimate](https://docs.solidjs.com/concepts/reactivity)

출처:

- [Reactivity](https://docs.solidjs.com/concepts/reactivity)

### effect 두 단계와 불필요한 effect 피하기

Effects and Avoiding Unnecessary Effects

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

Solid 2.0의 createEffect는 함수 두 개를 받는다. 첫 함수는 tracking scope에서 의존성을 읽어 값을 돌려주고, 둘째 함수는 그 값을 받아 추적 없이 명령형 작업을 하므로 첫 함수가 곧 의존성 목록이 된다.

언제 쓰나: localStorage, 문서 제목, 차트 라이브러리, WebSocket처럼 Solid 밖으로 데이터를 내보낼 때만 쓴다. 한 signal을 다른 signal로 복사하는 effect는 파생 함수, memo, async memo, 쓰기 가능한 파생 signal로 바꾼다.

구현 요령:

- createEffect(() => quantity(), (value, previous) => { localStorage.setItem('cart:quantity', String(value)); });
- 정리 함수 반환: createEffect(() => productId(), (id) => { const source = new EventSource(`/stock/${id}`); return () => source.close(); });
- setter를 호출할 때는 중괄호로 감싼다: (value) => { setDraft(value); }
- 사용자 행동으로 생기는 일은 이벤트 핸들러에서 처리한다.

주의할 점:

- 둘째 함수에서 읽은 signal은 추적되지 않아 바뀌어도 effect가 다시 돌지 않는다.
- effect 함수는 정리 함수나 undefined만 반환해야 한다. (value) => setDraft(value)는 setter 반환값 때문에 개발 빌드에서 오류가 난다.
- 이벤트 핸들러 안에서 만든 effect는 소유자가 없어 영원히 정리되지 않는다.

예시:

- [Avoid unnecessary effects](https://docs.solidjs.com/guides/avoid-unnecessary-effects)

출처:

- [Reactivity (Effects, Ownership)](https://docs.solidjs.com/concepts/reactivity)
- [Avoid unnecessary effects](https://docs.solidjs.com/guides/avoid-unnecessary-effects)

### props 구조 분해 주의

Do Not Destructure Props

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

Solid 컴파일러는 동적 속성을 props 객체의 getter로 바꾸므로, 자식이 JSX 안에서 props.quantity를 읽을 때 비로소 부모 signal이 읽혀 갱신이 이어진다. 매개변수에서 구조 분해하면 컴포넌트 본문에서 getter를 한 번 호출해 버려 값이 고정된다.

언제 쓰나: 모든 컴포넌트에서 props 객체를 그대로 두고 쓰는 자리에서 읽는다.

구현 요령:

- 피할 것: function LineItem({ product, quantity }: LineItemProps) { ... }
- 권장: function LineItem(props: LineItemProps) { return <span>{props.quantity}</span>; }
- 부모는 signal을 호출한 값을 넘긴다: <LineItem quantity={quantity()} />

주의할 점:

- 구조 분해한 버전은 부모 값이 바뀌어도 첫 값을 계속 보여 주고, 개발 모드에서 STRICT_READ_UNTRACKED 경고와 컴포넌트 이름을 알려 준다.

예시:

- [Components and JSX — Props](https://docs.solidjs.com/concepts/components-and-jsx)

출처:

- [Components and JSX](https://docs.solidjs.com/concepts/components-and-jsx)

### 제어 흐름 컴포넌트 For·Show

Control Flow Components

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

컴포넌트가 다시 실행되지 않으므로 Solid는 목록과 조건을 JSX의 map이나 삼항식 대신 For, Show 같은 제어 흐름 컴포넌트로 표현한다. For는 기본이 keyed 모드라 같은 항목의 행을 재사용하고, 항목 하나를 지우면 그 행만 정리한다.

언제 쓰나: 배열 렌더링은 For, 조건부 렌더링은 Show, 여러 분기는 Switch/Match를 쓴다. 위치 기준으로 매핑하려면 For에 keyed={false}를 준다.

구현 요령:

- <For each={todos()} fallback={<li>No tasks</li>}>{(todo, index) => <li>{index() + 1}. {todo.text}</li>}</For>
- <Show when={user()} fallback={<a href="/sign-in">Sign in</a>}>{(current) => <p>Signed in as {current().name}</p>}</Show>
- 항목 일부로 식별하려면 key 함수를 넘긴다.

주의할 점:

- Show의 함수 자식은 좁혀진 값의 accessor를 받으므로 current().name처럼 호출해 읽는다.
- keyed Show는 값의 identity가 바뀌면 자식을 다시 마운트한다.

예시:

- [Lists](https://docs.solidjs.com/guides/lists)
- [Components and JSX — Rendering lists](https://docs.solidjs.com/concepts/components-and-jsx)

출처:

- [Components and JSX](https://docs.solidjs.com/concepts/components-and-jsx)

### async memo와 Loading·Errored

Async Reactivity with Loading and Errored Boundaries

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

Solid 2.0에서는 Promise를 반환하는 memo가 비동기 데이터의 기본 도구이며, Solid 1의 createResource를 대체한다. 첫 값이 오기 전에는 가장 가까운 Loading 바운더리가 폴백을 보여 주고, 이후 갱신 중에는 현재 화면을 자동으로 유지한다.

언제 쓰나: 상세 페이지, 검색, 대시보드 데이터 로딩에 쓴다. 로딩 표시와 오류 표시는 분리되어 Loading은 첫 로딩만, Errored는 하위 트리의 오류만 담당한다.

구현 요령:

- const product = createMemo(() => fetchProduct(props.id));
- <Loading fallback={<p>Loading product…</p>}><ProductPanel product={product()} /></Loading>
- <Errored fallback={(error, reset) => <button onClick={reset}>Retry</button>}>...</Errored>
- 갱신 중임을 알리려면 isPending, 특정 입력이 바뀔 때만 폴백을 다시 보이려면 <Loading on={productId()}>를 쓴다.
- 데이터는 위에서 가져오고 막는 것은 아래에서: 읽는 곳 가까이에 Loading을 둔다.

주의할 점:

- Promise를 넘기는 것과 읽는 것은 다르다. 컴포넌트에 넘기기만 하면 막히지 않고, 실제로 읽는 곳이 바운더리를 활성화한다.
- Solid 1의 createResource·로딩 플래그 패턴을 그대로 옮기지 말고 문서의 마이그레이션 안내를 따른다.

예시:

- [Async reactivity](https://docs.solidjs.com/concepts/async-reactivity)
- [Boundaries](https://docs.solidjs.com/concepts/boundaries)

출처:

- [Async reactivity](https://docs.solidjs.com/concepts/async-reactivity)
- [Boundaries](https://docs.solidjs.com/concepts/boundaries)

### 스토어: draft로 갱신, projection으로 파생

Stores with Drafts and Projections

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

createStore는 중첩 객체·배열을 읽기 전용 proxy와 setter로 감싸, 속성마다 따로 구독되게 한다. Solid 2.0에서 setter는 draft를 받아 그 자리에서 바꾸는 방식이고, createProjection은 다른 반응형 값에서 계산되면서 항목 identity를 유지하는 파생 스토어를 만든다.

언제 쓰나: 장바구니, 폼, 서버에서 받은 중첩 데이터처럼 일부 속성만 자주 바뀌는 상태에 쓴다. 필터·정렬된 목록 뷰는 projection으로 만든다.

구현 요령:

- const [cart, setCart] = createStore({ items: [], coupon: '' });
- draft 쓰기: setCart((draft) => { draft.coupon = 'SAVE10'; });
- Solid 1의 경로 setter setCart('coupon', 'SAVE10')는 draft 쓰기로 옮긴다.
- 파생 스토어: createProjection((draft) => { ... }, seed) // 반환한 배열은 id 기준으로 맞춰 넣는다

주의할 점:

- 서버 응답처럼 새 객체로 된 배열을 그대로 넣으면 이전 항목과 짝이 맞춰지지 않는다. projection의 key나 reconcile을 쓴다.

예시:

- [Stores](https://docs.solidjs.com/concepts/stores)

출처:

- [Stores](https://docs.solidjs.com/concepts/stores)

### action과 낙관적 스토어

Mutations with Actions and Optimistic Stores

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

Solid 2.0은 서버 변경을 generator 기반 action으로 감싸, yield 앞의 쓰기와 뒤의 refresh가 한 트랜잭션에 함께 들어가게 한다. createOptimisticStore에 쓴 값은 바로 보이지만 임시이며, 액션이 끝나면 서버 값으로 다시 맞춰지고 실패하면 스스로 되돌아간다.

언제 쓰나: 장바구니 추가·삭제·수량 변경처럼 응답 전에 결과를 보여 주고 싶은 변경에 쓴다.

구현 요령:

- const [items, setItems] = createOptimisticStore<CartItem[]>(() => api.list(), []);
- const add = action(function* (item: CartItem) { setItems((list) => { list.push(item); }); yield api.add(item); refresh(items); });
- 저장 중인 행은 pending: true 같은 표시로 흐리게 보여 준다.
- 액션 동안 어떤 데이터가 바뀌는지 표시: affects(target, key?)

주의할 점:

- 트랜잭션 밖에서 쓴 낙관적 값은 그 갱신이 끝날 때 버려져 행이 깜빡이거나 아예 안 보인다.
- 액션이 yield하는 async 헬퍼 안에서 첫 await 뒤는 트랜잭션 밖이다. refresh는 헬퍼가 돌아온 뒤 generator에서 부른다.

예시:

- [Mutations](https://docs.solidjs.com/concepts/mutations)

출처:

- [Mutations](https://docs.solidjs.com/concepts/mutations)

### context로 상태 공유, 모듈 스코프 금지

Sharing State with Context

분류: Solid 2.0 문서 기준 (docs.solidjs.com, npm 최신 solid-js 2.0.3)

여러 컴포넌트가 같은 상태를 써야 하면 모두를 덮는 위치의 provider 컴포넌트에서 한 번 만들고 context로 내려준다. 문서는 모듈 스코프 signal보다 이 방식을 권하는데, 모듈 스코프 상태는 소유자가 없어 정리되지 않고 서버 렌더링에서 요청끼리 공유되기 때문이다.

언제 쓰나: 장바구니·로그인 사용자처럼 트리 여러 곳이 쓰는 상태에 쓴다. URL에 둘 상태(필터, 페이지 번호)와 서버에 둘 상태는 따로 판단한다.

구현 요령:

- const CartContext = createContext<CartContextValue>();
- export function CartProvider(props: ParentProps) { return <CartContext value={createCart()}>{props.children}</CartContext>; }
- export function useCart() { return useContext(CartContext); }
- 기본값 없는 context를 provider 밖에서 읽으면 ContextNotFoundError가 나므로 null 확인 코드가 필요 없다.

주의할 점:

- 모듈 스코프 store를 서버에서 쓰면 한 사용자의 상태가 다른 사용자 응답에 섞인다.
- 상태 공유를 위해 createRoot를 쓰지 않는다. 테스트나 다른 프레임워크와의 통합용 고급 API다.

예시:

- [State management](https://docs.solidjs.com/guides/state-management)

출처:

- [Reactivity (Share state between components)](https://docs.solidjs.com/concepts/reactivity)
- [State management](https://docs.solidjs.com/guides/state-management)


## Astro (6개)

### 아일랜드와 client 지시어

Islands Architecture and client:* Directives

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

Astro는 페이지 대부분을 정적 HTML로 렌더링하고, 상호작용이 필요한 부분만 독립된 아일랜드로 하이드레이션한다. 기본으로 모든 UI 컴포넌트에서 클라이언트 JS를 빼고, client:* 지시어를 붙인 컴포넌트만 브라우저에서 실행한다.

언제 쓰나: 콘텐츠 중심 페이지에 검색창, 장바구니 버튼, 이미지 캐러셀처럼 일부만 상호작용이 있을 때 맞는다. 지시어로 컴포넌트마다 로딩 시점을 정해 중요한 아일랜드가 덜 중요한 아일랜드를 기다리지 않게 한다.

구현 요령:

- 즉시: <InteractiveButton client:load />
- 브라우저가 한가할 때: <Carousel client:idle />
- 화면에 들어올 때: <InteractiveCounter client:visible />
- 조건부: <MobileMenu client:media="(max-width: 50em)" />
- 서버 렌더링 없이 브라우저에서만: <InteractiveModal client:only="svelte" />

주의할 점:

- client:* 아일랜드에 넘기는 props는 직렬화할 수 있어야 한다. 함수는 서버 렌더링 때만 쓰이고 상호작용에 쓸 수 없다.
- 접근성 관련 JS가 제때 실행되도록 지시어를 고른다(예: 첫 화면 메뉴에 client:visible을 쓰면 키보드 사용자가 늦게 쓸 수 있다).

예시:

- [Islands architecture](https://docs.astro.build/en/concepts/islands/)
- [Front-end frameworks — Hydrating interactive components](https://docs.astro.build/en/guides/framework-components/)

출처:

- [Islands architecture](https://docs.astro.build/en/concepts/islands/)
- [Front-end frameworks](https://docs.astro.build/en/guides/framework-components/)

### 프레임워크 혼용

Mixing UI Frameworks

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

Astro는 React, Preact, Svelte, Vue, Solid 등의 컴포넌트를 같은 프로젝트, 같은 페이지에서 함께 쓸 수 있다. 같은 프레임워크를 쓰는 컴포넌트가 여러 개면 프레임워크 런타임은 한 번만 보낸다.

언제 쓰나: 기존 컴포넌트 자산을 옮기거나, 위젯마다 맞는 라이브러리를 쓰고 싶을 때 쓴다. 대부분의 팀은 프레임워크 하나에 머문다.

구현 요령:

- 쓰려는 프레임워크의 공식 통합(@astrojs/react 등)을 설치하고 설정한다(Integrations Guide 참고).
- .astro 파일에서 섞기: <MyReactComponent /> <MySvelteComponent client:visible />
- 프레임워크 컴포넌트에 자식으로 다른 컴포넌트를 넘긴다: <MyReactSidebar><p>Here is a sidebar</p></MyReactSidebar>
- 아일랜드끼리 상태를 나누려면 프레임워크 중립적인 공유 저장소를 쓴다(아일랜드는 서로 다른 컴포넌트 컨텍스트에서 실행된다).

주의할 점:

- 여러 프레임워크를 한 파일에서 섞을 수 있는 것은 .astro 컴포넌트뿐이다. .jsx나 .svelte 파일 자체는 섞을 수 없다.

예시:

- [Front-end frameworks — Mixing frameworks](https://docs.astro.build/en/guides/framework-components/)

출처:

- [Front-end frameworks](https://docs.astro.build/en/guides/framework-components/)
- [Islands architecture](https://docs.astro.build/en/concepts/islands/)

### 콘텐츠 컬렉션

Content Collections

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

콘텐츠 컬렉션은 Markdown, MDX, YAML, JSON 같은 콘텐츠를 loader로 읽어 오고 Zod schema로 모양을 검증해 타입 안전하게 조회하는 기능이다. 빌드 시점 컬렉션이 기본이고, 실시간 갱신이 필요하면 live 컬렉션을 쓴다.

언제 쓰나: 블로그, 문서, 상품 설명처럼 같은 구조의 콘텐츠가 여러 개일 때 쓴다. 데이터 소스에 자체 SDK가 있고 loader가 없으면 SDK를 직접 써도 된다.

구현 요령:

- // src/content.config.ts: import { defineCollection } from 'astro:content'; import { glob } from 'astro/loaders'; import { z } from 'astro/zod';
- const blog = defineCollection({ loader: glob({ base: './src/content/blog', pattern: '**/*.{md,mdx}' }), schema: z.object({ title: z.string(), pubDate: z.coerce.date() }) });
- export const collections = { blog };
- 조회: const allBlogPosts = await getCollection('blog');

주의할 점:

- 문서는 가능하면 빌드 시점 컬렉션을 쓰고, 실시간성이 필요하고 성능 비용을 받아들일 수 있을 때만 live 컬렉션을 쓰라고 권한다.

예시:

- [공식 블로그 스타터 예제](https://github.com/withastro/astro/tree/latest/examples/blog)
- [Content collections](https://docs.astro.build/en/guides/content-collections/)

출처:

- [Content collections](https://docs.astro.build/en/guides/content-collections/)

### 서버 아일랜드

Server Islands

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

server:defer를 붙인 컴포넌트는 페이지 본문과 분리되어, 페이지는 먼저 대체 내용과 함께 렌더링되고 그 컴포넌트는 나중에 서버에서 렌더링되어 채워진다. 정적으로 캐시할 수 있는 페이지 안에 사용자별 아바타·장바구니 같은 동적 부분을 넣는 방법이다.

언제 쓰나: 대부분 정적이지만 일부가 사용자별·요청별로 달라지는 페이지에 쓴다. 지연 렌더링을 할 서버 어댑터가 필요하다.

구현 요령:

- <Avatar server:defer><GenericAvatar slot="fallback" /></Avatar>
- 대체 내용: 일반 아바타, 스켈레톤, 로딩 표시 같은 것을 slot="fallback"으로 넣는다.
- 빌드 때 각 서버 아일랜드는 별도 라우트로 나뉘고 페이지에는 그 라우트를 불러오는 스크립트가 들어간다.

주의할 점:

- server:defer 컴포넌트에는 함수나 순환 참조 객체를 props로 넘길 수 없다(직렬화 불가).

예시:

- [Server islands](https://docs.astro.build/en/guides/server-islands/)

출처:

- [Server islands](https://docs.astro.build/en/guides/server-islands/)
- [Islands architecture](https://docs.astro.build/en/concepts/islands/)

### 뷰 전환과 ClientRouter

View Transitions and <ClientRouter />

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

Astro는 브라우저 기본 View Transition API로 페이지 간 애니메이션을 지원하고, <ClientRouter />를 넣으면 SPA처럼 클라이언트 라우팅을 하면서 미지원 브라우저용 폴백과 상태 유지 기능을 더한다. 문서는 웹 표준이 발전할수록 ClientRouter가 점점 필요 없어질 것이라고 적는다.

언제 쓰나: 문서 사이트나 블로그에 부드러운 페이지 전환을 넣거나, 오디오 플레이어처럼 페이지를 넘어가도 상태가 유지되어야 하는 요소가 있을 때 쓴다.

구현 요령:

- 공통 head에 추가: import { ClientRouter } from 'astro:transitions'; <ClientRouter />
- 요소 짝 지정: <img transition:name="hero" />
- 상태 유지: <Counter client:load transition:persist />
- 미지원 브라우저 동작은 fallback 옵션으로 정한다.

주의할 점:

- ClientRouter를 넣으면 번들된 모듈 스크립트는 처음 한 번만 실행되고 페이지를 옮겨도 다시 실행되지 않는다. 페이지마다 실행해야 하는 스크립트는 문서의 Script behavior 절을 따라 고친다.

예시:

- [View transitions](https://docs.astro.build/en/guides/view-transitions/)

출처:

- [View transitions](https://docs.astro.build/en/guides/view-transitions/)

### Actions

Astro Actions

분류: Astro 7 문서 기준 (docs.astro.build, npm 최신 7.4.13)

Astro Actions는 클라이언트 컴포넌트나 HTML 폼에서 타입 안전하게 호출하는 서버 함수로, 입력을 Zod로 자동 검증하고 결과를 { data, error }로 돌려준다. 오류는 ActionError에 사람이 읽을 수 있는 코드를 담아 던진다.

언제 쓰나: 뉴스레터 구독, 좋아요, 폼 제출처럼 서버에서 처리할 변경을 API 엔드포인트를 따로 만들지 않고 정의할 때 쓴다.

구현 요령:

- // src/actions/index.ts: export const server = { getGreeting: defineAction({ input: z.object({ name: z.string() }), handler: async (input) => `Hello, ${input.name}!` }) };
- 호출: const { data, error } = await actions.getGreeting({ name: 'Houston' });
- HTML 폼 데이터 받기: defineAction({ accept: 'form', input: z.object({ email: z.string().email() }), handler: ... })
- 오류: throw new ActionError({ code: 'NOT_FOUND', message: '...' });

주의할 점:

- 기본 입력 형식은 JSON이다. 폼에서 부르려면 accept: 'form'을 명시한다.

예시:

- [Actions](https://docs.astro.build/en/guides/actions/)

출처:

- [Actions](https://docs.astro.build/en/guides/actions/)


## Qwik (4개)

### resumability

Resumability vs. Hydration

분류: qwik.dev 문서 기준 (예제는 2.0 패키지 @qwik.dev/core, 2026-11 npm 안정판은 @builder.io/qwik 1.20.4이고 2.0은 RC)

다른 프레임워크의 하이드레이션은 서버가 만든 HTML에 이벤트를 붙이려고 클라이언트에서 앱 로직을 다시 실행한다. Qwik은 서버에서 실행을 멈추고 리스너, 컴포넌트 경계, 상태를 HTML에 직렬화해 두었다가 브라우저에서 그 자리부터 이어 실행하므로 시작할 때 다시 실행할 것이 없다.

언제 쓰나: 첫 상호작용까지의 시간이 중요하고 페이지 JS가 큰 사이트에 맞는다. 상태와 클로저가 직렬화돼야 한다는 제약을 받아들일 수 있어야 한다.

구현 요령:

- 직렬화된 리스너 예: <button q-e:click="./chunk.js#handler_symbol">click me</button>
- qwikloader가 문서 전체에 전역 리스너 하나를 두고, 이벤트가 생기면 그 핸들러 청크만 불러온다.
- 지연 로딩은 별도 작업이 아니라 resumable 구조에서 자연히 따라온다.

주의할 점:

- 직렬화할 수 없는 값(일부 클래스 인스턴스, 클로저 속 지역 값)을 상태나 $ 클로저에 담으면 오류가 난다.

예시:

- [Resumable vs. Hydration](https://qwik.dev/docs/concepts/resumable/)
- [Think Qwik](https://qwik.dev/docs/concepts/think-qwik/)

출처:

- [Resumable vs. Hydration](https://qwik.dev/docs/concepts/resumable/)
- [Think Qwik](https://qwik.dev/docs/concepts/think-qwik/)

### $ 경계

The $ Dollar Sign Boundary

분류: qwik.dev 문서 기준 (예제는 2.0 패키지 @qwik.dev/core, 2026-11 npm 안정판은 @builder.io/qwik 1.20.4이고 2.0은 RC)

이름이 $로 끝나는 함수(component$, onClick$, useTask$ 등)는 Optimizer에게 그 인자를 별도 청크로 떼어 낼 수 있다고 알리는 표시다. 떼어 낸 코드는 나중에 따로 불러오므로, $ 경계 안에서는 일반 JavaScript와 다른 규칙이 적용된다.

언제 쓰나: Qwik 코드 전반에 적용된다. $ 안에서 참조하는 값은 import할 수 있는 식별자이거나 직렬화할 수 있는 값이어야 한다는 점을 늘 염두에 둔다.

구현 요령:

- import { component$ } from '@qwik.dev/core';
- export default component$(() => <button onClick$={() => console.log('hello')}>Hello Qwik</button>);
- 직접 $로 감싸기: useOnDocument('mousemove', $((event) => { ... }));
- 클로저가 잡는 지역 변수는 const이고 직렬화 가능해야 한다.

주의할 점:

- $ 경계 안에서 직렬화할 수 없는 지역 값(함수, DOM 노드 등)을 잡으면 Optimizer가 오류를 낸다.
- Optimizer는 $ 접미사만 보고 떼어 낼 곳을 정하므로, 직접 만든 $ 함수도 같은 규칙을 지킨다.

예시:

- [The dollar $ sign](https://qwik.dev/docs/advanced/dollar/)

출처:

- [The dollar $ sign](https://qwik.dev/docs/advanced/dollar/)

### useVisibleTask$는 마지막 수단

Use useVisibleTask$() as a Last Resort

분류: qwik.dev 문서 기준 (예제는 2.0 패키지 @qwik.dev/core, 2026-11 npm 안정판은 @builder.io/qwik 1.20.4이고 2.0은 RC)

useVisibleTask$는 코드를 즉시 내려받아 실행하고 메인 스레드를 막아, Qwik이 피하려는 즉시 실행을 다시 불러온다. 문서는 이것을 탈출구로 보고 useOn·useOnDocument·useTask$로 바꿀 수 있는지 먼저 확인하라고 권한다.

언제 쓰나: 브라우저에서만 할 수 있고 이벤트로 지연할 수 없는 초기화(서드파티 위젯 마운트 등)에만 쓴다.

구현 요령:

- DOM 이벤트는 선언적으로: useOnDocument('mousemove', $((event) => { ... }));
- 보일 때·한가할 때 실행: useOn('qvisible', $(() => { ... })) 또는 useOn('qidle', ...)
- 상태 변화 반응은 useTask$로 옮긴다.
- location은 window.location 대신 useLocation()으로 읽는다.

주의할 점:

- useVisibleTask$로 이벤트를 수동 등록하면 이벤트가 일어나지 않아도 JS를 미리 받아 실행한다.
- 린터 경고(qwik/no-use-visible-task)를 끄기 전에 대안을 검토한다.

예시:

- [Best practices](https://qwik.dev/docs/guides/best-practices/)

출처:

- [Best practices](https://qwik.dev/docs/guides/best-practices/)

### signal은 템플릿 안에서 읽기

Inline Signal Reads in Templates

분류: qwik.dev 문서 기준 (예제는 2.0 패키지 @qwik.dev/core, 2026-11 npm 안정판은 @builder.io/qwik 1.20.4이고 2.0은 RC)

Qwik Optimizer는 signal 읽기가 템플릿에 직접 들어가 있을 때 해당 부분만 갱신한다. 컴포넌트 함수 본문에서 signal.value를 읽어 변수에 담으면 signal이 바뀔 때 컴포넌트 함수가 다시 실행되어 템플릿 전체가 다시 렌더링된다.

언제 쓰나: 파생 값을 만들 때마다 점검한다. 간단한 식은 템플릿 안에, 재사용하거나 비싼 계산은 useComputed$에 둔다.

구현 요령:

- 템플릿 안에서 읽기: <div>{signal.value > 0 ? 'Bigger than zero' : 'Smaller than zero'}</div>
- 파생 값: const doubleCount = useComputed$(() => count.value * 2); <div>{doubleCount.value}</div>
- 비동기 파생 값도 useComputed$에 async 함수로 두고, 키 입력마다 진행 중인 작업을 중단한다.

주의할 점:

- const isBig = signal.value > 0 ? ... 처럼 본문에서 계산하면 전체 템플릿이 다시 렌더링된다.

예시:

- [Best practices — Inline operations in templates](https://qwik.dev/docs/guides/best-practices/)

출처:

- [Best practices](https://qwik.dev/docs/guides/best-practices/)


## 웹 컴포넌트·Lit (8개)

### 커스텀 엘리먼트 정의

Defining Custom Elements

분류: MDN 문서 기준 (2026-11 열람) / Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

커스텀 엘리먼트는 HTMLElement를 상속하는 autonomous 엘리먼트와 기존 HTML 요소를 확장하는 customized built-in 엘리먼트 두 종류다. 브라우저가 connectedCallback, disconnectedCallback, attributeChangedCallback 같은 생명주기 콜백을 부른다.

언제 쓰나: 프레임워크와 무관하게 쓰일 UI 부품(디자인 시스템 버튼, 날짜 선택기)을 만들 때 쓴다. Lit은 그 위에 반응형 속성과 템플릿을 얹는 얇은 라이브러리다.

구현 요령:

- class PopupInfo extends HTMLElement { connectedCallback() { ... } } customElements.define('popup-info', PopupInfo);
- 속성 변경 감지: static observedAttributes = ['size']; attributeChangedCallback(name, oldValue, newValue) { ... }
- Lit: @customElement('my-element') export class MyElement extends LitElement { @property() name = 'World'; render() { return html`<p>Hello, ${this.name}!</p>`; } }
- 초기화는 생성자보다 connectedCallback에서 하라고 명세가 권한다.

주의할 점:

- Safari는 customized built-in 엘리먼트를 지원할 계획이 없다. 교차 브라우저 부품은 autonomous로 만든다.
- 태그 이름에는 하이픈이 있어야 한다.

예시:

- [Using custom elements (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements)

출처:

- [Using custom elements](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements)
- [Lit — Reactive properties](https://lit.dev/docs/components/properties/)

### Shadow DOM 스타일 경계

Shadow DOM Style Encapsulation

분류: MDN 문서 기준 (2026-11 열람) / Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

Shadow DOM은 요소에 숨겨진 DOM 트리를 붙여 그 안의 마크업과 스타일을 페이지의 JavaScript·CSS로부터 보호한다. Lit 템플릿은 기본으로 shadow tree에 렌더링되어, 컴포넌트 스타일이 문서나 다른 컴포넌트에 영향을 주지 않는다.

언제 쓰나: 어떤 페이지에 넣어도 같은 모습으로 동작해야 하는 재사용 부품에 쓴다. 전역 스타일(유틸리티 CSS 등)을 그대로 적용받아야 하는 컴포넌트에는 맞지 않을 수 있다.

구현 요령:

- Lit 정적 스타일: static styles = css`:host { display: block; } p { color: blue; }`;
- 호스트 요소 꾸미기: :host, :host(.active)
- 슬롯으로 들어온 자식 꾸미기: ::slotted(*)
- 서버 렌더링용 선언적 Shadow DOM: <template shadowrootmode="open">...</template>

주의할 점:

- 상속되는 CSS 속성(color, font-*, 모든 CSS 커스텀 속성)은 shadow 경계를 넘어 들어온다. 완전한 격리로 오해하지 않는다.
- ::slotted()는 슬롯에 직접 들어온 최상위 자식만 선택한다.

예시:

- [Using shadow DOM (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)
- [Lit — Styles](https://lit.dev/docs/components/styles/)

출처:

- [Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)
- [Lit — Styles](https://lit.dev/docs/components/styles/)
- [Lit — Shadow DOM](https://lit.dev/docs/components/shadow-dom/)

### 슬롯으로 자식 받기

Slots in Web Components

분류: Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

<slot>은 사용자가 커스텀 엘리먼트 안에 넣은 light DOM 자식이 shadow tree의 어디에 보일지 정한다. 이름 있는 슬롯은 같은 slot 속성을 가진 자식만 받는다.

언제 쓰나: 카드·대화상자·탭처럼 틀은 컴포넌트가, 내용은 사용하는 쪽이 정하는 부품에 쓴다.

구현 요령:

- 기본 슬롯: render() { return html`<div class="card"><slot></slot></div>`; }
- 이름 있는 슬롯: html`<header><slot name="title"></slot></header>` / 사용: <my-card><h2 slot="title">Hi</h2></my-card>
- 슬롯 내용 접근: @queryAssignedElements({ slot: 'title' }) _titles!: Array<HTMLElement>;

주의할 점:

- slot 속성이 있는 자식은 이름이 맞는 슬롯에만 렌더링된다. 맞는 슬롯이 없으면 보이지 않는다.

예시:

- [Lit — Rendering children with slots](https://lit.dev/docs/components/shadow-dom/)

출처:

- [Lit — Shadow DOM (slots)](https://lit.dev/docs/components/shadow-dom/)

### CSS 커스텀 속성과 ::part로 테마 열기

Theming with CSS Custom Properties and ::part

분류: Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3) / MDN 문서 기준 (2026-11 열람)

Shadow DOM 컴포넌트를 바깥에서 꾸미게 하는 공식 통로는 둘이다. 상속되는 CSS 커스텀 속성으로 색·간격 같은 디자인 토큰을 열고, part 속성을 단 내부 요소는 ::part()로 바깥에서 직접 스타일을 줄 수 있다.

언제 쓰나: 디자인 시스템 컴포넌트에서 테마와 브랜드별 변형을 허용할 때 쓴다. 커스텀 속성은 값 단위의 제한된 공개 API, ::part는 요소 단위의 넓은 공개 API다.

구현 요령:

- 컴포넌트: :host { color: var(--my-element-text-color, black); }
- 사용하는 쪽: my-element { --my-element-text-color: crimson; }
- 내부 요소 공개: <button part="confirm-button">
- 바깥에서: my-dialog::part(confirm-button):hover { background: navy; }
- 중첩 컴포넌트의 part를 다시 내보내기: <inner-el exportparts="label">

주의할 점:

- ::part()에는 :empty, :last-child 같은 구조 의사 클래스를 붙일 수 없고, ::part(a)::part(b)처럼 이어 쓸 수 없다.
- part는 직계 부모 DOM에만 보인다. 여러 단계로 중첩되면 exportparts로 다시 내보내야 한다.

예시:

- [Lit — Theming](https://lit.dev/docs/components/styles/)
- [::part() (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/::part)

출처:

- [Lit — Styles (Theming)](https://lit.dev/docs/components/styles/)
- [::part()](https://developer.mozilla.org/en-US/docs/Web/CSS/::part)

### 속성은 아래로, 이벤트는 위로 (composed 이벤트)

Properties Down, Events Up

분류: Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

Lit 문서는 DOM 모델을 따라 하위 컴포넌트에는 속성을 설정하고, 하위 컴포넌트는 이벤트를 보내 알리라고 권한다. shadow root 안에서 보낸 이벤트는 기본으로 바깥에 보이지 않으므로 composed: true와 bubbles: true를 함께 준다.

언제 쓰나: 컴포넌트 사이 데이터 교환의 기본 규칙이다. 형제나 먼 컴포넌트 사이 데이터는 공통 조상, context, 별도 상태 저장소로 넘긴다.

구현 요령:

- 속성 설정(Lit 템플릿): html`<child-el .items=${this.items}></child-el>`
- 이벤트 보내기: this.dispatchEvent(new Event('my-event', { bubbles: true, composed: true }));
- 데이터 실은 이벤트: new CustomEvent('change', { detail: { value }, bubbles: true, composed: true })
- 이벤트 듣기: html`<child-el @my-event=${this._onMyEvent}></child-el>`

주의할 점:

- composed 없이 보낸 이벤트는 shadow root 밖의 리스너가 받지 못한다.
- 하위 컴포넌트의 메서드를 직접 부르기보다 속성을 바꾸는 편이 선언적 템플릿과 잘 맞는다.

예시:

- [Lit — Component composition](https://lit.dev/docs/composition/component-composition/)
- [Lit — Events](https://lit.dev/docs/components/events/)

출처:

- [Lit — Component composition](https://lit.dev/docs/composition/component-composition/)
- [Lit — Events](https://lit.dev/docs/components/events/)

### 공개 속성과 내부 상태, attribute 반영

Reactive Properties, Internal State and Attribute Reflection

분류: Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

Lit은 반응형 속성마다 관찰되는 attribute를 기본으로 만들어 attribute가 바뀌면 속성을 갱신하고, 원하면 속성 값을 attribute로 되돌려 반영한다. 컴포넌트 API가 아닌 내부 반응형 상태는 @state로 선언해 attribute를 만들지 않는다.

언제 쓰나: HTML에서 설정할 문자열·불리언 값은 attribute와 연결된 @property로, 객체·배열은 attribute: false로, 내부 UI 상태는 @state로 둔다. CSS 선택자로 상태를 꾸미려면 reflect: true를 쓴다.

구현 요령:

- @property({ type: String }) mode = 'light';
- @property({ attribute: false }) items: Item[] = [];
- @property({ type: Boolean, reflect: true }) active = false; // :host([active]) 선택자에 쓴다
- @state() private _open = false;

주의할 점:

- TypeScript의 class field 문법(useDefineForClassFields)이 반응형 접근자를 덮어써 갱신이 안 되는 문제가 있다. 문서의 '클래스 필드 문제 피하기' 설정을 따른다.
- 모든 속성을 reflect하면 불필요한 DOM 쓰기가 늘어난다.

예시:

- [Lit — Reactive properties](https://lit.dev/docs/components/properties/)

출처:

- [Lit — Reactive properties](https://lit.dev/docs/components/properties/)

### reactive controller로 로직 재사용

Reactive Controllers

분류: Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3)

reactive controller는 호스트 컴포넌트의 생명주기에 연결되는 객체로, 마우스 추적·타이머·비동기 작업 같은 상태 있는 로직을 컴포넌트 상속 없이 재사용한다. 컨트롤러는 host.addController(this)로 자신을 등록하고 hostConnected 같은 콜백을 받는다.

언제 쓰나: 여러 컴포넌트가 같은 외부 입력이나 비동기 작업을 다룰 때 믹스인 대신 쓴다. @lit/react의 useController로 React 훅으로도 쓸 수 있다.

구현 요령:

- class ClockController { host; constructor(host) { (this.host = host).addController(this); } hostConnected() { ... } hostDisconnected() { ... } }
- 컴포넌트에서: private clock = new ClockController(this);
- 값이 바뀌면 this.host.requestUpdate()로 호스트를 다시 렌더링한다.
- 컨트롤러끼리도 조합할 수 있다(자식 컨트롤러에 host를 넘긴다).

주의할 점:

- hostDisconnected에서 타이머·리스너를 정리하지 않으면 요소가 제거된 뒤에도 남는다.

예시:

- [Lit — Reactive controllers](https://lit.dev/docs/composition/controllers/)

출처:

- [Lit — Reactive controllers](https://lit.dev/docs/composition/controllers/)

### 디자인 시스템 배포 수단으로서의 웹 컴포넌트

Web Components for Design System Distribution

분류: MDN 문서 기준 (2026-11 열람) / Lit 3 문서 기준 (lit.dev, npm 최신 3.3.3) / React 19.3

커스텀 엘리먼트는 HTML 요소이므로 어느 프레임워크에서나 렌더링된다. 여러 프레임워크를 쓰는 조직에서 디자인 시스템 부품을 한 번 만들어 배포하는 데 쓰이며, 폼에 참여해야 하는 입력 부품은 ElementInternals로 폼 연동을 구현한다.

언제 쓰나: React, Vue, Angular, 서버 템플릿을 함께 쓰는 조직의 공통 UI 부품에 맞는다. 한 프레임워크만 쓰는 팀이라면 그 프레임워크의 컴포넌트 라이브러리가 더 단순하다.

구현 요령:

- 폼 연동 부품: class MyInput extends HTMLElement { static formAssociated = true; constructor() { super(); this.internals = this.attachInternals(); } }
- 값 보고: this.internals.setFormValue(value);
- React 19는 클래스에 정의된 속성 이름을 인식해 객체·배열 같은 값을 속성으로 넘긴다(그 밖의 값은 attribute로 직렬화).
- React용 래퍼를 제공하려면 @lit/react: createComponent({ tagName: 'my-element', elementClass: MyElement, react: React, events: { onactivate: 'activate' } })

주의할 점:

- @lit/react 문서의 '래퍼가 필요한 이유' 설명은 React가 속성 설정을 못 하던 시기를 전제로 한다. React 19의 커스텀 엘리먼트 지원을 확인하고 래퍼 필요 여부를 판단한다.
- Shadow DOM 안 입력은 기본으로 바깥 <form>에 값이 포함되지 않는다. formAssociated를 빼먹으면 제출 데이터에서 빠진다.

예시:

- [ElementInternals (MDN) — form-associated 예제](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals)
- [Lit — React 통합](https://lit.dev/docs/frameworks/react/)

출처:

- [ElementInternals](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals)
- [React DOM Components — Custom HTML elements](https://react.dev/reference/react-dom/components)
- [Lit — React](https://lit.dev/docs/frameworks/react/)


## HTML 중심(HTMX 등) (4개)

### 하이퍼미디어가 맞는 상황

When to Use Hypermedia

분류: htmx 에세이 (2022-10-23 작성, 2026-11 열람)

htmx 저자 Carson Gross의 글은 UI가 주로 텍스트와 이미지일 때, CRUD 중심일 때, 갱신이 정해진 블록 안에서 일어나는 '중첩' 구조일 때, 딥 링크와 첫 렌더링 성능이 중요할 때 하이퍼미디어 방식이 잘 맞는다고 정리한다. 반대로 UI 요소 사이의 동적 의존이 많을 때, 오프라인 기능이 필요할 때, 상태가 매우 자주 갱신될 때는 맞지 않는다고 본다.

언제 쓰나: 뉴스·미디어·관리 화면처럼 서버가 HTML을 만들어 보내는 편이 자연스러운 앱에 고려한다. 스프레드시트처럼 사용자가 셀 사이 의존을 즉석에서 만드는 UI에는 SPA 방식이 낫다.

구현 요령:

- 전부 아니면 전무가 아니다. 하이퍼미디어와 SPA를 섞는 'Transitional' 방식을 쓸 수 있다.
- 편집 범위를 한 행으로 묶는 'editable row' 패턴은 스프레드시트형 동작의 대안이 된다.
- 요소에 동작을 직접 적는다: <button hx-get="/clicked" hx-target="#result" hx-swap="outerHTML">Click Me</button>

주의할 점:

- 글에 인용된 Contexte 사례(React→htmx 전환 후 코드 67% 감소)는 텍스트·이미지 중심 앱이라 가능했던 결과로, 모든 팀에 일반화할 수 없다고 저자도 밝힌다.
- 팀이 이 방식에 동의하지 않으면 맞지 않는다는 점도 글의 기준에 들어 있다.

예시:

- [When Should You Use Hypermedia?](https://htmx.org/essays/when-to-use-hypermedia/)

출처:

- [When Should You Use Hypermedia? (htmx essay, 2022)](https://htmx.org/essays/when-to-use-hypermedia/)

### hx-boost와 점진적 향상

htmx Boosting and Progressive Enhancement

분류: htmx 2.x 문서 기준 (npm 최신 2.0.11)

htmx는 HTML 속성으로 AJAX 요청, 응답 HTML을 넣을 대상, 넣는 방식을 선언한다. hx-boost는 일반 링크와 폼을 AJAX로 바꾸되 JS가 없으면 원래대로 동작해 점진적 향상과 접근성에 도움이 된다.

언제 쓰나: 서버 렌더링 앱에 페이지 전체 새로고침 없는 탐색과 부분 갱신을 더하고 싶을 때 쓴다.

구현 요령:

- 영역 단위 부스트: <div hx-boost="true"><a href="/blog">Blog</a></div>
- 대상과 교체 방식: hx-target="#search-results" hx-swap="outerHTML"
- 요청 중 표시: hx-indicator로 로딩 표시 요소를 지정한다.
- 점진적 향상을 지키려면 hx-post가 폼의 action과 같은 주소를 가리키게 하거나 hx-boost를 쓴다.

주의할 점:

- 문서의 active search 예제처럼 hx 속성만으로 만든 기능은 JS가 없으면 동작하지 않는다. 폼으로 감싸 기본 동작을 남긴다.
- 일반 HTML 접근성 권장 사항(의미 있는 요소, 레이블)은 그대로 적용된다.

예시:

- [htmx docs — Boosting, Progressive Enhancement](https://htmx.org/docs/)

출처:

- [htmx Documentation](https://htmx.org/docs/)

### 동작의 지역성(LoB)과 Alpine.js

Locality of Behaviour and Alpine.js

분류: Alpine.js 3.x (npm 최신 3.17.5), htmx 에세이 2020

Locality of Behaviour는 코드 단위의 동작을 그 코드만 보고 알 수 있어야 한다는 원칙으로, htmx와 Alpine.js처럼 마크업에 동작을 적는 도구의 설계 근거다. Alpine.js는 x-data, x-on, x-text 같은 속성으로 HTML 안에서 작은 상태와 상호작용을 만든다.

언제 쓰나: 드롭다운, 모달, 탭처럼 서버 렌더링 페이지 안의 작은 클라이언트 상호작용에 쓴다. 화면 전체 상태를 다루는 앱에는 컴포넌트 프레임워크가 낫다.

구현 요령:

- <div x-data="{ count: 0 }"><button x-on:click="count++">Increment</button><span x-text="count"></span></div>
- 드롭다운: <div x-data="{ open: false }"><button @click="open = !open">Toggle</button><div x-show="open">...</div></div>
- CDN 한 줄로 시작: <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>

주의할 점:

- 마크업 속 식이 길어지면 지역성의 장점이 사라진다. 긴 로직은 Alpine.data()로 이름 붙인 컴포넌트로 옮긴다.

예시:

- [Alpine.js — Start Here](https://alpinejs.dev/start-here)
- [Locality of Behaviour (htmx essay)](https://htmx.org/essays/locality-of-behaviour/)

출처:

- [Locality of Behaviour (LoB)](https://htmx.org/essays/locality-of-behaviour/)
- [Alpine.js — Start Here](https://alpinejs.dev/start-here)

### Hotwire Turbo: Drive·Frames·Streams

Hotwire Turbo

분류: Turbo 8 문서 기준 (npm 최신 @hotwired/turbo 8.0.23)

Turbo는 서버가 HTML을 직접 보내는 방식으로 SPA 수준의 빠른 탐색을 얻는 도구 모음이다. Turbo Drive는 링크와 폼을 가로채 페이지를 fetch로 바꿔 끼우고, Turbo Frames는 페이지를 독립된 탐색 영역으로 나누며, Turbo Streams는 WebSocket 등으로 받은 지시로 페이지 일부를 바꾼다.

언제 쓰나: 권한 확인과 도메인 로직을 서버 언어에 두고 JS는 '양념'처럼 조금만 쓰고 싶은 서버 렌더링 앱(Rails 등)에 맞는다. 작은 클라이언트 동작은 Stimulus 컨트롤러로 붙인다.

구현 요령:

- 독립 영역: <turbo-frame id="messages">...</turbo-frame> // 안의 링크·폼은 이 프레임만 바꾼다
- 실시간 갱신: <turbo-stream action="append" target="messages"><template>...</template></turbo-stream>
- Streams 동작은 append, prepend, replace, update, remove, before, after, refresh 여덟 가지다.
- 네이티브 앱 셸 안에서 같은 HTML 화면을 쓰고, 꼭 필요한 화면만 네이티브로 만든다.

주의할 점:

- 클라이언트 라우터와 상태 관리를 따로 두지 않으므로, 오프라인 동작이나 복잡한 클라이언트 상태가 핵심인 앱에는 맞지 않는다.

예시:

- [Turbo Handbook — Introduction](https://turbo.hotwired.dev/handbook/introduction)
- [Stimulus — The Origin of Stimulus](https://stimulus.hotwired.dev/handbook/origin)

출처:

- [Turbo Handbook — Introduction](https://turbo.hotwired.dev/handbook/introduction)
- [The Origin of Stimulus](https://stimulus.hotwired.dev/handbook/origin)


## React Native (5개)

### New Architecture

The New Architecture

분류: React Native 0.88 기준 (0.82부터 New Architecture 전용)

React Native 0.76에서 New Architecture가 기본이 되었고, 0.82부터는 유일한 아키텍처가 되어 newArchEnabled=false 같은 설정은 무시된다. 비동기 브리지 대신 JSI로 JavaScript와 네이티브가 서로의 객체를 직접 참조하고, 동기 레이아웃과 동시성 렌더러를 지원한다.

언제 쓰나: 새 앱은 자동으로 이 아키텍처에서 동작한다. 기존 앱과 라이브러리는 New Architecture 호환 여부를 확인하고 올린다.

구현 요령:

- 레이아웃 측정 후 위치 조정은 useLayoutEffect로 한 번의 커밋에서 처리해 화면이 튀지 않게 한다.
- Suspense, transition 같은 React 18 이후 동시성 기능을 그대로 쓴다: startTransition(() => setFilter(next));
- 네이티브 이벤트 핸들러의 state 갱신도 자동 배칭된다.

주의할 점:

- 레거시 브리지에 기대는 오래된 네이티브 모듈은 0.82 이후 동작하지 않을 수 있다.

예시:

- [New Architecture is here (0.76)](https://reactnative.dev/blog/2024/10/23/the-new-architecture-is-here)
- [About the New Architecture](https://reactnative.dev/architecture/landing-page)

출처:

- [React Native 0.82 — A New Era](https://reactnative.dev/blog/2025/10/08/react-native-0.82)
- [About the New Architecture](https://reactnative.dev/architecture/landing-page)

### FlatList 성능

Optimizing FlatList

분류: React Native 0.88 기준 (0.82부터 New Architecture 전용)

긴 목록은 FlatList로 화면 근처 항목만 렌더링하고, 항목 컴포넌트를 가볍게 유지하는 것이 핵심이다. 공식 문서는 항목 높이가 같으면 getItemLayout으로 측정을 건너뛰고, React.memo와 keyExtractor를 쓰라고 권한다.

언제 쓰나: 수십 개 이상 항목을 스크롤하는 모든 화면에서 적용한다. 문서는 더 빠른 서드파티 목록으로 FlashList와 Legend List도 소개한다.

구현 요령:

- <FlatList data={items} renderItem={renderItem} keyExtractor={(item) => item.id} />
- 고정 높이: getItemLayout={(data, index) => ({ length: ITEM_HEIGHT, offset: ITEM_HEIGHT * index, index })}
- 항목 메모이제이션: const MyListItem = memo(({ title }) => <View><Text>{title}</Text></View>);
- windowSize, maxToRenderPerBatch, initialNumToRender로 메모리와 빈 영역 사이를 조절한다.
- 목록 이미지는 잘라 낸 썸네일 같은 작은 버전을 쓴다.

주의할 점:

- windowSize를 키우면 빈 영역은 줄지만 메모리가 늘고, 줄이면 그 반대다.
- 개발 모드와 console.log가 성능을 크게 떨어뜨리므로 측정은 릴리스 빌드에서 한다.

예시:

- [Optimizing FlatList Configuration](https://reactnative.dev/docs/optimizing-flatlist-configuration)

출처:

- [Optimizing FlatList Configuration](https://reactnative.dev/docs/optimizing-flatlist-configuration)
- [Performance Overview](https://reactnative.dev/docs/performance)

### 플랫폼별 코드 나누기

Platform-Specific Code

분류: React Native 0.88 기준 (0.82부터 New Architecture 전용)

React Native는 작은 차이는 Platform 모듈로, 큰 차이는 .ios.·.android.·.native. 확장자로 파일을 나눠 처리한다. 번들러가 실행 플랫폼에 맞는 파일을 자동으로 고른다.

언제 쓰나: 스타일 값 몇 개나 동작 하나가 다르면 Platform.select를, 컴포넌트 구현 자체가 다르면 파일을 나눈다. 웹과 코드를 나눌 때는 .native.를 쓴다.

구현 요령:

- const styles = StyleSheet.create({ container: { flex: 1, ...Platform.select({ ios: { backgroundColor: 'red' }, android: { backgroundColor: 'green' }, default: { backgroundColor: 'blue' } }) } });
- 조건: if (Platform.OS === 'ios') { ... }
- 파일 분리: BigButton.ios.js, BigButton.android.js → import BigButton from './BigButton';
- Android API 수준: Platform.Version

주의할 점:

- 플랫폼 분기가 컴포넌트 곳곳에 흩어지면 관리가 어렵다. 차이가 커지면 파일 분리로 옮긴다.

예시:

- [Platform-Specific Code](https://reactnative.dev/docs/platform-specific-code)

출처:

- [Platform-Specific Code](https://reactnative.dev/docs/platform-specific-code)

### 프레임워크(Expo)로 시작하기

Use a React Native Framework

분류: React Native 0.88 기준 (0.82부터 New Architecture 전용)

React Native 문서는 새 앱을 만들 때 프레임워크 사용을 권하고, 대표로 Expo를 든다. 파일 기반 라우팅, 범용 라이브러리, 네이티브 코드 관리 같은 기능을 직접 만들지 않아도 된다는 이유다.

언제 쓰나: 새 앱은 Expo로 시작한다. 프레임워크 없이도 쓸 수 있지만, 그 경우 프레임워크가 해 주는 일을 직접 만들어야 한다.

구현 요령:

- 문서의 설치 안내에 따라 Expo 프로젝트로 시작한다.
- 네이티브 모듈이 필요해도 Expo의 개발 빌드로 추가할 수 있다.
- 웹·iOS·Android를 한 코드베이스로 다룬다.

주의할 점:

- '프레임워크 없이 시작했다가 나중에 옮기기'는 라우팅·빌드 설정을 다시 짜야 해 비용이 크다.

예시:

- [Get Started with React Native](https://reactnative.dev/docs/environment-setup)

출처:

- [Get Started with React Native](https://reactnative.dev/docs/environment-setup)

### Expo Router 파일 기반 라우팅

Expo Router File-based Routing

분류: Expo Router 문서 기준 (docs.expo.dev, npm 최신 expo 58.0.26)

Expo Router에서는 src/app 디렉터리의 파일이 곧 화면이고, 모든 화면이 URL을 가져 웹 주소와 앱 딥 링크로 같은 경로를 연다. 루트 _layout.tsx가 기존 App.tsx를 대신하고, 첫 index.tsx가 초기 화면이 된다.

언제 쓰나: Expo로 만드는 앱의 기본 내비게이션 방식이다. 딥 링크와 웹 지원이 필요한 앱에 특히 맞는다.

구현 요령:

- 화면: src/app/home.tsx → /home, src/app/profile/friends.tsx → /profile/friends
- 초기화 코드는 루트 레이아웃에: src/app/_layout.tsx
- 플랫폼별 탭: src/components/app-tabs.native.tsx(네이티브 탭)와 app-tabs.tsx(웹)
- 화면이 아닌 컴포넌트·훅·유틸은 src/app 밖(src/components, src/hooks)에 둔다.

주의할 점:

- src/app 안에 일반 컴포넌트 파일을 두면 화면으로 취급된다.

예시:

- [Expo Router — Core concepts](https://docs.expo.dev/router/basics/core-concepts/)
- [Expo Router — Introduction](https://docs.expo.dev/router/introduction/)

출처:

- [Core concepts of file-based routing](https://docs.expo.dev/router/basics/core-concepts/)
- [Introduction to Expo Router](https://docs.expo.dev/router/introduction/)


## Flutter (5개)

### 위젯 합성과 작은 위젯 나누기

Widget Composition

분류: Flutter 3.50 문서 기준 (docs.flutter.dev)

Flutter UI는 build()가 다른 위젯을 조합해 돌려주는 위젯 트리이며, 레이아웃 규칙은 '제약은 아래로, 크기는 위로'다. Flutter 3.50 문서는 큰 위젯을 작은 위젯으로 나누고, 재사용 조각은 함수 대신 StatelessWidget으로 만들며, const 위젯을 쓰라고 권한다.

언제 쓰나: 모든 화면 설계에 적용한다. 3.50에서는 Material·Cupertino 위젯이 pub.dev의 material_ui·cupertino_ui 패키지로 나뉘어, 자체 디자인 시스템은 widgets 패키지만으로 만들 수 있다.

구현 요령:

- 재사용 조각은 위젯 클래스로: class PriceTag extends StatelessWidget { const PriceTag({super.key, required this.price}); ... }
- 변하지 않는 하위 트리는 const로: const SizedBox(height: 8)
- 디자인 시스템이 Material이면 package:material_ui, iOS 스타일이면 package:cupertino_ui를 쓴다.
- 같은 위젯 인스턴스를 다시 만나면 하위 재빌드가 멈추는 원리를 애니메이션에 쓴다(TransitionBuilder 패턴).

주의할 점:

- build() 안에서 반복적이고 비싼 작업을 하지 않는다. 조상이 재빌드될 때마다 자주 호출된다.
- 위젯을 돌려주는 헬퍼 함수는 위젯 클래스보다 재빌드 최적화에 불리하다.

예시:

- [Building user interfaces with Flutter](https://docs.flutter.dev/ui)

출처:

- [Building user interfaces with Flutter](https://docs.flutter.dev/ui)
- [Performance best practices](https://docs.flutter.dev/perf/best-practices)

### setState 범위 좁히기

Localize setState

분류: Flutter 3.50 문서 기준 (docs.flutter.dev)

State 객체에서 setState()를 부르면 그 아래 모든 위젯이 다시 빌드된다. 그래서 공식 성능 가이드는 실제로 바뀌는 부분의 하위 트리에서만 setState를 부르고, 트리 높은 곳에서 부르지 말라고 권한다.

언제 쓰나: 한 위젯의 일시적 상태(펼침 여부, 선택 탭, 입력 중인 값)는 setState로 충분하다. 바뀌는 부분을 별도 StatefulWidget으로 떼어 내 재빌드 범위를 줄인다.

구현 요령:

- 바뀌는 부분만 StatefulWidget으로 뺀다: class FavoriteButton extends StatefulWidget { ... }
- setState(() { _isFavorited = !_isFavorited; });
- 목록 상태 보존이 필요하면 PageStorageKey 등으로 스크롤 위치를 복원한다.

주의할 점:

- 화면 최상단 위젯에서 setState를 부르면 작은 변화에도 화면 전체가 재빌드된다.
- operator ==를 함부로 오버라이드하면 오히려 비교 비용이 커질 수 있다(가이드의 pitfalls 절).

예시:

- [Performance best practices — Control build() cost](https://docs.flutter.dev/perf/best-practices)

출처:

- [Performance best practices](https://docs.flutter.dev/perf/best-practices)

### 상태 관리 선택지

State Management Options

분류: Flutter 3.50 문서 기준 (docs.flutter.dev)

Flutter 문서는 내장 방식으로 위젯 단위 일시 상태용 setState, Flutter API만으로 상태 변경을 알리는 ValueNotifier·InheritedNotifier, 조상에서 자손으로 값을 전하는 InheritedWidget·InheritedModel을 든다. 그 밖의 패키지는 pub.dev의 state-management 토픽에서 앱 복잡도와 팀 선호에 따라 고르라고 안내한다.

언제 쓰나: 한 위젯 안의 상태는 setState로 시작하고, 여러 위젯이 공유하면 ChangeNotifier/ValueNotifier와 InheritedWidget 계열로 올린다. 팀 규모가 크고 일관된 구조가 필요하면 패키지를 검토한다.

구현 요령:

- final counter = ValueNotifier<int>(0); ValueListenableBuilder(valueListenable: counter, builder: (context, value, _) => Text('$value'))
- 앱 아키텍처 가이드는 ViewModel을 ChangeNotifier로 만드는 방식을 예시로 쓴다.
- 패키지 선택 기준: 앱 복잡도, 팀 선호, 해결하려는 구체적 문제

주의할 점:

- Provider 등 많은 패키지가 내부적으로 InheritedWidget을 쓴다. 원리를 모르고 패키지를 쌓으면 재빌드 범위를 놓치기 쉽다.

예시:

- [List of state management approaches](https://docs.flutter.dev/data-and-backend/state-mgmt/options)

출처:

- [List of state management approaches](https://docs.flutter.dev/data-and-backend/state-mgmt/options)

### 앱 아키텍처: MVVM과 repository

Recommended App Architecture

분류: Flutter 3.50 문서 기준 (docs.flutter.dev)

Flutter 아키텍처 권장 사항은 관심사 분리를 가장 중요한 원칙으로 두고, 데이터 계층과 UI 계층을 분명히 나누라고 강하게 권한다. UI 계층은 View와 ViewModel(MVVM)로, 데이터 계층은 repository 패턴으로 만들고, 데이터는 단방향으로 흐르며 모델은 불변으로 둔다.

언제 쓰나: 화면이 여러 개이고 여러 사람이 함께 유지보수하는 앱에 적용한다. 작은 앱은 같은 원칙을 가볍게 적용한다.

구현 요령:

- 위젯에는 로직을 두지 않는다. View에 남는 로직은 ViewModel 플래그에 따라 위젯을 보이거나 숨기는 간단한 if 정도다.
- 사용자 행동은 Command로 ViewModel에 전달한다(권장).
- repository가 API·DB 접근을 감싸 나머지 앱과 분리한다.
- 불변 데이터 모델: 바꿀 때는 새 인스턴스를 만든다(copyWith 등).

주의할 점:

- 위젯 안에서 API를 직접 부르면 테스트와 재사용이 어려워진다.

예시:

- [Guide to app architecture](https://docs.flutter.dev/app-architecture/guide)

출처:

- [Architecture recommendations](https://docs.flutter.dev/app-architecture/recommendations)
- [Guide to app architecture](https://docs.flutter.dev/app-architecture/guide)

### 적응형 레이아웃

Adaptive and Responsive Best Practices

분류: Flutter 3.50 문서 기준 (docs.flutter.dev)

Flutter 적응형 디자인 가이드는 기기 종류나 방향이 아니라 앱 창이 실제로 받은 공간으로 레이아웃을 정하라고 권한다. 같은 기기에서도 앱이 크기 조절 창, 멀티 윈도우, PIP로 실행될 수 있기 때문이다.

언제 쓰나: 태블릿·데스크톱·웹·폴더블까지 지원하는 앱에 적용한다. 터치를 먼저 해결하고 마우스·키보드 입력 지원을 더한다.

구현 요령:

- 창 크기로 판단: final width = MediaQuery.sizeOf(context).width; 또는 LayoutBuilder(builder: (context, constraints) => ...)
- Material이 권하는 적응형 중단점에 맞춰 레이아웃을 바꾼다.
- 큰 화면에서 입력창·상자가 가로 전체를 차지하지 않게 GridView나 최대 너비를 쓴다.
- 기기마다 잘하는 일에 맞춰 기능을 다르게 둔다(모바일은 촬영, 데스크톱은 정리 작업).

주의할 점:

- 앱 방향을 고정하지 않는다.
- MediaQuery의 orientation이나 OrientationBuilder로 트리 상단에서 레이아웃을 바꾸지 않는다.
- '폰인가 태블릿인가'를 검사하는 코드를 쓰지 않는다.

예시:

- [Best practices for adaptive design](https://docs.flutter.dev/ui/adaptive-responsive/best-practices)

출처:

- [Best practices for adaptive design](https://docs.flutter.dev/ui/adaptive-responsive/best-practices)


## SwiftUI (5개)

### @Observable 모델

Observable Data Models

분류: Apple SwiftUI 문서 기준 (2026-11 열람, Observation은 iOS 17+, Xcode 27부터 @State는 State() 매크로)

SwiftUI는 Observation으로 뷰와 데이터 모델을 연결한다. 모델에 @Observable 매크로를 붙이면, 뷰의 body가 실제로 읽은 속성만 추적해 그 속성이 바뀔 때만 뷰를 갱신한다.

언제 쓰나: iOS 17·macOS 14 이상을 대상으로 하는 앱의 모델 기본값이다. ObservableObject를 쓰던 기존 앱은 모델 하나씩 점진적으로 옮길 수 있다.

구현 요령:

- @Observable class Book: Identifiable { var title = "Sample Book Title"; var isAvailable = true }
- 뷰는 읽는 속성에만 의존한다: struct BookView: View { var book: Book; var body: some View { Text(book.title) } }
- 계산 속성도 추적된다: var availableBooksCount: Int { books.filter(\.isAvailable).count }
- 옮길 때: StateObject → @State, EnvironmentObject → @Environment, ObservedObject 제거

주의할 점:

- Observable 프로토콜만 채택하고 매크로를 붙이지 않으면 관찰 기능이 생기지 않는다.
- List 콘텐츠 클로저처럼 body가 나중에 호출하는 클로저 안에서 읽은 속성은 그 뷰의 의존성이 아니다.

예시:

- [Managing model data in your app](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)
- [Migrating from ObservableObject to the Observable macro](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro)

출처:

- [Managing model data in your app](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)
- [Migrating from the Observable Object protocol to the Observable macro](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro)

### @State로 source of truth 소유

Owning State with @State

분류: Apple SwiftUI 문서 기준 (2026-11 열람, Observation은 iOS 17+, Xcode 27부터 @State는 State() 매크로)

@State는 SwiftUI가 저장소를 관리하는 값으로, 뷰 계층의 source of truth다. Apple 문서는 그 값이 필요한 가장 높은 뷰에서 private으로 선언하고, 하위 뷰에는 읽기용 값이나 쓰기용 Binding으로 나눠 주라고 권한다.

언제 쓰나: 뷰와 그 하위 뷰에서만 쓰는 로컬 상태, 그리고 App·Scene·View가 소유하는 @Observable 모델 인스턴스에 쓴다.

구현 요령:

- @State private var isPlaying = false
- 하위 뷰에 쓰기 권한 주기: PlayButton(isPlaying: $isPlaying) / struct PlayButton: View { @Binding var isPlaying: Bool }
- 모델 소유: @State private var library = Library()
- 무거운 초기화는 .task 수정자로 미룬다.

주의할 점:

- @State 기본값은 SwiftUI가 뷰를 만들 때마다 평가되므로 자주 갱신되는 뷰에서 비싼 객체를 기본값으로 만들지 않는다.
- ObservableObject를 @State에 넣으면 참조가 바뀔 때만 갱신되고 속성 변경에는 반응하지 않는다.
- Xcode 27부터 @State는 State() 매크로로 처리된다.

예시:

- [State](https://developer.apple.com/documentation/swiftui/state)

출처:

- [State](https://developer.apple.com/documentation/swiftui/state)

### Bindable과 environment로 모델 공유

Sharing Models with @Bindable and Environment

분류: Apple SwiftUI 문서 기준 (2026-11 열람, Observation은 iOS 17+, Xcode 27부터 @State는 State() 매크로)

Observation에서는 하위 뷰에 모델 참조를 그대로 넘기면 속성 변경이 반영되고, TextField처럼 Binding이 필요할 때만 @Bindable로 감싼다. 계층 여러 곳이 쓰는 모델은 environment에 넣어 중간 뷰를 거치지 않고 꺼낸다.

언제 쓰나: 계층이 얕으면 참조를 넘기고, 깊거나 누가 쓸지 모르면 environment를 쓴다. environment에 없을 수 있는 객체는 옵셔널로 꺼낸다.

구현 요령:

- 편집 뷰: struct BookEditView: View { @Bindable var book: Book; var body: some View { TextField("Title", text: $book.title) } }
- 넣기: ContentView().environment(library)
- 꺼내기: @Environment(Library.self) private var library
- 없을 수 있으면: @Environment(Library.self) private var library: Library?

주의할 점:

- 타입을 키로 non-optional로 꺼냈는데 environment에 없으면 실행 중 오류가 난다.

예시:

- [Managing model data in your app — Share model data](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)

출처:

- [Managing model data in your app](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)

### 뷰 합성

Declaring and Composing Custom Views

분류: Apple SwiftUI 문서 기준 (2026-11 열람, Observation은 iOS 17+, Xcode 27부터 @State는 State() 매크로)

SwiftUI 뷰는 View 프로토콜을 따르는 구조체이고, body 계산 속성에서 기본 뷰와 직접 만든 뷰를 조합해 화면을 그린다. SwiftUI는 사용자 입력이나 시스템 이벤트로 갱신이 필요할 때마다 body를 다시 읽는다.

언제 쓰나: 모든 화면 설계에 적용한다. 큰 body는 의미 단위의 작은 뷰로 나누고 수정자로 모양을 정한다.

구현 요령:

- struct MyView: View { var body: some View { VStack { Text("Hello"); Text("World") } } }
- 반복 조각은 별도 뷰로: struct BookRow: View { var book: Book; var body: some View { ... } }
- 수정자로 꾸미기: Text("Title").font(.headline).padding()

주의할 점:

- body는 자주 다시 계산된다. 무거운 작업을 body 안에서 하지 않는다.

예시:

- [Declaring a custom view](https://developer.apple.com/documentation/swiftui/declaring-a-custom-view)

출처:

- [Declaring a custom view](https://developer.apple.com/documentation/swiftui/declaring-a-custom-view)

### NavigationStack 경로와 NavigationSplitView

NavigationStack and NavigationSplitView

분류: Apple SwiftUI 문서 기준 (2026-11 열람, Observation은 iOS 17+, Xcode 27부터 @State는 State() 매크로)

NavigationStack은 루트 뷰 위에 화면을 쌓고, navigationDestination(for:)로 데이터 타입과 목적지 뷰를 묶는다. 경로를 Binding으로 주면 코드에서 스택을 읽고 바꿀 수 있다. NavigationSplitView는 2~3단 열 구성을 만들고 좁은 화면에서는 스택으로 접힌다.

언제 쓰나: iPhone 중심의 단일 흐름은 NavigationStack, iPad·Mac에서 사이드바-목록-상세 구성이 필요하면 NavigationSplitView를 루트로 쓴다.

구현 요령:

- NavigationStack { List(parks) { park in NavigationLink(park.name, value: park) }.navigationDestination(for: Park.self) { park in ParkDetails(park: park) } }
- 경로 제어: @State private var presentedParks: [Park] = []; NavigationStack(path: $presentedParks) { ... }
- 여러 타입 경로: NavigationPath
- 분할 뷰: NavigationSplitView { SidebarList(selection: $selection) } detail: { Detail(item: selection) }

주의할 점:

- NavigationSplitView는 watchOS·tvOS와 iPhone 같은 좁은 크기에서 모든 열을 스택으로 접는다. 접힌 상태에서도 흐름이 자연스러운지 확인한다.

예시:

- [NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack)
- [NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview)

출처:

- [NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack)
- [NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview)


## Jetpack Compose (7개)

### 상태 호이스팅

State Hoisting

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

상태 호이스팅은 composable 안의 상태를 호출하는 쪽으로 올려, composable을 값과 이벤트 콜백만 받는 상태 없는 함수로 만드는 패턴이다. Android 문서는 상태를 읽고 쓰는 모든 composable의 가장 낮은 공통 조상까지만 올리라고 권한다.

언제 쓰나: 여러 composable이 같은 상태를 읽거나 바꿀 때, 재사용·테스트를 위해 상태 없는 버전이 필요할 때 쓴다. UI 요소 내부 상태는 composable 안에 두어도 된다.

구현 요령:

- 상태 없는 버전: @Composable fun HelloContent(name: String, onNameChange: (String) -> Unit)
- 호출하는 쪽이 소유: var name by rememberSaveable { mutableStateOf("") }; HelloContent(name = name, onNameChange = { name = it })
- UI 로직이 복잡하면 plain state holder 클래스로 옮긴다.
- 비즈니스 로직과 화면 상태는 ViewModel이 소유한다.

주의할 점:

- 필요 이상 높이 올리면 관련 없는 composable까지 리컴포지션된다. 상태는 쓰이는 곳에 가깝게 둔다.
- 상태를 하위 composable에 그대로 넘기지 말고 필요한 값만 넘긴다.

예시:

- [Where to hoist state](https://developer.android.com/develop/ui/compose/state-hoisting)

출처:

- [Where to hoist state](https://developer.android.com/develop/ui/compose/state-hoisting)
- [State and Jetpack Compose](https://developer.android.com/develop/ui/compose/state)

### 단방향 데이터 흐름

Unidirectional Data Flow in Compose

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

Compose에서 상태는 아래로 흐르고 이벤트는 위로 흐른다. 탭·텍스트 변경 같은 모든 입력을 이벤트로 표현해 ViewModel이 처리하고 UI 상태를 갱신하며, UI 계층은 이벤트 핸들러 밖에서 상태를 바꾸지 않는다.

언제 쓰나: ViewModel을 쓰는 화면 전체에 적용한다. 각 composable은 필요한 최소한의 정보만 받게 매개변수를 정한다.

구현 요령:

- ViewModel이 상태를 소유하고 읽기 전용으로 노출한다: private val _uiState = mutableStateOf<UiState>(UiState.SignedOut); val uiState: State<UiState> get() = _uiState
- 이벤트 전달: MyScreen(uiState = uiState, onSave = viewModel::save)
- composable 매개변수는 객체 전체보다 필요한 필드만 받는다.

주의할 점:

- 이벤트 핸들러 밖(composition 중)에서 상태를 바꾸면 동시성 문제와 예측하기 어려운 화면이 생긴다.

예시:

- [Architecting your Compose UI](https://developer.android.com/develop/ui/compose/architecture)

출처:

- [Architecting your Compose UI](https://developer.android.com/develop/ui/compose/architecture)

### remember와 rememberSaveable

remember and rememberSaveable

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

composable 함수는 자주 다시 실행되므로, 리컴포지션을 넘어 값을 유지하려면 remember를 쓴다. remember는 구성 변경(화면 회전 등)을 넘지 못하므로, 그때도 남아야 하는 값은 rememberSaveable로 Bundle에 저장한다.

언제 쓰나: 입력 중인 텍스트, 펼침 여부 같은 UI 상태는 rememberSaveable, 계산 비용이 큰 객체 캐시는 remember로 둔다.

구현 요령:

- var expanded by remember { mutableStateOf(false) }
- var name by rememberSaveable { mutableStateOf("") }
- 비싼 계산 캐시: val sortedContacts = remember(contacts, comparator) { contacts.sortedWith(comparator) }

주의할 점:

- composable 안에서 기기 저장소 읽기 같은 비싼 작업을 하면 애니메이션 프레임마다 실행되어 버벅임이 생긴다.
- Compose는 Compose State 객체의 변경만 추적한다. 일반 변수나 가변 리스트를 바꿔도 리컴포지션되지 않는다.

예시:

- [State and Jetpack Compose](https://developer.android.com/develop/ui/compose/state)

출처:

- [State and Jetpack Compose](https://developer.android.com/develop/ui/compose/state)
- [Thinking in Compose](https://developer.android.com/develop/ui/compose/mental-model)

### 리컴포지션 최적화

Recomposition Performance Best Practices

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

Compose 성능 가이드는 비싼 계산을 remember로 캐시하고, lazy 목록에 key와 contentType을 주고, 빠르게 바뀌는 상태는 derivedStateOf(Compose Runtime 1.13 이상은 computedStateOf)로 필요한 변화만 걸러 내라고 권한다. 상태 읽기는 가능한 한 늦춰 레이아웃·그리기 단계에서 하게 한다.

언제 쓰나: 스크롤 위치에 따라 버튼을 보여 주는 경우, 애니메이션 값이 매 프레임 바뀌는 경우, 큰 목록을 다루는 경우에 점검한다.

구현 요령:

- lazy 키: items(items = notes, key = { note -> note.id }) { note -> NoteRow(note) }
- 필요한 변화만: val showButton by remember { derivedStateOf { listState.firstVisibleItemIndex > 0 } }
- 읽기 늦추기: 빠르게 바뀌는 값은 Modifier.offset { ... } 같은 람다형 수정자나 drawBehind에서 읽는다.
- 목록 항목 종류가 여럿이면 contentType = { it.type }

주의할 점:

- composition 중 이미 읽은 상태에 다시 쓰는 '역방향 쓰기'는 무한 리컴포지션을 부른다. composition 안에서 상태에 쓰지 않는다.
- lazy 목록에서 indexOf를 부르지 말고 itemsIndexed를 쓴다.

예시:

- [Follow best practices (Compose performance)](https://developer.android.com/develop/ui/compose/performance/bestpractices)

출처:

- [Follow best practices](https://developer.android.com/develop/ui/compose/performance/bestpractices)

### 안정성과 strong skipping

Stability and Strong Skipping

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

Compose는 composable의 입력을 비교해 리컴포지션을 건너뛸지 정한다. 안정적인 매개변수는 equals로 비교하고, Kotlin 2.0.20부터 기본인 strong skipping 모드에서는 불안정한 매개변수도 같은 인스턴스(===)면 건너뛴다.

언제 쓰나: 리컴포지션이 예상보다 많을 때 Compose 컴파일러 보고서로 불안정한 타입을 찾는다. UI 모델은 불변 클래스로 만드는 것이 기본이다.

구현 요령:

- 불변 UI 모델: data class Contact(val name: String, val number: String)
- 불안정 타입을 제자리에서 바꾸지 말고 새 인스턴스를 넘긴다.
- 컴파일러 지표로 composable과 타입의 안정성을 확인한다.

주의할 점:

- 불안정 클래스의 속성을 제자리에서 바꾸면(contact.name = ...) strong skipping에서 같은 인스턴스로 보여 리컴포지션되지 않는다.
- 값이 같아도 새로 만든 불안정 인스턴스를 넘기면 리컴포지션이 강제된다.

예시:

- [Stability in Compose](https://developer.android.com/develop/ui/compose/performance/stability)

출처:

- [Stability in Compose](https://developer.android.com/develop/ui/compose/performance/stability)

### 부수 효과 API

Side-effects in Compose

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

composable은 부수 효과가 없어야 하므로, 앱 상태를 바꾸는 작업은 생명주기를 아는 효과 API 안에서 한다. LaunchedEffect는 composition에 들어갈 때 코루틴을 시작하고, 키가 바뀌면 취소 후 다시 시작하며, 나가면 취소한다.

언제 쓰나: 스낵바 표시, 일정 간격 작업, 키에 따라 다시 시작해야 하는 suspend 작업은 LaunchedEffect, 리스너 등록과 해제는 DisposableEffect로 한다.

구현 요령:

- LaunchedEffect(pulseRateMs) { while (isActive) { delay(pulseRateMs); ... } }
- 오래 사는 효과 안에서 최신 값 참조: val currentOnTimeout by rememberUpdatedState(onTimeout)
- 등록·해제: DisposableEffect(lifecycleOwner) { ... onDispose { ... } }

주의할 점:

- composable 본문에서 직접 부수 효과를 실행하면 리컴포지션마다, 순서 없이, 때로는 병렬로 실행될 수 있다.

예시:

- [Side-effects in Compose](https://developer.android.com/develop/ui/compose/side-effects)

출처:

- [Side-effects in Compose](https://developer.android.com/develop/ui/compose/side-effects)
- [Thinking in Compose](https://developer.android.com/develop/ui/compose/mental-model)

### 창 크기 클래스로 적응형 레이아웃

Adaptive Layouts with Window Size Classes

분류: Jetpack Compose 문서 기준 (2026-11 열람, 최신 BOM 2026.11.01)

적응형 앱은 창 크기에 따라 레이아웃 구성 요소를 바꾸고 내용을 보이거나 숨긴다. Android 문서는 기기 종류 대신 앱 창 크기로 판단하는 창 크기 클래스를 레이아웃 결정 기준으로 쓰라고 권하며, 창 크기 클래스에 따라 한 번에 보이는 콘텐츠 창 수를 정한다.

언제 쓰나: 폴더블, 태블릿, 데스크톱 창 모드, 멀티 윈도우를 지원하는 앱에 쓴다. Google Play도 큰 화면 품질을 추천에 반영한다.

구현 요령:

- val windowSizeClass = currentWindowAdaptiveInfo().windowSizeClass
- 작은 창에서는 목록과 상세를 번갈아, 넓은 창에서는 두 창을 나란히 보여 준다.
- 창 크기는 언제든 바뀌므로 회전·크기 조절 때 상태가 유지되게 rememberSaveable과 ViewModel을 쓴다.

주의할 점:

- 기기 종류나 화면 방향으로 레이아웃을 정하면 멀티 윈도우와 크기 조절 창에서 틀어진다.

예시:

- [About adaptive layouts](https://developer.android.com/develop/ui/compose/layouts/adaptive)

출처:

- [About adaptive layouts](https://developer.android.com/develop/ui/compose/layouts/adaptive)


## 프레임워크 선택 (6개)

### 콘텐츠 중심 사이트

Choosing for Content-driven Sites

분류: Astro 7 문서, State of JS 2025 (2026-11 열람)

블로그, 문서, 마케팅, 출판 사이트처럼 콘텐츠를 보여 주는 것이 핵심이면 서버 렌더링과 최소 JS가 유리하다. Astro는 스스로 콘텐츠 중심·서버 우선·기본 JS 0을 설계 원칙으로 내세우고, State of JS 2025 메타 프레임워크 부문에서 만족도 1위였다.

언제 쓰나: 상호작용이 일부 위젯에 한정되고 검색 노출과 첫 로딩 속도가 중요할 때 Astro 같은 아일랜드 방식이나 정적 생성 중심 도구를 먼저 검토한다. 로그인 후 대부분이 앱처럼 동작한다면 아래 '앱형 화면' 항목을 본다.

구현 요령:

- 콘텐츠는 콘텐츠 컬렉션이나 CMS loader로, 상호작용은 client:* 아일랜드로 나눈다.
- 같은 사이트 안에 동적 영역이 있으면 서버 아일랜드나 on-demand 렌더링으로 일부만 동적으로 만든다.
- Nuxt route rules나 Next.js PPR처럼 경로별·영역별로 정적과 동적을 섞는 방식도 비교한다.

주의할 점:

- 조사 결과의 만족도는 사용자층과 용도가 다른 도구끼리 비교한 값이다. 우리 프로젝트의 요구사항(팀 경험, 호스팅, 상호작용 비율)을 먼저 따진다.

예시:

- [Why Astro?](https://docs.astro.build/en/concepts/why-astro/)

출처:

- [Why Astro?](https://docs.astro.build/en/concepts/why-astro/)
- [State of JavaScript 2025: Meta-Frameworks](https://2025.stateofjs.com/en-US/libraries/meta-frameworks/)

### 앱형 화면(대시보드·관리 도구)

Choosing for App-like Dashboards

분류: htmx 에세이, Angular 22 문서, State of JS 2025 (2026-11 열람)

로그인 뒤 대부분의 화면이 필터, 표, 차트처럼 서로 얽힌 상태로 움직이는 대시보드는 컴포넌트 프레임워크가 잘 맞는다. htmx 에세이도 UI 요소 사이 의존이 많고 상태가 매우 자주 바뀌는 경우는 하이퍼미디어 방식에 맞지 않는다고 본다.

언제 쓰나: 실시간 갱신, 복잡한 클라이언트 상태, 오프라인이 필요하면 React·Vue·Angular·Svelte·Solid 같은 컴포넌트 프레임워크를 쓴다. 정해진 블록 안에서만 갱신되는 CRUD 관리 화면은 htmx나 Turbo로도 충분할 수 있다.

구현 요령:

- 대형 팀과 일관된 규약이 중요하면 DI·폼·라우팅·SSR이 한 프레임워크 안에 있는 Angular 같은 통합형을 검토한다.
- 서버 데이터가 대부분이면 React Router의 loader/action이나 Nuxt useFetch처럼 프레임워크의 데이터 계층에 상태를 맡겨 클라이언트 상태를 줄인다.
- SSR이 필요 없는 내부 도구는 Nuxt routeRules의 ssr: false나 SPA 모드도 선택지다.

주의할 점:

- 대시보드 목적의 앱에 콘텐츠 사이트용 도구를 고르면 상호작용이 늘수록 아일랜드 사이 상태 공유가 부담이 된다.
- State of JS 2025에서 개발자들이 꼽은 프론트엔드 프레임워크의 주요 불편은 성능, 상태 관리, 생태계 복잡성이었다. 선택 전 이 셋에 대한 팀의 기준을 정한다.

예시:

- [When Should You Use Hypermedia? — Not A Good Fit If…](https://htmx.org/essays/when-to-use-hypermedia/)

출처:

- [When Should You Use Hypermedia?](https://htmx.org/essays/when-to-use-hypermedia/)
- [What is Angular?](https://angular.dev/overview)
- [State of JavaScript 2025: Front-end Frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/)

### 커머스(정적·동적 혼합)

Choosing for E-commerce

분류: Next.js 16.4, Nuxt 4.x, Astro 7 문서 (2026-11 열람)

상품 목록과 상세는 대부분 모든 사용자에게 같고 장바구니·추천·가격은 사용자나 요청에 따라 달라, 한 페이지 안에서 정적·캐시·동적 렌더링을 섞는 능력이 핵심이다. Next.js의 Partial Prerendering, Nuxt의 route rules, Astro의 서버 아일랜드가 이 문제를 각기 다른 방식으로 푼다.

언제 쓰나: 페이지 단위로 캐시 정책이 갈리면 Nuxt routeRules(prerender, swr, isr), 한 페이지 안에서 영역 단위로 갈리면 Next.js PPR이나 Astro server:defer를 비교한다.

구현 요령:

- Next.js: 상품 정보는 'use cache'로 정적 셸에, 장바구니는 cookies()를 읽고 Suspense로 감싸 스트리밍
- Nuxt: '/products/**': { swr: 3600 }, '/cart': { ssr: false } 처럼 경로별 정책
- Astro: 정적 상품 페이지 안에 <Cart server:defer>로 사용자별 영역만 지연 렌더링
- 어느 쪽이든 결제·가격 확인은 서버에서 다시 검증한다.

주의할 점:

- Nuxt의 isr CDN 캐시처럼 일부 기능은 특정 호스팅 플랫폼에서만 동작한다. 배포 환경을 먼저 정한다.
- 사용자별 데이터를 공유 캐시에 넣는 실수(Angular resource의 SSR 캐시 id 경고와 같은 문제)는 다른 사용자에게 정보를 노출한다.

예시:

- [Next.js Caching — Static, cached, and streaming](https://nextjs.org/docs/app/getting-started/caching)
- [Nuxt Rendering Modes — Hybrid Rendering](https://nuxt.com/docs/4.x/guide/concepts/rendering)
- [Astro Server islands](https://docs.astro.build/en/guides/server-islands/)

출처:

- [Next.js — Caching](https://nextjs.org/docs/app/getting-started/caching)
- [Nuxt — Rendering Modes](https://nuxt.com/docs/4.x/guide/concepts/rendering)
- [Astro — Server islands](https://docs.astro.build/en/guides/server-islands/)

### HTML 중심 접근 대 SPA

Hypermedia-driven vs. SPA

분류: htmx 에세이(2022), State of JS 2025 (2026-11 열람)

서버가 HTML을 보내고 JS를 조금 더하는 방식(htmx, Hotwire, Alpine)과 클라이언트에서 앱을 실행하는 SPA 방식은 상호 배타적이지 않다. Rich Harris가 'Transitional' 앱이라 부른, 둘을 섞는 방식을 htmx 저자도 지지한다.

언제 쓰나: 서버 팀이 화면까지 맡고 상호작용이 블록 단위라면 HTML 중심 방식이 코드와 빌드 체계를 줄인다. 상호작용이 화면 전체에 얽혀 있으면 SPA나 메타 프레임워크를 쓴다.

구현 요령:

- React Router·SvelteKit·Next.js의 점진적 향상 폼은 SPA 프레임워크 안에서 HTML 폼의 장점을 가져오는 중간 지점이다.
- State of JS 2025 사용량 순위에서 Alpine.js와 HTMX가 서로 자리를 바꾼 것 외에는 프레임워크 순위 변화가 없었다는 점은 HTML 중심 도구가 주류 선택지 안에 자리 잡았다는 신호로 읽을 수 있다.
- 기존 서버 렌더링 앱이라면 Turbo Drive·hx-boost로 전체 새로고침만 먼저 없애 본다.

주의할 점:

- 오프라인 지원, 매우 잦은 상태 갱신, 복잡한 클라이언트 의존 관계는 HTML 중심 방식의 약점이다.

예시:

- [When Should You Use Hypermedia?](https://htmx.org/essays/when-to-use-hypermedia/)
- [Turbo Handbook](https://turbo.hotwired.dev/handbook/introduction)

출처:

- [When Should You Use Hypermedia?](https://htmx.org/essays/when-to-use-hypermedia/)
- [State of JavaScript 2025: Front-end Frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/)
- [React Router — Progressive Enhancement](https://reactrouter.com/explanation/progressive-enhancement)

### 크로스플랫폼 모바일 UI 선택

Choosing a Mobile UI Stack

분류: React Native 0.88, Flutter 3.50, SwiftUI·Compose 공식 문서 (2026-11 열람)

React Native는 React 지식과 웹 생태계를 쓰면서 네이티브 컴포넌트로 렌더링하고, Flutter는 자체 위젯 렌더링으로 여러 플랫폼에서 같은 모습을 낸다. SwiftUI와 Jetpack Compose는 각 플랫폼의 공식 선언형 UI로, 플랫폼 기능과 최신 OS 지원이 가장 빠르다.

언제 쓰나: 웹 팀이 React를 쓰고 있고 웹·앱 코드 공유가 중요하면 React Native+Expo, 디자인을 플랫폼마다 똑같이 맞추고 Dart를 받아들일 수 있으면 Flutter, 한 플랫폼 경험을 깊게 다듬어야 하면 SwiftUI·Compose를 쓴다.

구현 요령:

- React Native 문서는 새 앱에 Expo 같은 프레임워크를 권한다.
- Flutter 3.50은 Material·Cupertino를 별도 패키지로 나눠 자체 디자인 시스템을 만들기 쉬워졌다.
- 어느 쪽이든 상태 호이스팅·단방향 데이터 흐름·적응형 레이아웃(창 크기 기준) 원칙은 같다.

주의할 점:

- 크로스플랫폼 도구도 플랫폼별 코드(.ios/.android, 플랫폼 채널)는 남는다. 차이가 큰 화면은 따로 만들 각오를 한다.
- State of JS 2025 응답자 가운데 Expo를 '기타 메타 프레임워크'로 직접 적은 응답이 있었지만, 이 조사는 모바일 스택 비교 조사가 아니므로 선택 근거로 쓰지 않는다.

예시:

- [React Native — Get Started](https://reactnative.dev/docs/environment-setup)
- [Flutter — Building user interfaces](https://docs.flutter.dev/ui)

출처:

- [React Native — Get Started](https://reactnative.dev/docs/environment-setup)
- [Flutter — Building user interfaces](https://docs.flutter.dev/ui)
- [SwiftUI — Managing model data](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)
- [Compose — Architecting your UI](https://developer.android.com/develop/ui/compose/architecture)

### 조사 자료 읽는 법: 사용량과 만족도

Reading Developer Surveys

분류: State of JS 2025 결과 기준 (2026-11 열람)

State of JS 2025는 프론트엔드 프레임워크의 사용량 순위가 1년 동안 거의 바뀌지 않았고, Solid가 5년 연속 만족도 1위이지만 사용률은 약 10%라고 보고한다. 메타 프레임워크에서는 Next.js 사용량이 계속 늘면서 만족도는 떨어져 1위 Astro와의 만족도 격차가 39%였다.

언제 쓰나: 후보를 좁힐 때 참고 자료로 쓰되, 사용량(채용·생태계 크기)과 만족도(써 본 사람의 평가)를 따로 읽는다. 응답자 한 명이 평생 써 본 프론트엔드 프레임워크는 평균 2.6개였다.

구현 요령:

- 사용량이 높으면 라이브러리·채용·자료가 많다는 뜻이다.
- 만족도가 높고 사용량이 낮으면 특정 용도에서 평가가 좋은 도구일 수 있으니 그 용도가 우리와 맞는지 본다.
- 조사 시점에 정식 출시 전이었던 도구(예: TanStack Start)는 기타 응답에만 나타나므로 다음 해 결과를 함께 본다.

주의할 점:

- 조사 응답자는 전체 개발자를 대표하지 않는다. 숫자를 '좋은 프레임워크 순위'로 읽지 않는다.

예시:

- [State of JavaScript 2025: Front-end Frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/)
- [State of JavaScript 2025: Meta-Frameworks](https://2025.stateofjs.com/en-US/libraries/meta-frameworks/)

출처:

- [State of JavaScript 2025: Front-end Frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/)
- [State of JavaScript 2025: Meta-Frameworks](https://2025.stateofjs.com/en-US/libraries/meta-frameworks/)


## API 경계 (18개)

### 개발 서버 프록시

Dev server proxy

분류: webpack-dev-server 시절부터 쓰인 관행. Vite server.proxy, Angular CLI proxyConfig

로컬 개발 서버가 /api 같은 경로의 요청을 실제 백엔드로 넘겨 주는 설정이다. 브라우저 입장에서는 같은 출처로 요청하므로 개발 중 CORS 설정 없이 백엔드를 붙일 수 있다.

언제 쓰나: 프론트엔드와 백엔드를 다른 포트·호스트에서 띄우는 거의 모든 팀에 맞다. 운영 환경의 경로 구조를 흉내 내는 용도이므로 운영 프록시(리버스 프록시·BFF)를 따로 정해야 한다.

구현 요령:

- Vite: server.proxy: { '/api': { target: 'http://localhost:3000', changeOrigin: true, rewrite: p => p.replace(/^\/api/, '') } }
- Angular: src/proxy.conf.json에 { "/api/**": { "target": "http://localhost:3000", "secure": false } }를 두고 angular.json의 serve 옵션에 proxyConfig로 연결한다
- 운영에서 쓸 경로 접두사(/api)를 개발 프록시에도 똑같이 써서, 코드가 환경마다 다른 기본 URL을 갖지 않게 한다
- WebSocket·HMR까지 넘겨야 하면 ws 옵션을 켠다(Vite는 http-proxy-3 기반)

주의할 점:

- Vite 문서는 WebSocket 요청의 Origin을 검사하지 않으므로 대상 서버가 Origin을 확인해야 한다고 적는다 — 개발 서버를 외부에 열면 CSRF에 노출될 수 있다
- Angular CLI는 프록시 설정 파일을 바꾸면 ng serve를 다시 시작해야 반영된다
- 개발에서만 프록시로 숨긴 CORS·쿠키 문제가 운영 배포에서 처음 드러날 수 있다

예시:

- [Vite — Server Options (server.proxy)](https://vite.dev/config/server-options)
- [Angular — Serving Angular apps for development (proxy)](https://angular.dev/tools/cli/serve)

출처:

- [Vite — Server Options (server.proxy)](https://vite.dev/config/server-options)
- [Angular — Serving Angular apps for development (proxy)](https://angular.dev/tools/cli/serve)

### 같은 출처 리버스 프록시

Same-origin reverse proxy

정적 파일을 내보내는 호스트(CDN·웹 서버)가 /api/* 요청을 백엔드로 넘기도록 해서, 브라우저가 보기에 화면과 API가 한 출처에 있게 만드는 구성이다. CORS preflight가 사라지고, 퍼스트 파티 쿠키를 그대로 쓸 수 있다.

언제 쓰나: SPA와 API가 서로 다른 도메인에 있고 쿠키 기반 세션을 쓰려는 경우에 먼저 검토한다. API가 이미 여러 외부 클라이언트용 공개 API라면 CORS를 제대로 설정하는 편이 단순할 수 있다.

구현 요령:

- Netlify: _redirects에 '/api/*  https://api.example.com/:splat  200' — 상태 코드 200을 주면 주소창은 그대로 두고 서버가 대신 가져오는 rewrite가 된다
- Next.js: next.config.js의 rewrites()로 source '/api/:path*'를 외부 destination으로 넘긴다 — 문서는 rewrite가 URL 프록시처럼 동작해 목적지 경로를 가린다고 설명한다
- Vercel rewrites, Nginx location /api { proxy_pass ... }처럼 플랫폼이 제공하는 설정을 먼저 쓴다
- 프록시가 넘길 헤더를 고른다 — Cookie·Authorization을 통째로 넘기지 말고 백엔드가 필요한 것만 보낸다

주의할 점:

- Cloudflare Pages의 _redirects 프록시는 사이트 안의 상대 경로만 지원하고 외부 도메인으로 넘길 수 없다 — 플랫폼별 제약을 먼저 확인한다
- 프록시를 하나 더 거치므로 레이턴시와 장애 지점이 늘어난다
- CDN 캐시 규칙이 /api 응답까지 캐시하지 않도록 Cache-Control을 명시한다

예시:

- [Netlify — Rewrites and proxies](https://docs.netlify.com/routing/redirects/rewrites-proxies/)
- [Next.js — rewrites](https://nextjs.org/docs/app/api-reference/config/next-config-js/rewrites)

출처:

- [Netlify — Rewrites and proxies](https://docs.netlify.com/routing/redirects/rewrites-proxies/)
- [Next.js — rewrites](https://nextjs.org/docs/app/api-reference/config/next-config-js/rewrites)
- [Cloudflare Pages — Redirects](https://developers.cloudflare.com/pages/configuration/redirects/)
- [Vercel — Rewrites](https://vercel.com/docs/rewrites)
- [MDN — Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)

### route handler를 프록시로 쓰기

Framework route handlers as a proxy

분류: Next.js App Router(2023~), Nuxt 3 Nitro 서버

Next.js Route Handler, Nuxt server/api, Nitro route rules처럼 프론트엔드 프레임워크에 들어 있는 서버 코드로 백엔드 호출을 중계하는 방식이다. 단순 전달은 설정(rewrite)으로, 검증·인증·응답 변환이 필요하면 핸들러 코드로 나눈다.

언제 쓰나: 별도 BFF 서비스를 운영할 여력은 없지만 서버 쪽에서 토큰을 붙이거나 응답을 줄여야 할 때 맞다. 백엔드가 이미 화면에 맞는 API를 주고 인증도 쿠키로 끝난다면 rewrite만으로 충분하다.

구현 요령:

- Next.js 문서 기준: 단순 전달은 rewrites나 proxy rewrite, 요청 검증·백엔드 인증·응답 변환이 필요하면 Route Handler를 쓴다
- Nuxt: ~~/server/api 아래 파일은 자동으로 /api 접두사를 갖는 서버 라우트가 된다 — export default defineEventHandler(...)
- Nitro routeRules: 라우트 패턴마다 redirect·proxy·cache·CORS·헤더를 핸들러 코드 없이 설정으로 붙인다
- 백엔드로는 필요한 헤더와 자격 증명만 보낸다 — Next.js 문서는 들어온 헤더를 모두 복사하면 사용자의 Cookie·Authorization까지 넘어간다고 경고한다

주의할 점:

- Next.js는 Server Component에서 자기 Route Handler를 fetch하지 말라고 한다 — 빌드 시 프리렌더에서는 서버가 없어 실패하고, 요청 시에도 HTTP 왕복이 하나 더 생긴다
- 서버리스로 배포되면 핸들러 간 상태 공유·파일 쓰기·장시간 연결(WebSocket)이 안 된다
- Route Handler는 누구나 호출할 수 있는 공개 엔드포인트다 — 인증·권한·레이트 리밋을 핸들러마다 건다

예시:

- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)
- [Nuxt — server directory](https://nuxt.com/docs/guide/directory-structure/server)

출처:

- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)
- [Nuxt — server directory](https://nuxt.com/docs/guide/directory-structure/server)
- [Nitro — Routing (Route rules)](https://nitro.build/guide/routing)

### 비밀 키를 서버에 두는 프록시

Secret-holding API proxy

서드파티 API 키처럼 브라우저에 내려가면 안 되는 비밀 값을 서버 쪽 프록시만 알게 하고, 브라우저는 그 프록시를 호출하게 하는 구성이다. 번들에 들어간 값은 누구나 읽을 수 있으므로 클라이언트에서 직접 호출하면 키가 노출된다.

언제 쓰나: 결제·지도·LLM·검색처럼 요금이나 권한이 붙은 키를 쓰는 모든 경우에 필요하다. 처음부터 공개용(publishable)으로 설계된 키는 그대로 브라우저에 둬도 된다.

구현 요령:

- 키는 서버 환경 변수에만 둔다 — Vite는 VITE_, Next.js는 NEXT_PUBLIC_ 접두사가 붙은 변수만 번들에 들어간다
- 프록시는 허용한 엔드포인트·메서드만 넘긴다 — 임의 URL을 받아 넘기는 범용 프록시로 만들지 않는다
- 사용자 인증과 레이트 리밋을 프록시에 둬서, 남이 프록시를 공짜 API 게이트로 쓰지 못하게 한다
- 브라우저가 대용량 파일을 직접 저장소에 올려야 하면 키 대신 권한과 기간을 좁힌 서명 URL을 발급한다(Valet Key 패턴)

주의할 점:

- 프록시가 백엔드 오류 메시지를 그대로 돌려주면 내부 정보가 샌다 — Next.js 문서도 오류 응답에 민감한 정보를 넣지 말라고 한다
- CDN이 인증된 응답을 Cache-Control: public으로 캐시하면 핸들러의 권한 검사를 건너뛴 채 다른 사용자에게 나갈 수 있다

예시:

- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

출처:

- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)
- [Vite — Env Variables and Modes](https://vite.dev/guide/env-and-mode)
- [Next.js — Environment variables](https://nextjs.org/docs/app/guides/environment-variables)
- [Azure Architecture Center — Valet Key pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key)

### BFF

Backend for Frontend

분류: Phil Calçado가 SoundCloud에서 이름 붙임, Sam Newman 정리(2015)

하나의 사용자 경험(웹, iOS, 서드파티 등)만을 위해 두는 서버 쪽 구성 요소다. Sam Newman은 화면 앱을 경계 밖의 클라이언트와 경계 안의 BFF 두 부분으로 보라고 하며, BFF는 그 UI를 만드는 팀이 함께 소유하는 것을 전제로 한다.

언제 쓰나: Sam Newman은 웹 UI만 있는 경우 서버 쪽 집계가 상당히 많을 때에만 BFF가 의미 있다고 보고, 모바일·서드파티용 기능이 필요해지는 순간부터는 처음부터 클라이언트별 BFF를 강하게 고려하라고 한다. Azure 문서는 여러 인터페이스가 같은 요청을 하거나 인터페이스가 하나뿐이면 맞지 않는다고 적는다.

구현 요령:

- BFF는 UI 팀이 소유한다 — UI와 API를 같은 팀이 함께 바꿔야 릴리스 조율 비용이 준다
- 하나의 BFF 호출이 여러 다운스트림 호출로 퍼질 때, 순서가 필요 없는 호출은 병렬로 보낸다
- 다운스트림 일부가 죽으면 전체 실패 대신 부분 응답을 주고(예: 재고 표시만 빼기), 클라이언트가 부분 응답을 그릴 수 있게 계약을 정한다
- BFF 앞에 리버스 프록시 캐시를 둘 수 있지만, 집계 응답의 만료는 가장 신선해야 하는 조각에 맞춘다
- 인증·로깅 같은 공통 경계 처리는 BFF에 넣을지, 더 앞단(Nginx 계층 등)에 둘지 레이턴시와 배포 복잡도로 판단한다

주의할 점:

- BFF 간 중복을 없애려고 범용 집계 Edge API로 다시 합치면 여러 관심사가 뒤섞인 비대한 코드가 된다고 Sam Newman은 경고한다
- 공유 라이브러리로 중복을 빼면 서비스 간 결합이 생긴다 — 세 번째로 필요할 때 추상화하라는 경험칙을 제시한다
- 서비스가 하나 더 늘어 배포·운영 비용이 생긴다

예시:

- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

출처:

- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [microservices.io — Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html)
- [Azure Architecture Center — Backends for Frontends pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 클라이언트 종류별 BFF 나누기

One experience, one BFF

BFF를 몇 개 둘지 정하는 기준이다. Sam Newman은 REA처럼 클라이언트 종류마다 BFF를 따로 두는 방식과, SoundCloud처럼 같은 종류의 UI(iOS·Android 청취자 앱)가 BFF 하나를 공유하는 방식을 비교한다.

언제 쓰나: iOS·Android 경험이 거의 같고 한 팀이 둘 다 맡으면 BFF 하나를 공유해도 된다. 경험이 크게 다르거나 팀이 나뉘어 있으면 BFF도 나눈다.

구현 요령:

- 판단 기준으로 Stewart Gleadow의 'one experience, one BFF'를 쓴다
- 팀 경계를 따른다 — Pete Hodgson은 모바일 팀이 하나면 BFF 하나, iOS·Android 팀이 나뉘면 BFF도 둘이라고 본다
- 팀 구조는 시스템보다 자주 바뀌므로, 처음부터 BFF를 나눠 두면 팀을 나눌 때 소유권만 옮기면 된다
- 서드파티 연동용 BFF를 따로 두면 일부 외부 업체 때문에 범용 API의 옛 버전을 유지해야 하는 부담이 준다

주의할 점:

- 한 BFF를 쓰는 클라이언트 종류가 늘수록 여러 관심사를 맡게 되어 비대해질 유혹이 커진다
- SoundCloud 엔지니어들도 다시 정한다면 공유 BFF를 재고할 수 있다고 말했다고 Sam Newman은 적는다

예시:

- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)

출처:

- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [microservices.io — Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html)

### API 게이트웨이와 BFF의 차이

API gateway vs BFF

API 게이트웨이는 모든 클라이언트의 단일 진입점으로, 요청을 서비스로 그대로 라우팅하거나 여러 서비스로 퍼뜨린다. BFF는 microservices.io가 이 패턴의 변형으로 정리하듯 클라이언트 종류마다 별도 게이트웨이를 두는 것이다.

언제 쓰나: 인증·TLS 종료·레이트 리밋처럼 모든 클라이언트에 같은 정책을 걸 때는 게이트웨이 하나가 맞다. 클라이언트마다 필요한 데이터 형태가 달라 게이트웨이에 클라이언트별 분기가 쌓이면 BFF로 나눈다.

구현 요령:

- 게이트웨이: 공통 횡단 관심사(TLS 종료, 인증, 로깅)를 모으는 곳 — Azure의 Gateway Offloading 패턴
- BFF: 특정 UI에 맞춘 응답 조합과 변환을 맡는 곳
- 둘을 겹쳐 쓸 수 있다 — 앞단 공용 게이트웨이 뒤에 클라이언트별 BFF를 둔다
- 범용 게이트웨이에 화면 로직이 쌓이기 시작하면 그 게이트웨이를 별도 팀이 소유하게 되고, UI 팀이 그 팀을 기다리는 병목이 생긴다(Sam Newman)

주의할 점:

- 게이트웨이에 비즈니스 로직을 넣으면 어느 도메인에도 속하지 않는 '똑똑한 미들웨어'가 된다
- 계층이 늘 때마다 레이턴시가 늘어난다

예시:

- [microservices.io — Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html)

출처:

- [microservices.io — Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html)
- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [Azure Architecture Center — Gateway Offloading pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading)

### API 집계

API aggregation (gateway aggregation)

한 화면을 그리려고 클라이언트가 여러 백엔드를 각각 부르던 것을 게이트웨이나 BFF가 대신 모아 한 번의 요청·응답으로 바꾸는 패턴이다. 모바일처럼 왕복 비용이 큰 환경에서 요청 수와 배터리 소모를 줄인다.

언제 쓰나: 한 화면에 3개 이상 서비스의 데이터가 필요하고 클라이언트 네트워크가 느릴 때 효과가 크다. 데스크톱 웹처럼 연결이 좋은 환경에서는 클라이언트가 직접 여러 번 불러도 감당할 만하다고 Sam Newman은 본다.

구현 요령:

- 집계 계층은 다운스트림 호출을 병렬로 보내고, 순서가 필요한 호출(목록을 먼저 받아야 상세를 부를 수 있는 경우)만 순차로 둔다
- 각 다운스트림에 타임아웃을 두고, 실패한 조각은 빼고 나머지를 돌려준다
- 같은 집계를 여러 BFF가 반복하면 집계를 도메인 서비스 쪽으로 내리는 것을 검토한다(Sam Newman의 위시리스트 예)
- GraphQL 게이트웨이도 같은 문제를 스키마 수준에서 푼다

주의할 점:

- 집계 계층이 모든 다운스트림의 장애 영향을 함께 받는다 — 하나가 느리면 전체 응답이 느려진다
- 집계 응답을 캐시할 때 조각마다 신선도가 달라 만료 시간을 정하기 어렵다

예시:

- [Azure Architecture Center — Gateway Aggregation pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation)

출처:

- [Azure Architecture Center — Gateway Aggregation pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation)
- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)

### GraphQL 페더레이션

GraphQL federation / gateway

분류: Apollo Federation(2019~), GraphQL.org federation 문서

여러 팀이 각자 서브그래프(subgraph)를 정의하고, 게이트웨이(라우터)가 이를 하나의 통합 스키마로 묶어 클라이언트에 내보내는 구조다. 클라이언트는 한 엔드포인트에 필요한 필드만 질의한다.

언제 쓰나: 도메인별 팀이 여럿이고 화면마다 여러 도메인 데이터를 섞어 써야 할 때 맞다. 서비스가 몇 개뿐이고 팀이 하나라면 일반 GraphQL 서버나 REST BFF가 더 단순하다.

구현 요령:

- 팀마다 자기 도메인의 타입과 필드를 서브그래프로 소유한다 — GraphQL.org 예: 상품·계정·주문 팀이 각자 서브그래프를 맡는다
- 엔티티(여러 서브그래프가 함께 확장하는 타입)는 키 필드로 연결한다(Apollo Federation 용어)
- 게이트웨이 구현으로 Apollo Router, Hive Gateway 같은 제품을 쓴다
- 프론트엔드는 GraphQL Code Generator로 질의마다 타입을 생성해 쓴다

주의할 점:

- 질의 하나가 여러 서브그래프로 퍼져 성능 문제를 추적하기 어렵다 — 쿼리 계획과 트레이싱을 함께 본다
- 스키마 변경이 다른 팀 질의를 깨뜨리지 않는지 스키마 검사(레지스트리)를 CI에 둔다

예시:

- [Apollo — Introduction to Apollo Federation](https://www.apollographql.com/docs/graphos/schema-design/federated-schemas/federation)
- [The Guild — Hive Gateway](https://the-guild.dev/graphql/hive/docs/gateway)

출처:

- [GraphQL.org — GraphQL federation](https://graphql.org/learn/federation/)
- [Apollo — Introduction to Apollo Federation](https://www.apollographql.com/docs/graphos/schema-design/federated-schemas/federation)
- [Apollo — Apollo Router](https://www.apollographql.com/docs/graphos/routing)
- [The Guild — Hive Gateway](https://the-guild.dev/graphql/hive/docs/gateway)
- [The Guild — GraphQL Code Generator](https://the-guild.dev/graphql/codegen)

### GraphQL 프래그먼트 콜로케이션

Fragment colocation

컴포넌트가 필요한 데이터 필드를 GraphQL 프래그먼트로 컴포넌트 옆에 선언하고, 화면 최상단 쿼리가 이를 모아 한 번에 요청하는 방식이다. Relay는 프래그먼트를 React 컴포넌트의 데이터 의존성을 선언하는 기본 단위로 삼는다.

언제 쓰나: GraphQL을 쓰고 컴포넌트 트리가 깊어 필드 누락·과다 조회가 잦을 때 맞다. REST 기반이면 같은 생각을 화면별 BFF 엔드포인트로 대신한다.

구현 요령:

- 컴포넌트 파일 옆에 fragment UserCard_user on User { name avatar }처럼 필요한 필드만 적는다
- 부모 쿼리는 자식 프래그먼트를 펼쳐(spread) 포함한다 — 자식이 필드를 바꿔도 부모를 고치지 않는다
- 프래그먼트에서 생성된 타입만 받게 해서, 자식이 선언하지 않은 필드에 기대지 못하게 한다

주의할 점:

- 도구 지원(Relay 컴파일러, 코드 생성) 없이 손으로 하면 이점이 크게 준다

예시:

- [Relay — Fragments](https://relay.dev/docs/guided-tour/rendering/fragments/)

출처:

- [Relay — Fragments](https://relay.dev/docs/guided-tour/rendering/fragments/)

### tRPC·서버 함수식 RPC

Type-safe RPC (tRPC, server functions)

분류: tRPC v10~v11, React Server Functions·Next.js Server Actions(2023~)

HTTP 경로와 메서드를 직접 다루지 않고 서버 함수를 클라이언트에서 함수처럼 부르는 방식이다. tRPC는 TypeScript 모노레포에서 서버 타입을 클라이언트가 그대로 가져다 쓰게 하고, Next.js Server Actions는 'use server' 함수를 폼이나 클라이언트에서 호출하게 한다.

언제 쓰나: 프론트엔드와 백엔드를 같은 TypeScript 저장소에서 한 팀이 함께 바꾸는 경우 생산성이 크다. 다른 언어의 클라이언트나 외부 소비자가 있으면 OpenAPI·GraphQL처럼 언어 중립 계약이 낫다.

구현 요령:

- tRPC 문서는 HTTP 동사 대신 함수 이름(getUser(id))으로 의미를 나타내라고 한다
- Server Action 안에서도 세션을 다시 확인한다 — Next.js 예제는 auth()로 사용자를 확인한 뒤 쓰기를 하고 revalidatePath로 캐시를 갱신한다
- 입력은 런타임 스키마(zod 등)로 검증한다 — 타입은 컴파일 시점에만 보장된다
- 공개 API가 필요해지면 RPC 계층 옆에 별도 REST/OpenAPI 계층을 둔다

주의할 점:

- Next.js 문서: Server Actions는 큐에 쌓여 순서대로 실행되므로 데이터 조회 용도로 쓰면 요청이 직렬화된다 — 주목적은 데이터 변경이다
- Server Action도 공개 HTTP 엔드포인트로 노출된다 — '숨은 함수'라고 보고 인증을 빠뜨리면 안 된다

예시:

- [tRPC — Concepts](https://trpc.io/docs/concepts)
- [Next.js — Server Actions](https://nextjs.org/docs/app/guides/server-actions)

출처:

- [tRPC — Concepts](https://trpc.io/docs/concepts)
- [Next.js — Server Actions](https://nextjs.org/docs/app/guides/server-actions)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

### OpenAPI에서 클라이언트 코드 생성

OpenAPI client generation

분류: OpenAPI Specification 3.2.0이 현재 최신판(swagger.io 기준)

백엔드가 내보내는 OpenAPI 문서에서 TypeScript 타입이나 API 클라이언트 함수를 자동으로 만드는 방식이다. 손으로 쓴 타입이 백엔드와 어긋나는 문제를 빌드 단계에서 잡는다.

언제 쓰나: 백엔드가 OpenAPI 문서를 신뢰할 수 있게 생성·관리하고 있을 때 맞다. 문서가 실제 동작과 자주 어긋나는 조직이라면 먼저 백엔드 쪽 문서 생성을 바로잡아야 한다.

구현 요령:

- 타입만 원하면 openapi-typescript — 런타임 비용 없이 정적 타입만 만든다
- 요청 함수·TanStack Query 훅까지 원하면 Orval 같은 생성기를 쓴다
- 여러 언어 클라이언트가 필요하면 OpenAPI Generator를 쓴다
- 생성 결과는 CI에서 다시 생성해 diff가 없는지 확인하거나, 생성 디렉터리를 코드 리뷰 대상에서 빼고 스펙 diff를 리뷰한다
- 생성된 응답 타입을 화면 컴포넌트까지 그대로 퍼뜨리지 말고 변환 계층(안티코럽션 계층)에서 화면 모델로 바꾼다

주의할 점:

- 생성된 타입은 런타임 검증이 아니다 — 서버가 스펙과 다른 값을 보내도 타입 오류가 나지 않는다
- 스펙 버전(OpenAPI 3.2.0 등)과 생성기 지원 범위가 어긋날 수 있다

예시:

- [openapi-typescript](https://openapi-ts.dev/)
- [Orval](https://orval.dev/)
- [OpenAPI Generator](https://openapi-generator.tech/)

출처:

- [OpenAPI Specification v3.2.0](https://swagger.io/specification/)
- [openapi-typescript](https://openapi-ts.dev/)
- [Orval](https://orval.dev/)
- [OpenAPI Generator](https://openapi-generator.tech/)

### API 클라이언트 계층

API client layer (fetch wrapper)

분류: RFC 9457(2023, RFC 7807 대체)

컴포넌트가 fetch를 직접 부르지 않고, 기본 URL·인증 헤더·타임아웃·에러 형태를 한 곳에서 정하는 얇은 계층을 두는 설계다. FSD는 이 코드를 shared/api 세그먼트에 두라고 한다.

언제 쓰나: API를 부르는 화면이 몇 개만 넘어가도 필요하다. 이미 생성된 클라이언트(OpenAPI·GraphQL)를 쓰면 그 위에 인터셉터 정도만 얹는다.

구현 요령:

- 요청 전 처리(인증 헤더, 상관관계 ID, traceparent)와 응답 후 처리(401 처리, 에러 정규화)를 인터셉터로 모은다
- 서버 오류 응답을 하나의 에러 타입으로 정규화한다 — 백엔드가 RFC 9457 problem details(application/problem+json)를 쓰면 그 필드를 그대로 따른다
- AbortController로 화면 이탈·중복 요청을 취소한다
- HTTP 상태와 비즈니스 오류를 구분해, 화면은 '재시도 가능', '권한 없음', '입력 오류' 같은 의미 있는 분류만 보게 한다

주의할 점:

- 모든 오류를 하나의 토스트로 처리하면 사용자가 무엇을 해야 하는지 알 수 없다
- 토큰 갱신을 인터셉터에서 하면 동시 요청 여러 개가 각각 갱신을 시도한다 — 진행 중인 갱신 하나를 공유하게 한다

예시:

- [Feature-Sliced Design — Layers](https://feature-sliced.design/docs/reference/layers)

출처:

- [Feature-Sliced Design — Layers](https://feature-sliced.design/docs/reference/layers)
- [RFC 9457 — Problem Details for HTTP APIs](https://datatracker.ietf.org/doc/html/rfc9457)
- [MDN — AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)

### 안티코럽션 계층

Anti-corruption layer (response → view model)

분류: Eric Evans, Domain-Driven Design(2003)

의미 체계가 다른 두 시스템 사이에 변환 계층을 둬서, 한쪽의 모델이 다른 쪽 설계를 제약하지 않게 하는 패턴이다. 프론트엔드에서는 백엔드 응답을 화면이 쓰는 모델로 바꾸는 매퍼가 이 역할을 한다.

언제 쓰나: 백엔드 응답 형태가 자주 바뀌거나, 레거시 API의 이름·형태가 화면 개념과 다를 때 효과가 크다. 화면과 API를 같은 팀이 함께 설계해 형태가 이미 맞으면 얇게 두거나 생략한다.

구현 요령:

- Azure 정의: 서로 다른 의미 체계를 가진 하위 시스템 사이에 퍼사드나 어댑터 계층을 두고 요청을 번역한다(Eric Evans, DDD)
- Juntao Qiu는 React 앱에서 데이터 매핑·null 처리·기본값을 맡는 도메인 객체를 뷰에서 떼어 내라고 한다
- 변환은 API 클라이언트 계층 바로 위 한 곳에서만 한다 — 컴포넌트마다 옵셔널 체이닝을 흩어 두지 않는다
- 날짜 문자열→Date, 금액 정수→표시용 값, enum 코드→라벨처럼 화면 친화적 형태로 바꾼다

주의할 점:

- 변환 계층 자체가 유지보수 대상이 된다 — 두 모델이 거의 같으면 비용이 이득보다 크다
- 변환 중 값을 조용히 기본값으로 바꾸면 백엔드 오류가 화면에서 드러나지 않는다

예시:

- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)

출처:

- [Azure Architecture Center — Anti-Corruption Layer pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer)
- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)

### 계약 테스트

Contract testing (consumer-driven contracts)

분류: Ian Robinson, Consumer-Driven Contracts(2006)

API를 쓰는 쪽(소비자)이 기대하는 요청·응답을 계약으로 기록하고, 제공하는 쪽이 그 계약을 만족하는지 각자 검증하는 테스트다. 프론트엔드와 백엔드를 함께 띄우는 통합 테스트 없이 호환성을 확인한다.

언제 쓰나: 프론트엔드와 백엔드를 다른 팀이 따로 배포하고, API 변경으로 화면이 깨지는 일이 반복될 때 맞다. 한 팀이 같은 저장소에서 함께 배포하면 타입 공유(tRPC)나 생성 코드로 충분할 수 있다.

구현 요령:

- Pact: 소비자 테스트가 목 서버를 상대로 실행되며 계약 파일(pact)을 만들고, 제공자 쪽이 그 파일을 재생해 검증한다
- 계약에는 화면이 실제로 쓰는 필드만 넣는다 — 응답 전체를 박제하지 않는다
- Cam Jackson은 마이크로 프론트엔드 간 연동에도 consumer-driven contracts를 쓰면 모두 띄우지 않고 검증할 수 있다고 한다
- 계약 검증 결과를 버전별로 모아 두고, 배포 전에 CI에서 상대 버전과 호환되는지 확인한다

주의할 점:

- 계약 도구 운영(브로커, 버전 태깅)이 팀에 새 부담이 된다
- 계약이 형태만 보고 의미(정렬 순서, 단위)는 보지 않는다

예시:

- [Pact Docs — Introduction](https://docs.pact.io/)

출처:

- [Ian Robinson — Consumer-Driven Contracts (martinfowler.com, 2006)](https://martinfowler.com/articles/consumerDrivenContracts.html)
- [Pact Docs — Introduction](https://docs.pact.io/)
- [Pact Docs — How Pact works](https://docs.pact.io/getting_started/how_pact_works)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### API 버전 대응

Handling API versions on the frontend

백엔드 API가 바뀌어도 이미 배포된 프론트엔드(열려 있는 탭, 업데이트 안 한 앱)가 깨지지 않게 하는 설계다. 새 필드는 추가로만 넣고, 모르는 값은 안전한 기본 처리로 떨어지게 한다.

언제 쓰나: 모바일 앱처럼 옛 클라이언트가 오래 남는 경우는 필수다. 웹 SPA도 탭을 오래 열어 두는 사용자가 있으므로 배포 직후 구버전 클라이언트를 고려해야 한다.

구현 요령:

- 추가는 호환, 삭제·의미 변경은 비호환으로 보고 비호환 변경은 새 엔드포인트나 버전으로 낸다
- 클라이언트는 모르는 enum·레이아웃 타입을 받으면 기본 처리로 그린다 — Shopify Shop 앱은 모르는 섹션 레이아웃이 오면 클라이언트가 정한 기본 레이아웃으로 그린다
- BFF를 클라이언트별로 두면 일부 소비자 때문에 범용 API의 옛 버전을 오래 유지하는 부담이 준다(Sam Newman)
- 웹에서는 배포 버전 불일치(skew) 대응과 함께 설계한다

주의할 점:

- 버전을 URL에 계속 늘리면 여러 버전을 동시에 운영하는 비용이 쌓인다
- 프론트엔드가 응답 검증 없이 필드를 읽으면 서버 변경이 조용한 실패로 이어진다

예시:

- [Shopify Engineering — Implementing Server-Driven UI Architecture on the Shop App (2022)](https://shopify.engineering/server-driven-ui-in-shop-app)

출처:

- [Shopify Engineering — Implementing Server-Driven UI Architecture on the Shop App (2022)](https://shopify.engineering/server-driven-ui-in-shop-app)
- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [Vercel — Skew Protection](https://vercel.com/docs/skew-protection)

### MSW로 API 모킹

API mocking with Mock Service Worker

브라우저에서는 서비스 워커로, Node에서는 요청 가로채기로 네트워크 수준에서 요청을 받아 가짜 응답을 돌려주는 도구다. 애플리케이션 코드의 fetch를 바꾸지 않고 개발·테스트·Storybook에서 같은 목 정의를 쓴다.

언제 쓰나: 백엔드가 아직 없거나 불안정할 때, 테스트에서 실제 네트워크 계층까지 거치고 싶을 때 맞다. 계약 테스트를 대신하지는 않는다.

구현 요령:

- MSW는 특정 테스트 도구에 묶이지 않는 독립 계층이라는 점을 철학으로 내세운다 — 한 번 정의한 핸들러를 개발 서버·단위 테스트·E2E에서 재사용한다
- 핸들러를 OpenAPI 스펙이나 계약에서 생성하거나, 스펙과 비교하는 검사를 둬서 목이 실제 API와 어긋나지 않게 한다
- 오류·지연·빈 목록 같은 경계 상황 핸들러를 따로 만들어 화면 상태를 검증한다

주의할 점:

- 목이 실제 API와 어긋나도 테스트는 통과한다 — 목은 계약의 사본이므로 출처를 하나로 묶어 둔다
- 서비스 워커 등록 파일(mockServiceWorker.js)이 운영 번들에 섞이지 않게 한다

예시:

- [Mock Service Worker — Introduction](https://mswjs.io/docs/)

출처:

- [Mock Service Worker — Introduction](https://mswjs.io/docs/)
- [Mock Service Worker — Philosophy](https://mswjs.io/docs/philosophy)
- [Mock Service Worker — Browser integration](https://mswjs.io/docs/integrations/browser)

### Valet Key 서명 URL

Valet key (signed direct-upload URLs)

서버가 특정 리소스에만, 짧은 기간 동안 접근할 수 있는 토큰(서명 URL)을 발급하고 브라우저가 그 토큰으로 저장소에 직접 업로드·다운로드하는 패턴이다. 대용량 파일이 애플리케이션 서버를 거치지 않는다.

언제 쓰나: 이미지·동영상 업로드처럼 데이터가 크고 저장소가 클라우드 스토리지일 때 맞다. 작은 파일이면 BFF로 받아 넘기는 편이 검증하기 쉽다.

구현 요령:

- 서버는 인증·권한 확인 후 객체 경로, 허용 메서드, 만료 시간을 좁힌 서명 URL만 발급한다
- Next.js 문서도 사용자 생성 정적 자산은 전용 서비스에 두고, 가능하면 브라우저에서 직접 올린 뒤 받은 URI만 DB에 저장하라고 권한다
- 업로드 완료는 저장소 이벤트나 클라이언트 콜백으로 서버에 알리고, 서버가 파일을 검증한다

주의할 점:

- 토큰 범위가 넓거나 만료가 길면 유출 시 피해가 크다
- 클라이언트가 올린 파일의 형식·크기는 서버가 따로 검증해야 한다

예시:

- [Azure Architecture Center — Valet Key pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key)

출처:

- [Azure Architecture Center — Valet Key pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)


## 인증·보안 구조 (15개)

### 세션 쿠키 대 토큰

Session cookies vs tokens

분류: RFC 10017 / BCP 212 (2026-08)

브라우저 앱의 인증 상태를 서버 세션 ID가 담긴 쿠키로 유지할지, 액세스 토큰을 자바스크립트가 들고 다닐지의 선택이다. RFC 10017은 같은 도메인의 프론트엔드·백엔드라면 OAuth 토큰 대신 전통적인 쿠키 세션으로 충분한 경우가 많다고 적는다.

언제 쓰나: 자기 도메인의 API만 부르는 일반 웹앱은 쿠키 세션이 단순하고 안전하다. 여러 도메인의 리소스 서버를 불러야 하거나 서드파티 API 접근이 필요할 때 OAuth 토큰을 쓰고, 그 경우에도 BFF로 토큰을 서버에 둔다.

구현 요령:

- RFC 10017 7.1절: 단순한 앱을 OAuth로 세션 관리를 대신해 불필요하게 복잡하게 만드는 경우가 많다 — 사용자 인증만 OpenID Connect로 맡기고 앱 세션은 쿠키로 둔다
- 쿠키 세션은 HttpOnly·Secure·SameSite와 __Host- 접두사를 기본으로 건다
- 토큰을 쓰면 수명을 짧게, 범위(scope)를 좁게 잡는다
- 서버 세션은 즉시 폐기할 수 있지만 확장 시 세션 저장소가 필요하다 — RFC 10017은 BFF에서 서버 세션 대신 암호화된 쿠키 세션 상태도 다룬다

주의할 점:

- 쿠키를 쓰면 CSRF 방어가 반드시 필요하다
- localStorage에 토큰을 두면 XSS 한 번으로 토큰이 빠져나간다

예시:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)

출처:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)
- [draft-ietf-oauth-browser-based-apps-27 (본문)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-browser-based-apps)
- [OWASP — Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

### 브라우저 토큰 저장 위치

Token storage in the browser

분류: RFC 10017 8절

브라우저가 토큰을 직접 다뤄야 할 때 어디에 둘지의 선택이다. RFC 10017 8절은 쿠키, 서비스 워커, 웹 워커, 메모리, 영구 저장소(localStorage 등)를 비교하며, 어떤 저장 방식도 공격자가 새 토큰을 받아 가는 흐름 자체는 막지 못한다고 정리한다.

언제 쓰나: 가능하면 토큰을 브라우저에 두지 않는 BFF가 먼저다. 브라우저 전용 OAuth 클라이언트를 써야만 하는 경우에 저장 위치를 고른다.

구현 요령:

- 메모리 저장: 현재 실행 컨텍스트에만 노출되지만 새로고침하면 사라진다
- 클로저 변수로 감싸도 프로토타입 오염으로 fetch 같은 바깥 함수를 바꿔치기하면 토큰이 샐 수 있다고 RFC는 경고한다
- 웹 워커에 리프레시 토큰을 가두고 메인 스레드에는 액세스 토큰만 넘기는 방식을 RFC가 실용적 패턴으로 소개한다
- localStorage 같은 범용 저장소는 악성 스크립트가 가장 쉽게 읽는 곳이다
- 자바스크립트용 저장소로 쿠키를 쓰는 관행은 RFC가 NOT RECOMMENDED로 적는다

주의할 점:

- 저장 위치를 아무리 숨겨도 XSS가 있으면 공격자가 사용자 브라우저로 직접 요청을 보내거나 새 토큰 흐름을 시작할 수 있다
- 서비스 워커에서 OAuth 흐름을 다루는 패턴은 복잡도에 비해 이득이 적어 권장하지 않는다(RFC 7.4절)

예시:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)

출처:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)
- [draft-ietf-oauth-browser-based-apps-27 (본문)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-browser-based-apps)

### BFF로 토큰을 서버에 가두기

BFF token handling (OAuth for browser-based apps)

분류: RFC 10017 6.1절 (2026-08 BCP 212)

BFF가 기밀 OAuth 클라이언트로 인가 서버와 통신하고, 액세스·리프레시 토큰을 쿠키 세션에 묶어 서버에만 보관하며, 브라우저의 모든 API 요청을 받아 토큰을 붙여 리소스 서버로 넘기는 구조다. RFC 10017이 세 아키텍처 가운데 가장 안전한 것으로 먼저 제시한다.

언제 쓰나: RFC 10017은 업무용·민감 정보·개인 정보를 다루는 앱에 이 구조를 강하게 권한다. 리소스 서버를 직접 부를 수밖에 없는 사정이 있을 때만 Token-Mediating Backend를 검토한다.

구현 요령:

- BFF의 세 책임: 기밀 클라이언트로 인가 서버와 통신, 토큰을 쿠키 세션 안에서 관리, 모든 요청을 리소스 서버로 전달하며 토큰 부착
- 세션 쿠키는 Secure, HttpOnly, SameSite=Strict와 __Host- 접두사를 쓴다(RFC 6.1.3.2절)
- CSRF 방어로 CORS를 쓰되, preflight 없이 가는 단순 요청을 막기 위해 앱이 고정된 사용자 정의 헤더를 보내게 하고 BFF는 모든 요청에서 그 헤더를 확인한다
- Authorization Code 흐름에 PKCE를 함께 쓴다
- 서버 쪽 세션은 sticky session·세션 복제 같은 확장 부담이 있어 RFC는 소규모에서만 권하고, 그 외에는 암호화한 쿠키 세션 상태를 검토한다

주의할 점:

- BFF가 모든 요청을 중계하므로 레이턴시와 운영 비용이 늘어난다
- XSS가 있으면 공격자는 여전히 사용자 브라우저를 통해 BFF로 요청을 보낼 수 있다 — 토큰 탈취는 막지만 세션 악용은 남는다

예시:

- [Next.js — Authentication](https://nextjs.org/docs/app/guides/authentication)

출처:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)
- [draft-ietf-oauth-browser-based-apps-27 (본문)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-browser-based-apps)
- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)

### BFF 프록시 대상 허용 목록

BFF outbound allowlist (proxy restrictions)

분류: RFC 10017 6.1.3.6절

쿠키를 토큰으로 바꿔 넘기는 BFF가 임의의 목적지로 요청을 넘기지 못하게, 허용한 리소스 서버와 경로만 프록시하도록 제한하는 규칙이다. 제한이 없으면 공격자가 BFF를 이용해 토큰을 엉뚱한 서버로 보내게 할 수 있다.

언제 쓰나: 경로 기반으로 동적 라우팅하는 범용 BFF 프록시를 만들 때 반드시 둔다.

구현 요령:

- RFC 10017: BFF는 목적지 호스트를 검증하는 명시적 허용 목록을 MUST로 유지한다 — 예: /bff/orders/create는 https://order-api.example.com/create로만 연결
- /bff/orders/{id}처럼 경로를 동적으로 쓰면 결과 목적지를 엄격히 검증한다
- 엔드포인트마다 허용 HTTP 메서드를 좁힌다
- 들어온 헤더를 그대로 넘기지 말고 필요한 헤더만 다시 만든다

주의할 점:

- 설정으로 프록시 규칙을 바꿀 수 있게 하면 그 설정 자체가 공격 표면이 된다

출처:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)
- [draft-ietf-oauth-browser-based-apps-27 (본문)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-browser-based-apps)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

### Token-Mediating Backend

Token-mediating backend

분류: RFC 10017 6.2절

백엔드가 OAuth 흐름과 리프레시 토큰을 맡고, 브라우저 앱에는 액세스 토큰만 내려 주어 앱이 리소스 서버를 직접 부르게 하는 구조다. 모든 요청을 중계하지 않아 BFF보다 가볍지만, 액세스 토큰은 여전히 브라우저에 노출된다.

언제 쓰나: RFC 10017은 먼저 완전한 BFF가 가능한지 평가하고, 요구 사항 때문에 프록시 BFF를 쓸 수 없을 때에만 이 구조를 고려하라고 강하게 권한다.

구현 요령:

- 백엔드는 기밀 클라이언트로 동작해야 한다(MUST) — 인가 코드를 탈취당해도 클라이언트 자격 증명 없이는 교환할 수 없다
- 리프레시 토큰은 백엔드 세션에만 두고 브라우저에 내리지 않는다
- 캐시한 액세스 토큰의 scope가 프론트엔드가 요청한 것보다 넓으면 그대로 주지 말고 좁은 scope로 새로 받는다(SHOULD NOT 반환)
- 쿠키 세션 수명을 리프레시 토큰 최대 수명에 맞춘다

주의할 점:

- 액세스 토큰이 탈취되면 공격자가 리소스 서버에 직접 접근할 수 있다
- 토큰을 받는 엔드포인트에 CSRF 방어가 필요하다

출처:

- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)
- [draft-ietf-oauth-browser-based-apps-27 (본문)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-browser-based-apps)

### 리프레시 토큰 회전

Refresh token rotation

분류: RFC 9700(2025) 4.14.2절

리프레시 토큰을 쓸 때마다 인가 서버가 새 리프레시 토큰을 주고 이전 것을 무효화하는 방식이다. 탈취된 토큰과 정상 토큰이 함께 쓰이면 한쪽이 무효 토큰을 내밀게 되어 서버가 유출을 알아차리고 활성 토큰을 폐기한다.

언제 쓰나: 브라우저나 모바일 같은 공개 클라이언트가 리프레시 토큰을 들고 있다면 필수에 가깝다. BFF가 리프레시 토큰을 서버에만 두는 구조에서도 함께 쓰면 피해 범위가 줄어든다.

구현 요령:

- RFC 9700 정의: 매 갱신 응답마다 새 리프레시 토큰을 발급하고 이전 토큰을 무효화하되 관계 정보는 서버가 보관한다
- RFC 10017도 토큰 유출 위험을 줄이는 방어로 수명·범위 축소와 함께 회전을 든다
- 클라이언트는 동시 갱신 요청이 서로의 토큰을 무효화하지 않게 갱신을 직렬화한다
- DPoP 같은 송신자 제한 토큰을 쓰지 않는 브라우저 클라이언트의 리프레시 토큰은 bearer 토큰이라는 점을 전제로 설계한다

주의할 점:

- 재사용이 감지되면 정상 사용자도 다시 로그인해야 한다 — RFC 9700이 명시한 비용이다
- 탭 여러 개가 동시에 갱신하면 경쟁 조건으로 로그아웃이 날 수 있다

출처:

- [RFC 9700 — Best Current Practice for OAuth 2.0 Security](https://datatracker.ietf.org/doc/html/rfc9700)
- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)

### 쿠키 보안 속성과 __Host- 접두사

Secure cookie attributes

분류: SameSite 기본값 Lax 전환(2020년 전후 브라우저 적용)

세션 쿠키에 HttpOnly(스크립트 접근 차단), Secure(HTTPS 전용), SameSite(교차 사이트 전송 제한), __Host- 접두사(도메인 속성 없이 Path=/ 고정)를 붙여 탈취·위조 경로를 줄이는 설정이다.

언제 쓰나: 쿠키로 인증하는 모든 앱에 기본으로 적용한다. 서브도메인 간 공유가 정말 필요할 때만 __Secure-나 Domain 속성을 검토한다.

구현 요령:

- 예: Set-Cookie: __Host-session=...; Path=/; Secure; HttpOnly; SameSite=Lax
- OWASP: __Host-는 Secure 필수, Domain 속성 금지, Path=/ 필수로 서브도메인 위조와 HTTPS 다운그레이드를 막으며 세션 ID에 권장된다
- SameSite를 생략하면 브라우저가 Lax로 취급하지만 web.dev는 명시적으로 Lax를 적으라고 권한다
- 로그인 직후 세션 ID를 새로 발급해 세션 고정 공격을 막는다

주의할 점:

- SameSite=Strict는 외부 링크로 들어올 때 로그인 상태가 보이지 않는 사용성 문제를 만든다
- SameSite는 같은 사이트의 다른 서브도메인에서 오는 요청은 막지 못한다 — CSRF 방어를 따로 둔다

출처:

- [OWASP — Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [MDN — Set-Cookie header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)
- [MDN — Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies)
- [web.dev — SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained)

### CSRF 방어

CSRF defense

분류: Fetch Metadata 헤더(Chrome 76~, Safari 16.4~)

사용자가 로그인한 상태를 이용해 다른 사이트가 상태 변경 요청을 보내게 하는 공격을 막는 구조다. OWASP는 상태가 있는 서버에는 synchronizer token, 상태 없는 서버에는 double submit cookie, form을 쓰지 않는 API 중심 사이트에는 사용자 정의 요청 헤더를 권한다.

언제 쓰나: 쿠키로 인증하는 모든 앱에 필요하다. Authorization 헤더로 토큰을 보내는 앱은 브라우저가 자동으로 붙이지 않으므로 CSRF 위험이 낮지만 XSS 위험을 대신 진다.

구현 요령:

- 최신 브라우저만 대상이면 Fetch Metadata(Sec-Fetch-Site)를 보고 cross-site 상태 변경 요청을 서버에서 거절한다
- SPA + API라면 X-Requested-With 같은 고정 사용자 정의 헤더를 요구하고 CORS로 교차 출처 preflight를 거절한다 — RFC 10017의 BFF 권고와 같다
- GET 요청으로 상태를 바꾸지 않는다
- SameSite 쿠키는 방어를 겹겹이 두는 보조 수단으로 쓴다

주의할 점:

- 본문 없는 POST처럼 preflight 없이 가는 CORS 단순 요청은 CORS만으로 막히지 않는다(RFC 10017)
- OWASP는 SameSite 쿠키를 특정 도메인용으로 설정하면 오히려 취약점이 생길 수 있다고 경고한다

출처:

- [OWASP — Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [web.dev — Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata)
- [MDN — Sec-Fetch-Site header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site)
- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)

### CORS 설계

CORS policy design

분류: Fetch 표준의 CORS 프로토콜

브라우저가 다른 출처로 보내는 스크립트 요청을 서버가 Access-Control-* 헤더로 허용하는 규칙이다. preflight(OPTIONS)로 먼저 묻고 허용될 때만 실제 요청을 보낸다.

언제 쓰나: API를 다른 도메인에서 직접 불러야 할 때 설정한다. 같은 출처 프록시나 BFF로 감싸면 CORS 자체가 필요 없어진다.

구현 요령:

- 자격 증명(쿠키)을 포함하는 요청에는 Access-Control-Allow-Origin에 * 대신 구체적인 출처를 적어야 한다(MDN)
- 허용 출처는 고정 목록으로 관리하고, 요청의 Origin을 그대로 되돌려 주지 않는다
- Access-Control-Max-Age로 preflight 결과를 캐시해 요청 수를 줄인다
- Next.js Route Handler는 OPTIONS를 정의하지 않으면 자동으로 추가해 Allow 헤더를 채운다 — CORS 헤더는 직접 설정한다

주의할 점:

- CORS는 브라우저가 지키는 규칙이지 서버 보호가 아니다 — 서버 간 호출이나 curl은 막지 못한다
- CORS 실패는 자바스크립트에 자세한 이유가 보이지 않아 디버깅이 어렵다

출처:

- [MDN — Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)
- [RFC 10017 (BCP 212) — OAuth 2.0 for Browser-Based Applications (2026-08, 구 draft-ietf-oauth-browser-based-apps)](https://datatracker.ietf.org/doc/rfc10017/)

### CSP

Content Security Policy

분류: CSP Level 3, strict CSP(nonce + strict-dynamic)

페이지가 불러올 수 있는 스크립트·스타일·연결 대상을 응답 헤더로 제한해 XSS가 일어나도 실행 범위를 줄이는 장치다. web.dev는 우회되기 쉬운 호스트 허용 목록 방식 대신 nonce나 hash 기반의 strict CSP를 권한다.

언제 쓰나: 사용자 입력을 렌더링하거나 서드파티 스크립트를 쓰는 모든 서비스에 권한다. 인라인 스크립트가 많은 레거시는 Report-Only로 먼저 위반을 모은다.

구현 요령:

- nonce 기반 strict CSP: Content-Security-Policy: script-src 'nonce-{RANDOM}' 'strict-dynamic'; object-src 'none'; base-uri 'none';
- Content-Security-Policy-Report-Only와 report-to로 위반을 먼저 수집한 뒤 강제로 바꾼다
- Next.js: 요청마다 새 nonce를 만들어야 하므로 nonce를 쓰는 페이지는 동적 렌더링이 필요하다
- 정적 사이트·CDN 캐시 HTML이면 hash 기반 CSP를 검토한다

주의할 점:

- nonce를 쓰면 HTML을 CDN에 정적으로 캐시하기 어려워진다
- 개발 모드에는 'unsafe-eval'이 필요하다고 Next.js 문서가 적는다 — 운영 정책과 분리한다

출처:

- [web.dev — Mitigate XSS with a strict CSP](https://web.dev/articles/strict-csp)
- [MDN — Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)
- [OWASP — Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [Next.js — Content Security Policy](https://nextjs.org/docs/app/guides/content-security-policy)
- [MDN — CSP report-to directive](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-to)

### XSS 방어와 Trusted Types

XSS defense and Trusted Types

분류: Trusted Types — Baseline 2026(MDN)

DOM XSS는 공격자 데이터가 innerHTML 같은 주입 지점(injection sink)에 들어가 코드로 실행될 때 생긴다. Trusted Types는 이런 지점에 문자열 대신 정책을 거친 객체만 넣게 강제해, 위험한 대입을 코드베이스 전체에서 한 곳(정책)으로 모은다.

언제 쓰나: 사용자 생성 HTML을 다루거나 레거시 DOM 조작이 많은 대규모 코드에서 효과가 크다. 프레임워크 템플릿만 쓰고 원시 HTML 삽입이 거의 없으면 린트로 금지하는 것만으로도 충분할 수 있다.

구현 요령:

- CSP에 require-trusted-types-for 'script'를 Report-Only로 먼저 걸어 위반 지점을 찾는다
- HTML을 넣어야 하는 곳은 검증된 sanitizer를 감싼 정책 하나만 거치게 한다
- 프레임워크의 기본 이스케이프를 믿고, dangerouslySetInnerHTML·bypassSecurityTrust* 같은 우회 API 사용을 리뷰 대상으로 둔다 — Angular는 템플릿 바인딩 값을 기본적으로 신뢰하지 않고 정제한다
- OWASP XSS 치트 시트의 출력 위치별 인코딩 규칙을 따른다

주의할 점:

- MDN 기준 Trusted Types는 2026년 2월에 Baseline이 됐다 — 그보다 오래된 브라우저는 지원하지 않는다
- 서드파티 라이브러리가 정책 없이 innerHTML을 쓰면 강제 모드에서 깨진다

출처:

- [MDN — Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)
- [web.dev — Prevent DOM-based XSS with Trusted Types](https://web.dev/articles/trusted-types)
- [OWASP — Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [Angular — Security](https://angular.dev/best-practices/security)

### 서드파티 스크립트 격리

Third-party script isolation

광고·분석·채팅 위젯 같은 외부 스크립트가 페이지 데이터에 접근하거나 바꿔치기되는 위험을 줄이는 구조다. OWASP는 공급자 쪽에서 스크립트가 바뀌면 다음 요청부터 모든 브라우저가 바뀐 코드를 받는다는 점을 위험으로 든다.

언제 쓰나: 외부 태그가 결제·개인 정보 페이지에 함께 실리는 서비스는 반드시 설계한다.

구현 요령:

- 고정 버전 파일은 Subresource Integrity(integrity 속성의 sha384 해시)로 변조를 막는다
- 격리가 필요한 위젯은 sandbox iframe에 넣고 postMessage로만 통신한다 — 받는 쪽은 event.origin을 확인하고, 보낼 때는 targetOrigin을 구체적으로 적는다
- 같은 출처 iframe에 allow-scripts와 allow-same-origin을 함께 주면 sandbox를 스스로 풀 수 있으므로 피한다(MDN)
- 태그 매니저 게시 권한을 제한하고 변경을 애플리케이션 코드처럼 리뷰한다 — OWASP는 데이터 레이어가 샌드박스가 아니라고 적는다
- 결제 페이지에는 서드파티 태그를 싣지 않는다

주의할 점:

- SRI는 계속 바뀌는 스크립트(태그 매니저 등)에는 쓸 수 없다
- iframe 격리는 레이아웃·접근성·성능 비용이 있다

출처:

- [OWASP — Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- [MDN — Subresource Integrity](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity)
- [MDN — <iframe> element (sandbox)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)
- [MDN — Window: postMessage()](https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage)
- [OWASP — HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)

### 권한에 따른 UI 분기와 라우트 가드

Authorization-aware UI and route guards

사용자 역할에 따라 메뉴·버튼·라우트를 보이거나 막는 클라이언트 쪽 처리다. 사용성을 위한 장치일 뿐 보안 경계가 아니며, Angular 문서는 클라이언트 가드를 유일한 접근 제어로 삼지 말고 서버에서 항상 권한을 확인하라고 적는다.

언제 쓰나: 역할이 둘 이상인 모든 앱에 필요하다. 권한 규칙이 복잡하면 서버가 '이 사용자가 할 수 있는 동작' 목록을 내려 주고 클라이언트는 그대로 그리는 편이 규칙 중복을 줄인다.

구현 요령:

- Angular: CanActivate·CanMatch 가드로 라우트 진입을 막고, 로그인 페이지로 리다이렉트한다
- Next.js: proxy(구 middleware)에서 쿠키만 보고 하는 빠른 검사(optimistic check)를 하고, 데이터 접근 계층에서 다시 확인한다
- 권한 판단 함수를 한 모듈(can(user, action, resource))로 모아 화면과 라우트가 같은 규칙을 쓰게 한다
- 권한 없음(403)과 미인증(401)을 다른 화면으로 처리한다

주의할 점:

- 번들에 들어간 관리자 화면 코드는 누구나 볼 수 있다 — 민감한 로직·데이터를 클라이언트 코드에 두지 않는다
- Next.js 문서: proxy만으로 인증·권한을 처리하지 말고 리소스에 접근하는 곳에서 확인한다

출처:

- [Angular — Control route access with guards](https://angular.dev/guide/routing/route-guards)
- [Next.js — Authentication](https://nextjs.org/docs/app/guides/authentication)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

### 비밀 값의 클라이언트 노출 방지

Preventing secret leakage to the client

환경 변수·서버 전용 데이터가 실수로 브라우저 번들이나 직렬화된 props에 들어가는 것을 막는 장치다. 번들러는 정해진 접두사가 붙은 변수만 클라이언트에 넣으므로, 접두사 규칙과 서버 전용 모듈 표시가 1차 방어선이다.

언제 쓰나: 서버와 클라이언트 코드가 한 저장소·한 프레임워크에 섞이는 메타 프레임워크(Next.js, Nuxt, SvelteKit)에서 특히 중요하다.

구현 요령:

- Vite는 VITE_, Next.js는 NEXT_PUBLIC_ 접두사가 붙은 변수만 번들에 넣는다 — 비밀 값에 이 접두사를 붙이지 않는다
- 서버 전용 모듈 맨 위에 import 'server-only'를 둬서 클라이언트에서 import하면 빌드가 실패하게 한다
- React Taint API(experimental_taintObjectReference·experimental_taintUniqueValue)로 특정 객체·값이 클라이언트로 넘어가는 것을 막는다(Next.js experimental.taint)
- 서버 컴포넌트에서 클라이언트 컴포넌트로 넘기는 props는 화면에 필요한 필드만 고른 DTO로 만든다

주의할 점:

- Next.js 문서: NEXT_PUBLIC_ 값은 next build 시점에 번들에 박혀서 빌드 후에는 환경 변수를 바꿔도 반영되지 않는다
- Taint는 추가 보호 장치일 뿐이라고 Next.js 문서가 적는다 — 데이터 접근 계층에서 거르는 것이 먼저다

출처:

- [Vite — Env Variables and Modes](https://vite.dev/guide/env-and-mode)
- [Next.js — Environment variables](https://nextjs.org/docs/app/guides/environment-variables)
- [Next.js — Data Security](https://nextjs.org/docs/app/guides/data-security)

### 데이터 접근 계층

Data Access Layer (server-side)

분류: Next.js App Router 데이터 보안 가이드

서버에서만 실행되며, 데이터를 언제·어떻게 가져오고 무엇을 렌더링 컨텍스트로 넘길지 통제하는 내부 라이브러리다. Next.js는 새 프로젝트에 이 방식을 권하고, 기존 대규모 조직은 HTTP API 방식을 쓰라고 구분한다.

언제 쓰나: 서버 컴포넌트·서버 함수가 DB나 내부 서비스에 직접 접근하는 구조라면 필요하다. 별도 백엔드 팀의 HTTP API만 부르는 구조라면 권한 검사는 그 API가 맡는다.

구현 요령:

- Next.js 권고: 데이터 접근 계층은 서버에서만 실행되고, 권한 검사를 수행하고, 안전한 최소 DTO만 반환한다
- 데이터 접근 방식을 하나로 정하고 섞지 않는다 — Next.js는 HTTP API·데이터 접근 계층·컴포넌트 수준 접근 셋을 프로젝트 규모와 나이에 따라 고르라고 한다
- 세션 확인 함수를 이 계층에 두고 모든 조회 함수가 그것을 부르게 한다

주의할 점:

- 컴포넌트 수준에서 DB를 직접 부르는 방식은 Next.js가 프로토타입·학습용으로만 권한다

출처:

- [Next.js — Data Security](https://nextjs.org/docs/app/guides/data-security)
- [Next.js — Authentication](https://nextjs.org/docs/app/guides/authentication)


## 코드 구조·모듈 경계 (14개)

### 기능 단위 폴더

Feature-based folder structure

components/, hooks/, api/처럼 파일 종류로 나누는 대신, 기능이나 라우트별 폴더에 컴포넌트·스타일·테스트·API 코드를 함께 두는 구조다. 한 기능을 고칠 때 열어야 하는 폴더가 하나로 준다.

언제 쓰나: 화면과 기능이 늘어나는 앱이라면 대부분 맞다. 파일이 수십 개 수준인 작은 앱은 종류별 구조도 충분하다.

구현 요령:

- React 옛 문서: 상위 폴더 구성이 고민되면 사용자에게 제품의 주요 부분이 무엇인지 묻고 그 머릿속 모델을 청사진으로 쓰라고 한다
- Angular 스타일 가이드: 공통 주제나 기능 영역에 맞지 않는 코드는 파일을 나누고, helpers.ts·utils.ts·common.ts 같은 이름을 피하라고 한다
- 여러 기능이 함께 쓰는 코드만 공용 폴더로 올린다
- 기능 폴더 밖에서는 index(공개 API)로만 접근하게 한다

주의할 점:

- 기능 사이의 의존이 규칙 없이 늘면 폴더만 나뉜 스파게티가 된다 — 의존 방향 규칙을 함께 둔다

출처:

- [React (legacy docs) — File Structure](https://legacy.reactjs.org/docs/faq-structure.html)
- [Angular — Style Guide](https://angular.dev/style-guide)
- [Feature-Sliced Design — Overview](https://feature-sliced.design/docs/get-started/overview)

### Feature-Sliced Design

Feature-Sliced Design (FSD)

분류: FSD 2.x 공식 문서(processes 레이어 폐기 예정 표시)

프론트엔드 코드를 레이어(layer)·슬라이스(slice)·세그먼트(segment) 세 단계로 나누는 방법론이다. 레이어는 위에서부터 app, processes(폐기 예정), pages, widgets, features, entities, shared 일곱 개이며, 한 슬라이스의 모듈은 자기보다 엄격히 아래 레이어의 슬라이스만 import할 수 있다.

언제 쓰나: 여러 사람이 오래 유지할 중대형 앱에서 폴더 규칙을 팀 합의로 고정하고 싶을 때 맞다. FSD 문서도 모든 레이어를 쓸 필요는 없고 대부분의 프로젝트에 최소 shared, pages, app이 있다고 적는다.

구현 요령:

- 레이어 이름은 표준화돼 있으므로 새 레이어를 만들지 않는다(문서 권고)
- 같은 레이어의 슬라이스끼리는 import하지 않는다 — 예: features/aaa는 features/bbb를 부를 수 없고 entities·shared만 부른다
- app과 shared는 슬라이스 없이 세그먼트로만 나뉘고 세그먼트끼리 자유롭게 import한다
- 표준 세그먼트는 ui, api, model, lib, config — components·hooks·types처럼 본질로 짓지 말고 목적으로 짓는다
- shared/api에는 API 클라이언트와 엔드포인트 요청 함수, shared/ui에는 비즈니스 로직 없는 UI 키트를 둔다

주의할 점:

- features와 entities 경계를 어디에 그을지가 팀마다 달라 초기 합의 비용이 크다
- 작은 앱에 모든 레이어를 적용하면 파일 이동만 늘어난다

예시:

- [Feature-Sliced Design — Tutorial](https://feature-sliced.design/docs/get-started/tutorial)

출처:

- [Feature-Sliced Design — Overview](https://feature-sliced.design/docs/get-started/overview)
- [Feature-Sliced Design — Layers](https://feature-sliced.design/docs/reference/layers)
- [Feature-Sliced Design — Slices and segments](https://feature-sliced.design/docs/reference/slices-segments)

### 슬라이스 공개 API

Public API of a slice (index file)

슬라이스나 모듈이 바깥에 내놓을 것만 index 파일에서 다시 내보내고, 바깥 코드는 그 index만 import하게 하는 계약이다. 내부 파일 구조를 바꿔도 사용하는 쪽이 깨지지 않는다.

언제 쓰나: 모듈 경계를 지키고 싶은 모든 구조(FSD, 모노레포 패키지)에 쓴다.

구현 요령:

- FSD가 말하는 좋은 공개 API의 세 목표: 내부 구조 변경으로부터 나머지 앱을 보호, 동작이 크게 바뀌면 공개 API도 바뀌게, 필요한 것만 노출
- export * 와일드카드 재수출은 무엇이 인터페이스인지 알 수 없게 하고 내부를 새게 하므로 쓰지 않는다
- 엔티티끼리 꼭 참조해야 하면 entities/A/@x/B.ts처럼 특정 소비자 전용 공개 API를 둔다(@x 표기) — entities 레이어에서만, 최소한으로
- 패키지 단위에서는 package.json의 exports 필드로 같은 일을 한다

주의할 점:

- index 파일이 무거운 배럴 파일이 되면 빌드·테스트가 느려진다 — 공개 API는 작게 유지한다

출처:

- [Feature-Sliced Design — Public API](https://feature-sliced.design/docs/reference/public-api)
- [Feature-Sliced Design — Slices and segments](https://feature-sliced.design/docs/reference/slices-segments)
- [Node.js — Modules: Packages (exports)](https://nodejs.org/api/packages.html)

### 계층형 대 수직 분할

Layered vs vertical slicing

코드를 표현·도메인·데이터처럼 기술 계층으로 먼저 나눌지, 기능·도메인 단위로 먼저 나눈 뒤 그 안에서 계층을 둘지의 선택이다. Fowler는 표현·도메인·데이터 계층 분리가 유용하지만, 큰 시스템의 최상위 구조는 도메인 지향 모듈로 나누고 그 안에서 계층을 두는 편을 권한다.

언제 쓰나: 작은 앱은 계층형이 단순하다. 팀이 여럿이고 기능 단위로 일하면 수직 분할이 변경 범위를 줄인다.

구현 요령:

- 최상위 폴더는 도메인·기능, 그 안에 ui/model/api 세그먼트를 두는 FSD식 조합이 흔하다
- Fowler: 표현과 도메인 로직을 분리하면 같은 도메인 로직 위에 웹·모바일·스크립트용 API 등 여러 표현을 중복 없이 올릴 수 있다
- Nx 문서도 프로젝트를 나눌 때 비즈니스 도메인을 기준으로 생각하라고 한다

주의할 점:

- 수직 분할에서 도메인 간 공유가 많아지면 공용 계층이 비대해진다

출처:

- [Martin Fowler — Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html)
- [Nx — Project Size](https://nx.dev/docs/concepts/decisions/project-size)
- [Feature-Sliced Design — Overview](https://feature-sliced.design/docs/get-started/overview)

### 클린 아키텍처·헥사고날의 프론트엔드 적용

Clean / hexagonal architecture on the frontend

분류: Hexagonal(Cockburn, 2005), Clean Architecture(2012)

비즈니스 규칙을 가운데 두고 UI 프레임워크·HTTP·저장소 같은 외부 장치를 바깥 어댑터로 밀어내는 구조다. 헥사고날(Ports and Adapters)은 앱이 사용자·프로그램·테스트·배치 어느 쪽에서든 똑같이 구동되고 실행 장치와 분리돼 테스트될 수 있게 하는 것을 목적으로 한다.

언제 쓰나: 프레임워크 교체 가능성이 있거나, 같은 도메인 로직을 웹·모바일·데스크톱에서 함께 쓰는 경우 의미가 크다. CRUD 화면 위주 앱에 전부 적용하면 파일과 간접 계층만 늘어난다.

구현 요령:

- 의존성 규칙: 소스 코드 의존은 바깥에서 안쪽으로만 향한다(Robert C. Martin)
- 포트 예: OrderRepository 인터페이스, 어댑터 예: fetch 기반 HttpOrderRepository, 테스트용 InMemoryOrderRepository
- React 컴포넌트와 훅은 바깥 어댑터로 보고, 도메인 함수는 React를 import하지 않게 한다
- 린트 규칙으로 domain 폴더가 ui·api 폴더를 import하지 못하게 강제한다

주의할 점:

- 프론트엔드 로직 대부분이 화면 상태라 도메인 계층이 얇으면 이득이 거의 없다
- 인터페이스·어댑터 파일이 늘어 신규 인원이 흐름을 따라가기 어렵다

출처:

- [Alistair Cockburn — Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture/)
- [Robert C. Martin — The Clean Architecture (2012)](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)

### 도메인 모델과 뷰 모델 분리

Domain model vs view model

서버·도메인이 정의한 데이터 모델과, 화면이 그리기 좋게 가공한 뷰 모델을 따로 두는 설계다. 화면 요구가 바뀌어도 도메인 모델과 API 계약은 바뀌지 않는다.

언제 쓰나: 같은 데이터를 여러 화면이 다르게 보여 주거나, 계산된 표시 값이 많을 때 맞다.

구현 요령:

- Juntao Qiu의 React 모듈화 글: 뷰에서 로직을 떼어 내고, 데이터 매핑·null 처리·기본값을 맡는 도메인 객체를 추출한 뒤, 필요하면 다형성으로 분기를 정리한다
- MVVM의 뷰 모델처럼 화면 상태와 명령을 한 객체·훅에 모은다
- 뷰 모델은 화면 단위로, 도메인 모델은 업무 개념 단위로 이름 짓는다

주의할 점:

- 두 모델이 거의 같으면 변환 코드만 늘어난다

출처:

- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)
- [Microsoft Learn — Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm)
- [Martin Fowler — GUI Architectures (2006)](https://martinfowler.com/eaaDev/uiArchs.html)

### 헤드리스 컴포넌트

Headless component

상태와 동작 로직만 제공하고 마크업·스타일은 사용하는 쪽에 맡기는 컴포넌트 설계다. React에서는 주로 훅으로 구현한다.

언제 쓰나: 같은 동작(드롭다운, 콤보박스)을 여러 디자인으로 써야 하는 디자인 시스템이나, 접근성 동작을 재사용하고 싶을 때 맞다.

구현 요령:

- Juntao Qiu 정의: 로직과 상태 관리만 책임지고 UI를 정하지 않는 패턴 — '두뇌'만 주고 '모양'은 맡긴다
- React Aria, Radix Primitives처럼 접근성 동작을 담은 헤드리스 라이브러리를 기반으로 삼는다
- 훅은 상태와 이벤트 핸들러, ARIA 속성 묶음(getXProps)을 돌려주게 설계한다

주의할 점:

- 단순한 컴포넌트까지 헤드리스로 나누면 사용하는 쪽 코드가 장황해진다

예시:

- [React Aria](https://react-aria.adobe.com/)
- [Radix Primitives — Accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility)

출처:

- [Juntao Qiu — Headless Component: a pattern for composing React UIs](https://martinfowler.com/articles/headless-component.html)
- [React Aria](https://react-aria.adobe.com/)
- [Radix Primitives — Accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility)

### 의존 방향 규칙과 린트 강제

Enforcing import boundaries

어느 모듈이 어느 모듈을 import할 수 있는지 규칙으로 정하고 린트·CI에서 자동으로 막는 것이다. 문서로만 둔 아키텍처 규칙은 시간이 지나면 깨지므로 도구로 강제한다.

언제 쓰나: 레이어·패키지 구조를 정한 순간부터 둔다. 규칙 위반이 리뷰에서 반복적으로 지적된다면 늦은 것이다.

구현 요령:

- Nx: 프로젝트에 태그를 달고 @nx/enforce-module-boundaries의 depConstraints로 { sourceTag: 'scope:admin', onlyDependOnLibsWithTags: ['scope:shared','scope:admin'] }처럼 제한한다
- eslint-plugin-boundaries: 폴더 패턴으로 요소 종류를 정의하고 종류 간 허용 의존을 적는다
- dependency-cruiser: 사용자 규칙으로 의존 그래프를 검증하고 시각화한다 — 순환 의존 금지 규칙도 둔다
- FSD 규칙(같은 레이어 슬라이스 간 import 금지, 공개 API로만 접근)을 이런 도구로 옮긴다

주의할 점:

- 예외 허용(allow 목록)이 늘면 규칙이 무력해진다 — 예외마다 이유를 남긴다

출처:

- [Nx — Enforce Module Boundaries](https://nx.dev/docs/features/enforce-module-boundaries)
- [javierbrea/eslint-plugin-boundaries](https://github.com/javierbrea/eslint-plugin-boundaries)
- [sverweij/dependency-cruiser](https://github.com/sverweij/dependency-cruiser)
- [Feature-Sliced Design — Layers](https://feature-sliced.design/docs/reference/layers)

### 배럴 파일의 문제

Barrel file pitfalls

분류: 2023년 전후 커뮤니티 문제 제기

다른 파일을 다시 내보내기만 하는 index 파일(배럴 파일)이 쌓이면 import 하나가 수많은 모듈을 끌어와 도구가 느려지고 순환 import가 생긴다. Marvin Hagemeister는 배럴 파일을 큰 프로젝트에서 자바스크립트 도구가 느린 주요 원인으로 지목한다.

언제 쓰나: 라이브러리 공개 진입점처럼 꼭 필요한 곳에만 둔다. 앱 내부 폴더마다 index.ts를 습관처럼 만들지 않는다.

구현 요령:

- 앱 내부에서는 구체 파일 경로로 import하고, 배럴은 패키지·슬라이스의 공개 API에만 둔다
- 같은 폴더 안 파일이 자기 폴더의 배럴을 import하면 순환 import가 된다 — 형제 파일은 상대 경로로 직접 부른다(TkDodo 예)
- 테스트 러너·번들러가 배럴 때문에 쓰지 않는 모듈까지 평가하는지 프로파일로 확인한다

주의할 점:

- FSD 같은 방법론이 공개 API로 index를 요구하므로, 공개 API를 작게 유지해 배럴 비용과 균형을 맞춘다

출처:

- [Marvin Hagemeister — The barrel file debacle (2023)](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-7/)
- [TkDodo — Please Stop Using Barrel Files](https://tkdodo.eu/blog/please-stop-using-barrel-files)
- [Feature-Sliced Design — Public API](https://feature-sliced.design/docs/reference/public-api)

### 공용 코드 승격 기준

When to promote code to shared

기능 안에 있던 코드를 공용 모듈·패키지로 올릴 시점을 정하는 기준이다. 너무 일찍 올리면 API를 추측해 만들어 자주 바뀌고, 늦게 올리면 중복이 퍼진다.

언제 쓰나: 같은 코드가 세 번째로 필요해질 때 검토하는 것이 경험칙이다(Sam Newman이 서비스 수준에서도 유효하다고 인용).

구현 요령:

- Cam Jackson: 처음엔 각 팀이 자기 코드베이스에 컴포넌트를 만들게 두고, API가 분명해지면 중복 코드를 공용 라이브러리로 '수확'한다
- 공용 라이브러리에는 UI 로직만 두고 도메인 로직은 넣지 않는다 — 예: ProductTable 같은 도메인 컴포넌트는 공유하지 않는다
- 승격할 때 소유 팀을 정한다 — '모두가 소유'는 실제로 '아무도 소유하지 않음'이 된다
- FSD에서는 여러 슬라이스가 쓰는 도메인 개념은 entities, 도메인 없는 것은 shared로 올린다

주의할 점:

- 공용 코드는 결합을 만든다 — Sam Newman은 서비스 사이의 중복보다 공유 라이브러리로 생기는 결합을 더 걱정한다

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)
- [Sam Newman — Pattern: Backends For Frontends (2015)](https://samnewman.io/patterns/architectural/bff/)
- [Feature-Sliced Design — Layers](https://feature-sliced.design/docs/reference/layers)

### 모노레포와 패키지 경계

Monorepo package boundaries

분류: Turborepo, Nx, pnpm/yarn/npm workspaces

여러 앱과 라이브러리를 한 저장소에 두고 패키지 매니저 워크스페이스로 연결하는 구조다. Turborepo·Nx는 패키지 의존 그래프를 보고 변경된 부분만 빌드·테스트하고 결과를 캐시한다.

언제 쓰나: 앱 여러 개가 디자인 시스템·API 클라이언트·설정을 공유하는 조직에 맞다. 앱 하나에 라이브러리가 없다면 워크스페이스만으로 충분하다.

구현 요령:

- 앱은 apps/, 공유 코드는 packages/에 둔다(Turborepo 권장 구조)
- 내부 패키지는 버전 대신 워크스페이스 문법으로 설치한다 — "@repo/ui": "workspace:*"
- pnpm의 workspace: 프로토콜은 로컬 워크스페이스 패키지로만 해석되고, 없으면 레지스트리 대신 설치를 실패시킨다
- Nx는 '프로젝트로 나누는 것은 재사용보다 코드 조직이 목적'이라고 보고, 비즈니스 도메인을 기준으로 나누라고 한다
- 패키지마다 package.json exports로 공개 진입점을 정한다

주의할 점:

- 저장소가 커지면 클론·CI 시간이 문제다 — 토스 프론트엔드 챕터는 200여 개 서비스 모노레포에서 filter=blob:none 없이는 클론이 어려워졌다고 적는다
- 공유 패키지 하나를 바꾸면 영향 받는 앱 전부를 다시 검증해야 한다

예시:

- [토스 테크 — 200여개 서비스 모노레포의 파이프라인 최적화 (2024)](https://toss.tech/article/monorepo-pipeline)

출처:

- [Turborepo — Structuring a repository](https://turborepo.com/docs/crafting-your-repository/structuring-a-repository)
- [Turborepo — Internal Packages](https://turborepo.com/docs/core-concepts/internal-packages)
- [pnpm — Workspace](https://pnpm.io/workspaces)
- [Nx — Project Size](https://nx.dev/docs/concepts/decisions/project-size)
- [Node.js — Modules: Packages (exports)](https://nodejs.org/api/packages.html)

### 모노레포 CI 최적화

Monorepo CI: affected builds and caching

모노레포에서 변경된 패키지와 그에 의존하는 것만 빌드·테스트하고, 같은 입력의 결과는 캐시에서 가져오는 운영 방식이다. 저장소가 커질수록 이것 없이는 CI 시간이 선형으로 늘어난다.

언제 쓰나: 서비스·패키지가 수십 개를 넘으면 필요하다.

구현 요령:

- Turborepo는 작업 입력(파일, 환경 변수)의 해시로 결과를 캐시하고 원격 캐시로 팀 간 공유한다
- Nx는 프로젝트 그래프로 영향 받는 프로젝트를 계산한다
- 토스 사례: 변경 서비스 수 × 환경 수(개발·스테이징·라이브)만큼 빌드가 늘어나는 문제를 빌드 병렬화로 줄여 push부터 배포까지 5분을 유지했다고 적는다
- 캐시 키에 빠진 환경 변수가 있으면 잘못된 결과를 재사용하므로 입력 선언을 명시한다

주의할 점:

- 캐시 입력 선언이 틀리면 조용히 옛 빌드 결과가 배포된다
- 병렬 빌드가 한 머신의 CPU·메모리를 나눠 쓰면 오히려 느려질 수 있다(토스 글)

예시:

- [토스 테크 — 200여개 서비스 모노레포의 파이프라인 최적화 (2024)](https://toss.tech/article/monorepo-pipeline)

출처:

- [Turborepo — Caching](https://turborepo.com/docs/crafting-your-repository/caching)
- [Nx — Explore your Workspace](https://nx.dev/docs/features/explore-graph)
- [토스 테크 — 200여개 서비스 모노레포의 파이프라인 최적화 (2024)](https://toss.tech/article/monorepo-pipeline)

### 디자인 시스템 패키지 구조와 배포

Design system packaging and release

디자인 토큰·컴포넌트·아이콘을 별도 패키지로 나누고 시맨틱 버전으로 배포해 여러 앱이 같은 버전을 쓰게 하는 구조다. 변경 기록과 버전 올리기를 자동화해야 소비하는 앱이 업그레이드 영향을 판단할 수 있다.

언제 쓰나: 디자인 시스템을 쓰는 앱이 둘 이상이거나 팀이 나뉘어 있으면 필요하다. 앱 하나면 앱 안의 폴더로 충분하다.

구현 요령:

- 토큰 패키지(tokens), 컴포넌트 패키지(react), 아이콘 패키지처럼 변경 주기가 다른 것을 나눈다
- Changesets로 PR마다 변경 의도(major·minor·patch)를 기록하고 릴리스 때 버전과 변경 기록을 만든다
- SemVer 2.0.0: 비호환 API 변경은 MAJOR, 하위 호환 기능 추가는 MINOR, 하위 호환 버그 수정은 PATCH
- 컴포넌트 패키지에는 도메인 로직을 넣지 않는다(Cam Jackson의 공용 라이브러리 원칙)

주의할 점:

- 시각적 변경(간격·색)이 API는 그대로여도 소비 앱 화면을 깨뜨릴 수 있다 — 시각 회귀 테스트를 함께 둔다
- 메이저 버전이 자주 오르면 소비 앱이 옛 버전에 머문다

출처:

- [changesets/changesets](https://github.com/changesets/changesets)
- [Semantic Versioning 2.0.0](https://semver.org/)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 디자인 토큰 파이프라인

Design token pipeline

분류: DTCG Format Module 2025.10, Style Dictionary v4~v5

색·간격·타이포 값을 플랫폼 중립 JSON 토큰으로 한 곳에 정의하고, 빌드 도구가 CSS 변수·iOS·Android 형식으로 변환해 내보내는 흐름이다. W3C Design Tokens Community Group이 파일 형식(DTCG 2025.10)을 정의했다.

언제 쓰나: 웹 외 플랫폼이 있거나 테마가 여럿일 때 효과가 크다. 웹 한 곳만 쓰면 CSS 변수 파일 하나로 시작해도 된다.

구현 요령:

- DTCG 형식: 토큰마다 $value와 $type을 두고, 다른 토큰을 참조해 별칭을 만든다
- Style Dictionary 흐름: 설정 파싱 → 토큰 파일 찾기 → 파싱 → 병합 → 플랫폼별 전처리·변환 → 참조 해소 → 필터 → 포맷으로 파일 출력
- 원시 토큰(blue-500)과 의미 토큰(color-text-primary)을 나누고, 컴포넌트는 의미 토큰만 쓴다
- 테마·브랜드별로 의미 토큰 값만 바꿔 화이트 라벨을 구현한다

주의할 점:

- 토큰 이름을 바꾸면 모든 소비자가 깨진다 — 토큰도 공개 API로 보고 버전 관리한다

출처:

- [Design Tokens Format Module 2025.10 (DTCG)](https://www.designtokens.org/tr/drafts/format/)
- [Style Dictionary — Architecture](https://styledictionary.com/info/architecture/)


## 대규모 분할 (14개)

### 마이크로 프론트엔드

Micro frontends

분류: ThoughtWorks Technology Radar 2016 말, Cam Jackson 글 2019

독립적으로 배포할 수 있는 프론트엔드 앱들을 합쳐 하나의 제품을 만드는 아키텍처다. micro-frontends.org는 2016년 말 ThoughtWorks Technology Radar에서 처음 나온 용어로, 각 팀이 데이터베이스부터 UI까지 한 업무 영역을 끝까지 맡는 구조라고 설명한다.

언제 쓰나: 여러 팀이 한 프론트엔드에서 서로 기다리며 배포가 막히는 조직 문제가 있을 때 쓴다. 팀이 하나거나 둘이면 모듈형 모놀리스로 충분하고, 마이크로 프론트엔드는 번들 중복·운영 복잡도라는 비용을 가져온다.

구현 요령:

- Cam Jackson이 든 이점: 점진적 업그레이드, 단순하고 분리된 코드베이스, 독립 배포, 자율적인 팀
- 페이지 시각 구조에서 분할을 정한다 — 보통 페이지마다 마이크로 프론트엔드 하나와 공통 요소를 맡는 컨테이너 앱 하나
- 컨테이너는 헤더·푸터, 인증·내비게이션 같은 횡단 관심사, 각 앱의 마운트 시점과 위치를 맡는다
- 각 팀은 독립 실행(standalone) 모드로 개발할 수 있게 한다

주의할 점:

- 번들 크기: 팀마다 React를 따로 넣으면 사용자가 n번 내려받는다 — 공통 의존을 빼면 다시 버전을 맞춰야 하는 결합이 생긴다
- 환경 차이: 독립 실행 환경과 실제 컨테이너 환경이 달라 통합 후에야 드러나는 문제가 있다
- 운영·거버넌스 복잡도: 저장소·파이프라인·도구가 팀 수만큼 늘어난다

예시:

- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)
- [Zalando Engineering — Micro Frontends: from Fragments to Renderers (Part 1, 2021)](https://engineering.zalando.com/posts/2021/03/micro-frontends-part1.html)

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)
- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)

### 빌드 타임 통합

Build-time integration

각 마이크로 프론트엔드를 npm 패키지로 배포하고 컨테이너 앱이 의존성으로 설치해 하나의 번들로 빌드하는 방식이다. 의존성 중복은 줄지만 한 부분만 바꿔도 전체를 다시 빌드·배포해야 한다.

언제 쓰나: Cam Jackson은 이 방식을 마이크로 프론트엔드로는 강하게 반대한다 — 독립 배포라는 목적을 릴리스 단계에서 다시 묶기 때문이다. 팀 간 코드 공유가 목적이라면 모노레포 내부 패키지로 보는 편이 정확하다.

구현 요령:

- 컨테이너 package.json에 "@feed-me/order-food": "^4.5.6"처럼 각 앱을 의존성으로 적는다
- 이 구조를 택한다면 '마이크로 프론트엔드'가 아니라 패키지로 나눈 모놀리스로 이름 붙이고 기대치를 맞춘다
- 독립 배포가 목적이라면 런타임 통합(JavaScript 진입 함수, Web Components, Module Federation)으로 옮긴다 — Cam Jackson의 결론

주의할 점:

- 모든 팀이 한 번에 맞춰 릴리스하는 lockstep 배포가 생긴다

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 런타임 통합(JavaScript·Web Components)

Run-time integration via JavaScript / Web Components

각 마이크로 프론트엔드 번들을 script 태그로 불러오면 전역 진입 함수(또는 커스텀 엘리먼트)를 등록하고, 컨테이너가 현재 라우트에 맞는 것을 골라 렌더링 위치를 알려 주는 방식이다. Cam Jackson은 유연성과 독립 배포 덕분에 이를 기본 선택으로 꼽는다.

언제 쓰나: 팀별 독립 배포가 필요하고 화면 안에서 앱 간 연동이 있어야 할 때 맞다.

구현 요령:

- 진입 함수 방식: window.renderOrderFood('micro-frontend-root')처럼 컨테이너가 마운트할 요소 ID를 넘긴다
- Web Components 방식: 각 앱이 micro-frontend-order-food 같은 커스텀 엘리먼트를 정의하고 컨테이너가 createElement로 붙인다
- 번들은 필요할 때만 내려받고, 렌더링 때 데이터를 주고받을 수 있게 확장한다
- CSS는 전역이므로 BEM 규칙, CSS Modules, CSS-in-JS, Shadow DOM 중 하나로 팀 간 충돌을 막는다

주의할 점:

- 팀마다 같은 라이브러리를 번들에 넣어 중복 다운로드가 생긴다
- 전역 함수·엘리먼트 이름 충돌을 막는 명명 규칙이 필요하다

예시:

- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)
- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)

### Module Federation

Module Federation

분류: webpack 5에 내장, 이후 Module Federation 2.0으로 확장

따로 빌드된 앱들이 컨테이너로서 서로 모듈을 노출(expose)하고 런타임에 가져다 쓰는(consume) webpack의 기능이다. 원격 모듈은 import() 같은 청크 로딩 시점에 비동기로 불러오고, 공유 의존성은 버전 범위를 맞춰 한 번만 내려받게 할 수 있다.

언제 쓰나: 같은 번들러 생태계(webpack, Rspack, Vite 플러그인 등)를 쓰는 팀들이 런타임에 컴포넌트를 나눠 쓰고 싶을 때 맞다. 팀 간 기술 스택이 완전히 다르면 iframe이나 Web Components가 더 느슨하다.

구현 요령:

- host와 remote를 정하고, remote는 exposes로 내보낼 모듈을, host는 remotes로 불러올 컨테이너를 적는다
- React처럼 한 인스턴스만 있어야 하는 라이브러리는 shared에 singleton과 requiredVersion을 건다
- webpack 문서: 같은 모듈의 같은 버전을 두 빌드가 등록하면 output.uniqueName으로 우선순위를 가리므로 두 빌드가 같은 uniqueName을 쓰면 안 된다
- Module Federation 2.0(module-federation.io)은 Rsbuild·Rspack·Vite·Next.js 등 통합과 매니페스트·타입 힌트 기능을 제공한다

주의할 점:

- 공유 의존성 버전이 어긋나면 런타임에야 오류가 드러난다
- remote 서버가 내려가면 host 화면 일부가 깨진다 — 로딩 실패 시 대체 UI가 필요하다

예시:

- [Module Federation — Introduction](https://module-federation.io/guide/start/index.html)

출처:

- [webpack — Module Federation](https://webpack.js.org/concepts/module-federation/)
- [Module Federation — Introduction](https://module-federation.io/guide/start/index.html)

### single-spa 루트 설정

single-spa root config

분류: single-spa 6.x

여러 프레임워크로 만든 SPA를 한 페이지에 함께 올리는 마이크로 프론트엔드 프레임워크다. 루트 설정이 HTML과 앱 등록 코드를 렌더링하고, 각 앱은 이름·코드 로드 함수·활성 조건 함수 세 가지로 등록된다.

언제 쓰나: AngularJS 같은 레거시 위에 새 프레임워크 화면을 하나씩 올리며 옮겨 가는 상황에서 특히 맞다. single-spa 자체가 Canopy가 AngularJS에서 React로 옮기려다 만든 것이다.

구현 요령:

- 앱마다 bootstrap·mount·unmount 생명주기 함수를 내보낸다
- 활성 조건은 보통 URL 경로 접두사로 정한다
- 공유 의존성은 import maps로 한 번만 불러온다

주의할 점:

- 앱 간 전역 상태·스타일 충돌을 따로 관리해야 한다

예시:

- [single-spa — Getting Started](https://single-spa.js.org/docs/getting-started-overview)

출처:

- [single-spa — Getting Started](https://single-spa.js.org/docs/getting-started-overview)
- [MDN — <script type="importmap">](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap)

### import maps로 공유 의존성 관리

Import maps for shared dependencies

분류: Baseline 널리 사용 가능 — 2023년 3월부터 주요 브라우저 지원(MDN)

브라우저가 모듈 지정자('react')를 어떤 URL로 해석할지 JSON으로 정하는 표준이다. 번들러 없이도 여러 독립 배포 앱이 같은 라이브러리 URL을 가리키게 할 수 있다.

언제 쓰나: 런타임 통합 마이크로 프론트엔드에서 공통 라이브러리를 한 번만 내려받게 하고 싶을 때 쓴다.

구현 요령:

- <script type="importmap">{ "imports": { "react": "https://cdn.example.com/react@19/index.js" } }</script>
- import map은 그것을 쓰는 모듈 스크립트보다 먼저 선언·처리돼야 한다(MDN)
- 공유 라이브러리 버전을 올릴 때는 import map 한 곳만 바꾸면 되지만, 모든 앱이 그 버전과 호환돼야 한다

주의할 점:

- 모든 앱이 같은 버전을 쓰게 되므로 Cam Jackson이 지적한 '정확히 같은 버전을 써야 한다'는 암묵적 계약이 생긴다

출처:

- [MDN — <script type="importmap">](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 서버 사이드 조합

Server-side composition (SSI / ESI)

분류: SSI, ESI 1.0(2001), Zalando Mosaic(2015~)

서버나 CDN이 여러 팀이 만든 HTML 조각을 받아 한 페이지로 이어 붙여 내보내는 방식이다. Nginx SSI, CDN의 Edge Side Includes, Zalando Tailor 같은 스트리밍 레이아웃 서비스가 여기에 속한다.

언제 쓰나: 콘텐츠 중심 사이트처럼 초기 HTML 렌더링과 SEO가 중요할 때 맞다. micro-frontends.org는 문서에 가까운 사이트일수록 웹 서버 수준 통합이 잘 맞는다고 설명한다.

구현 요령:

- Nginx: ssi on과 <!--# include file="$PAGE.html" -->로 경로별 조각을 끼운다(Cam Jackson 예)
- ESI 1.0(2001년 W3C Note)은 HTTP 대리 서버(CDN)가 마크업 안의 XML 태그로 콘텐츠를 조립하는 언어다
- 조각마다 캐시 정책을 따로 두면 조립된 페이지도 레이턴시 손해 없이 빨라질 수 있다
- 조각 서버마다 독립 배포 파이프라인을 둔다

주의할 점:

- Zalando는 Mosaic(조각 기반)에서 기술 스택·번들·배포가 조각마다 달라 일관성이 떨어지고 진입 장벽이 높았다고 회고하고 Interface Framework로 옮겼다
- Tailor 저장소는 2022년 보관(archived) 상태다

예시:

- [zalando/tailor (보관됨, 2022)](https://github.com/zalando/tailor)
- [Zalando Engineering — Micro Frontends: from Fragments to Renderers (Part 1, 2021)](https://engineering.zalando.com/posts/2021/03/micro-frontends-part1.html)

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)
- [W3C Note — ESI Language Specification 1.0 (2001)](https://www.w3.org/TR/esi-lang/)
- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)
- [zalando/tailor (보관됨, 2022)](https://github.com/zalando/tailor)
- [Zalando Engineering — Micro Frontends: from Fragments to Renderers (Part 1, 2021)](https://engineering.zalando.com/posts/2021/03/micro-frontends-part1.html)

### iframe 통합

Iframe integration

각 마이크로 프론트엔드를 iframe 안에서 독립 페이지로 띄우는 방식이다. 스타일과 전역 변수가 서로 간섭하지 않는 강한 격리를 별도 작업 없이 얻는다.

언제 쓰나: 격리가 최우선인 경우(서드파티 앱, 보안 경계, 기술 스택이 완전히 다른 레거시)에 맞다. 화면 간 연동이 많으면 비용이 크다.

구현 요령:

- 컨테이너가 라우트에 따라 iframe.src를 바꾼다(Cam Jackson 예)
- 부모·자식 통신은 postMessage로 하고 출처를 검증한다
- sandbox 속성으로 권한을 좁힌다

주의할 점:

- Cam Jackson: 앱 간 연동이 어렵고 라우팅·히스토리·딥 링크가 복잡해지며 반응형 레이아웃이 어렵다
- Spotify 데스크톱 클라이언트는 페이지마다 독립 앱을 iframe으로 띄우는 구조로 팀 자율성을 얻었지만, 결국 웹 플레이어 코드베이스 하나로 합쳤다

예시:

- [Spotify Engineering — Building the Future of Our Desktop Apps (2021)](https://engineering.atspotify.com/2021/04/building-the-future-of-our-desktop-apps)

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)
- [Spotify Engineering — Building the Future of Our Desktop Apps (2021)](https://engineering.atspotify.com/2021/04/building-the-future-of-our-desktop-apps)
- [MDN — <iframe> element (sandbox)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

### 마이크로 프론트엔드 간 통신

Cross-micro-frontend communication

독립 앱들이 서로 정보를 주고받는 방법이다. Cam Jackson은 통신을 최소로 하라고 권하며, 커스텀 이벤트, 컨테이너가 콜백과 데이터를 내려 주는 방식, 주소창(URL)을 통한 전달을 대안으로 든다.

언제 쓰나: 통신이 꼭 필요할 때만 쓴다. 통신이 많다면 분할 경계가 잘못 그어진 신호다.

구현 요령:

- URL을 계약으로 쓴다 — 목록 앱이 /restaurant/:id로 이동하면 상세 앱이 ID를 읽는다
- 커스텀 이벤트는 직접 결합을 줄이지만 계약을 확인·강제하기 어렵다 — 이벤트 이름과 페이로드를 타입으로 문서화한다
- Redux를 쓰더라도 앱마다 자기 스토어를 두고, 공유 상태 대신 메시지·이벤트로 통신한다
- 인증 토큰 같은 횡단 데이터는 컨테이너가 소유하고 초기화 때 각 앱에 주입한다

주의할 점:

- 데이터 구조·도메인 모델을 공유하는 순간 마이크로서비스가 DB를 공유하는 것과 같은 강한 결합이 생긴다

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 수직 분할(Self-contained Systems)

Self-contained systems (vertical split)

큰 시스템을 데이터·로직·웹 UI를 모두 가진 자율적인 웹 앱 여러 개로 나누는 접근이다. 각 SCS는 한 팀이 소유하고, 다른 SCS를 자기 요청-응답 주기 안에서 동기 호출하지 않는다.

언제 쓰나: 업무 영역이 뚜렷하게 나뉘고 팀이 그 영역을 끝까지 맡을 수 있을 때 맞다. micro-frontends.org도 SCS와 공통점이 많다고 적는다.

구현 요령:

- SCS 특징: 자율적인 웹 앱, 한 팀 소유, 가능한 한 비동기 의존, 서비스 API는 선택
- 다른 SCS가 잠시 내려가도 동작하도록 데이터를 복제하거나 요청을 버퍼링한다
- SCS 간 UI 연결은 주로 링크와 서버 사이드 조합으로 한다

주의할 점:

- 공통 내비게이션·디자인 일관성을 SCS마다 맞추는 비용이 든다

출처:

- [Self-contained Systems](https://scs-architecture.org/)
- [micro-frontends.org — Micro Frontends](https://micro-frontends.org/)

### 앱 셸 모델

Application shell architecture

분류: PWA 초기(2015~2016) 정착

UI 틀을 그리는 최소한의 HTML·CSS·JS(앱 셸)를 서비스 워커로 캐시해 즉시 띄우고, 콘텐츠는 API로 동적으로 채우는 구조다. Addy Osmani와 Matt Gaunt는 앱 셸을 네이티브 앱이라면 앱 스토어에 올릴 코드 묶음에 비유한다.

언제 쓰나: 재방문이 잦고 오프라인·느린 네트워크에서도 첫 화면이 바로 떠야 하는 PWA에 맞다. SEO가 중요하고 첫 방문이 대부분인 콘텐츠 사이트는 서버 렌더링이 우선이다.

구현 요령:

- 앱 셸의 조건: 빠르게 로드, 캐시, 콘텐츠를 동적으로 표시
- 셸은 서비스 워커 install 단계에서 캐시하고, 콘텐츠는 네트워크 우선이나 stale-while-revalidate로 받는다
- 마이크로 프론트엔드의 컨테이너 앱이 셸 역할을 겸할 수 있다

주의할 점:

- 셸이 캐시된 채로 새 배포의 API와 어긋날 수 있다 — 서비스 워커 갱신 흐름과 버전 불일치 대응을 함께 설계한다

출처:

- [Addy Osmani, Matt Gaunt — Instant Loading Web Apps with an Application Shell Architecture](https://developer.chrome.com/blog/app-shell)
- [MDN — Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)
- [Workbox — Strategies for service worker caching](https://developer.chrome.com/docs/workbox/caching-strategies-overview)

### 모듈형 모놀리스

Modular monolith

분류: Shopify 2019 글, Monolith First(2015)

코드를 한 저장소·한 배포 단위로 유지하면서 내부 컴포넌트 경계를 정하고 지키는 구조다. Shopify는 마이크로서비스 대신 이 방식을 택해, 모든 코드를 한 코드베이스에 두되 컴포넌트 간 경계를 정의하고 강제했다.

언제 쓰나: 팀이 몇 개 수준이고 독립 배포보다 일관성·단순한 운영이 중요할 때 마이크로 프론트엔드보다 먼저 검토한다. Fowler는 성공한 마이크로서비스 사례 대부분이 너무 커진 모놀리스를 쪼개며 시작했다고 관찰한다.

구현 요령:

- 기능·도메인 단위 폴더나 모노레포 패키지로 경계를 만든다
- 의존 방향 규칙을 린트로 강제한다(Nx 태그, eslint-plugin-boundaries, FSD 규칙)
- 경계가 안정된 뒤 정말 독립 배포가 필요한 부분만 마이크로 프론트엔드로 떼어 낸다

주의할 점:

- 경계를 도구로 강제하지 않으면 시간이 지나며 그냥 모놀리스로 돌아간다
- 배포 단위가 하나라 한 팀의 장애가 전체 배포를 막을 수 있다

예시:

- [Shopify Engineering — Deconstructing the Monolith (2019)](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)

출처:

- [Shopify Engineering — Deconstructing the Monolith (2019)](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)
- [Martin Fowler — Monolith First (2015)](https://martinfowler.com/bliki/MonolithFirst.html)
- [Nx — Enforce Module Boundaries](https://nx.dev/docs/features/enforce-module-boundaries)

### 스트랭글러 패턴으로 레거시 프론트엔드 옮기기

Strangler fig migration

분류: Fowler bliki Strangler Fig(2024-08 개정판)

레거시 시스템 앞에 새 시스템을 세우고 기능을 하나씩 옮겨, 결국 옛 시스템이 쓰이지 않게 만드는 점진 이전 방식이다. Fowler는 이 방식이 투자와 성과를 점진적이고 눈에 보이게 만든다고 설명한다.

언제 쓰나: 빅뱅 재작성이 위험한 크고 오래된 프론트엔드에 맞다. 작은 앱은 다시 쓰는 편이 빠를 수 있다.

구현 요령:

- 앞단 라우팅(리버스 프록시, Next.js rewrites, Multi-Zones, single-spa)으로 경로별로 새 앱과 옛 앱을 나눈다
- 옮긴 경로는 새 앱으로, 나머지는 옛 앱으로 보내며 경로 단위로 범위를 넓힌다
- Spotify는 데스크톱 클라이언트를 새로 쓰는 대신, 지속 배포되는 웹 플레이어 코드베이스 위에서 데스크톱 수준 기능을 갖출 때까지 반복해 빅뱅 재작성을 피했다
- Cam Jackson은 점진적 업그레이드를 마이크로 프론트엔드의 첫 번째 이점으로 꼽는다

주의할 점:

- 옛 앱과 새 앱이 공존하는 동안 디자인·인증·세션을 양쪽에서 맞춰야 한다
- 마지막 몇 퍼센트 기능이 오래 남아 이전이 끝나지 않는 경우가 많다

예시:

- [Spotify Engineering — Building the Future of Our Desktop Apps (2021)](https://engineering.atspotify.com/2021/04/building-the-future-of-our-desktop-apps)

출처:

- [Martin Fowler — Strangler Fig (2024 개정)](https://martinfowler.com/bliki/StranglerFigApplication.html)
- [Azure Architecture Center — Strangler Fig pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)
- [Spotify Engineering — Building the Future of Our Desktop Apps (2021)](https://engineering.atspotify.com/2021/04/building-the-future-of-our-desktop-apps)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### 경로 단위 앱 분할(Next.js Multi-Zones)

Path-based app splitting (Multi-Zones)

한 도메인 아래에서 경로 묶음(/blog/*, /dashboard/* 등)마다 별도 앱을 두고 각자 개발·배포하는 방식이다. 사용자는 같은 사이트로 보지만 영역 간 이동은 전체 페이지 이동(hard navigation)이 된다.

언제 쓰나: 서로 거의 관련 없는 페이지 묶음이 있고 각 앱의 빌드 시간·크기를 줄이고 싶을 때 맞다. 영역 간 이동이 잦은 화면에는 맞지 않는다.

구현 요령:

- 앞단 앱의 rewrites로 경로를 각 zone으로 넘긴다
- 각 zone은 정적 자산 경로가 겹치지 않게 assetPrefix를 다르게 둔다
- Next.js 문서: 앱이 분리돼 있어 도메인의 다른 앱이 다른 프레임워크를 써도 된다

주의할 점:

- zone 간 이동마다 페이지를 새로 받으므로 SPA식 부드러운 전환이 없다
- 공통 헤더·인증을 zone마다 맞춰야 한다

예시:

- [Next.js — Multi-Zones](https://nextjs.org/docs/app/guides/multi-zones)

출처:

- [Next.js — Multi-Zones](https://nextjs.org/docs/app/guides/multi-zones)


## 데이터 흐름 구조 (16개)

### 단방향 데이터 흐름

Unidirectional data flow

분류: Flux(2014)와 React가 대중화

데이터는 부모에서 자식으로 props로 내려가고, 변경은 이벤트나 액션으로만 위로 올라가 상태를 바꾸는 흐름이다. 상태가 어디서 바뀌는지 한 방향으로만 추적하면 된다.

언제 쓰나: React·Vue·Svelte 같은 컴포넌트 프레임워크의 기본 전제다. 양방향 바인딩이 편한 폼 같은 국소 영역도 바깥 경계에서는 단방향으로 정리한다.

구현 요령:

- React 'Thinking in React': 상태를 둘 최소 위치를 찾고, 자식은 콜백으로 부모 상태 변경을 요청한다
- Redux 흐름: UI 이벤트 → 액션 dispatch → 리듀서가 새 상태 계산 → UI 다시 렌더
- 상태를 두는 위치는 그 상태를 쓰는 컴포넌트들의 가장 가까운 공통 부모로 정한다

주의할 점:

- 깊은 트리에서 props를 여러 단계 넘기게 되면 컨텍스트나 스토어로 옮기되, 전역으로 올리는 범위를 최소로 한다

출처:

- [React — Thinking in React](https://react.dev/learn/thinking-in-react)
- [Redux Fundamentals — Concepts and Data Flow](https://redux.js.org/tutorials/fundamentals/part-2-concepts-data-flow)
- [Flux — In-Depth Overview](https://facebookarchive.github.io/flux/docs/in-depth-overview)

### Flux

Flux architecture

분류: 2014 발표, 2023-03 저장소 보관

Facebook이 React와 함께 쓰려고 내놓은 단방향 데이터 흐름 아키텍처다. 디스패처, 스토어, 뷰(React 컴포넌트) 세 부분으로 이루어지며 MVC와 혼동하지 말라고 공식 문서가 적는다.

언제 쓰나: 오늘 새 프로젝트에 Flux 라이브러리를 직접 쓰지는 않는다. 저장소는 2023년 보관됐고 Redux, MobX, Zustand, Jotai 같은 대안을 권한다. 다만 액션 → 디스패처 → 스토어 → 뷰 흐름은 이후 상태 관리 도구의 기본 틀로 남았다.

구현 요령:

- 모든 변경을 액션 객체로 표현하고 디스패처 한 곳을 지나게 한다
- 스토어는 자기 도메인 상태와 변경 로직을 갖고, 뷰는 스토어를 구독한다
- 최상위 controller-view가 스토어에서 데이터를 받아 자식에게 내려 준다

주의할 점:

- 스토어 간 의존(waitFor)이 늘면 흐름이 다시 복잡해진다

출처:

- [Flux — In-Depth Overview](https://facebookarchive.github.io/flux/docs/in-depth-overview)
- [facebookarchive/flux (2023 보관)](https://github.com/facebookarchive/flux)

### 단일 스토어(Redux 원칙)

Single store (Redux principles)

분류: Redux(2015)

앱 전역 상태를 하나의 스토어 객체 트리에 두고, 상태는 읽기 전용이며 액션으로만 바꾸고, 변경은 순수 함수(리듀서)로 기술한다는 세 원칙이다. 상태 직렬화·시간 여행 디버깅·서버 상태 주입이 쉬워진다.

언제 쓰나: 여러 화면이 같은 클라이언트 상태를 함께 바꾸는 복잡한 앱에 맞다. 서버 데이터 캐시는 TanStack Query 같은 서버 상태 도구에 맡기면 전역 스토어가 훨씬 작아진다.

구현 요령:

- Redux 세 원칙: 단일 진실 공급원, 상태는 읽기 전용, 변경은 순수 함수로
- 서버에서 만든 상태를 직렬화해 클라이언트에서 그대로 hydrate할 수 있다(문서 설명)
- 마이크로 프론트엔드라면 앱마다 자기 스토어를 둔다(Cam Jackson)

주의할 점:

- 서버 캐시까지 전역 스토어에 넣으면 무효화·로딩 상태 코드가 폭증한다

출처:

- [Redux — Three Principles](https://redux.js.org/understanding/thinking-in-redux/three-principles)
- [Redux Fundamentals — Concepts and Data Flow](https://redux.js.org/tutorials/fundamentals/part-2-concepts-data-flow)
- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### MVC·MVP·MVVM의 프론트엔드 해석

MVC / MVP / MVVM on the frontend

분류: Fowler GUI Architectures(2006)

화면(View)과 도메인(Model)을 떼고 그 사이 조정 역할을 Controller, Presenter, ViewModel 중 무엇이 맡는지로 갈리는 패턴 계열이다. Fowler는 MVC를 하나의 정해진 구조가 아니라 표현과 도메인 분리, 이벤트(옵저버)로 표현 상태 동기화라는 원칙 묶음으로 보라고 한다.

언제 쓰나: 컴포넌트 프레임워크에서는 컴포넌트가 View와 Controller를 함께 맡는 경우가 많다. 화면 로직이 커지면 MVVM식 뷰 모델(커스텀 훅, 스토어)로 로직을 떼어 테스트한다.

구현 요령:

- MVVM: 뷰는 뷰 모델에 바인딩하고, 뷰 모델은 화면 상태와 명령을 노출하며 모델을 감싼다(Microsoft 문서)
- React에서는 커스텀 훅이 뷰 모델 역할을 하고 컴포넌트는 그 결과를 그린다
- 뷰 모델은 UI 프레임워크 없이 단위 테스트할 수 있게 만든다

주의할 점:

- 이름만 MVC/MVVM이고 책임 경계가 없으면 '거대한 컨트롤러·훅'으로 다시 뭉친다

출처:

- [Martin Fowler — GUI Architectures (2006)](https://martinfowler.com/eaaDev/uiArchs.html)
- [Microsoft Learn — Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm)
- [Juntao Qiu — Modularizing React Applications with Established UI Patterns (2023)](https://martinfowler.com/articles/modularizing-react-apps.html)

### MVI

Model-View-Intent

분류: Cycle.js(2015~)

사용자 입력을 해석하는 Intent, 정보를 처리해 상태를 만드는 Model, 상태를 화면으로 내보내는 View 세 함수로 나누는 반응형 패턴이다. Cycle.js가 main() 함수를 이 세 부분으로 리팩터링하는 패턴으로 정리했다.

언제 쓰나: 스트림(Observable) 기반 앱이나 Android처럼 상태를 하나의 불변 값으로 관리하는 환경에서 쓰인다. 일반 React 앱에서는 리듀서 + 이벤트 핸들러가 같은 생각을 더 가볍게 구현한다.

구현 요령:

- Intent: DOM 이벤트를 의미 있는 액션 스트림으로 바꾼다(예: 체중 슬라이더 입력 → changeWeight$)
- Model: 액션 스트림을 결합해 상태 스트림을 만든다
- View: 상태 스트림을 가상 DOM 스트림으로 매핑한다

주의할 점:

- 스트림 라이브러리에 익숙하지 않은 팀에는 진입 장벽이 높다

출처:

- [Cycle.js — Model-View-Intent](https://cycle.js.org/model-view-intent.html)

### 이벤트 버스의 위험

Global event bus pitfalls

컴포넌트나 앱이 전역 이벤트 버스에 이벤트를 발행·구독해 서로 직접 참조 없이 통신하는 방식이다. 결합은 줄어 보이지만 누가 누구에게 무엇을 기대하는지 계약이 코드에서 사라진다.

언제 쓰나: 마이크로 프론트엔드처럼 정말로 서로를 모르는 독립 앱 사이의 드문 알림에만 제한적으로 쓴다. 같은 앱 안의 상태 공유에는 props·컨텍스트·스토어가 낫다.

구현 요령:

- Cam Jackson: 커스텀 이벤트는 직접 결합을 줄이지만 마이크로 프론트엔드 간 계약을 확인하고 강제하기 어렵게 만든다
- 써야 한다면 이벤트 이름·페이로드 타입을 한 모듈에 모아 정의하고, 발행처·구독처를 검색할 수 있게 한다
- 상태 공유가 목적이면 이벤트 대신 URL이나 컨테이너가 내려 주는 데이터로 계약을 드러낸다

주의할 점:

- 구독 해제를 빠뜨리면 메모리 누수와 중복 처리가 생긴다
- 이벤트 순서에 의존하는 로직은 재현이 어려운 버그를 만든다

출처:

- [Cam Jackson — Micro Frontends (martinfowler.com, 2019)](https://martinfowler.com/articles/micro-frontends.html)

### CQRS식 읽기·쓰기 분리

CQRS-style read/write separation

정보를 바꾸는 모델과 읽는 모델을 다르게 두는 패턴이다. 프론트엔드에서는 조회는 화면별로 최적화한 쿼리·캐시로, 변경은 명령(mutation·서버 함수)으로 나누고, 변경 후 관련 조회를 무효화하는 형태로 나타난다.

언제 쓰나: Fowler는 일부 상황에서 유용하지만 대부분 시스템에서 CQRS는 위험한 복잡도를 더한다고 경고한다. 프론트엔드의 가벼운 형태(쿼리와 뮤테이션 분리)는 서버 상태 라이브러리를 쓰면 거의 비용 없이 얻는다.

구현 요령:

- 읽기: TanStack Query의 queryKey 단위 캐시, 화면별 BFF 조회 엔드포인트
- 쓰기: 뮤테이션·Server Action으로만 변경하고, 성공 시 queryClient.invalidateQueries({ queryKey: ['todos'] })나 revalidatePath로 읽기 모델을 갱신한다
- 서버 쪽 CQRS가 있으면 읽기 모델 반영 지연(최종 일관성)을 UI가 감안한다 — 낙관적 업데이트나 '처리 중' 표시

주의할 점:

- 읽기 모델이 늦게 따라오면 사용자가 방금 바꾼 값이 안 보이는 혼란이 생긴다

출처:

- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html)
- [Azure Architecture Center — CQRS pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
- [TanStack Query — Query Invalidation](https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation)
- [Next.js — Server Actions](https://nextjs.org/docs/app/guides/server-actions)

### 로컬 퍼스트

Local-first software

분류: Kleppmann 외, Local-first software(2019)

데이터의 기본 사본을 사용자 기기에 두고 서버는 동기화·백업을 돕는 보조 사본으로 보는 설계다. Ink & Switch의 2019년 에세이는 스피너 없음, 여러 기기, 오프라인, 협업, 장기 보존, 보안·프라이버시, 사용자 소유권의 일곱 이상을 제시한다.

언제 쓰나: 문서 편집기·노트·디자인 도구처럼 사용자가 자기 데이터를 오래 다루고 협업하는 앱에 맞다. 서버가 진실 공급원이어야 하는 결제·재고 같은 도메인에는 맞지 않는다.

구현 요령:

- 로컬 저장소(IndexedDB 등)에 먼저 쓰고 UI는 로컬 데이터만 읽는다 — 네트워크 대기가 없다
- 동기화는 백그라운드에서 하고, 충돌 해결은 CRDT 같은 자료 구조에 맡긴다
- 서버 스키마 변경 시 기기마다 다른 버전의 데이터가 남아 있다는 전제로 마이그레이션을 설계한다

주의할 점:

- 권한·삭제·감사 같은 서버 중심 요구를 만족시키기 어렵다
- 기기 저장소가 지워지면 동기화되지 않은 데이터가 사라진다

예시:

- [Automerge](https://automerge.org/)
- [Yjs Docs](https://docs.yjs.dev/)

출처:

- [Kleppmann 외 — Local-first software (Ink & Switch, 2019)](https://www.inkandswitch.com/essay/local-first/)
- [crdt.tech — About CRDTs](https://crdt.tech/)

### CRDT

Conflict-free replicated data types

여러 사본에서 각자 수정해도 별도 충돌 해결 코드나 사용자 개입 없이 항상 같은 상태로 병합되도록 설계된 자료 구조다. 중앙 서버 없이도 동작하는 탈중앙 병합을 지원한다.

언제 쓰나: 실시간 공동 편집이나 오프라인 편집 후 병합이 필요할 때 쓴다. 마지막 쓰기가 이기는 단순 규칙으로 충분한 데이터에는 과하다.

구현 요령:

- Yjs, Automerge 같은 라이브러리를 쓰고 직접 구현하지 않는다
- 문서 단위로 CRDT 객체를 만들고, 네트워크 전송(WebSocket, WebRTC)과 저장(IndexedDB)은 프로바이더로 붙인다
- UI 상태(선택 영역, 커서)는 문서 데이터와 분리해 별도 채널(awareness)로 보낸다

주의할 점:

- 병합 결과가 '수학적으로 일관'되어도 사용자 의도와 다를 수 있다
- 편집 이력이 쌓여 문서 크기가 커진다 — 압축·스냅샷 정책이 필요하다

예시:

- [Yjs Docs](https://docs.yjs.dev/)
- [Automerge](https://automerge.org/)

출처:

- [crdt.tech — About CRDTs](https://crdt.tech/)
- [Kleppmann 외 — Local-first software (Ink & Switch, 2019)](https://www.inkandswitch.com/essay/local-first/)
- [Yjs Docs](https://docs.yjs.dev/)
- [Automerge](https://automerge.org/)

### 오프라인 퍼스트

Offline-first with service workers

분류: Service Worker(2015~), Workbox

네트워크가 없거나 불안정해도 앱이 동작하도록 서비스 워커가 요청을 가로채 캐시 전략을 적용하고, 오프라인 중 변경은 나중에 보내는 설계다.

언제 쓰나: 현장 업무 앱, 이동 중 쓰는 앱, 재방문이 잦은 PWA에 맞다. 항상 최신이어야 하는 데이터(가격·재고)는 오프라인 표시를 분명히 한다.

구현 요령:

- 자원 종류마다 전략을 고른다 — 정적 자산은 cache first, API는 network first(실패 시 캐시), 자주 바뀌는 덜 중요한 자원은 stale-while-revalidate
- web.dev 오프라인 쿡북: 사이트 전체를 오프라인으로 둘 수 없으면 사용자가 고른 콘텐츠만 저장하는 '사용자 상호작용 시' 캐시를 쓴다
- 오프라인 중 쓰기는 큐에 쌓았다가 연결되면 재전송한다 — Background Sync API는 일부 주요 브라우저에서 동작하지 않으므로(Limited availability) 폴백을 둔다
- 서비스 워커 캐시와 HTTP 캐시가 겹치므로 둘의 만료 정책을 함께 설계한다

주의할 점:

- 캐시된 옛 셸·자산과 새 API가 어긋나는 버전 문제가 생긴다
- 오프라인 큐의 요청이 나중에 중복 실행되지 않게 멱등 키를 둔다

출처:

- [web.dev — Common techniques to build offline applications](https://web.dev/articles/offline-cookbook)
- [Workbox — Strategies for service worker caching](https://developer.chrome.com/docs/workbox/caching-strategies-overview)
- [MDN — Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)
- [MDN — Background Synchronization API](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API)
- [web.dev — Service worker caching and HTTP caching](https://web.dev/articles/service-worker-caching-and-http-caching)

### 실시간 전송 방식 선택

Choosing WebSocket, SSE, or polling

분류: SSE(HTML 표준), WebSocket(RFC 6455)

서버에서 클라이언트로 데이터를 밀어줄 때 WebSocket(양방향), Server-Sent Events(서버→클라이언트 단방향, HTTP 기반), 폴링 중 무엇을 쓸지의 선택이다.

언제 쓰나: 알림·피드처럼 서버→클라이언트 단방향이면 SSE가 단순하다. 채팅·협업처럼 양방향이 잦으면 WebSocket. 갱신 주기가 길고 인프라가 단순해야 하면 폴링으로 시작한다.

구현 요령:

- SSE는 일반 HTTP 응답(text/event-stream)이라 프록시·인증 쿠키를 그대로 쓸 수 있고, 브라우저가 자동 재연결한다
- HTTP/1.1에서 SSE 연결은 브라우저·도메인당 6개로 제한된다(MDN) — HTTP/2에서는 협상된 스트림 수(기본 100)를 따른다
- WebSocket은 서버리스 함수에서 유지할 수 없다 — Next.js 문서는 람다로 배포되는 Route Handler에서 WebSocket이 동작하지 않는다고 적는다
- 백프레셔·비순서 전달·데이터그램이 필요하면 WebTransport를 검토한다

주의할 점:

- 탭을 여러 개 열면 연결도 늘어난다 — SharedWorker나 BroadcastChannel로 한 연결을 공유하는 방안을 검토한다
- 로드 밸런서·프록시의 유휴 타임아웃이 장시간 연결을 끊는다

출처:

- [MDN — Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [MDN — WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [MDN — WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)

### 재연결과 이어 받기

Reconnection and resumption

분류: HTML 표준 9.2 Server-sent events

실시간 연결이 끊긴 뒤 다시 붙고, 끊긴 동안 놓친 이벤트를 이어 받는 설계다. SSE는 표준에 재연결과 Last-Event-ID 헤더가 들어 있고, WebSocket은 앱이 직접 구현해야 한다.

언제 쓰나: 실시간 기능이 있는 모든 앱에 필요하다.

구현 요령:

- SSE: 서버가 이벤트마다 id:를 보내면 브라우저가 재연결 때 Last-Event-ID 헤더로 마지막 ID를 보낸다 — 서버는 그 뒤 이벤트부터 다시 보낸다
- SSE: 서버가 retry: 필드로 재연결 대기 시간을 지정할 수 있다
- WebSocket: 지수 백오프에 무작위 지연(jitter)을 더해 재연결하고, 재연결 후 마지막 시퀀스 이후 데이터를 요청한다
- 재연결 중에는 UI에 연결 상태를 표시하고, 재연결 후 놓친 구간은 REST로 다시 조회하는 방식도 쓴다

주의할 점:

- 모든 클라이언트가 같은 간격으로 재연결하면 서버 장애 복구 직후 요청이 몰린다

출처:

- [HTML Standard — 9.2 Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [MDN — EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)
- [MDN — Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)

### 백프레셔

Backpressure in streaming

받는 쪽이 처리하는 속도보다 데이터가 빨리 들어올 때 보내는 쪽 속도를 늦추는 흐름 제어다. MDN은 WebSocket 인터페이스가 백프레셔를 지원하지 않아 메시지가 쏟아지면 메모리를 채우거나 CPU를 100% 쓰게 된다고 설명한다.

언제 쓰나: 시세·로그·대용량 스트림처럼 초당 메시지가 많은 실시간 화면에서 고려한다.

구현 요령:

- 스트림 기반 API(WebTransport, Streams API)를 쓰면 백프레셔를 자동으로 받는다
- WebSocketStream은 스트림으로 송수신해 백프레셔를 쓸 수 있지만 MDN 기준 실험적·비표준 기능이다
- WebSocket을 쓴다면 서버 쪽에서 묶어 보내기(batching), 화면 갱신은 requestAnimationFrame 단위로 합치기, 오래된 메시지 버리기로 대응한다

주의할 점:

- UI가 모든 메시지를 그리려 하면 메인 스레드가 막혀 입력 반응이 느려진다

출처:

- [MDN — WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [MDN — WebSocketStream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream)
- [MDN — WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API)

### 서버 주도 UI

Server-driven UI

분류: Shopify 2022, Zalando IF 2018~2021

어떤 섹션을 어떤 순서·레이아웃으로 보여 줄지 서버가 응답으로 정하고, 클라이언트는 받은 구조를 미리 만든 컴포넌트로 그리는 구조다. 앱 배포 없이 화면 구성과 실험을 바꿀 수 있다.

언제 쓰나: 앱 스토어 심사 때문에 배포가 느린 모바일이나, 판매자·사용자마다 화면을 개인화해야 할 때 효과가 크다. 화면이 거의 바뀌지 않는 서비스에는 서버·클라이언트 양쪽에 계약과 렌더러를 두는 비용이 이득보다 크다.

구현 요령:

- Shopify Shop 앱 Store 화면: 서버가 템플릿 처리·오케스트레이터·데이터 로딩·GraphQL 계층으로 섹션 목록을 만들고, 클라이언트는 섹션 타입별 컴포넌트로 그린다
- 모르는 레이아웃 타입이 오면 클라이언트가 정한 기본 레이아웃으로 그려 옛 앱 버전이 깨지지 않게 한다(Shopify)
- Zalando Interface Framework: 엔티티(상품·컬렉션·코디) 트리를 선언적 렌더링 규칙으로 렌더러 트리에 매핑한다
- Airbnb도 서버 주도 UI 시스템을 공개했으나 이번 조사에서 원문(Medium)을 열지 못해 세부는 미확인

주의할 점:

- 서버 응답 스키마가 사실상 UI 언어가 되므로 버전 관리·하위 호환이 필수다
- 접근성·포커스 순서처럼 화면 구조에 걸린 요구를 서버 쪽 조합에서도 지켜야 한다

예시:

- [Shopify Engineering — Implementing Server-Driven UI Architecture on the Shop App (2022)](https://shopify.engineering/server-driven-ui-in-shop-app)
- [Zalando Engineering — Micro Frontends: from Fragments to Renderers (Part 1, 2021)](https://engineering.zalando.com/posts/2021/03/micro-frontends-part1.html)

출처:

- [Shopify Engineering — Implementing Server-Driven UI Architecture on the Shop App (2022)](https://shopify.engineering/server-driven-ui-in-shop-app)
- [Zalando Engineering — Micro Frontends: from Fragments to Renderers (Part 1, 2021)](https://engineering.zalando.com/posts/2021/03/micro-frontends-part1.html)
- [Zalando Engineering — Micro Frontends: Deep Dive into Rendering Engine (Part 2, 2021)](https://engineering.zalando.com/posts/2021/09/micro-frontends-part2.html)

### 캐시 계층 설계

Cache layers (browser, CDN, server)

브라우저 HTTP 캐시, 서비스 워커 캐시, CDN, 서버(애플리케이션) 캐시가 각각 무엇을 얼마 동안 들고 있을지 정하는 설계다. 같은 자원이 여러 계층에 있으면 가장 오래 보관하는 계층이 사용자가 보는 신선도를 정한다.

언제 쓰나: 정적 자산과 공개 데이터가 많은 서비스라면 반드시 설계한다.

구현 요령:

- 해시가 붙은 정적 자산: Cache-Control: max-age=31536000, immutable — 내용이 바뀌면 URL이 바뀌므로 길게 캐시한다(web.dev의 버전 URL 전략)
- HTML: no-cache로 매번 재검증해 새 자산 URL을 받게 한다
- 개인화 응답: Cache-Control: private 또는 no-store — Cloudflare는 private·no-store·no-cache·max-age=0이나 Set-Cookie가 있으면 캐시하지 않는다
- CDN 전용 수명은 s-maxage로 따로 준다
- Vercel Routing Middleware처럼 캐시 앞에서 도는 엣지 코드로 정적 페이지에 개인화를 더한다

주의할 점:

- 인증이 필요한 응답을 public으로 캐시하면 다른 사용자에게 노출된다(Next.js 문서 경고)
- 서비스 워커 캐시와 HTTP 캐시가 이중으로 잡혀 갱신이 늦어질 수 있다

출처:

- [web.dev — Prevent unnecessary network requests with the HTTP Cache](https://web.dev/articles/http-cache)
- [MDN — HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)
- [MDN — Cache-Control header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)
- [Cloudflare — Default Cache Behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)
- [Vercel — CDN Caching](https://vercel.com/docs/edge-network/caching)
- [web.dev — Service worker caching and HTTP caching](https://web.dev/articles/service-worker-caching-and-http-caching)

### 캐시 무효화

Cache invalidation

분류: Cache-Control stale-while-revalidate 확장

데이터가 바뀌었을 때 각 캐시 계층에서 옛 값을 언제·어떻게 버릴지 정하는 것이다. 정적 자산은 URL을 바꾸고, API 데이터는 만료·재검증·명시적 무효화를 섞는다.

언제 쓰나: 캐시를 하나라도 두면 무효화 경로도 같이 설계해야 한다.

구현 요령:

- 정적 자산: 파일 이름에 콘텐츠 해시를 넣어 URL 자체를 바꾼다
- API: Cache-Control: max-age=1, stale-while-revalidate=59처럼 잠깐은 옛 값을 주고 뒤에서 갱신한다(web.dev 예)
- 클라이언트 서버 상태 캐시: 변경 성공 후 queryClient.invalidateQueries({ queryKey: ['todos'] })로 관련 질의를 stale로 표시하고 다시 가져온다
- CDN: 배포·콘텐츠 변경 이벤트(CMS 웹훅)로 태그·경로 단위 퍼지를 건다 — Next.js는 웹훅 Route Handler에서 revalidate하는 예를 든다

주의할 점:

- 무효화 키 설계가 틀리면 일부 화면만 옛 값을 보여 '가끔 안 맞는' 버그가 된다

출처:

- [web.dev — Keeping things fresh with stale-while-revalidate](https://web.dev/articles/stale-while-revalidate)
- [web.dev — Prevent unnecessary network requests with the HTTP Cache](https://web.dev/articles/http-cache)
- [TanStack Query — Query Invalidation](https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation)
- [Next.js — How to use Next.js as a backend for your frontend](https://nextjs.org/docs/app/guides/backend-for-frontend)


## 배포·운영 구조 (14개)

### 정적 호스팅과 CDN

Static hosting and CDN

빌드된 HTML·JS·CSS를 계산 서버 없이 클라우드 저장소·CDN에서 바로 내보내는 배포 방식이다. Azure는 처리할 필요 없는 콘텐츠를 저장소 서비스에서 직접 전달해 비싼 계산 인스턴스 필요를 줄이는 패턴으로 정리한다.

언제 쓰나: SPA, 정적 생성 사이트, 문서 사이트에 기본으로 맞다. 요청마다 서버 렌더링이 필요한 페이지만 서버·엣지 함수로 분리한다.

구현 요령:

- SPA 라우팅을 위해 존재하지 않는 경로를 index.html로 돌리는 rewrite를 둔다(Netlify 200 rewrite 등)
- API는 같은 출처 프록시로 붙이거나 CORS를 설정한다
- Cloudflare Workers Static Assets처럼 정적 자산과 엣지 코드를 한 배포로 묶는 선택지도 있다
- 배포마다 원자적으로 교체되는(immutable deploy) 호스팅을 고르면 롤백이 쉽다

주의할 점:

- SPA 폴백 rewrite가 404를 200으로 바꿔 검색 엔진·모니터링이 오류를 못 보게 할 수 있다

출처:

- [Azure Architecture Center — Static Content Hosting pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/static-content-hosting)
- [Cloudflare Workers — Static Assets](https://developers.cloudflare.com/workers/static-assets/)
- [Netlify — Rewrites and proxies](https://docs.netlify.com/routing/redirects/rewrites-proxies/)

### 엣지 함수·미들웨어

Edge functions and middleware

분류: Next.js middleware → proxy 이름 변경(2026 문서 기준)

CDN 위치에서 요청마다 짧은 코드를 실행해 리다이렉트·rewrite·헤더 추가·인증 사전 검사·개인화를 하는 계층이다. Vercel은 Routing Middleware가 전 세계에서 캐시보다 먼저 실행되므로 정적 콘텐츠에 개인화를 더하기 좋다고 설명한다.

언제 쓰나: 지역·언어별 라우팅, A/B 분기, 봇 차단처럼 응답 전에 빠르게 판단할 일이 있을 때 맞다. 무거운 데이터 조회나 DB 연결이 필요한 로직에는 맞지 않는다.

구현 요령:

- Next.js의 middleware 파일 규칙은 폐기 예정이 되고 proxy로 이름이 바뀌었다 — 프로젝트당 하나만 두고 config.matcher로 적용 경로를 좁힌다
- Next.js 처리 순서: headers → redirects → proxy → beforeFiles rewrites → 정적 파일 순으로 적용된다
- Cloudflare Workers, Netlify Edge Functions도 같은 역할을 한다
- 엣지에서는 쿠키 존재 여부 같은 빠른 검사만 하고, 권한 판정은 데이터에 접근하는 서버에서 다시 한다

주의할 점:

- Next.js 문서: proxy만으로 인증·권한을 처리하지 말라
- 엣지 런타임은 Node API 일부가 없고 실행 시간이 짧다

출처:

- [Next.js — proxy.js (구 middleware)](https://nextjs.org/docs/app/api-reference/file-conventions/proxy)
- [Vercel — Routing Middleware](https://vercel.com/docs/routing-middleware)
- [Cloudflare Workers — Overview](https://developers.cloudflare.com/workers/)
- [Netlify — Edge Functions overview](https://docs.netlify.com/build/edge-functions/overview/)
- [Next.js — rewrites](https://nextjs.org/docs/app/api-reference/config/next-config-js/rewrites)

### 환경별 설정 주입

Per-environment configuration

분류: Twelve-Factor App(2011)

API 주소·기능 플래그·공개 키 같은 설정을 코드에서 떼어 환경(dev, staging, prod)마다 다르게 넣는 구조다. Twelve-Factor는 설정을 코드와 엄격히 분리하라고 하며, 코드베이스를 당장 공개해도 비밀이 새지 않는지를 판별 기준으로 든다.

언제 쓰나: 환경이 둘 이상이면 필요하다. 같은 빌드 산출물을 staging에서 prod로 승격하는 파이프라인이라면 빌드 타임 주입과 런타임 주입을 구분해야 한다.

구현 요령:

- 빌드 타임 주입: Vite의 VITE_*, Next.js의 NEXT_PUBLIC_*은 빌드할 때 번들에 박힌다
- 런타임 주입: Next.js 문서는 동적 렌더링 중에는 서버에서 환경 변수를 안전하게 읽을 수 있다고 한다 — 서버가 필요한 공개 설정을 HTML이나 /config 엔드포인트로 내려 준다
- 정적 SPA라면 배포 시 config.json을 따로 두고 앱 시작 시 읽어, 같은 번들을 여러 환경에 쓴다
- Vercel처럼 플랫폼의 환경별 변수 관리 기능을 쓴다

주의할 점:

- Next.js 문서: 빌드 후에는 NEXT_PUBLIC_ 변수 변경이 반영되지 않으므로, 한 환경에서 만든 빌드를 다른 환경으로 승격하면 옛 값이 남는다

출처:

- [The Twelve-Factor App — III. Config](https://12factor.net/config)
- [Next.js — Environment variables](https://nextjs.org/docs/app/guides/environment-variables)
- [Next.js — Self-Hosting](https://nextjs.org/docs/app/guides/self-hosting)
- [Vite — Env Variables and Modes](https://vite.dev/guide/env-and-mode)
- [Vercel — Environment Variables](https://vercel.com/docs/environment-variables)

### 기능 플래그

Feature flags

분류: Pete Hodgson 글(2017), OpenFeature 공개 명세

코드를 바꾸지 않고 런타임에 기능을 켜고 끄는 장치다. Pete Hodgson은 수명과 동적성에 따라 릴리스·실험·운영·권한 토글 네 범주로 나누고, 범주마다 관리 방식을 다르게 하라고 한다.

언제 쓰나: 트렁크 기반 개발로 미완성 기능을 배포하거나, 일부 사용자에게만 먼저 열거나, 장애 시 기능을 끌 때 쓴다. 플래그 수가 늘면 조합 테스트와 정리 비용이 커지므로 시스템의 토글 수를 제한하라는 것이 같은 글의 결론이다.

구현 요령:

- 결정 지점(if 문)과 결정 로직(누구에게 켤지)을 분리한다 — 화면 코드는 isEnabled('new-checkout')만 부른다
- OpenFeature 같은 공급사 중립 API로 감싸 LaunchDarkly·Unleash·GrowthBook 등 공급자를 바꿀 수 있게 한다
- 릴리스 토글은 수명을 짧게 두고 정리 일정을 함께 만든다
- 서버에서 플래그를 평가해 결과만 내려 주면 깜빡임과 규칙 노출을 줄인다

주의할 점:

- 오래 남은 플래그가 죽은 코드와 조합 폭발을 만든다
- 클라이언트에서 평가하면 숨긴 기능의 존재와 규칙이 번들로 노출된다

예시:

- [OpenFeature — Introduction](https://openfeature.dev/docs/reference/intro)
- [Unleash Docs](https://docs.getunleash.io/)
- [GrowthBook](https://growthbook.io/)

출처:

- [Pete Hodgson — Feature Toggles (aka Feature Flags) (2017)](https://martinfowler.com/articles/feature-toggles.html)
- [Martin Fowler — Feature Flag](https://martinfowler.com/bliki/FeatureToggle.html)
- [OpenFeature — Introduction](https://openfeature.dev/docs/reference/intro)
- [Vercel — Feature Flags](https://vercel.com/docs/feature-flags)

### 카나리·블루그린 배포

Canary and blue-green releases

새 버전을 일부 사용자·인프라에만 먼저 내보내 문제를 확인한 뒤 넓히는 카나리, 두 환경을 번갈아 쓰며 트래픽을 한 번에 전환하는 블루그린 방식이다. 둘 다 롤백을 빠르게 하려는 것이다.

언제 쓰나: 사용자가 많아 배포 실수의 영향이 큰 서비스에 맞다. 프론트엔드는 정적 자산이라 CDN 경로·헤더·쿠키 기준으로 트래픽을 나눈다.

구현 요령:

- 카나리 정의: 새 버전을 일부 사용자에게 천천히 내보내 위험을 줄이고, 처음에는 사용자가 없는 인프라 일부에 배포한다(martinfowler.com)
- 프론트엔드 카나리는 엣지에서 쿠키나 사용자 ID 해시로 새 배포 URL에 라우팅하고, 한 번 배정된 사용자는 같은 버전에 고정한다
- 카나리 구간에서는 에러율·Core Web Vitals를 버전별로 나눠 본다
- 기능 플래그는 배포와 별개로 기능 노출을 나누는 데 쓴다

주의할 점:

- 새 HTML과 옛 자산이 섞이는 버전 불일치가 생기기 쉽다 — skew 대응과 함께 설계한다

출처:

- [martinfowler.com bliki — Canary Release](https://martinfowler.com/bliki/CanaryRelease.html)
- [Martin Fowler — Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)
- [Pete Hodgson — Feature Toggles (aka Feature Flags) (2017)](https://martinfowler.com/articles/feature-toggles.html)

### A/B 실험 구조

A/B experimentation architecture

사용자를 무작위로 나눠 서로 다른 화면을 보여 주고 지표 차이를 비교하는 구조다. Pete Hodgson의 분류에서는 요청마다 동적으로 결정되는 실험 토글에 해당한다.

언제 쓰나: 트래픽이 통계적으로 의미 있는 차이를 낼 만큼 많을 때 쓴다. 트래픽이 적으면 실험 기간이 길어져 결론을 내기 어렵다.

구현 요령:

- 배정은 사용자 ID 해시처럼 안정적인 키로 하고, 같은 사용자는 실험 기간 내내 같은 변형을 본다
- 엣지·서버에서 배정해 첫 렌더부터 변형을 보여 주면 깜빡임(flicker)과 레이아웃 이동을 막는다
- 노출 이벤트와 전환 이벤트를 같은 실험 ID로 기록한다
- Shopify는 서버 주도 UI로 템플릿마다 다른 실험을 동시에 돌릴 수 있게 됐다고 적는다

주의할 점:

- 클라이언트 쪽 실험 스크립트가 늦게 실행되면 원래 화면이 보였다 바뀌어 CLS가 나빠진다

예시:

- [GrowthBook](https://growthbook.io/)

출처:

- [Pete Hodgson — Feature Toggles (aka Feature Flags) (2017)](https://martinfowler.com/articles/feature-toggles.html)
- [Shopify Engineering — Implementing Server-Driven UI Architecture on the Shop App (2022)](https://shopify.engineering/server-driven-ui-in-shop-app)
- [GrowthBook](https://growthbook.io/)

### 버전 불일치(skew) 대응

Version skew protection

배포 직후 이미 열려 있는 옛 클라이언트가 새 서버(또는 그 반대)와 통신하며, 지워진 청크를 요청하거나 바뀐 API 형태를 받아 오류가 나는 문제를 막는 장치다. Vercel은 이를 클라이언트와 서버가 다른 버전으로 동작해 생기는 오류로 정의한다.

언제 쓰나: 코드 분할을 쓰는 SPA, 서버 함수를 쓰는 메타 프레임워크, 롤링 배포를 하는 모든 서비스에 필요하다.

구현 요령:

- Next.js deploymentId(또는 NEXT_DEPLOYMENT_ID): 정적 자산 URL에 ?dpl=를 붙이고, 내비게이션 요청·응답 헤더로 배포 ID를 주고받아 어긋나면 전체 새로고침으로 바꾼다
- 이전 배포의 해시 청크를 일정 기간 CDN에 남겨 둔다
- 동적 import 실패(청크 로드 오류)를 잡아 한 번 새로고침하는 처리를 둔다
- Vercel은 Skew Protection을 Pro·Enterprise 요금제 기능으로 제공한다

주의할 점:

- Next.js 문서: ?dpl= 쿼리는 캐시 무효화용이지 라우팅에 쓰이지 않는다 — 버전별 라우팅은 호스팅 쪽에서 해야 한다
- 서버 API가 비호환으로 바뀌면 자산을 남겨 둬도 옛 클라이언트는 깨진다

출처:

- [Vercel — Skew Protection](https://vercel.com/docs/skew-protection)
- [Next.js — deploymentId](https://nextjs.org/docs/app/api-reference/config/next-config-js/deploymentId)
- [Next.js — Self-Hosting](https://nextjs.org/docs/app/guides/self-hosting)

### 미리보기 배포

Preview deployments

풀 리퀘스트마다 고유 URL의 배포를 자동으로 만들어 리뷰어·디자이너·QA가 실제 환경에서 확인하게 하는 운영 방식이다.

언제 쓰나: 정적 호스팅·서버리스 플랫폼을 쓰면 비용이 거의 없어 기본으로 켠다. 백엔드·DB가 함께 필요하면 미리보기용 데이터 격리를 설계해야 한다.

구현 요령:

- Netlify Deploy Previews처럼 PR·MR이 열리면 자동 배포하고 링크를 PR에 남긴다
- 미리보기 환경에는 운영 비밀 대신 별도 키와 테스트 데이터를 쓴다
- 미리보기 URL을 대상으로 E2E·접근성·Lighthouse 검사를 CI에서 돌린다
- 미리보기에 검색 엔진 색인 차단(noindex)을 건다

주의할 점:

- 미리보기가 운영 API·DB를 쓰면 리뷰 중 실제 데이터가 바뀐다
- 도메인이 매번 달라 CORS·쿠키·OAuth 리다이렉트 URI 설정이 깨진다

출처:

- [Netlify — Deploy Previews](https://docs.netlify.com/deploy/deploy-types/deploy-previews/)
- [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)

### 에러 수집과 소스맵

Error tracking with source maps

브라우저에서 난 예외를 수집 서비스로 보내고, 압축된 번들의 스택 트레이스를 소스맵으로 원래 코드 위치로 되돌려 보는 구조다.

언제 쓰나: 운영 중인 모든 프론트엔드에 필요하다.

구현 요령:

- 빌드 때 소스맵을 만들어 에러 수집 서비스(Sentry 등)에 업로드한다 — Sentry 문서는 업로드해야 읽을 수 있는 스택 트레이스가 나온다고 한다
- 소스맵을 공개 CDN에 올리지 않거나 접근을 막아 원본 코드 노출을 줄인다
- 에러에 배포 버전(release)·사용자 경로·기능 플래그 상태를 태그로 붙인다
- 전역 핸들러(window.onerror, unhandledrejection)와 프레임워크 에러 경계를 모두 연결한다

주의할 점:

- 릴리스 버전과 소스맵 버전이 어긋나면 엉뚱한 줄을 가리킨다
- 에러 메시지·브레드크럼에 개인정보가 섞이지 않게 걸러 낸다

예시:

- [Sentry — Browser JavaScript](https://docs.sentry.io/platforms/javascript/)

출처:

- [Sentry — Source Maps for Browser JavaScript](https://docs.sentry.io/platforms/javascript/sourcemaps/)
- [Sentry — Browser JavaScript](https://docs.sentry.io/platforms/javascript/)
- [MDN — Source map (Glossary)](https://developer.mozilla.org/en-US/docs/Glossary/Source_map)

### RUM

Real user monitoring

분류: Core Web Vitals(LCP·INP·CLS)

실제 사용자 브라우저에서 측정한 성능·오류 데이터를 모으는 모니터링이다. 실험실 측정(Lighthouse)이 보여 주지 못하는 기기·네트워크 분포를 본다.

언제 쓰나: 성능 목표를 세운 서비스라면 필요하다. 트래픽이 적으면 표본이 부족해 결론이 달라질 수 있다.

구현 요령:

- web-vitals 라이브러리로 LCP·INP·CLS를 수집해 분석 엔드포인트로 보낸다
- web.dev 기준 좋은 경험: LCP 2.5초 이내, INP 200ms 이하, CLS 0.1 이하 — 모바일·데스크톱을 나눠 75 백분위수로 본다
- Reporting API(Reporting-Endpoints 헤더)로 CSP 위반·지원 중단 경고 같은 브라우저 보고를 모은다
- 지표에 배포 버전·라우트·기기 유형을 붙여 회귀를 버전별로 찾는다

주의할 점:

- Reporting API는 보고 전달을 보장하지 않는다(MDN)
- 표본 추출 비율을 정하지 않으면 수집 비용이 트래픽에 비례해 커진다

예시:

- [GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)

출처:

- [web.dev — Web Vitals](https://web.dev/articles/vitals)
- [GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)
- [MDN — Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API)
- [MDN — Performance APIs](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API)

### 브라우저 분산 트레이싱

Browser tracing with OpenTelemetry

분류: OpenTelemetry JS — 브라우저 계측은 실험적(2026 문서 기준)

브라우저의 사용자 동작·fetch 요청부터 BFF·백엔드까지 하나의 트레이스로 잇는 관측 구조다. W3C Trace Context의 traceparent 헤더로 트레이스 ID를 전파한다.

언제 쓰나: 프론트엔드 지연이 어느 백엔드 호출 때문인지 추적해야 하는 서비스에 맞다. OpenTelemetry 문서는 브라우저 계측이 실험적이고 대부분 명세되지 않았다고 경고하므로, 운영 의존도를 높이기 전에 범위를 좁게 시작한다.

구현 요령:

- fetch·XHR 자동 계측으로 요청마다 span을 만들고 traceparent를 자기 API 출처로만 붙인다(서드파티로 보내지 않는다)
- 서버(Next.js 등)는 instrumentation 파일과 @vercel/otel 같은 패키지로 같은 트레이스를 이어 받는다
- traceparent는 고정 길이 형식으로 요청의 트레이스 위치를 나타내며, 모든 추적 도구가 반드시 설정해야 한다(W3C)
- CORS 설정에 traceparent 헤더 허용을 추가한다

주의할 점:

- 브라우저 계측 SDK가 번들 크기를 늘린다
- 교차 출처 요청에 사용자 정의 헤더를 붙이면 preflight가 생긴다

출처:

- [OpenTelemetry — Browser getting started](https://opentelemetry.io/docs/languages/js/getting-started/browser/)
- [OpenTelemetry — JavaScript](https://opentelemetry.io/docs/languages/js/)
- [W3C — Trace Context](https://www.w3.org/TR/trace-context/)
- [Next.js — OpenTelemetry](https://nextjs.org/docs/app/guides/open-telemetry)

### 국제화 라우팅과 번역 로딩

i18n routing and message loading

언어·지역(로캘)을 URL에 어떻게 반영하고, 번역 문자열을 언제 어떻게 불러올지 정하는 구조다. 검색 엔진과 공유 링크를 고려하면 로캘을 URL에 드러내는 편이 낫다.

언제 쓰나: 두 개 이상 언어를 지원하는 서비스에 필요하다.

구현 요령:

- URL 전략: 경로 접두사(/en/..., /ko/...), 도메인·서브도메인 중 하나를 고른다 — next-intl 같은 라이브러리가 라우팅 설정을 제공한다
- 첫 방문은 Accept-Language 헤더로 로캘을 고른다(Next.js 국제화 가이드 방식) — 사용자가 직접 고른 값은 따로 저장해 자동 추정보다 우선한다
- 번역 메시지는 로캘·라우트 단위로 나눠 필요한 것만 불러온다(i18next 네임스페이스, FormatJS 메시지 카탈로그)
- 날짜·숫자·통화·복수형은 Intl API로 포맷한다
- 로캘별 페이지에는 hreflang으로 서로를 연결한다

주의할 점:

- Google은 언어를 감지할 때 hreflang이나 lang 속성을 쓰지 않고 콘텐츠를 본다고 적는다 — 번역되지 않은 페이지를 로캘 URL로 내보내지 않는다
- IP 기반 자동 리다이렉트는 크롤러와 여행 중인 사용자를 엉뚱한 로캘에 가둔다

예시:

- [next-intl — Routing](https://next-intl.dev/docs/routing)
- [i18next](https://www.i18next.com/)
- [FormatJS — Installation](https://formatjs.github.io/docs/getting-started/installation)

출처:

- [Next.js — Internationalization](https://nextjs.org/docs/app/guides/internationalization)
- [Google Search Central — Localized versions of your pages (hreflang)](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [MDN — Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl)
- [next-intl — Routing](https://next-intl.dev/docs/routing)
- [i18next](https://www.i18next.com/)

### 멀티 테넌트·화이트 라벨 테마

Multi-tenant and white-label theming

하나의 코드베이스로 여러 고객사(테넌트)를 서비스하면서 도메인·브랜드 색·로고·기능을 테넌트마다 다르게 보이게 하는 구조다. Vercel은 코드베이스·배포 하나로 모든 테넌트를 서비스하는 멀티 테넌트와, 테넌트마다 프로젝트를 따로 배포하는 멀티 프로젝트를 격리 수준에 따라 고르라고 한다.

언제 쓰나: 기능은 같고 콘텐츠·브랜딩만 다른 SaaS 대시보드·사이트 빌더는 멀티 테넌트, 테넌트마다 코드나 인프라 격리가 필요하면 멀티 프로젝트가 맞다(Vercel 문서의 구분).

구현 요령:

- 요청 호스트 이름(커스텀 도메인·서브도메인)으로 엣지·미들웨어에서 테넌트를 찾아 내부 경로로 rewrite한다
- 테넌트 테마는 디자인 토큰의 의미 토큰 값만 바꿔 CSS 변수로 주입한다
- 테넌트별 기능 차이는 기능 플래그나 테넌트 설정으로 표현하고 코드 분기를 늘리지 않는다
- 캐시 키에 테넌트를 포함해 다른 테넌트 응답이 섞이지 않게 한다

주의할 점:

- 캐시·세션·데이터 조회에서 테넌트 구분이 하나라도 빠지면 데이터가 다른 고객에게 노출된다

예시:

- [Vercel — Platforms (multi-tenant)](https://vercel.com/docs/multi-tenant)

출처:

- [Vercel — Platforms (multi-tenant)](https://vercel.com/docs/multi-tenant)
- [Next.js — Multi-tenant](https://nextjs.org/docs/app/guides/multi-tenant)
- [Design Tokens Format Module 2025.10 (DTCG)](https://www.designtokens.org/tr/drafts/format/)

### SEO 구조

SEO architecture (metadata, sitemap, structured data)

검색 엔진이 페이지를 찾고 렌더링하고 색인하도록 메타 태그, 정규 URL, 사이트맵, 구조화 데이터, 렌더링 방식을 설계하는 것이다. Google은 자바스크립트 앱을 크롤링, 렌더링, 색인의 세 단계로 처리하며 렌더링 대기열이 따로 있다.

언제 쓰나: 검색 유입이 중요한 공개 페이지에 필요하다. 로그인 뒤 화면만 있는 앱에는 거의 필요 없다.

구현 요령:

- 중요한 콘텐츠와 링크는 서버 렌더링·정적 생성으로 첫 HTML에 넣는다
- Next.js: generateMetadata로 페이지별 title·description·Open Graph를, app/sitemap.ts로 sitemap.xml을 만든다
- 구조화 데이터는 schema.org 어휘로 JSON-LD를 넣는다 — Next.js JSON-LD 가이드 참고
- 중복 URL은 canonical로 대표 URL을 알린다
- 공유 미리보기를 위해 Open Graph(og:title, og:image) 메타를 둔다

주의할 점:

- 렌더링이 클라이언트 자바스크립트에만 의존하면 색인이 늦어지거나 빠질 수 있다
- SPA 폴백 rewrite가 없는 페이지에도 200을 돌려주면 soft 404가 생긴다

출처:

- [Google Search Central — JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Google Search Central — What is a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)
- [Google Search Central — Intro to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google Search Central — URL canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization)
- [Next.js — generateMetadata](https://nextjs.org/docs/app/api-reference/functions/generate-metadata)
- [Next.js — sitemap.xml](https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap)
- [Next.js — JSON-LD](https://nextjs.org/docs/app/guides/json-ld)
- [schema.org](https://schema.org/)
- [The Open Graph protocol](https://ogp.me/)


## 설계 결정·품질 (7개)

### ADR

Architecture Decision Records

분류: Michael Nygard(2011)

중요한 아키텍처 결정마다 맥락·결정·결과를 짧은 문서 하나로 남기는 관행이다. Michael Nygard가 2011년 글에서 애자일 프로젝트의 아키텍처 결정을 기록하는 방법으로 제안했다.

언제 쓰나: BFF 도입, 상태 관리 도구 선택, 마이크로 프론트엔드 분할처럼 되돌리기 비싼 결정마다 쓴다. 쉽게 바꿀 수 있는 결정까지 기록하면 문서만 쌓인다.

구현 요령:

- Nygard 형식: 제목, 상태(제안·승인·폐기), 맥락, 결정, 결과
- 저장소 안 docs/adr/에 번호를 붙여 두고 코드와 같이 리뷰한다
- 결정을 바꿀 때는 기존 ADR을 고치지 않고 새 ADR로 대체(superseded)한다
- 검토한 대안과 버린 이유를 함께 적는다

주의할 점:

- 결정 후에 몰아서 쓰면 당시 맥락이 빠진다

예시:

- [joelparkerhenderson/architecture-decision-record](https://github.com/joelparkerhenderson/architecture-decision-record)

출처:

- [Michael Nygard — Documenting Architecture Decisions (2011)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [adr.github.io — Architectural Decision Records](https://adr.github.io/)
- [joelparkerhenderson/architecture-decision-record](https://github.com/joelparkerhenderson/architecture-decision-record)

### 프론트엔드 테스트 피라미드와 트로피

Test pyramid vs testing trophy

분류: Testing Trophy(2018), Practical Test Pyramid(2018)

어떤 종류의 테스트에 얼마나 투자할지 정하는 모델이다. 피라미드는 빠른 단위 테스트를 가장 많이 두라고 하고, Kent C. Dodds의 트로피는 정적 검사를 바닥에 두고 통합 테스트에 가장 많이 투자하라고 한다.

언제 쓰나: UI 컴포넌트 비중이 큰 프론트엔드는 트로피 쪽이, 계산 로직이 많은 도메인 계층은 피라미드 쪽이 잘 맞는다.

구현 요령:

- 트로피 층: 정적(타입·린트) → 단위 → 통합 → E2E — 'Write tests. Not too many. Mostly integration.'
- Ham Vocke의 실용 테스트 피라미드: 세분화된 테스트를 많이, 거친 테스트를 적게 두되 층 이름보다 그 원칙을 지킨다
- 네트워크는 MSW로 가로채 통합 테스트에서 실제 fetch 경로를 거치게 한다
- 서비스 간 호환성은 E2E 대신 계약 테스트로 본다

주의할 점:

- E2E만 늘리면 느리고 불안정한 테스트 묶음이 된다
- 구현 세부(내부 상태)를 검사하는 단위 테스트는 리팩터링마다 깨진다

출처:

- [Kent C. Dodds — The Testing Trophy and Testing Classifications](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)
- [Ham Vocke — The Practical Test Pyramid (2018)](https://martinfowler.com/articles/practical-test-pyramid.html)
- [Mock Service Worker — Philosophy](https://mswjs.io/docs/philosophy)

### 의존성 정책

Dependency policy

새 라이브러리를 들일 기준, 버전을 올리는 주기, 자동 업데이트·보안 패치 처리 방식을 정해 두는 것이다. 프론트엔드는 전이 의존성이 많아 정책 없이 두면 업그레이드 부채가 빠르게 쌓인다.

언제 쓰나: 팀이 둘 이상이거나 서비스 수명이 1년을 넘으면 필요하다.

구현 요령:

- Renovate·Dependabot으로 의존성 업데이트 PR을 자동으로 받고, 일정(주 1회 등)과 묶음 규칙으로 소음을 줄인다
- SemVer를 믿되 메이저 업데이트는 변경 기록을 읽고 수동으로 올린다
- 새 의존성 추가 기준(유지보수 상태, 번들 크기, 라이선스, 대체 가능성)을 ADR이나 체크리스트로 둔다
- 모노레포에서는 공용 의존성 버전을 한 곳에서 맞춘다(pnpm catalog, 루트 package.json 등)

주의할 점:

- 업데이트 PR을 오래 쌓아 두면 한꺼번에 올릴 때 위험이 커진다

예시:

- [Mend Renovate Docs](https://docs.renovatebot.com/)
- [GitHub Docs — Dependabot version updates](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates)

출처:

- [Mend Renovate Docs](https://docs.renovatebot.com/)
- [GitHub Docs — Dependabot version updates](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates)
- [Semantic Versioning 2.0.0](https://semver.org/)

### 접근성을 컴포넌트 라이브러리에 내장

Accessibility built into components

키보드 조작, 포커스 관리, ARIA 속성 같은 접근성 동작을 공용 컴포넌트에 넣어, 각 화면 개발자가 매번 구현하지 않아도 기본으로 지켜지게 하는 구조다.

언제 쓰나: 디자인 시스템이나 공용 UI 패키지가 있는 조직이라면 가장 비용 대비 효과가 크다.

구현 요령:

- React Aria(50개 이상 컴포넌트의 동작·접근성·국제화를 제공)나 Radix Primitives 같은 헤드리스 라이브러리 위에 스타일만 얹는다
- 컴포넌트 API가 접근 가능한 이름을 필수 props로 받게 한다(예: 아이콘 버튼의 aria-label)
- Storybook 스토리마다 접근성 검사를 돌려 컴포넌트 단위로 회귀를 막는다
- Spotify는 데스크톱 클라이언트의 접근성 문제가 옛 구조에서는 거의 해결 불가능했던 것이 웹 플레이어 코드베이스로 합친 이유 중 하나였다고 적는다

주의할 점:

- 라이브러리를 써도 색 대비·문구·읽기 순서 같은 화면 수준 문제는 남는다

예시:

- [React Aria](https://react-aria.adobe.com/)
- [Radix Primitives — Accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility)

출처:

- [React Aria](https://react-aria.adobe.com/)
- [Radix Primitives — Accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility)
- [Storybook — Accessibility tests](https://storybook.js.org/docs/writing-tests/accessibility-testing)
- [Spotify Engineering — Building the Future of Our Desktop Apps (2021)](https://engineering.atspotify.com/2021/04/building-the-future-of-our-desktop-apps)

### CI 접근성 검사

Automated accessibility checks in CI

axe-core 같은 규칙 엔진으로 컴포넌트·페이지의 접근성 위반을 자동 검사해 PR 단계에서 막는 것이다. 자동 검사는 일부만 잡으므로 수동 검사를 대신하지 않는다.

언제 쓰나: UI가 있는 모든 저장소에 기본으로 둔다.

구현 요령:

- axe-core 문서: 평균적으로 WCAG 문제의 57%를 자동으로 찾고, 확신이 없으면 incomplete로 표시해 수동 검토를 요구한다
- Storybook addon-a11y(axe-core 기반)로 컴포넌트 단위, Playwright 등 E2E에서 페이지 단위로 검사한다
- W3C ACT 규칙은 검사 도구가 같은 기준으로 판정하도록 규칙을 공유하는 형식이다
- 기존 위반이 많으면 새로 생긴 위반만 실패로 처리하는 베이스라인 방식으로 시작한다

주의할 점:

- 자동 검사를 통과했다고 접근성을 보장하지 않는다 — 키보드·스크린 리더 수동 점검을 릴리스 절차에 둔다

예시:

- [dequelabs/axe-core](https://github.com/dequelabs/axe-core)
- [Storybook — Accessibility tests](https://storybook.js.org/docs/writing-tests/accessibility-testing)

출처:

- [dequelabs/axe-core](https://github.com/dequelabs/axe-core)
- [Storybook — Accessibility tests](https://storybook.js.org/docs/writing-tests/accessibility-testing)
- [W3C WAI — Accessibility Conformance Testing (ACT) Overview](https://www.w3.org/WAI/standards-guidelines/act/)

### 성능 예산을 아키텍처 제약으로 두기

Performance budgets as architectural constraints

번들 크기·요청 수 같은 양 지표와 LCP 같은 사용자 중심 시점 지표에 상한을 정하고, CI에서 넘으면 빌드를 실패시키는 운영 방식이다. 예산이 있으면 새 라이브러리·마이크로 프론트엔드 추가 같은 아키텍처 결정에 비용이 숫자로 드러난다.

언제 쓰나: 성능이 매출·이탈에 영향을 주는 서비스에 맞다. 예산은 현재 측정값과 경쟁 서비스를 기준으로 정하고 주기적으로 조정한다.

구현 요령:

- web.dev 분류: 양 기반 지표(JS 크기, 이미지 무게), 시점 지표(LCP 등), 규칙 기반 지표(Lighthouse 점수)
- Size Limit: 커밋마다 CI에서 JS의 실제 비용을 계산해 한도를 넘으면 오류를 낸다
- Lighthouse CI: 커밋마다 Lighthouse를 돌려 결과를 저장하고 assert로 기준을 건다
- 마이크로 프론트엔드라면 팀별 예산을 나눠 공통 의존 중복이 드러나게 한다

주의할 점:

- 실험실 측정 예산만 보면 실제 사용자 분포를 놓친다 — RUM과 함께 본다
- 예산을 넘을 때마다 예외로 올려 주면 의미가 사라진다

예시:

- [ai/size-limit](https://github.com/ai/size-limit)
- [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)

출처:

- [web.dev — Performance budgets 101](https://web.dev/articles/performance-budgets-101)
- [web.dev — Incorporate performance budgets into your build process](https://web.dev/articles/incorporate-performance-budgets-into-your-build-tools)
- [ai/size-limit](https://github.com/ai/size-limit)
- [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)
- [web.dev — Web Vitals](https://web.dev/articles/vitals)

### 모놀리스 먼저

Monolith first

분류: Fowler, Monolith First(2015)

처음부터 마이크로서비스·마이크로 프론트엔드로 나누지 않고 모놀리스로 시작해, 경계가 분명해지고 규모 문제가 실제로 생겼을 때 나누는 설계 순서다. Fowler는 처음부터 마이크로서비스로 만든 시스템 대부분이 심각한 문제에 빠졌다는 관찰을 근거로 든다.

언제 쓰나: 새 제품, 도메인 경계가 아직 자주 바뀌는 단계, 팀이 작은 경우의 기본 선택이다.

구현 요령:

- 모놀리스 안에서 기능 단위 폴더·의존 방향 규칙으로 경계를 먼저 연습한다
- 나눌 신호: 배포 대기열 병목, 팀 간 잦은 충돌, 빌드 시간 증가처럼 관찰되는 문제
- 나눌 때는 스트랭글러 방식으로 경로·기능 하나씩 떼어 낸다

주의할 점:

- 경계 없는 모놀리스는 나중에 나누기 더 어렵다 — '모놀리스 먼저'는 '경계 없이'가 아니다

출처:

- [Martin Fowler — Monolith First (2015)](https://martinfowler.com/bliki/MonolithFirst.html)
- [Shopify Engineering — Deconstructing the Monolith (2019)](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)
