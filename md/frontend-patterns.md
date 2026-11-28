# 프론트엔드 구현 패턴·최적화

디자인을 코드로 옮길 때 쓰는 구현 패턴과 성능을 올리는 방법을 모은 목록입니다. 항목마다 어떤 문제를 푸는지, 언제 쓰는지, 구현 요령과 주의할 점을 적었습니다. 이 문서는 2026-11-28에 만들었고, 같은 내용을 화면으로 보려면 `frontend-patterns.html`을 엽니다.

전체 220개 항목이 아래 18개 유형으로 나뉘어 있습니다.

- 컴포넌트 설계: 15개
- JS 디자인 패턴: 12개
- 상태 관리: 13개
- 데이터 페칭: 15개
- 폼: 11개
- 접근성 구현: 13개
- 스타일링 구조: 8개
- 라우팅·내비게이션: 8개
- 에러·복원력: 6개
- 구현 아이디어·테스트: 20개
- 렌더링 패턴: 15개
- Core Web Vitals: 10개
- 로딩 최적화: 28개
- 이미지·미디어·폰트: 10개
- 런타임 성능: 13개
- 체감 성능 구현: 6개
- 측정·운영: 11개
- CSS·HTML 성능: 6개

## 컴포넌트 설계 (15개)

### 프레젠테이셔널·컨테이너 컴포넌트

Presentational and Container Components

분류: Dan Abramov의 글로 알려짐. React 16.8 훅 이후 커스텀 훅으로 대체되는 흐름

데이터를 가져오고 가공하는 컴포넌트(컨테이너)와 props만 받아 화면을 그리는 컴포넌트(프레젠테이셔널)를 나누는 패턴이다. 화면 컴포넌트가 데이터 출처를 몰라도 되므로 재사용과 테스트가 쉬워진다.

언제 쓰나: 같은 화면을 여러 데이터 출처에 붙이거나, 디자인 시스템 컴포넌트를 앱 로직과 떼어 둘 때 쓴다. 훅이 생긴 뒤로는 로직을 커스텀 훅으로 빼는 쪽이 보일러플레이트가 적어서, 작은 앱에서는 과한 구조가 되기 쉽다.

구현 요령:

- 프레젠테이셔널 컴포넌트는 props → JSX만 하는 순수 함수로 둔다: const DogImages = ({ dogs }) => dogs.map(d => <img src={d} />)
- 컨테이너는 fetch·스토어 구독을 맡고 결과를 props로 내려 준다
- React 16.8 이후에는 컨테이너 대신 const dogs = useDogImages() 같은 커스텀 훅으로 같은 분리를 얻는다
- Storybook 스토리는 프레젠테이셔널 컴포넌트에 붙여 mock 데이터만으로 상태별 화면을 확인한다

주의할 점:

- 모든 컴포넌트를 두 겹으로 나누면 파일 수만 늘어난다. 로직이 실제로 재사용될 때 나눈다
- Server Components 환경에서는 서버 컴포넌트가 데이터를 읽고 클라이언트 컴포넌트가 상호작용을 맡는 식으로 경계가 다시 그어진다

예시:

- [patterns.dev 예제(CodeSandbox 포함)](https://www.patterns.dev/react/presentational-container-pattern)

출처:

- [Container/Presentational Pattern — patterns.dev](https://www.patterns.dev/react/presentational-container-pattern)
- [Thinking in React — react.dev](https://react.dev/learn/thinking-in-react)

### 합성 컴포넌트

Compound Components

분류: Radix UI, Headless UI, Reach UI 등 헤드리스 라이브러리의 기본 API 형태

여러 하위 컴포넌트가 상위 컴포넌트의 상태를 암묵적으로 나눠 쓰며 하나의 UI를 이루는 패턴이다. <Select>와 <option>처럼 쓰는 쪽이 하위 요소의 순서와 배치를 마음대로 정할 수 있다.

언제 쓰나: 탭, 아코디언, 메뉴, 셀렉트처럼 부품 구성이 쓰는 곳마다 달라지는 컴포넌트에 쓴다. 구성이 늘 같다면 props 하나로 받는 단순한 컴포넌트가 더 읽기 쉽다.

구현 요령:

- 상위 컴포넌트가 Context로 상태(open, toggle 등)를 제공하고 하위 컴포넌트는 useContext로 읽는다
- 하위 컴포넌트를 정적 속성으로 묶어 내보낸다: FlyOut.Toggle = Toggle; FlyOut.List = List
- Context 밖에서 하위 컴포넌트를 쓰면 바로 에러를 던지는 전용 훅을 둔다: if (!ctx) throw new Error('Toggle must be used within <FlyOut>')
- React.Children.map + cloneElement 방식은 직계 자식에게만 props가 전달되므로 Context 방식을 기본으로 한다

주의할 점:

- cloneElement 방식은 중간에 <div>를 끼우면 동작이 깨지고, 같은 이름의 props를 얕게 덮어쓴다
- 하위 컴포넌트를 서버 컴포넌트와 클라이언트 컴포넌트로 섞어 쓰면 Context가 닿지 않는다

예시:

- [FlyOut 메뉴 예제 — patterns.dev](https://www.patterns.dev/react/compound-pattern)

출처:

- [Compound Pattern — patterns.dev](https://www.patterns.dev/react/compound-pattern)
- [React Hooks: Compound Components — Kent C. Dodds](https://kentcdodds.com/blog/compound-components-with-react-hooks)

### 헤드리스 컴포넌트

Headless Component

분류: Downshift, Radix, React Aria, Headless UI, Ariakit, TanStack Virtual

상태·키보드 처리·ARIA 속성 같은 동작만 제공하고 마크업과 스타일은 쓰는 쪽에 맡기는 컴포넌트(또는 훅)다. 접근성 로직을 한 번만 제대로 만들고 디자인은 제품마다 바꿀 수 있다.

언제 쓰나: 디자인 시스템을 직접 만들면서 콤보박스·다이얼로그 같은 복잡한 상호작용을 다시 짜고 싶지 않을 때 쓴다. 스타일까지 갖춘 완성 컴포넌트가 필요하면 시간을 더 쓰게 되므로 맞지 않는다.

구현 요령:

- 동작을 훅으로 제공하고 요소에 붙일 props를 돌려준다: const { getToggleButtonProps, getMenuProps } = useSelect({ items })
- React Aria처럼 훅(useComboBox)과 스타일 없는 컴포넌트(ComboBox) 두 층을 함께 두면 선택지가 넓어진다
- TanStack Virtual·TanStack Table처럼 마크업을 전혀 렌더링하지 않는 유틸리티 형태도 같은 분류다
- Martin Fowler 사이트 글은 드롭다운의 키보드 탐색 로직을 useDropdown 훅으로 빼고 UI는 별도로 두는 순서로 리팩터링을 보여 준다

주의할 점:

- 쓰는 쪽이 ARIA 속성을 요소에 빠짐없이 펼쳐야 한다. prop getter를 빼먹으면 접근성이 조용히 깨진다
- 스타일 일관성은 라이브러리가 보장하지 않으므로 디자인 시스템 층을 따로 둬야 한다

예시:

- [Downshift — 헤드리스 콤보박스](https://github.com/downshift-js/downshift)
- [React Aria](https://react-aria.adobe.com/)

출처:

- [Headless Component: a pattern for composing React UIs — martinfowler.com](https://martinfowler.com/articles/headless-component.html)
- [Radix Primitives Introduction](https://www.radix-ui.com/primitives/docs/overview/introduction)
- [TanStack Virtual Introduction](https://tanstack.com/virtual/latest/docs/introduction)

### render props

Render Props

분류: Downshift, React Aria 등 헤드리스 라이브러리. 훅 이후 일반 데이터 공유 용도는 줄어듦

렌더링할 내용을 함수 prop으로 받아, 컴포넌트가 계산한 값을 그 함수에 넘겨 호출하는 패턴이다. 로직은 컴포넌트가, 마크업은 쓰는 쪽이 정한다.

언제 쓰나: 헤드리스 라이브러리처럼 라이브러리가 마크업을 정할 수 없는 경우(드래그 앤 드롭, 테이블, 접근성 프리미티브)에 맞다. 단순히 데이터를 나눠 쓰는 용도라면 커스텀 훅이 더 평평하고 읽기 쉽다.

구현 요령:

- <List items={rows} renderItem={(row) => <Row {...row} />} /> 처럼 이름 있는 함수 prop으로 받는다
- children을 함수로 받는 형태도 같다: <Mouse>{({ x, y }) => <Cursor x={x} y={y} />}</Mouse>
- TypeScript 제네릭과 잘 맞는다: <List<T> renderItem={(item: T) => ...}>
- Vue의 scoped slot, Svelte 5의 snippet이 같은 역할을 한다

주의할 점:

- 여러 render prop을 중첩하면 콜백 피라미드가 된다
- 부모가 렌더링할 때마다 새 인라인 함수가 생겨 메모이제이션이 무력해질 수 있다

예시:

- [patterns.dev 예제](https://www.patterns.dev/react/render-props-pattern)

출처:

- [Render Props Pattern — patterns.dev](https://www.patterns.dev/react/render-props-pattern)
- [React Hooks: What's going to happen to render props? — Kent C. Dodds](https://kentcdodds.com/blog/react-hooks-whats-going-to-happen-to-render-props)
- [Snippets — Svelte Docs](https://svelte.dev/docs/svelte/snippet)

### 고차 컴포넌트

Higher-Order Component (HOC)

분류: React Redux connect(대략 2015~2019년 주류). 훅 API 이후 신규 코드는 훅 권장

컴포넌트를 받아 기능을 덧붙인 새 컴포넌트를 돌려주는 함수다. 인증 확인, 분석 이벤트, 기능 플래그처럼 여러 화면에 똑같이 붙는 공통 관심사를 한곳에 모은다.

언제 쓰나: 커스터마이즈가 필요 없는 공통 기능을 많은 컴포넌트에 감쌀 때 쓴다. 로직을 쓰는 곳이 한두 곳이거나 쓰는 쪽이 동작을 조정해야 하면 커스텀 훅이 낫다.

구현 요령:

- const withAuth = (Component) => (props) => isAuthed ? <Component {...props} /> : <Login />
- 디버깅용 이름을 붙인다: Wrapped.displayName = `withAuth(${Component.displayName || Component.name})`
- HOC가 주입하는 props 이름이 원래 props와 겹치지 않도록 규칙을 정한다
- 라이브러리로 배포할 때는 ref 전달(forwardRef 또는 React 19의 ref prop)을 처리한다

주의할 점:

- HOC를 여러 겹 감싸면 props가 어디서 왔는지 추적하기 어렵다
- 렌더 함수 안에서 HOC를 호출하면 매번 새 컴포넌트가 만들어져 상태가 초기화된다

출처:

- [HOC Pattern — patterns.dev](https://www.patterns.dev/react/hoc-pattern)

### 커스텀 훅·컴포저블로 로직 분리

Custom Hooks / Composables

분류: React 16.8 훅, Vue 3 Composition API

상태와 부수 효과를 쓰는 로직을 use로 시작하는 함수로 빼서 여러 컴포넌트가 나눠 쓰게 하는 방식이다. Vue에서는 같은 개념을 컴포저블이라 부른다. 상태 자체가 아니라 상태를 다루는 로직을 공유한다는 점이 핵심이다.

언제 쓰나: 같은 구독·타이머·폼 로직이 여러 컴포넌트에 반복될 때, 또는 컴포넌트 하나가 너무 많은 일을 할 때 쓴다. 한 번만 쓰는 짧은 로직을 미리 훅으로 빼면 오히려 읽기 어려워진다.

구현 요령:

- 컴포넌트 안에 숨어 있는 동사를 이름으로 뽑는다: useOnlineStatus, useDebouncedSearch, useFeatureFlag
- 훅을 호출할 때마다 상태는 독립적으로 생긴다. 두 컴포넌트가 같은 useFormInput을 써도 값을 나눠 갖지 않는다
- Vue 컴포저블은 ref/computed를 돌려주고 onUnmounted에서 정리한다: export function useMouse() { const x = ref(0); ... return { x, y } }
- 효과는 바깥 시스템과 동기화할 때만 쓴다. props에서 계산할 수 있는 값은 렌더링 중에 계산한다
- 테스트는 컴포넌트를 통하거나 Testing Library의 renderHook으로 한다

주의할 점:

- 훅은 최상위에서만, React 함수 안에서만 호출한다. 조건문 뒤에 두면 호출 순서가 깨진다
- useMount처럼 생명주기를 감싸는 훅은 React의 동기화 모델을 가리므로 react.dev는 피하라고 권한다

예시:

- [useOnlineStatus 예제 — react.dev](https://react.dev/learn/reusing-logic-with-custom-hooks)

출처:

- [Reusing Logic with Custom Hooks — react.dev](https://react.dev/learn/reusing-logic-with-custom-hooks)
- [Composables — Vue.js](https://vuejs.org/guide/reusability/composables.html)
- [Hooks Pattern — patterns.dev](https://www.patterns.dev/react/hooks-pattern)

### 제어·비제어 컴포넌트

Controlled and Uncontrolled Components

값을 부모가 props로 갖고 있으면 제어 컴포넌트, 컴포넌트 자신(또는 DOM)이 갖고 있으면 비제어 컴포넌트다. 하나의 값에는 소유자가 하나만 있어야 한다는 원칙을 컴포넌트 API로 옮긴 것이다.

언제 쓰나: 부모가 값을 읽거나 바꿔야 하면(검증, 다른 필드와 연동) 제어 방식을 쓴다. 단순 입력은 비제어가 리렌더링이 적고 코드가 짧다. 재사용 컴포넌트는 두 방식을 모두 지원하는 경우가 많다.

구현 요령:

- 제어: <input value={text} onChange={e => setText(e.target.value)} />
- 비제어: <input defaultValue="초깃값" ref={inputRef} /> 후 제출할 때 읽는다
- 두 방식 지원: value가 undefined면 내부 상태를, 있으면 props를 쓰고 onChange는 항상 호출한다(Radix의 value/defaultValue/onValueChange 관례)
- Vue는 defineModel()로 부모 v-model과 양방향 바인딩을 만든다(Vue 3.4+)

주의할 점:

- value를 주고 onChange를 빼먹으면 읽기 전용 입력이 된다. React는 이때 경고를 낸다
- 렌더링 도중 value가 undefined ↔ 값으로 바뀌면 제어/비제어가 섞였다는 경고가 난다

출처:

- [Sharing State Between Components — react.dev](https://react.dev/learn/sharing-state-between-components)
- [<input> — react.dev](https://react.dev/reference/react-dom/components/input)
- [Component v-model — Vue.js](https://vuejs.org/guide/components/v-model.html)

### 슬롯·children 합성

Slots and Children Composition

컴포넌트가 내용 일부를 비워 두고 쓰는 쪽이 채워 넣게 하는 방식이다. props를 계속 늘리는 대신 마크업을 그대로 넘겨받아, 레이아웃 컴포넌트가 내용을 몰라도 된다.

언제 쓰나: 카드·모달·레이아웃처럼 틀은 같고 내용이 바뀌는 컴포넌트에 쓴다. props drilling을 줄이는 데도 효과가 있다. 내용 구조를 강제해야 하는 경우(정해진 필드만 허용)에는 데이터 props가 낫다.

구현 요령:

- React: children과 이름 있는 element props를 함께 쓴다: <Layout header={<Nav />} sidebar={<Filters />}>{content}</Layout>
- Vue: <slot name="header" />와 <template #header>로 이름 있는 슬롯을, <slot :item="item" />로 scoped slot을 만든다
- Angular: <ng-content select="[card-title]" />로 내용을 투영한다
- Web Components: <template> 안의 <slot name="...">에 light DOM 요소를 끼운다
- 중간 컴포넌트가 데이터를 쓰지 않고 넘기기만 한다면, 데이터를 쓰는 컴포넌트를 children으로 넘겨 props drilling을 없앤다

주의할 점:

- React.Children으로 children 내부 구조를 검사하는 코드는 깨지기 쉽다(react.dev가 대안을 권함)

출처:

- [Slots — Vue.js](https://vuejs.org/guide/components/slots.html)
- [Content projection with ng-content — Angular](https://angular.dev/guide/components/content-projection)
- [Using templates and slots — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots)
- [Prop Drilling — Kent C. Dodds](https://kentcdodds.com/blog/prop-drilling)
- [Component Composition is great btw — TkDodo](https://tkdodo.eu/blog/component-composition-is-great-btw)

### polymorphic 컴포넌트(as·asChild)

Polymorphic Components (as / asChild)

분류: styled-components의 as prop, Radix의 asChild, Ariakit의 render prop

같은 컴포넌트의 동작과 스타일은 유지하면서 실제로 렌더링되는 요소를 바꿀 수 있게 하는 API다. 버튼 스타일을 링크에 입히거나, 라이브러리 트리거를 내 컴포넌트로 바꿀 때 쓴다.

언제 쓰나: 디자인 시스템 버튼을 <a>나 라우터 <Link>로도 렌더링해야 할 때 쓴다. 의미가 다른 요소로 바꿀 때는 키보드 동작과 role이 따라오는지 확인해야 하므로 남용하지 않는다.

구현 요령:

- as prop: const Comp = as ?? 'button'; return <Comp {...props} />
- asChild prop(Radix): asChild가 true면 기본 요소를 렌더링하지 않고 자식 요소에 props와 동작을 합쳐 붙인다: <Dialog.Trigger asChild><MyButton /></Dialog.Trigger>
- Radix Slot으로 직접 asChild를 지원한다: const Comp = asChild ? Slot.Root : 'button'
- Ariakit은 render prop으로 같은 일을 한다: <Tab render={<Link href="/new" />}>New</Tab>
- 자식 컴포넌트는 받은 props를 DOM에 펼치고 ref를 전달해야 동작한다

주의할 점:

- asChild 대상 컴포넌트가 props를 펼치지 않거나 ref를 전달하지 않으면 이벤트·포커스가 조용히 빠진다
- <div>로 바꾸면 버튼의 키보드 동작이 사라진다. 요소를 바꿀 때 접근성 책임도 같이 옮겨 간다

출처:

- [Composition — Radix Primitives](https://www.radix-ui.com/primitives/docs/guides/composition)
- [Slot — Radix Primitives](https://www.radix-ui.com/primitives/docs/utilities/slot)
- [Composition — Ariakit](https://ariakit.com/guide/composition)

### variant 기반 스타일(cva)

Variant-based Styling (cva)

분류: cva, vanilla-extract styleVariants, Panda CSS recipe

size·intent 같은 variant 값 조합을 클래스 이름 목록으로 정의하고, props에서 클래스를 계산하는 방식이다. 컴포넌트 상태별 스타일을 조건문 대신 선언형 표로 관리한다.

언제 쓰나: Tailwind나 CSS Modules처럼 클래스 이름으로 스타일을 입히는 프로젝트에서 버튼·배지 같은 변형이 많은 컴포넌트에 쓴다. variant가 한두 개뿐이면 삼항 연산자로 충분하다.

구현 요령:

- const button = cva('btn', { variants: { intent: { primary: '...', secondary: '...' }, size: { sm: '...', md: '...' } }, defaultVariants: { intent: 'primary', size: 'md' } })
- 조합 조건은 compoundVariants로 따로 정의한다(예: primary이면서 disabled)
- VariantProps<typeof button>으로 props 타입을 뽑아 컴포넌트 API와 스타일 정의를 하나로 묶는다
- vanilla-extract의 styleVariants, Panda CSS의 recipe가 같은 개념을 빌드 타임 CSS로 제공한다

주의할 점:

- Tailwind에서 클래스 충돌을 해결하려면 tailwind-merge 같은 별도 도구가 필요하다
- variant 축이 늘어나면 조합 수가 곱으로 커진다. 디자인 토큰 단계에서 축을 줄인다

출처:

- [Class Variance Authority](https://cva.style/docs)
- [styleVariants — vanilla-extract](https://vanilla-extract.style/documentation/api/style-variants/)

### 상태 끌어올리기와 colocation

Lifting State Up and State Colocation

두 컴포넌트가 같은 상태를 써야 하면 가장 가까운 공통 부모로 상태를 올리고, 반대로 한 컴포넌트만 쓰는 상태는 그 컴포넌트 가까이 내려 두는 원칙이다. 각 상태마다 소유자가 하나인 구조(single source of truth)를 만든다.

언제 쓰나: 형제 컴포넌트가 값을 맞춰야 할 때 끌어올린다. 상태가 너무 위에 있어 관련 없는 화면까지 리렌더링될 때는 쓰는 곳 가까이 내린다(colocation).

구현 요령:

- 끌어올리기: 자식의 상태를 지우고 부모가 isActive와 onShow를 props로 내려 준다
- colocation: 전역 스토어나 최상위 컴포넌트에 있던 입력값 상태를 그 입력 컴포넌트로 옮긴다
- 느린 하위 트리가 있으면 상태를 가진 부분만 별도 컴포넌트로 떼어 내 리렌더링 범위를 줄인다(Before You memo)
- 상태가 정말 앱 전역에 필요할 때만 Context나 스토어로 올린다

주의할 점:

- 상태를 미리 최상위로 올려 두면 입력 한 글자마다 앱 전체가 리렌더링된다
- 같은 데이터를 두 곳에 복사해 두면 동기화 버그가 생긴다. 복사하지 말고 한 곳에서 내려 받는다

출처:

- [Sharing State Between Components — react.dev](https://react.dev/learn/sharing-state-between-components)
- [State Colocation will make your React app faster — Kent C. Dodds](https://kentcdodds.com/blog/state-colocation-will-make-your-react-app-faster)
- [Before You memo() — overreacted](https://overreacted.io/before-you-memo/)

### key로 컴포넌트 상태 초기화

Resetting State with a Key

React는 같은 위치에 같은 타입의 컴포넌트가 있으면 상태를 유지한다. key를 바꾸면 다른 컴포넌트로 보고 상태를 새로 만든다. 효과로 상태를 되돌리는 코드를 없앨 수 있다.

언제 쓰나: 선택한 사용자·문서가 바뀔 때 편집 폼을 깨끗하게 비워야 할 때 쓴다. 상태 일부만 바꿔야 하면 key 대신 렌더링 중 조정이나 상태 구조 변경을 쓴다.

구현 요령:

- <Profile key={userId} userId={userId} />처럼 식별자를 key로 준다
- useEffect(() => setComment(''), [userId]) 같은 효과는 지우고 key로 대체한다
- 같은 위치에서 다른 컴포넌트를 렌더링하면 하위 트리 상태가 모두 사라진다는 점을 의도적으로 활용한다

주의할 점:

- key를 바꾸면 하위 트리 DOM도 새로 만들어지므로 입력 포커스와 스크롤도 초기화된다
- 렌더링마다 Math.random() 같은 값을 key로 주면 매번 상태가 날아간다

출처:

- [Preserving and Resetting State — react.dev](https://react.dev/learn/preserving-and-resetting-state)
- [You Might Not Need an Effect — react.dev](https://react.dev/learn/you-might-not-need-an-effect)

### state reducer·제어 역전

State Reducer Pattern / Inversion of Control

분류: Downshift의 stateReducer

재사용 컴포넌트가 상태 전이를 내부에서 확정하지 않고, 쓰는 쪽이 넘긴 reducer로 바뀐 상태를 한 번 더 고칠 수 있게 하는 패턴이다. 옵션 props를 계속 늘리는 대신 결정권을 쓰는 쪽에 넘긴다(inversion of control).

언제 쓰나: 범용 라이브러리 컴포넌트(셀렉트, 토글, 콤보박스)가 쓰는 곳마다 다른 예외 동작을 요구받을 때 쓴다. 앱 내부 컴포넌트라면 코드를 직접 고치는 편이 단순하다.

구현 요령:

- 내부 reducer 결과를 사용자 reducer에 넘긴다: const [state, dispatch] = useReducer((s, a) => userReducer(s, { ...a, changes: internalReducer(s, a) }), init)
- action type을 상수로 내보내 쓰는 쪽이 특정 전이만 막게 한다: if (action.type === Toggle.types.toggle && tooMany) return { ...changes, on: false }
- Downshift가 stateReducer prop으로 이 패턴을 제공한다
- 옵션이 쌓일 때 '이 결정을 쓰는 쪽에 넘길 수 있는가'를 먼저 묻는다(Kent C. Dodds의 filter 예시)

주의할 점:

- API가 강력한 만큼 학습 비용이 크다. 대부분의 사용자는 기본 동작만 쓴다
- 내부 action type이 공개 계약이 되므로 바꿀 때 호환성을 지켜야 한다

출처:

- [The State Reducer Pattern with React Hooks — Kent C. Dodds](https://kentcdodds.com/blog/the-state-reducer-pattern-with-react-hooks)
- [Inversion of Control — Kent C. Dodds](https://kentcdodds.com/blog/inversion-of-control)
- [downshift — GitHub](https://github.com/downshift-js/downshift)

### Context provider 패턴

Provider Pattern

분류: React createContext, Vue provide/inject, Angular DI

트리 위쪽의 provider가 값을 제공하고 깊은 곳의 컴포넌트가 중간 단계를 거치지 않고 읽게 하는 패턴이다. 테마·로그인 사용자·로케일처럼 많은 컴포넌트가 읽는 값의 props drilling을 없앤다.

언제 쓰나: 앱 전역에서 읽지만 자주 바뀌지 않는 값에 쓴다. 자주 바뀌는 값을 큰 Context 하나에 넣으면 읽는 모든 컴포넌트가 리렌더링되므로, 이때는 Context를 쪼개거나 구독 기반 스토어를 쓴다.

구현 요령:

- provider와 전용 훅을 함께 만든다: function useCount() { const ctx = useContext(CountContext); if (!ctx) throw new Error('useCount must be used within CountProvider'); return ctx }
- 상태와 dispatch를 서로 다른 Context로 나눠, dispatch만 쓰는 컴포넌트가 상태 변경에 리렌더링되지 않게 한다
- useReducer + Context로 화면 단위 상태를 묶는다(react.dev의 Scaling Up 예시)
- Vue는 provide/inject, Angular는 DI 계층으로 같은 일을 한다

주의할 점:

- Context는 상태 관리 도구가 아니라 값 전달 수단이다. 선택적 구독이 없어 성능 문제가 생기기 쉽다
- provider 밖에서 기본값으로 조용히 동작하면 버그를 늦게 발견한다. 기본값 없이 만들고 훅에서 검사한다

출처:

- [Provider Pattern — patterns.dev](https://www.patterns.dev/vanilla/provider-pattern)
- [How to use React Context effectively — Kent C. Dodds](https://kentcdodds.com/blog/how-to-use-react-context-effectively)
- [Scaling Up with Reducer and Context — react.dev](https://react.dev/learn/scaling-up-with-reducer-and-context)
- [Provide / Inject — Vue.js](https://vuejs.org/guide/components/provide-inject.html)

### 컴포넌트 API 설계 원칙

Component API Design Principles

재사용 컴포넌트의 props 이름, 기본값, 전달되는 속성, ref, 접근성 연결을 일관되게 정하는 원칙이다. 쓰는 쪽이 문서를 덜 보고도 예상대로 쓸 수 있게 만드는 것이 목표다.

언제 쓰나: 디자인 시스템이나 여러 팀이 쓰는 컴포넌트를 만들 때 처음부터 적용한다. 화면 하나에서만 쓰는 컴포넌트는 가볍게 둔다.

구현 요령:

- 네이티브 요소를 감싸면 나머지 props를 DOM에 펼쳐 aria-*, data-*, 이벤트가 통과되게 한다: function Button({ variant, ...rest }) { return <button {...rest} /> }
- ref를 내부 DOM에 연결한다(React 19부터 함수 컴포넌트가 ref를 prop으로 받음, 이전에는 forwardRef)
- label과 설명을 연결할 id는 useId로 만든다: const id = useId(); <input aria-describedby={`${id}-hint`} />
- boolean props는 기본값이 false가 되게 이름을 짓고(disabled, not enabled), 이벤트는 onXxx, 값 변경은 value/defaultValue/onValueChange로 통일한다
- Vue는 선언하지 않은 속성이 루트 요소로 자동 전달된다(fallthrough attributes). 끄려면 inheritAttrs: false

주의할 점:

- props 하나로 모든 변형을 받으려 하면 boolean 조합이 폭발한다. 합성이나 variant로 나눈다
- useId 값을 목록 key나 use()의 캐시 키로 쓰지 않는다(react.dev)

출처:

- [Passing Props to a Component — react.dev](https://react.dev/learn/passing-props-to-a-component)
- [forwardRef — react.dev](https://react.dev/reference/react/forwardRef)
- [useId — react.dev](https://react.dev/reference/react/useId)
- [Fallthrough Attributes — Vue.js](https://vuejs.org/guide/components/attrs.html)


## JS 디자인 패턴 (12개)

### 옵저버 패턴

Observer Pattern

분류: GoF 디자인 패턴. 브라우저 EventTarget 생성자는 2017년부터(patterns.dev)

주체(subject)가 관찰자 목록을 갖고 있다가 변화가 생기면 모두에게 알리는 패턴이다. 데이터를 만드는 쪽이 어떤 화면이 그 데이터를 쓰는지 몰라도 된다.

언제 쓰나: 웹소켓 시세처럼 한 출처의 이벤트에 여러 UI가 반응해야 할 때 쓴다. 한 번만 오는 결과는 Promise가, 응답을 받아야 하는 요청은 함수 호출이 더 맞다.

구현 요령:

- subscribe가 구독 해제 함수를 돌려주게 한다: subscribe(fn) { this.#observers.add(fn); return () => this.#observers.delete(fn) }
- 브라우저 내장 EventTarget을 상속하면 직접 구현할 필요가 없다: class Ticker extends EventTarget { push(t) { this.dispatchEvent(new CustomEvent('tick', { detail: t })) } }
- addEventListener에 { signal }을 넘기고 controller.abort() 한 번으로 모든 리스너를 정리한다
- useSyncExternalStore에 subscribe와 getSnapshot을 넘기면 React 컴포넌트가 외부 주체를 구독한다
- signal은 읽은 함수를 자동으로 추적해 다시 실행하는 옵저버의 한 형태다

주의할 점:

- 관찰자 하나가 오래 걸리면 뒤의 관찰자가 모두 기다린다. 무거운 처리는 requestAnimationFrame으로 묶거나 미룬다
- 관찰자 실행 순서에 정확성을 기대지 않는다
- 구독 해제를 빼먹으면 메모리 누수가 된다

출처:

- [Observer Pattern — patterns.dev](https://www.patterns.dev/vanilla/observer-pattern)
- [EventTarget — MDN](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)
- [useSyncExternalStore — react.dev](https://react.dev/reference/react/useSyncExternalStore)

### 퍼블리시/서브스크라이브(이벤트 버스)

Publish/Subscribe (Event Bus)

발행자와 구독자가 서로를 모르고 중간의 브로커(이벤트 버스)와 토픽 이름만 아는 패턴이다. 옵저버와 달리 구독자가 관심 있는 토픽만 골라 받는다.

언제 쓰나: 서로 관련 없는 모듈(마이크로 프론트엔드, 분석 모듈, 알림)이 느슨하게 신호를 주고받을 때 쓴다. 같은 화면 안의 부모·자식 통신에 쓰면 데이터 흐름이 보이지 않게 되므로 props나 상태로 처리한다.

구현 요령:

- 토픽 이름을 상수 하나로 관리한다: export const TOPICS = { cartUpdated: 'cart/updated' } as const
- 작은 구현은 Map<topic, Set<handler>>로 충분하다. publish는 해당 Set만 돌린다
- 브라우저 내장 수단: 같은 문서는 EventTarget+CustomEvent, 같은 출처의 다른 탭은 BroadcastChannel
- payload 타입을 토픽별로 정의해 TypeScript로 발행·구독 양쪽을 검사한다

주의할 점:

- 누가 어떤 이벤트를 듣는지 코드에서 찾기 어려워진다. 토픽 목록과 로그를 남긴다
- 구독자가 처리 결과를 돌려줘야 한다면 pub/sub이 아니라 요청/응답 구조가 필요하다

출처:

- [Observer Pattern (Observer vs. Pub/Sub 비교) — patterns.dev](https://www.patterns.dev/vanilla/observer-pattern)
- [CustomEvent — MDN](https://developer.mozilla.org/en-US/docs/Web/API/CustomEvent)
- [BroadcastChannel — MDN](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel)

### 싱글턴과 모듈 스코프 상태

Singleton Pattern vs Module-scoped State

분류: GoF 디자인 패턴. ES 모듈 이후 모듈 스코프가 기본 대안

앱 전체에서 인스턴스가 하나만 있도록 보장하는 패턴이다. 분석 클라이언트, 기능 플래그 클라이언트, 웹소켓 연결처럼 둘이 생기면 안 되는 자원에 쓴다. ES 모듈은 한 번만 평가되므로 대부분은 클래스 없이 모듈 최상위 값으로 충분하다.

언제 쓰나: 진짜로 공유되는 자원에만 쓴다. 클래스 기능(상속, 지연 초기화 제어)이 필요 없다면 모듈에 export const client = createClient()로 둔다. 테스트에서 바꿔 끼워야 하는 의존성은 싱글턴으로 숨기지 않는다.

구현 요령:

- 클래스 방식: static #instance = null; static getInstance() { return this.#instance ??= new FeatureFlags() }
- 모듈 방식: 파일 최상위에서 인스턴스를 만들어 export한다. 모든 import가 같은 값을 받는다
- 테스트를 위해 호출처가 인자로 받게 하고(logger를 파라미터로), 조립 지점(composition root)에서만 싱글턴을 넘긴다

주의할 점:

- SSR 서버(Node)에서 모듈 최상위 상태는 모든 요청이 공유한다. 사용자별 데이터를 넣으면 다른 사용자에게 새어 나간다
- 숨은 전역 의존성이 되어 테스트 격리가 어려워진다

출처:

- [Singleton Pattern — patterns.dev](https://www.patterns.dev/vanilla/singleton-pattern)

### 프록시 패턴

Proxy Pattern

분류: ES2015 Proxy. Vue 3 reactive, Valtio, MobX

객체에 직접 접근하는 대신 대리 객체를 거치게 해 읽기·쓰기 같은 동작을 가로채는 패턴이다. JavaScript의 Proxy 객체가 get/set 트랩으로 이를 언어 차원에서 지원한다.

언제 쓰나: 값 검증, 변경 알림(반응성), 로깅, 지연 로딩에 쓴다. Vue 3 반응성과 Valtio·MobX 같은 proxy 계열 스토어가 이 원리로 동작한다. 매 접근마다 비용이 붙으므로 성능이 중요한 경로에는 피한다.

구현 요령:

- const p = new Proxy(target, { set(obj, prop, value) { if (prop === 'age' && typeof value !== 'number') return false; return Reflect.set(obj, prop, value) } })
- 트랩 안에서는 Reflect.get/Reflect.set으로 원래 동작을 위임한다
- set 트랩에서 구독자에게 알리면 간단한 반응형 스토어가 된다

주의할 점:

- 프록시와 원본 객체의 동일성(===)이 다르다. 원본을 직접 바꾸면 트랩이 실행되지 않는다
- 핸들러에서 무거운 작업을 하면 모든 속성 접근이 느려진다

출처:

- [Proxy Pattern — patterns.dev](https://www.patterns.dev/vanilla/proxy-pattern)
- [Proxy — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy)

### 팩토리 패턴

Factory Pattern

분류: GoF 디자인 패턴

new와 클래스 계층을 숨기고 설정을 받아 객체를 만들어 돌려주는 함수다. JavaScript에서는 클로저로 설정을 잡아 두고 객체 리터럴을 돌려주는 팩토리 함수가 흔하다.

언제 쓰나: 환경별로 다른 구현(API 클라이언트, 로거, 스토어)을 같은 인터페이스로 만들어야 할 때 쓴다. 한 가지 방식으로만 만든다면 팩토리는 이름만 늘린 생성자다.

구현 요령:

- const createLogger = ({ level = 'info', prefix = '' } = {}) => ({ info: (m) => ..., warn: (m) => ... })
- 메서드가 하나뿐이면 커링 함수가 곧 팩토리다: const withRetries = (n) => async (fn) => { ... }
- 의존성을 옵션으로 받으면 테스트에서 가짜 객체를 쉽게 넣는다
- zustand의 create, 쿼리 키 팩토리처럼 라이브러리 API에도 이 형태가 많다

주의할 점:

- 팩토리가 돌려준 일반 객체는 instanceof로 구분할 수 없다. 타입 구분이 필요하면 판별 필드를 둔다
- React 컴포넌트를 렌더링 중에 팩토리로 만들면 매번 새 컴포넌트가 되어 상태가 사라진다

출처:

- [Factory Pattern — patterns.dev](https://www.patterns.dev/vanilla/factory-pattern)

### 전략 패턴

Strategy Pattern

분류: GoF 디자인 패턴

같은 일을 하는 알고리즘 여러 개를 교체 가능한 객체(또는 함수)로 만들고, 실행할 때 하나를 골라 쓰는 패턴이다. 조건문이 기능마다 늘어나는 것을 막는다.

언제 쓰나: 정렬 기준, 가격 계산 규칙, 결제 수단별 처리, 검증 규칙처럼 한 작업에 방식이 여럿일 때 쓴다. 방식이 두 개뿐이고 늘어날 일이 없으면 조건문이 더 단순하다.

구현 요령:

- 함수 맵으로 구현한다: const sorters = { price: (a, b) => a.price - b.price, name: (a, b) => a.name.localeCompare(b.name) }; items.sort(sorters[sortKey])
- 전략의 인터페이스(인자·반환 타입)를 TypeScript 타입으로 고정한다: type Sorter = (a: Item, b: Item) => number
- URL 쿼리나 사용자 설정 값을 키로 전략을 고르면 화면 상태와 자연스럽게 연결된다

주의할 점:

- 커맨드와 헷갈리기 쉽다. 커맨드는 요청을 저장·되돌리기 위한 객체이고 전략은 방식을 고르는 것이다

출처:

- [Strategy — Refactoring Guru](https://refactoring.guru/design-patterns/strategy)
- [Command Pattern (Command vs Strategy vs callback 비교) — patterns.dev](https://www.patterns.dev/vanilla/command-pattern)

### 커맨드 패턴과 실행 취소

Command Pattern (Undo/Redo)

분류: GoF 디자인 패턴. Redux 액션, XState 이벤트

'이 문단 지우기' 같은 요청을 객체로 만들어 저장·큐잉·재실행·되돌리기를 할 수 있게 하는 패턴이다. Redux 액션, 상태 머신 이벤트, 에디터의 Cmd+Z가 모두 이 형태다.

언제 쓰나: 실행 취소/다시 실행, 오프라인 작업 큐, 작업 로그, 네트워크 전송처럼 요청이 호출보다 오래 살아야 할 때 쓴다. 그런 요구가 없으면 메서드를 바로 부르는 편이 짧고 명확하다.

구현 요령:

- 모든 커맨드가 execute(doc)와 undo(doc)를 구현하고, 실행기가 undo 스택에 쌓는다
- undo에 필요한 최소 데이터만 보관한다(지운 범위의 텍스트만 저장, 문서 전체 스냅샷은 피함)
- 연속 입력은 merge로 합쳐 Cmd+Z 한 번에 단어 단위로 되돌린다
- 커맨드를 직렬화 가능한 객체로 만들면 오프라인 큐나 협업 동기화에 그대로 쓴다

주의할 점:

- 커맨드가 큰 객체 그래프를 잡고 있으면 히스토리 스택이 메모리를 계속 차지한다
- execute와 undo 사이에 외부 상태가 바뀌면 undo가 맞지 않을 수 있다

출처:

- [Command Pattern — patterns.dev](https://www.patterns.dev/vanilla/command-pattern)

### 미디에이터·미들웨어 패턴

Mediator / Middleware Pattern

분류: GoF 디자인 패턴. Redux 미들웨어, Apollo Link

여러 컴포넌트가 서로 직접 부르지 않고 중재자 하나를 통해서만 소통하게 하는 패턴이다. N개 컴포넌트가 서로 연결되면 연결 수가 N²에 가깝게 늘지만, 중재자가 있으면 각자 한 줄만 갖는다. 요청이 여러 처리 단계를 차례로 통과하는 미들웨어도 같은 계열이다.

언제 쓰나: 다단계 마법사의 단계 전환 규칙, 채팅방 규칙처럼 세 개 이상의 부품이 얽힌 조율 로직에 쓴다. 두 컴포넌트만 이야기하거나 매번 같은 순서로 흐르는 파이프라인이면 직접 호출이나 함수 합성이 낫다.

구현 요령:

- 중재자는 notify(sender, event, payload)를 받아 다음 동작을 정한다. 각 단계 컴포넌트는 중재자만 안다
- Redux 미들웨어, Apollo Link처럼 요청 흐름에 끼우는 함수 체인(next 호출)으로 로깅·인증을 덧붙인다
- 도메인별로 중재자를 나눈다: CheckoutMediator, UploadMediator
- 이벤트 처리 중 다시 이벤트를 내는 경우 queueMicrotask로 큐에 넣어 재귀를 막는다

주의할 점:

- 모든 규칙을 한 중재자에 넣으면 수천 줄짜리 덩어리가 된다
- '이 버튼을 누르면 무슨 일이 일어나나'를 추적하기 어렵다. 중재자에서 구조화된 로그를 남긴다

출처:

- [Mediator/Middleware Pattern — patterns.dev](https://www.patterns.dev/vanilla/mediator-pattern)

### 모듈 패턴(ES 모듈)

Module Pattern (ES Modules)

분류: ES2015 모듈

파일 하나가 하나의 기능을 소유하고, 내보낼 것만 export하고 나머지는 파일 안에 숨기는 방식이다. 예전에는 IIFE 클로저로 흉내 냈지만 지금은 ES 모듈이 언어 기능으로 제공한다.

언제 쓰나: 모든 프론트엔드 코드의 기본 단위다. 상태나 동작을 깔끔한 API로 감쌀 수 있을 때 모듈로 나눈다. 아직 재사용되지 않는 함수들을 미리 파일로 쪼개면 경계만 늘어난다.

구현 요령:

- export하지 않은 값은 파일 밖에서 접근할 수 없다. 공개 API를 최소로 유지한다
- 모듈은 realm마다 한 번 평가되므로 모듈 최상위 Map은 앱 전역 캐시가 된다
- import()로 동적 로딩하면 라우트·기능 단위 코드 분할이 된다
- 파일 이름을 네 단어 안에 못 짓겠으면 두 개념이 섞인 신호로 본다

주의할 점:

- 순환 import는 초기화 순서 문제를 만든다
- 최상위 await는 모든 import하는 모듈의 평가를 멈추게 한다. 설정 로딩 정도에만 쓴다

출처:

- [Module Pattern — patterns.dev](https://www.patterns.dev/vanilla/module-pattern)

### 믹스인 패턴

Mixin Pattern

분류: Vue 2 mixins, TypeScript mixin 클래스. React 팀 글 'Mixins Considered Harmful' 이후 React에서는 사용 중단

상속 계층에 넣지 않고 재사용할 동작 묶음을 클래스나 객체에 섞어 넣는 패턴이다. JavaScript는 단일 상속이라 로깅·변경 추적·직렬화 같은 직교하는 기능을 나눠 쓰는 수단으로 쓰였다.

언제 쓰나: 서로 관련 없는 여러 클래스에 같은 기능을 붙여야 하고 그 기능이 클래스의 본질과 무관할 때만 쓴다. 컴포넌트 프레임워크에서는 훅·컴포저블이 믹스인을 대체하도록 설계됐으므로 그쪽을 먼저 쓴다.

구현 요령:

- 함수형 믹스인: const DirtyTrackable = (Base) => class extends Base { markDirty() { ... } }
- 여러 기능을 적용할 때 이름 충돌을 검사하는 헬퍼를 두고 충돌 시 에러를 던진다
- Vue 2 mixins는 Vue 3에서 컴포저블로 대체됐다

주의할 점:

- 클래스 선언에 없는 메서드가 인스턴스에 생겨 IDE 이동·코드 리뷰가 어려워진다
- 같은 이름의 메서드가 조용히 서로 덮어쓴다

출처:

- [Mixin Pattern — patterns.dev](https://www.patterns.dev/vanilla/mixin-pattern)

### 플라이웨이트 패턴

Flyweight Pattern

분류: GoF 디자인 패턴

많은 객체가 공통으로 갖는 바뀌지 않는 데이터(intrinsic)를 한 번만 만들어 공유하고, 객체마다 다른 값(extrinsic)은 사용할 때 넘기는 패턴이다. 메모리와 GC 부담을 줄인다.

언제 쓰나: 수만 개의 채팅 메시지나 리스트 항목이 같은 작성자·아바타·스타일 정보를 반복할 때, 포맷터처럼 생성 비용이 큰 객체를 반복해서 만들 때 쓴다. 좌표처럼 싼 객체를 풀링하면 Map 조회 비용이 더 크다.

구현 요령:

- 공유 객체를 Map에 캐시한다: const authors = new Map(); const getAuthor = (id) => authors.get(id) ?? authors.set(id, Object.freeze(load(id))).get(id)
- Intl.NumberFormat 같은 포맷터를 로케일·옵션별로 캐시해 재사용한다
- 가상 스크롤과 함께 쓰면 화면에 보이는 행만 위치(extrinsic)를 받아 그린다
- 아토믹 CSS도 같은 규칙을 클래스 하나로 공유한다는 점에서 같은 구조다

주의할 점:

- 공유 객체를 수정하면 그 객체를 쓰는 모든 곳이 한꺼번에 바뀐다. Object.freeze로 막는다
- 키가 무한히 늘어나면 Map이 메모리를 계속 붙잡는다. WeakMap이나 제거 정책을 둔다

출처:

- [Flyweight Pattern — patterns.dev](https://www.patterns.dev/vanilla/flyweight-pattern)

### 프로토타입 패턴과 객체 복제

Prototype Pattern

분류: structuredClone, HTML <template>

JavaScript 객체는 [[Prototype]]으로 다른 객체에 속성 조회를 위임한다. 이 위임 구조와, 템플릿 객체를 복제해 새 객체를 만드는 고전적 의미의 프로토타입 패턴을 함께 다룬다.

언제 쓰나: 설정 객체의 변형을 만들 때(얕으면 spread, 깊으면 structuredClone), 같은 DOM 조각을 여러 번 찍어낼 때(<template> + cloneNode) 쓴다. 사용자 입력을 키로 쓰는 사전에는 프로토타입이 없는 객체나 Map을 쓴다.

구현 요령:

- 깊은 복사는 structuredClone(obj)를 쓴다(순환 참조 지원, 직렬화할 수 없는 값이 있으면 예외)
- 반복 마크업은 template.content.cloneNode(true)로 찍어낸다
- 사용자 입력 키를 담을 때는 Object.create(null)이나 Map을 써 prototype pollution을 막는다
- 테스트 데이터는 기본값 객체 + spread 덮어쓰기 빌더 함수로 만든다

주의할 점:

- {...obj}는 한 단계만 복사한다. 중첩 객체는 원본과 공유된다
- lodash.merge류의 깊은 병합에 외부 입력을 넣으면 __proto__ 오염 취약점이 생길 수 있다

출처:

- [Prototype Pattern — patterns.dev](https://www.patterns.dev/vanilla/prototype-pattern)
- [structuredClone() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/structuredClone)


## 상태 관리 (13개)

### 서버 상태와 클라이언트 상태 구분

Server State vs Client State

분류: TanStack Query(구 React Query), SWR, RTK Query, Apollo

서버에서 가져온 데이터(서버 상태)와 UI에만 있는 값(모달 열림, 입력 중인 텍스트 같은 클라이언트 상태)을 다른 도구로 관리하는 원칙이다. 서버 상태는 원격에 있고, 비동기로만 읽고 쓰며, 다른 사람이 바꿀 수 있어서 캐시·재검증·중복 제거가 필요하다.

언제 쓰나: API 데이터를 Redux 같은 범용 스토어에 직접 넣고 로딩·에러·갱신 코드를 반복해서 쓰고 있다면 이 구분부터 적용한다. 서버 상태를 쿼리 라이브러리로 옮기면 남는 전역 클라이언트 상태는 생각보다 적다.

구현 요령:

- 서버 상태는 TanStack Query·SWR·RTK Query·Apollo 같은 캐시 라이브러리에 맡긴다
- 남은 클라이언트 상태는 쓰는 곳 가까이 useState로 두고, 정말 전역인 것만 작은 스토어에 둔다
- 서버 데이터를 클라이언트 스토어에 복사하지 않는다. 필요한 값은 쿼리 결과에서 파생한다(예: 선택된 id가 목록에 아직 있는지 확인)
- staleTime을 데이터 성격에 맞춰 정한다. 신선한 동안에는 네트워크 요청 없이 캐시만 읽는다

주의할 점:

- 서버 데이터를 useEffect로 스토어에 동기화하면 두 원본이 생겨 어긋난다
- 쿼리 라이브러리를 상태 관리자로 쓰면서 staleTime을 0으로 두면 마운트마다 백그라운드 요청이 발생한다

출처:

- [Overview — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/overview)
- [React Query as a State Manager — TkDodo](https://tkdodo.eu/blog/react-query-as-a-state-manager)
- [Deriving Client State from Server State — TkDodo](https://tkdodo.eu/blog/deriving-client-state-from-server-state)
- [Application State Management with React — Kent C. Dodds](https://kentcdodds.com/blog/application-state-management-with-react)

### flux·redux 계열 스토어

Flux / Redux-style Store

분류: Flux, Redux, Redux Toolkit, Zustand

앱 상태를 하나의 스토어 객체 트리에 두고, 상태 변경은 액션을 보내 순수 함수(reducer)가 새 상태를 돌려주는 방식으로만 하는 구조다. 데이터가 한 방향으로만 흐르므로 변경 이력 추적, 시간 여행 디버깅, 미들웨어 확장이 쉽다.

언제 쓰나: 여러 화면이 같은 클라이언트 상태를 복잡한 규칙으로 바꾸고, 변경 로그와 디버깅이 중요한 큰 앱에 쓴다. 상태가 적거나 대부분이 서버 상태라면 과하다. Zustand처럼 스토어+selector 모델만 가볍게 가져온 라이브러리도 같은 계열이다.

구현 요령:

- Redux Toolkit의 createSlice로 액션과 reducer를 함께 정의한다(immer로 변경 코드를 써도 불변 업데이트가 된다)
- 컴포넌트는 selector로 필요한 조각만 구독한다: const total = useSelector(selectCartTotal)
- Zustand: const useBears = create((set) => ({ bears: 0, inc: () => set((s) => ({ bears: s.bears + 1 })) })) 후 useBears((s) => s.bears)
- Zustand는 스토어 전체를 구독하지 못하도록 selector를 감싼 커스텀 훅만 내보낸다(TkDodo 권장)
- Redux의 세 원칙: 단일 출처 스토어, 읽기 전용 상태, 순수 함수로만 변경

주의할 점:

- selector가 매번 새 객체를 돌려주면 매번 리렌더링된다. 원시값을 고르거나 얕은 비교를 쓴다
- 서버 데이터까지 스토어에 넣으면 캐시 무효화를 직접 구현하게 된다. RTK Query 같은 쿼리 계층을 함께 쓴다

출처:

- [Three Principles — Redux](https://redux.js.org/understanding/thinking-in-redux/three-principles)
- [Redux Essentials, Part 1 — Redux](https://redux.js.org/tutorials/essentials/part-1-overview-concepts)
- [pmndrs/zustand — GitHub](https://github.com/pmndrs/zustand)
- [Working with Zustand — TkDodo](https://tkdodo.eu/blog/working-with-zustand)

### atom 계열 상태

Atomic State (Jotai-style atoms)

분류: Jotai, Recoil

상태를 작은 atom 단위로 나누고, 다른 atom에서 계산한 파생 atom을 조합해 상태 그래프를 만드는 방식이다. 컴포넌트는 쓰는 atom만 구독하므로 관련 없는 변경에 리렌더링되지 않는다.

언제 쓰나: 서로 의존하는 작은 상태가 많고, 위에서 아래로 내려 주기보다 필요한 곳에서 바로 꺼내 쓰고 싶을 때 맞다. 상태 변경 규칙이 한곳에 모여 있어야 하는 도메인 로직에는 reducer형 스토어가 추적하기 쉽다.

구현 요령:

- 기본 atom: const priceAtom = atom(10)
- 읽기 전용 파생 atom: const doubledAtom = atom((get) => get(priceAtom) * 2)
- 쓰기 전용 atom으로 동작을 캡슐화한다: atom(null, (get, set, update) => set(priceAtom, get(priceAtom) - update))
- atom 정의(config)는 값을 갖지 않는 불변 객체이고 값은 스토어에 있다. Provider로 스토어 범위를 나눌 수 있다

주의할 점:

- 렌더링 함수 안에서 atom을 만들면 매번 새 atom이 된다. 모듈 최상위나 useMemo로 만든다
- atom이 수백 개로 흩어지면 상태 흐름을 한눈에 보기 어렵다

출처:

- [atom — Jotai docs (GitHub 원본)](https://raw.githubusercontent.com/pmndrs/jotai/main/docs/core/atom.mdx)
- [pmndrs/jotai — GitHub](https://github.com/pmndrs/jotai)

### signal 계열 반응성

Signals

분류: Preact Signals, Solid, Angular Signals, Svelte 5 runes, TC39 Signals 제안(Stage 1)

값이 바뀌면 그 값을 읽은 계산과 화면만 다시 실행되는 세밀한 반응성 단위다. signal 객체 자체는 그대로이고 .value만 바뀌므로, 트리 전체를 다시 렌더링하지 않고 바뀐 곳만 갱신한다.

언제 쓰나: Solid, Preact, Angular, Svelte 5, Vue처럼 signal이 기본인 프레임워크에서는 그대로 쓴다. React에서 쓰려면 별도 통합이 필요하고 React 모델과 섞여 이해 비용이 생긴다.

구현 요령:

- Preact: const count = signal(0); const double = computed(() => count.value * 2); effect(() => console.log(count.value))
- Angular: const count = signal(0); count.set(1); count.update(v => v + 1); const d = computed(() => count() * 2)
- Svelte 5: let count = $state(0); let double = $derived(count * 2)
- Solid: const [count, setCount] = createSignal(0) — 컴포넌트 함수는 한 번만 실행되고 signal을 읽은 JSX 부분만 갱신된다
- TC39 Signals 제안(Stage 1)은 프레임워크 간 공통 signal 그래프를 목표로 한다

주의할 점:

- signal을 구조 분해하거나 값을 변수에 옮겨 담으면 추적이 끊긴다
- effect에서 다른 signal을 쓰면 순환 갱신이 생기기 쉽다. 파생 값은 computed로 만든다

출처:

- [Signals — Preact Guide](https://preactjs.com/guide/v10/signals/)
- [Signals — Angular](https://angular.dev/guide/signals)
- [$state — Svelte Docs](https://svelte.dev/docs/svelte/$state)
- [Reactivity — SolidJS](https://docs.solidjs.com/concepts/reactivity)
- [tc39/proposal-signals — GitHub](https://github.com/tc39/proposal-signals)

### proxy 계열 스토어

Proxy-based Mutable Stores

분류: MobX, Valtio, Vue 3 reactive

평범한 객체처럼 store.count++로 바꾸면, Proxy가 변경을 가로채 구독자에게 알리는 방식이다. Valtio는 렌더링용 불변 스냅샷을, MobX는 읽은 필드를 자동 추적해 필요한 컴포넌트만 갱신한다.

언제 쓰나: 변경 코드를 직관적으로 쓰고 싶고, React 밖(타이머, 웹소켓 핸들러)에서도 상태를 바꿔야 할 때 맞다. 상태가 어디서 바뀌는지 엄격하게 추적해야 하면 액션 기반 스토어가 낫다.

구현 요령:

- Valtio: const store = proxy({ todos: [] }); 컴포넌트에서 const snap = useSnapshot(store); 읽기는 snap, 쓰기는 store
- 모듈 스코프에서 store를 바꾸거나 subscribe로 변경을 받아 localStorage에 저장할 수 있다
- MobX: makeAutoObservable(this)로 클래스를 관찰 가능하게 만들고 observer로 감싼 컴포넌트가 읽은 값만 추적한다
- Vue 3의 reactive()도 같은 Proxy 원리다

주의할 점:

- 렌더링 중에 snapshot이 아니라 store를 읽으면 변경 추적이 되지 않는다
- 구조 분해로 원시값을 꺼내면 반응성이 끊긴다

출처:

- [Getting Started — Valtio](https://valtio.dev/docs/introduction/getting-started)
- [About MobX](https://mobx.js.org/README.html)
- [Proxy Pattern — patterns.dev](https://www.patterns.dev/vanilla/proxy-pattern)

### 상태 머신과 상태차트(XState)

State Machines and Statecharts (XState)

분류: Harel 상태차트. XState v5

화면이 가질 수 있는 상태, 상태를 바꾸는 이벤트, 허용된 전이를 명시적으로 정의하는 방식이다. 불리언 여러 개로 상태를 표현할 때 생기는 '불가능한 조합'을 구조적으로 막고, 다이어그램으로 볼 수 있다.

언제 쓰나: 결제·업로드·다단계 마법사·미디어 플레이어처럼 단계와 예외 흐름이 많은 로직에 쓴다. 토글 하나처럼 단순한 상태에는 과하다. 라이브러리 없이 status 문자열과 reducer만으로도 상태 머신의 이점을 많이 얻는다.

구현 요령:

- createMachine({ initial: 'idle', states: { idle: { on: { FETCH: 'loading' } }, loading: { on: { RESOLVE: 'success', REJECT: 'failure' } } } })
- 조건부 전이는 guard로 표현한다: on: { SUBMIT: { guard: 'isValid', target: 'submitting' } }
- createActor(machine).start()로 실행하고, React에서는 useMachine/useActor로 연결한다
- 중첩 상태·병렬 상태로 '전체 화면이면서 재생 중' 같은 복합 상태를 나눠 표현한다
- 라이브러리 없이: type Status = 'idle' | 'pending' | 'resolved' | 'rejected'로 isLoading 같은 불리언 여러 개를 대체한다

주의할 점:

- 모든 UI 상태를 머신으로 옮기면 작은 변경에도 정의가 커진다. 복잡한 흐름에만 쓴다
- 머신 정의와 실제 UI가 어긋나지 않게 이벤트 이름을 화면 동작과 맞춘다

예시:

- [Stately Studio 시각 편집기(문서 내 미리보기)](https://stately.ai/docs/state-machines-and-statecharts)

출처:

- [What are state machines? — Stately](https://stately.ai/docs/state-machines-and-statecharts)
- [XState v5 — Stately](https://stately.ai/docs/xstate/v5)
- [Guards — Stately](https://stately.ai/docs/xstate/v5/guards)
- [Stop using isLoading booleans — Kent C. Dodds](https://kentcdodds.com/blog/stop-using-isloading-booleans)

### URL을 상태로 쓰기

URL as State

검색어·필터·정렬·페이지·선택한 탭처럼 공유하거나 뒤로 가기로 돌아와야 하는 값을 URL 쿼리 문자열에 두는 방식이다. 새로고침해도 유지되고, 링크를 보내면 같은 화면이 열린다.

언제 쓰나: 목록 필터, 검색 결과, 대시보드 기간 선택처럼 다른 사람에게 보내거나 북마크할 만한 상태에 쓴다. 입력 중인 텍스트처럼 매 글자 바뀌는 값을 그대로 URL에 쓰면 히스토리가 넘친다.

구현 요령:

- URLSearchParams로 읽고 쓴다: const params = new URLSearchParams(location.search); params.set('page', '2')
- 필터 변경은 history.replaceState(또는 라우터의 replace)로, 의미 있는 이동은 pushState로 기록한다
- nuqs: const [page, setPage] = useQueryState('page', parseAsInteger.withDefault(1))
- TanStack Router는 validateSearch에 스키마를 넣어 검색 파라미터를 타입 있는 상태로 다룬다
- URL 값이 바뀌면 쿼리 키에 넣어 데이터를 다시 가져온다

주의할 점:

- URL에서 읽은 값은 사용자가 바꿀 수 있는 입력이다. 숫자 변환·허용 값 검사를 한다
- URL과 로컬 상태를 둘 다 원본으로 두면 어긋난다. URL을 원본으로 두고 화면은 거기서 읽는다

예시:

- [nuqs 데모](https://nuqs.dev/)

출처:

- [URLSearchParams — MDN](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams)
- [Search Params — TanStack Router](https://tanstack.com/router/latest/docs/guide/search-params)
- [nuqs](https://nuqs.dev/)

### 파생 상태

Derived State

기존 상태나 props에서 계산할 수 있는 값은 상태로 저장하지 않고 렌더링할 때 계산하는 원칙이다. 저장하지 않으면 동기화할 필요도 없어 어긋날 일이 없다.

언제 쓰나: 합계, 필터된 목록, 전체 이름, 유효성 여부처럼 다른 값에서 나오는 모든 값에 쓴다. 계산이 정말 비싸면 메모이제이션(useMemo, computed, $derived)을 붙인다.

구현 요령:

- const fullName = firstName + ' ' + lastName — useState와 useEffect로 동기화하지 않는다
- 선택 상태는 객체 대신 id만 저장하고 목록에서 찾아 쓴다: const selected = items.find(i => i.id === selectedId)
- Vue computed, Svelte $derived, Jotai 파생 atom, MobX computed가 같은 개념을 프레임워크 차원에서 제공한다
- props를 useState 초깃값으로 복사하면 이후 props 변경이 반영되지 않는다. 의도한 경우만 initialX처럼 이름을 붙인다

주의할 점:

- useEffect로 상태를 다른 상태에 맞추면 렌더링이 두 번 일어나고 한 프레임 동안 틀린 값이 보인다

출처:

- [Choosing the State Structure — react.dev](https://react.dev/learn/choosing-the-state-structure)
- [You Might Not Need an Effect — react.dev](https://react.dev/learn/you-might-not-need-an-effect)
- [Don't Sync State. Derive It! — Kent C. Dodds](https://kentcdodds.com/blog/dont-sync-state-derive-it)
- [Putting props to useState — TkDodo](https://tkdodo.eu/blog/putting-props-to-use-state)
- [Computed Properties — Vue.js](https://vuejs.org/guide/essentials/computed.html)

### 낙관적 업데이트와 롤백

Optimistic Updates with Rollback

분류: TanStack Query onMutate, SWR optimisticData, React 19 useOptimistic

서버 응답을 기다리지 않고 성공을 가정해 화면을 먼저 바꾸고, 실패하면 이전 값으로 되돌리는 방식이다. 좋아요·체크박스·순서 변경처럼 거의 항상 성공하는 동작의 체감 속도를 높인다.

언제 쓰나: 실패율이 낮고 되돌려도 사용자가 혼란스럽지 않은 동작에 쓴다. 결제·삭제처럼 되돌리기 어렵거나 서버가 값을 크게 바꾸는 동작에는 서버 확인 후 반영한다.

구현 요령:

- TanStack Query: onMutate에서 cancelQueries → getQueryData로 스냅샷 → setQueryData로 낙관적 반영 → 스냅샷을 반환, onError에서 스냅샷으로 복원, onSettled에서 invalidateQueries
- 캐시를 건드리지 않는 간단한 방법: useMutation의 variables를 목록에 임시로 그려 준다
- SWR: mutate(key, update, { optimisticData, rollbackOnError: true })
- React 19: const [optimistic, addOptimistic] = useOptimistic(state, reducer)를 Action(전환) 안에서 호출한다
- 같은 항목에 동시에 여러 변경이 진행되면 queryClient.isMutating() === 1일 때만 무효화해 화면이 이전 값으로 깜빡이는 것을 막는다

주의할 점:

- 진행 중인 refetch를 취소하지 않으면 늦게 도착한 응답이 낙관적 값을 덮어쓴다
- useOptimistic 설정 함수를 Action 밖에서 부르면 낙관적 값이 잠깐 보였다가 바로 원래 값으로 돌아간다
- 실패했을 때 롤백만 하고 알리지 않으면 사용자는 저장된 줄 안다. 오류 안내를 함께 한다

출처:

- [Optimistic Updates — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates)
- [Concurrent Optimistic Updates in React Query — TkDodo](https://tkdodo.eu/blog/concurrent-optimistic-updates-in-react-query)
- [Mutation & Revalidation — SWR](https://swr.vercel.app/docs/mutation)
- [useOptimistic — react.dev](https://react.dev/reference/react/useOptimistic)

### 상태 정규화

Normalizing State Shape

분류: Redux Toolkit createEntityAdapter, Apollo InMemoryCache

중첩된 API 응답을 엔티티 종류별로 id를 키로 하는 조회 객체와 순서용 id 배열로 펼쳐 저장하는 방식이다. 같은 엔티티가 여러 곳에 복사되지 않으므로 한 곳만 고치면 모든 화면에 반영된다.

언제 쓰나: 같은 사용자·게시글이 여러 목록과 상세에 동시에 나오고 클라이언트에서 자주 수정할 때 쓴다. 읽기 전용이거나 화면마다 독립된 데이터라면 쿼리 캐시를 그대로 쓰는 편이 단순하다.

구현 요령:

- { posts: { byId: { post1: {...} }, allIds: ['post1'] }, users: { byId: {...}, allIds: [...] } }
- 엔티티 안의 관계는 객체 대신 id로 참조한다: { id: 'post1', author: 'user1', comments: ['c1', 'c2'] }
- Redux Toolkit의 createEntityAdapter가 { ids: [], entities: {} } 구조와 CRUD reducer·selector를 만들어 준다
- GraphQL 클라이언트(Apollo)는 __typename과 id로 캐시 ID를 만들어 자동으로 정규화한다

주의할 점:

- 화면에 그릴 때 다시 조립하는 selector가 필요하다. 매번 새 배열을 만들면 리렌더링이 늘어나므로 메모이즈한다
- 삭제 시 다른 엔티티가 가진 참조 id도 함께 정리해야 한다

출처:

- [Normalizing State Shape — Redux](https://redux.js.org/usage/structuring-reducers/normalizing-state-shape)
- [createEntityAdapter — Redux Toolkit](https://redux.js.org/toolkit/api/createEntityAdapter)
- [Caching in Apollo Client](https://www.apollographql.com/docs/react/caching/overview)

### 상태 영속화

State Persistence

새로고침이나 다음 방문에도 상태가 남도록 localStorage·IndexedDB 등에 저장하고 앱 시작 시 복원하는 방식이다. 장바구니, 사용자 설정, 작성 중인 글, 쿼리 캐시가 대상이다.

언제 쓰나: 사용자가 잃으면 아쉬운 값, 오프라인에서도 보여야 하는 데이터에 쓴다. 민감 정보나 서버가 원본인 권한 정보는 저장하지 않거나 짧게만 둔다.

구현 요령:

- 작은 값은 localStorage(동기 API, 문자열만), 큰 데이터·구조화된 데이터는 IndexedDB(비동기)에 둔다
- 저장 형식에 버전을 붙이고, 버전이 다르면 마이그레이션하거나 버린다
- TanStack Query: PersistQueryClientProvider + createAsyncStoragePersister({ storage: window.localStorage }); gcTime은 maxAge(기본 24시간) 이상으로 둔다
- Valtio·Zustand는 subscribe로 변경을 받아 저장하는 방식을 쓴다
- 다른 탭의 변경은 window의 storage 이벤트로 받아 맞춘다

주의할 점:

- SSR에서는 서버 렌더링 결과와 저장된 값이 달라 hydration 불일치가 생긴다. 복원 전 상태를 따로 처리한다
- localStorage 쓰기는 메인 스레드를 막고 용량 한도가 있다. 큰 캐시는 IndexedDB로 보낸다

출처:

- [persistQueryClient — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/plugins/persistQueryClient)
- [Window: localStorage — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)
- [IndexedDB API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)
- [Window: storage event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

### 외부 스토어 구독

Subscribing to External Stores (useSyncExternalStore)

분류: React useSyncExternalStore

React 밖에 있는 값(브라우저 API, 서드파티 스토어, 웹소켓 상태)을 React 컴포넌트가 안전하게 구독하는 방법이다. 동시성 렌더링 중에도 한 렌더링 안에서 같은 값을 보도록 보장한다.

언제 쓰나: navigator.onLine, matchMedia, 직접 만든 스토어처럼 React 상태가 아닌 값을 화면에 반영할 때 쓴다. React 상태로 충분하면 쓰지 않는다.

구현 요령:

- const isOnline = useSyncExternalStore(subscribe, () => navigator.onLine, () => true)
- subscribe는 콜백을 등록하고 해제 함수를 돌려준다: (cb) => { window.addEventListener('online', cb); return () => window.removeEventListener('online', cb) }
- 세 번째 인자 getServerSnapshot으로 SSR과 hydration 때 쓸 값을 준다
- 작은 스토어를 직접 만들 때 이 훅만 있으면 selector 구독까지 구현할 수 있다

주의할 점:

- getSnapshot이 호출마다 새 객체를 돌려주면 무한 리렌더링이 난다. 같은 값이면 같은 참조를 돌려준다
- subscribe 함수를 컴포넌트 안에서 매번 새로 만들면 매 렌더링마다 재구독한다

출처:

- [useSyncExternalStore — react.dev](https://react.dev/reference/react/useSyncExternalStore)

### 탭 간 상태 동기화

Cross-tab State Sync

같은 사이트를 여러 탭에서 열었을 때 로그아웃·테마·장바구니 같은 상태를 맞추는 방법이다. 브라우저가 storage 이벤트, BroadcastChannel, Web Locks 같은 도구를 제공한다.

언제 쓰나: 로그아웃이 한 탭에만 반영되거나, 두 탭이 같은 동기화 작업을 동시에 돌리는 문제가 있을 때 쓴다.

구현 요령:

- localStorage에 쓰면 다른 탭의 window에서 storage 이벤트가 발생한다(쓴 탭에는 발생하지 않음)
- const ch = new BroadcastChannel('auth'); ch.postMessage({ type: 'logout' }); ch.onmessage = (e) => ...
- Web Locks로 여러 탭 중 한 탭만 동기화 작업을 맡게 한다: navigator.locks.request('sync', async () => { ... })
- 로그아웃 같은 이벤트는 모든 탭이 받아 각자 캐시와 화면을 정리하게 한다

주의할 점:

- 메시지에는 직렬화 가능한 값만 담긴다
- 두 탭이 동시에 같은 키를 쓰면 마지막에 쓴 값만 남는다. 충돌이 문제라면 버전이나 잠금을 둔다

출처:

- [Window: storage event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)
- [BroadcastChannel — MDN](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel)
- [Web Locks API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API)


## 데이터 페칭 (15개)

### 캐시 키와 stale-while-revalidate

Query Keys and Stale-While-Revalidate

분류: HTTP 확장 RFC 5861(2010). SWR, TanStack Query

요청을 키로 식별해 결과를 캐시하고, 캐시가 오래됐더라도 먼저 보여 준 뒤 백그라운드에서 다시 가져와 바꾸는 전략이다. HTTP Cache-Control의 stale-while-revalidate(RFC 5861)에서 이름을 따왔다. 화면은 빨리 뜨고 데이터는 결국 최신이 된다.

언제 쓰나: 대부분의 읽기 API에 기본으로 쓴다. 항상 최신 값이 보여야 하는 데이터(재고 확정, 잔액)는 staleTime을 0으로 두고 중요한 동작 전에 다시 확인한다.

구현 요령:

- 쿼리 함수가 쓰는 모든 변수를 키에 넣는다: useQuery({ queryKey: ['todos', { status, page }], queryFn })
- TanStack Query 기본값: 캐시는 바로 stale, 비활성 쿼리는 5분 뒤 정리(gcTime), 실패는 3번 재시도, 창 포커스·재연결·마운트 때 stale 쿼리 재요청
- staleTime으로 신선 기간을 정한다. 신선한 동안은 네트워크 요청이 없다. staleTime: Infinity는 수동 무효화로만 갱신한다
- SWR: const { data, error, isLoading } = useSWR('/api/user', fetcher)
- 키 객체의 속성 순서는 해시에 영향을 주지 않지만 배열 순서는 영향을 준다

주의할 점:

- 키에 변수를 빼먹으면 다른 조건의 데이터가 같은 캐시를 덮어쓴다(ESLint exhaustive-deps 규칙으로 잡는다)
- 창 포커스마다 재요청되는 것을 버그로 오해하고 기능을 끄기보다 staleTime을 조정한다

출처:

- [Important Defaults — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)
- [Query Keys — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys)
- [Getting Started — SWR](https://swr.vercel.app/docs/getting-started)
- [RFC 5861 — HTTP Cache-Control Extensions for Stale Content](https://datatracker.ietf.org/doc/html/rfc5861)

### 요청 중복 제거

Request Deduplication

같은 데이터를 쓰는 컴포넌트가 여러 개 동시에 렌더링돼도 네트워크 요청은 한 번만 보내고 결과를 나눠 쓰는 기법이다. 컴포넌트마다 데이터 훅을 자유롭게 불러도 성능 걱정이 줄어든다.

언제 쓰나: 아바타처럼 같은 사용자 정보를 화면 여러 곳에서 쓸 때 효과가 크다. 쿼리 라이브러리를 쓰면 기본으로 켜져 있다.

구현 요령:

- 같은 키를 쓰는 훅이 진행 중인 Promise를 공유한다. SWR은 dedupingInterval로 중복 제거 간격을 바꾼다
- 직접 구현: const inflight = new Map(); function get(key) { if (!inflight.has(key)) inflight.set(key, fetch(key).finally(() => inflight.delete(key))); return inflight.get(key) }
- 데이터 훅을 useUser()처럼 커스텀 훅으로 감싸 키를 한곳에서 정한다

주의할 점:

- 렌더링 주기가 다른 시점에 연달아 마운트되면 staleTime이 0일 때 요청이 여러 번 나간다(TkDodo). staleTime을 조금 둔다
- 요청 취소와 함께 쓸 때, 한 구독자가 취소해도 다른 구독자의 요청이 끊기지 않게 해야 한다

출처:

- [Performance — SWR](https://swr.vercel.app/docs/advanced/performance)
- [React Query as a State Manager — TkDodo](https://tkdodo.eu/blog/react-query-as-a-state-manager)

### 쿼리 키 팩토리와 무효화

Query Key Factories and Invalidation

기능별로 쿼리 키를 만드는 함수를 한곳에 모으고, 키의 계층 구조를 이용해 관련 캐시를 한 번에 무효화하는 방식이다. 데이터를 바꾼 뒤 어떤 화면을 다시 불러올지 일관되게 정할 수 있다.

언제 쓰나: 변경(mutation)이 여러 목록·상세 캐시에 영향을 주는 앱에서 쓴다. 키를 문자열로 흩어 쓰면 오타와 누락으로 갱신이 빠진다.

구현 요령:

- const todoKeys = { all: ['todos'] as const, lists: () => [...todoKeys.all, 'list'] as const, list: (f) => [...todoKeys.lists(), { f }] as const, detail: (id) => [...todoKeys.all, 'detail', id] as const }
- 목록 전체 무효화: queryClient.invalidateQueries({ queryKey: todoKeys.lists() }) — 앞부분이 같은 키가 모두 대상이다
- 변경 응답에 새 엔티티가 담겨 오면 setQueryData로 상세 캐시를 바로 갱신한다
- 간단한 앱은 MutationCache의 전역 onSuccess에서 invalidateQueries()로 전부 무효화하는 방법도 있다(TkDodo)
- 웹소켓 이벤트를 받으면 해당 키만 invalidateQueries로 무효화해 실시간 갱신을 단순하게 만든다

주의할 점:

- onSettled에서 무효화 Promise를 반환하지 않으면 mutation이 재조회 완료 전에 끝난 것으로 보인다

출처:

- [Effective React Query Keys — TkDodo](https://tkdodo.eu/blog/effective-react-query-keys)
- [Query Invalidation — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation)
- [Automatic Query Invalidation after Mutations — TkDodo](https://tkdodo.eu/blog/automatic-query-invalidation-after-mutations)
- [Using WebSockets with React Query — TkDodo](https://tkdodo.eu/blog/using-web-sockets-with-react-query)

### 페이지네이션(이전 데이터 유지)

Paginated Queries (Keep Previous Data)

페이지 번호가 키에 들어가므로 페이지를 바꾸면 새 쿼리가 되어 화면이 로딩 상태로 깜빡인다. 새 데이터가 올 때까지 이전 페이지 데이터를 보여 주는 방식으로 이를 막는다.

언제 쓰나: 번호형 페이지네이션, 정렬·필터 변경처럼 키가 바뀌지만 화면 틀은 유지돼야 하는 목록에 쓴다.

구현 요령:

- useQuery({ queryKey: ['projects', page], queryFn, placeholderData: keepPreviousData })
- isPlaceholderData로 '이전 데이터를 보여 주는 중'임을 표시하고 다음 버튼을 잠시 막는다
- 다음 페이지를 미리 prefetch하면 넘길 때 바로 뜬다
- SWR은 페이지마다 useSWR을 쓰는 컴포넌트를 렌더링하는 방식으로 단순 페이지네이션을 만든다

주의할 점:

- 이전 데이터를 보여 주는 동안 사용자가 새 데이터로 착각하지 않게 흐림·진행 표시를 한다

출처:

- [Paginated / Lagged Queries — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/paginated-queries)
- [Pagination — SWR](https://swr.vercel.app/docs/pagination)

### 무한 스크롤과 커서 기반 페이지네이션

Infinite Queries with Cursor Pagination

서버가 다음 페이지를 가리키는 커서를 돌려주고, 클라이언트는 페이지 배열을 쌓아 이어 붙이는 방식이다. 오프셋 방식과 달리 중간에 항목이 추가·삭제돼도 중복·누락이 적다.

언제 쓰나: 피드, 채팅 기록, 검색 결과처럼 끝없이 이어지는 목록에 쓴다. 특정 페이지로 바로 가거나 푸터에 닿아야 하는 화면에서는 번호형 페이지나 '더 보기' 버튼이 낫다.

구현 요령:

- useInfiniteQuery({ queryKey: ['projects'], queryFn: ({ pageParam }) => fetchPage(pageParam), initialPageParam: 0, getNextPageParam: (last) => last.nextCursor })
- hasNextPage, fetchNextPage, isFetchingNextPage로 '더 보기' 상태를 구분한다
- 목록 끝의 감시 요소를 IntersectionObserver로 관찰해 보이면 fetchNextPage를 부른다
- maxPages로 메모리에 둘 페이지 수를 제한하고 getPreviousPageParam으로 양방향 로딩을 한다
- SWR: useSWRInfinite(getKey, fetcher) — getKey가 이전 페이지 데이터를 받아 다음 키를 만든다

주의할 점:

- 무한 쿼리를 다시 불러오면 모든 페이지를 처음부터 순서대로 다시 가져온다
- 스크린리더·키보드 사용자를 위해 APG feed 패턴(role=feed, aria-busy)이나 '더 보기' 버튼 대안을 둔다

출처:

- [Infinite Queries — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/infinite-queries)
- [Pagination (useSWRInfinite) — SWR](https://swr.vercel.app/docs/pagination)
- [IntersectionObserver — MDN](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver)
- [Feed Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/feed/)

### 프리페치

Prefetching

사용자가 곧 볼 데이터를 미리 가져와 캐시에 넣어 두는 기법이다. 링크 호버, 라우트 진입 직전, 다음 페이지처럼 다음 동작을 예측할 수 있는 지점에서 쓴다.

언제 쓰나: 다음 화면 이동이 예측 가능하고 데이터가 가벼울 때 쓴다. 모바일 데이터나 서버 부하를 생각해 모든 링크에 걸지 않는다.

구현 요령:

- 호버·포커스 시 미리 가져온다: onMouseEnter={() => queryClient.prefetchQuery({ queryKey, queryFn })}
- 최신 TanStack Query 문서는 prefetchQuery·ensureQueryData 대신 queryClient.query()를 쓰라고 안내한다(다음 메이저에서 제거 예정)
- 라우터 로더에서 미리 가져와 컴포넌트 렌더링과 요청을 병렬로 만든다(요청 워터폴 제거)
- 컴포넌트 안에서는 usePrefetchQuery로 하위 Suspense 쿼리를 먼저 시작한다
- 중요하지 않은 프리페치는 void로 실행하고 에러를 무시한다. 실제 화면에서 다시 시도된다

주의할 점:

- staleTime이 0이면 프리페치한 데이터도 마운트 순간 다시 요청된다. 프리페치에 쓰는 staleTime을 맞춘다
- 쓰이지 않은 프리페치 결과는 gcTime이 지나면 사라진다

출처:

- [Prefetching & Router Integration — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/prefetching)
- [Data Fetching Patterns in Single-Page Applications — martinfowler.com](https://martinfowler.com/articles/data-fetch-spa.html)

### 실시간 갱신 방식 선택: 폴링·SSE·WebSocket

Polling vs SSE vs WebSocket

서버 변경을 화면에 반영하는 세 가지 방법이다. 폴링은 일정 간격으로 다시 요청하고, SSE(EventSource)는 서버에서 클라이언트로 한 방향 스트림을 열며, WebSocket은 양방향 연결을 유지한다.

언제 쓰나: 몇 초 늦어도 되면 폴링이 가장 단순하다. 알림·진행률·AI 응답 스트리밍처럼 서버가 보내기만 하면 SSE가 맞다. 채팅·협업 편집처럼 양쪽이 자주 보내면 WebSocket을 쓴다.

구현 요령:

- 폴링: useQuery({ queryKey, queryFn, refetchInterval: 5000 }) — 탭이 숨겨지면 멈추게 둔다
- SSE: const es = new EventSource('/events'); es.addEventListener('ping', (e) => ...); 서버는 Content-Type: text/event-stream으로 응답
- WebSocket 메시지를 받으면 데이터를 직접 넣기보다 해당 쿼리 키를 무효화해 다시 가져오게 하면 단순하다
- SWR의 useSWRSubscription(key, subscribe)으로 실시간 소스를 캐시 키에 연결한다
- Page Visibility API로 탭이 보이지 않을 때 폴링·연결을 줄인다

주의할 점:

- SSE는 클라이언트에서 서버로 보낼 수 없다. 보내기는 일반 HTTP 요청으로 한다
- WebSocket은 재연결·하트비트·재연결 후 놓친 메시지 복구를 직접 처리해야 한다

출처:

- [Using server-sent events — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [WebSocket API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
- [Using WebSockets with React Query — TkDodo](https://tkdodo.eu/blog/using-web-sockets-with-react-query)
- [Subscription — SWR](https://swr.vercel.app/docs/subscription)
- [Page Visibility API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)

### 재시도와 지수 백오프

Retry with Exponential Backoff

일시적인 네트워크 오류는 잠시 뒤 다시 시도하되, 시도할 때마다 대기 시간을 늘려 서버에 부담을 주지 않는 방식이다.

언제 쓰나: 읽기 요청의 일시적 실패에 쓴다. 4xx처럼 다시 해도 결과가 같은 오류와, 두 번 실행되면 안 되는 쓰기 요청에는 재시도하지 않거나 멱등 키를 함께 쓴다.

구현 요령:

- TanStack Query 기본 retryDelay: attemptIndex => Math.min(1000 * 2 ** attemptIndex, 30000) — 1초에서 두 배씩, 최대 30초
- retry를 함수로 주어 상태 코드에 따라 멈춘다: retry: (count, err) => err.status >= 500 && count < 3
- 쓰기 요청(mutation)의 재시도는 서버가 같은 요청을 두 번 처리해도 안전한지 확인한 뒤에만 켠다
- 여러 클라이언트가 동시에 재시도하는 상황이면 대기 시간에 무작위 값(jitter)을 더한다

주의할 점:

- 재시도 동안 사용자는 로딩만 보게 된다. 재시도 중임을 알리거나 횟수를 줄인다
- 오프라인이면 재시도가 의미 없다. networkMode로 연결이 돌아올 때까지 멈추게 한다

출처:

- [Query Retries — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-retries)
- [Important Defaults — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)

### 요청 취소(AbortController)

Request Cancellation with AbortController

분류: AbortController, AbortSignal.timeout/any

더 이상 필요 없는 요청을 중단해 대역폭을 아끼고 늦은 응답이 화면을 덮어쓰지 않게 하는 방법이다. fetch에 AbortSignal을 넘기고 controller.abort()를 부른다.

언제 쓰나: 검색어를 바꿨을 때 이전 검색, 화면을 떠났을 때 진행 중인 요청, 업로드 취소 버튼에 쓴다.

구현 요령:

- const c = new AbortController(); fetch(url, { signal: c.signal }); c.abort()
- 취소되면 Promise가 이름이 AbortError인 DOMException으로 거부된다. 이 경우 오류 화면을 띄우지 않는다: if (err.name === 'AbortError') return
- 시간 제한: fetch(url, { signal: AbortSignal.timeout(5000) }), 여러 신호 합치기: AbortSignal.any([a, b])
- useEffect 정리 함수에서 abort하면 컴포넌트가 사라지거나 의존 값이 바뀔 때 이전 요청이 끊긴다
- TanStack Query는 queryFn에 signal을 넘겨 주므로 fetch에 전달만 하면 자동으로 취소된다

주의할 점:

- abort한 요청도 서버에서는 이미 처리됐을 수 있다. 쓰기 요청의 취소는 '결과를 무시'일 뿐이다
- 하나의 controller를 여러 요청이 공유하면 하나를 취소할 때 모두 끊긴다

출처:

- [AbortController — MDN](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- [Abortable fetch — Chrome for Developers](https://developer.chrome.com/blog/abortable-fetch)
- [Query Cancellation — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-cancellation)
- [AbortSignal.timeout() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static)

### 경쟁 조건 막기

Avoiding Race Conditions in Fetching

빠르게 연달아 보낸 요청의 응답이 보낸 순서와 다르게 도착하면, 오래된 응답이 최신 화면을 덮어쓴다. 마지막 요청의 결과만 반영하도록 막는 기법이다.

언제 쓰나: 검색 입력, 탭·필터 전환, 상세 화면의 id 변경처럼 같은 위치의 데이터를 빠르게 바꿔 요청하는 모든 곳에 쓴다.

구현 요령:

- useEffect 안에 ignore 플래그를 둔다: let ignore = false; fetchX().then(d => { if (!ignore) setData(d) }); return () => { ignore = true }
- AbortController로 이전 요청 자체를 끊는다
- 쿼리 라이브러리를 쓰면 키별로 캐시가 나뉘므로 늦은 응답이 다른 키의 화면을 덮지 않는다
- 요청마다 증가하는 id를 붙이고 응답 id가 최신일 때만 반영하는 방법도 있다

주의할 점:

- 디바운스만으로는 경쟁 조건이 사라지지 않는다. 느린 응답은 여전히 순서를 바꿀 수 있다

출처:

- [Synchronizing with Effects (Fetching data) — react.dev](https://react.dev/learn/synchronizing-with-effects)
- [You Might Not Need an Effect — react.dev](https://react.dev/learn/you-might-not-need-an-effect)
- [A Complete Guide to useEffect — overreacted](https://overreacted.io/a-complete-guide-to-useeffect/)

### 로딩·에러 상태 설계

Designing Loading and Error States

요청 상태를 isLoading·isError 같은 불리언 여러 개 대신 하나의 status 값으로 표현하고, 첫 로딩과 백그라운드 갱신, 첫 실패와 갱신 실패를 구분해 화면을 정하는 설계다.

언제 쓰나: 모든 비동기 화면에 쓴다. 특히 캐시된 데이터가 있는데 백그라운드 갱신이 실패했을 때 화면 전체를 에러로 바꿀지 판단해야 한다.

구현 요령:

- type State = { status: 'idle' } | { status: 'pending' } | { status: 'success', data: T } | { status: 'error', error: E } — 불가능한 조합을 타입으로 막는다
- TanStack Query는 데이터 상태(status: pending/error/success)와 요청 상태(fetchStatus: fetching/paused/idle)를 따로 준다
- 데이터가 있으면 먼저 그리고 에러는 배너로 알린다: if (data) return <List />; if (error) return <Error />; return <Spinner /> 순서를 의도적으로 정한다
- 공통 에러 알림은 QueryCache의 전역 onError에서 토스트로 처리하고, 백그라운드 갱신 실패만 알리도록 조건을 건다
- 오프라인에서 첫 요청은 pending이면서 paused일 수 있다. 스피너 대신 오프라인 안내를 보여 준다

주의할 점:

- isLoading만 보고 스피너를 띄우면 오프라인 대기와 실제 요청을 구분하지 못한다
- 캐시된 데이터가 있는데 재요청 실패로 전체 화면을 에러로 바꾸면 사용자는 보던 정보를 잃는다

출처:

- [Status Checks in React Query — TkDodo](https://tkdodo.eu/blog/status-checks-in-react-query)
- [React Query Error Handling — TkDodo](https://tkdodo.eu/blog/react-query-error-handling)
- [Network Mode — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/network-mode)
- [Stop using isLoading booleans — Kent C. Dodds](https://kentcdodds.com/blog/stop-using-isloading-booleans)

### Suspense 기반 데이터 페칭

Suspense-based Data Fetching

분류: React Suspense, React 19 use, TanStack Query useSuspenseQuery

데이터를 기다리는 컴포넌트가 렌더링을 잠시 멈추고, 가장 가까운 <Suspense>의 fallback이 대신 보이게 하는 방식이다. 로딩과 에러 처리를 컴포넌트 밖 경계로 옮겨, 컴포넌트는 데이터가 있다고 가정하고 쓸 수 있다.

언제 쓰나: 로딩 위치를 레이아웃 단위로 묶고 싶을 때, SSR 스트리밍과 함께 쓸 때 맞다. 조건부로 쿼리를 끄고 켜야 하는 경우에는 Suspense 쿼리가 맞지 않는다.

구현 요령:

- const { data } = useSuspenseQuery({ queryKey, queryFn }) — TypeScript에서 data가 항상 정의된다
- <ErrorBoundary fallback={...}><Suspense fallback={<Skeleton />}><Profile /></Suspense></ErrorBoundary>로 감싼다
- React 19: const data = use(promise) — 렌더링 밖에서 만든 Promise를 읽는다
- 키 변경으로 이미 보이던 화면이 fallback으로 바뀌는 것을 막으려면 변경을 startTransition으로 감싼다
- Suspense 경계를 형제로 나누면 독립적으로, 중첩하면 순서대로 드러난다

주의할 점:

- 한 컴포넌트 안에서 Suspense 쿼리를 차례로 쓰면 요청이 순차 워터폴이 된다. useSuspenseQueries나 프리페치로 병렬화한다
- 렌더링 중에 새 Promise를 만들면 매번 다시 멈춘다. 캐시된 Promise를 써야 한다

출처:

- [<Suspense> — react.dev](https://react.dev/reference/react/Suspense)
- [Suspense — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/suspense)
- [useTransition — react.dev](https://react.dev/reference/react/useTransition)

### 병렬 요청과 워터폴 제거

Parallel Data Fetching and Avoiding Waterfalls

부모가 데이터를 받은 뒤에야 자식이 요청을 시작하는 순차 요청(워터폴)을 피하고, 서로 의존하지 않는 요청을 동시에 시작하는 설계다. 전체 대기 시간이 가장 느린 요청 하나로 줄어든다.

언제 쓰나: 한 화면이 여러 API를 부를 때 항상 점검한다. 두 번째 요청이 첫 번째 결과(id 등)를 정말 필요로 하면 순차가 맞다.

구현 요령:

- 독립 요청은 Promise.all([fetchUser(id), fetchFriends(id)])로 동시에 시작한다
- 라우트 로더(React Router loader, TanStack Router loader)에서 화면 진입 전에 필요한 요청을 한꺼번에 시작한다
- Martin Fowler 사이트 글은 Asynchronous State Handler, Parallel Data Fetching, Fallback Markup, Code Splitting, Prefetching 다섯 패턴으로 정리한다
- Promise를 기다리지 않고 넘겨 하위 컴포넌트가 use()나 Await로 읽게 하면 덜 중요한 데이터는 나중에 스트리밍된다

주의할 점:

- 자식 컴포넌트마다 useEffect로 요청하면 트리 깊이만큼 워터폴이 생긴다

출처:

- [Data Fetching Patterns in Single-Page Applications — martinfowler.com](https://martinfowler.com/articles/data-fetch-spa.html)
- [Data Loading — React Router](https://reactrouter.com/start/framework/data-loading)
- [Data Loading — TanStack Router](https://tanstack.com/router/latest/docs/guide/data-loading)

### GraphQL 클라이언트 정규화 캐시

Normalized GraphQL Client Cache

분류: Apollo Client InMemoryCache, Relay, GraphQL Code Generator

GraphQL 응답 안의 객체를 타입과 id로 식별해 중첩 없는 조회 테이블에 저장하고, 필드는 참조로 바꾸는 캐시다. 한 쿼리에서 받은 사용자 정보가 바뀌면 그 사용자를 보여 주는 모든 쿼리 결과가 함께 바뀐다.

언제 쓰나: 같은 엔티티가 여러 쿼리에 겹쳐 나오는 GraphQL 앱에 쓴다. REST처럼 응답 형태가 엔드포인트마다 다르면 문서 캐시(쿼리 키 기반)가 단순하다.

구현 요령:

- Apollo InMemoryCache의 기본 캐시 ID는 __typename과 id(또는 _id)를 콜론으로 이은 값이다(예: Person:cGVv...)
- id가 없는 타입은 typePolicies의 keyFields로 식별 필드를 지정한다
- mutation 응답에 바뀐 필드와 id를 함께 요청하면 캐시가 자동으로 갱신된다
- GraphQL Code Generator로 스키마와 쿼리 문서에서 타입이 있는 훅·타입을 생성한다

주의할 점:

- id를 찾지 못한 객체는 부모 안에 그대로 저장돼 캐시가 완전히 평평하지 않다
- 목록에 새 항목이 추가되는 경우는 자동으로 반영되지 않아 cache.modify나 refetch가 필요하다

출처:

- [Caching in Apollo Client](https://www.apollographql.com/docs/react/caching/overview)
- [Configuring the Apollo Client cache](https://www.apollographql.com/docs/react/caching/cache-configuration)
- [GraphQL Code Generator](https://the-guild.dev/graphql/codegen)

### tRPC류 타입 공유 API

End-to-end Type Sharing (tRPC)

분류: tRPC

TypeScript 풀스택에서 서버 함수의 입력·출력 타입을 클라이언트가 그대로 추론해 쓰는 방식이다. 스키마 파일이나 코드 생성 단계 없이 API 계약이 어긋나면 빌드 단계에서 잡힌다.

언제 쓰나: 서버와 클라이언트가 같은 저장소(모노레포)에 있고 둘 다 TypeScript일 때 맞다. 외부에 공개하는 API나 다른 언어 클라이언트가 있으면 OpenAPI·GraphQL처럼 언어 중립적인 계약이 필요하다.

구현 요령:

- 서버에서 router({ getUser: publicProcedure.input(z.object({ id: z.string() })).query(...) })를 정의하고 AppRouter 타입만 export한다
- 클라이언트는 타입만 import해 trpc.getUser.useQuery({ id })처럼 자동완성과 타입 검사를 받는다
- 입력 검증은 zod 같은 스키마로 서버에서 한다. 클라이언트 타입은 검증을 대신하지 않는다
- TanStack Query 위에 얹혀 캐시·무효화 패턴을 그대로 쓴다

주의할 점:

- 서버 타입이 클라이언트 번들로 들어가지 않도록 타입 import(import type)만 쓴다
- 프론트·백엔드 배포가 분리되면 타입은 맞아도 실제 서버 버전이 다를 수 있다

출처:

- [tRPC Introduction](https://trpc.io/docs)
- [tRPC Concepts](https://trpc.io/docs/concepts)
- [Type-safe React Query — TkDodo](https://tkdodo.eu/blog/type-safe-react-query)


## 폼 (11개)

### 스키마 기반 검증(zod)

Schema-based Validation (Zod)

분류: Zod, Standard Schema, @hookform/resolvers

폼 데이터의 모양과 규칙을 스키마 하나로 정의하고, 같은 스키마로 클라이언트 검증·서버 검증·TypeScript 타입을 함께 얻는 방식이다. 규칙이 여러 곳에 흩어져 어긋나는 문제를 줄인다.

언제 쓰나: 필드가 많거나 필드 간 규칙(비밀번호 확인 일치)이 있는 폼, 서버와 검증 규칙을 나눠 쓰는 풀스택 앱에 쓴다. 필드 두세 개짜리 폼은 HTML 기본 검증으로 충분하다.

구현 요령:

- const Schema = z.object({ email: z.string().email(), age: z.number().min(18) }); type Form = z.infer<typeof Schema>
- throw 대신 결과 객체를 받는다: const r = Schema.safeParse(input); if (!r.success) r.error else r.data — 결과 타입이 discriminated union이다
- React Hook Form: useForm({ resolver: zodResolver(Schema) })
- 필드 간 규칙(비밀번호 확인 일치)은 refine으로 쓰고 오류를 특정 필드에 붙인다
- Standard Schema는 스키마 라이브러리 공통 인터페이스(~standard 속성)를 정의해, 이를 받는 도구가 라이브러리별 어댑터 없이 스키마를 받게 한다

주의할 점:

- 클라이언트 검증은 편의 기능이다. 같은 스키마로 서버에서 반드시 다시 검증한다
- 비동기 refine을 쓰면 parseAsync/safeParseAsync를 써야 한다

출처:

- [Zod Intro](https://zod.dev/)
- [Basic usage — Zod](https://zod.dev/basics)
- [react-hook-form/resolvers — GitHub](https://github.com/react-hook-form/resolvers)
- [Standard Schema](https://standardschema.dev/)

### 필드 단위 검증 시점

Validation Timing (onSubmit / onBlur / onChange)

오류를 언제 보여 줄지 정하는 설계다. 입력하는 도중에 오류를 띄우면 사용자를 방해하고, 제출할 때만 띄우면 늦다. 흔한 절충은 처음에는 blur나 submit 때 검사하고, 오류가 생긴 필드는 고칠 때마다 다시 검사하는 방식이다.

언제 쓰나: 모든 폼에 기본 정책을 정한다. 비밀번호 강도처럼 입력하며 보는 게 도움이 되는 필드만 onChange를 쓴다.

구현 요령:

- React Hook Form: mode(제출 전 검증 시점, 기본 onSubmit)와 reValidateMode(제출 후 재검증, 기본 onChange)를 나눠 정한다
- mode: 'onTouched'는 첫 blur 이후부터 change마다 검사한다
- CSS :user-invalid는 사용자가 상호작용한 뒤에만 맞는다. 페이지를 열자마자 빨간 테두리가 뜨는 :invalid의 문제를 피한다
- WCAG 3.2.2(On Input): 값을 입력했다고 예고 없이 화면 맥락을 바꾸지 않는다

주의할 점:

- 키 입력마다 오류 메시지를 live region으로 읽게 하면 스크린리더가 계속 끼어든다
- blur 검증에서 포커스를 강제로 되돌리면 키보드 사용자가 갇힌다

출처:

- [useForm — React Hook Form](https://react-hook-form.com/docs/useform)
- [:user-invalid — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-invalid)
- [Understanding SC 3.2.2 On Input — W3C](https://www.w3.org/WAI/WCAG22/Understanding/on-input.html)
- [Validating Input — W3C WAI Tutorials](https://www.w3.org/WAI/tutorials/forms/validation/)

### 서버 검증 오류를 필드에 연결

Mapping Server Validation Errors to Fields

서버가 돌려준 검증 오류(이메일 중복, 재고 부족)를 해당 입력 필드의 오류로 표시하고, 특정 필드에 속하지 않는 오류는 폼 전체 오류로 보여 주는 방식이다.

언제 쓰나: 클라이언트에서 미리 알 수 없는 규칙이 있는 모든 폼에 쓴다. 서버 응답 형식을 { field: message } 구조로 맞추면 연결이 쉬워진다.

구현 요령:

- React Hook Form: setError('email', { type: 'server', message: '이미 가입된 이메일입니다' }, { shouldFocus: true })
- 필드와 무관한 오류: setError('root.serverError', { type: '400' }) 후 errors.root?.serverError로 표시한다
- React 19 useActionState로 서버 액션이 돌려준 오류 객체를 상태로 받아 필드 옆에 그린다
- SvelteKit form actions는 fail 함수로 상태 코드(보통 400·422)와 오류·입력값 데이터를 함께 돌려준다
- 오류가 생기면 오류 요약으로 포커스를 옮기고 각 항목을 해당 필드로 링크한다

주의할 점:

- 서버 오류를 보여 줄 때 사용자가 입력한 값을 지우지 않는다(WCAG 3.3.7 Redundant Entry 취지)
- root 오류는 다음 제출 때 유지되지 않으므로 제출마다 다시 설정한다

출처:

- [setError — React Hook Form](https://react-hook-form.com/docs/useform/seterror)
- [useActionState — react.dev](https://react.dev/reference/react/useActionState)
- [Form actions — SvelteKit](https://svelte.dev/docs/kit/form-actions)
- [React Query and Forms — TkDodo](https://tkdodo.eu/blog/react-query-and-forms)

### 다단계 폼

Multi-step Forms

긴 입력을 여러 단계로 나눠 한 번에 볼 양을 줄이는 폼이다. 단계 사이에 값과 검증 상태를 유지하고, 뒤로 가기·새로고침·중간 저장을 처리하는 것이 구현의 핵심이다.

언제 쓰나: 가입·보험 신청·결제처럼 질문이 많은 흐름에 쓴다. GOV.UK는 한 페이지에 한 질문을 기본으로 권한다. 필드 몇 개뿐이면 한 페이지가 낫다.

구현 요령:

- 전체 데이터는 상위(스토어나 폼 상태)에 두고 단계 컴포넌트는 자기 필드만 다룬다
- 단계마다 스키마를 나눠 그 단계 필드만 검증하고 넘긴다
- 단계를 URL(/apply/step-2)이나 쿼리에 반영해 뒤로 가기와 새로고침에 대응한다
- 단계 표시는 '3단계 중 2단계'처럼 텍스트로 알리고, 단계 제목을 페이지 제목과 문서 제목(title)에 반영한다
- 단계 전환 규칙이 복잡하면 상태 머신이나 미디에이터로 '다음'의 의미를 한곳에 모은다

주의할 점:

- 사용자가 앞 단계로 돌아갔을 때 입력값이 사라지면 안 된다
- 단계가 바뀔 때 포커스를 새 단계 제목으로 옮기지 않으면 스크린리더 사용자는 바뀐 줄 모른다

출처:

- [Multi-page Forms — W3C WAI Tutorials](https://www.w3.org/WAI/tutorials/forms/multi-page/)
- [Question pages — GOV.UK Design System](https://design-system.service.gov.uk/patterns/question-pages/)
- [Mediator/Middleware Pattern (WizardMediator 예) — patterns.dev](https://www.patterns.dev/vanilla/mediator-pattern)

### 자동 저장과 초안 보존

Autosave and Draft Persistence

사용자가 입력을 멈추면 일정 시간 뒤 자동으로 저장하고, 페이지를 떠났다 돌아와도 작성 중인 내용을 복원하는 방식이다.

언제 쓰나: 긴 글·설정 편집·문서 편집기처럼 입력을 잃으면 손실이 큰 화면에 쓴다. 제출해야 효력이 생기는 폼(결제)에는 자동 저장 대신 초안 보존만 한다.

구현 요령:

- 입력을 디바운스해 저장한다: 마지막 입력 뒤 정한 시간이 지나면 mutation 실행
- 저장 상태를 '저장 중… / 저장됨 / 저장 실패, 다시 시도' 텍스트로 보여 주고 role="status" 영역에 둔다
- 이전 저장이 진행 중이면 새 저장을 큐에 넣거나 이전 것을 취소해 순서가 뒤집히지 않게 한다
- 서버 저장 전 초안은 localStorage에 두고, SvelteKit snapshot처럼 뒤로 가기 때 복원하는 기능을 쓴다
- 저장하지 않은 변경이 있으면 beforeunload로 이탈 경고를 띄운다

주의할 점:

- 두 기기에서 같은 문서를 자동 저장하면 덮어쓰기가 난다. 버전 번호로 충돌을 감지한다
- beforeunload 리스너를 항상 등록해 두면 bfcache에 들어가지 못한다. 변경이 있을 때만 등록한다

출처:

- [Snapshots — SvelteKit](https://svelte.dev/docs/kit/snapshots)
- [Window: beforeunload event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)
- [Back/forward cache — web.dev](https://web.dev/articles/bfcache)

### 파일 업로드: 드래그 앤 드롭과 진행률

File Upload with Drag-and-Drop and Progress

<input type="file">을 기본으로 두고 드래그 앤 드롭 영역, 미리보기, 업로드 진행률을 덧붙이는 구현이다. 드롭 영역은 키보드와 스크린리더로도 같은 일을 할 수 있어야 한다.

언제 쓰나: 이미지·문서 업로드가 있는 모든 화면에 쓴다. 파일이 크거나 망이 불안정하면 재개 가능한 업로드를 함께 검토한다.

구현 요령:

- 네이티브 input을 숨기지 말고 label로 꾸미거나 버튼으로 연결한다. accept와 multiple로 형식·개수를 제한한다
- 드롭 영역: dragover에서 e.preventDefault()로 드롭을 허용하고, drop에서 e.dataTransfer.files를 읽는다
- fetch는 업로드 진행률 이벤트가 없으므로 XMLHttpRequest의 xhr.upload.onprogress(e.loaded / e.total)를 쓴다
- 진행률은 <progress>나 role="progressbar"로 표시하고 완료·실패는 live region으로 알린다
- 취소 버튼은 xhr.abort()나 AbortController로 구현한다

주의할 점:

- 확장자·MIME 검사는 클라이언트에서 편의로만 한다. 서버에서 다시 검사한다
- 드래그만 가능한 업로드는 WCAG 2.5.7(드래그 동작)에 걸린다. 버튼으로 고르는 경로를 항상 둔다

예시:

- [File upload — GOV.UK Design System](https://design-system.service.gov.uk/components/file-upload/)

출처:

- [<input type="file"> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file)
- [File drag and drop — MDN](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API/File_drag_and_drop)
- [XMLHttpRequestEventTarget: progress event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event)
- [Understanding SC 2.5.7 Dragging Movements — W3C](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

### 재개 가능한 업로드

Resumable Uploads (tus)

분류: tus 프로토콜 1.0.x, Uppy

큰 파일을 조각으로 나눠 보내고, 끊기면 서버에 지금까지 받은 위치(offset)를 물어 이어서 보내는 방식이다. 모바일처럼 연결이 자주 끊기는 환경에서 처음부터 다시 올리는 일을 막는다.

언제 쓰나: 수십 MB 이상의 동영상·데이터 파일 업로드에 쓴다. 작은 이미지에는 일반 업로드로 충분하다.

구현 요령:

- tus 프로토콜: HEAD로 Upload-Offset을 조회하고 PATCH로 남은 바이트를 보낸다
- 브라우저에서는 Blob.slice(start, end)로 파일을 조각낸다
- Uppy 같은 업로더가 tus·재시도·진행률·드래그 앤 드롭 UI를 함께 제공한다
- 업로드 URL을 localStorage에 저장해 페이지를 새로 열어도 이어 올린다

주의할 점:

- 서버도 같은 프로토콜을 지원해야 한다. 클라이언트만으로는 재개할 수 없다

출처:

- [Resumable upload protocol 1.0.x — tus.io](https://tus.io/protocols/resumable-upload)
- [tus](https://tus.io/)
- [Uppy](https://uppy.io/)
- [Blob: slice() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Blob/slice)

### 접근성 있는 폼 오류 안내

Accessible Form Error Messaging

오류가 난 필드를 프로그램으로도 알 수 있게 표시하고(aria-invalid), 오류 문구를 그 필드와 연결하며(aria-describedby), 제출 실패 시 오류 요약으로 포커스를 옮기는 구현이다. 색만으로 오류를 알리지 않는다.

언제 쓰나: 검증이 있는 모든 폼에 쓴다. WCAG 3.3.1(오류 식별)의 기본 요구다.

구현 요령:

- <input id="email" aria-invalid="true" aria-describedby="email-error email-hint"> + <p id="email-error">이메일 형식이 아닙니다</p>
- 오류가 없을 때는 aria-invalid를 빼거나 false로 둔다. 입력 전부터 true로 두지 않는다
- 제출 실패 시 페이지 위에 오류 요약을 두고 포커스를 옮긴다. 각 항목은 해당 필드로 가는 링크이고 문구는 필드 옆 문구와 같게 쓴다(GOV.UK)
- React Hook Form의 shouldFocusError(기본 켜짐)로 첫 오류 필드에 포커스를 줄 수도 있다
- aria-errormessage도 있지만 지원이 고르지 않아 aria-describedby를 함께 쓰는 경우가 많다

주의할 점:

- 오류 문구를 placeholder에 넣으면 입력하는 순간 사라진다
- 입력마다 assertive live region으로 오류를 읽히면 사용자를 계속 방해한다

예시:

- [Error summary — GOV.UK Design System](https://design-system.service.gov.uk/components/error-summary/)
- [Error message — GOV.UK Design System](https://design-system.service.gov.uk/components/error-message/)

출처:

- [aria-invalid — MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid)
- [aria-describedby — MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-describedby)
- [aria-errormessage — MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-errormessage)
- [User Notification — W3C WAI Tutorials](https://www.w3.org/WAI/tutorials/forms/notifications/)
- [Understanding SC 3.3.1 Error Identification — W3C](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html)

### 동적 필드 배열

Dynamic Field Arrays

주소 여러 개, 상품 옵션 목록처럼 사용자가 행을 추가·삭제·재정렬하는 입력 묶음을 다루는 구현이다. 각 행에 안정적인 id가 있어야 삭제·순서 변경 때 입력값과 오류가 엉뚱한 행으로 옮겨 가지 않는다.

언제 쓰나: 반복되는 입력 그룹이 있는 폼에 쓴다.

구현 요령:

- React Hook Form: const { fields, append, remove, move } = useFieldArray({ control, name: 'items' }) — key는 field.id를 쓴다(index 금지)
- Angular Reactive Forms는 FormArray로 같은 구조를 만든다
- 행을 추가하면 새 행의 첫 입력에 포커스를, 삭제하면 이전 행이나 추가 버튼에 포커스를 둔다
- 각 행의 레이블에 순번을 넣어 '주소 2 우편번호'처럼 구분되게 한다

주의할 점:

- index를 key로 쓰면 중간 행을 지울 때 아래 행의 입력값이 위로 밀려 보인다

출처:

- [useFieldArray — React Hook Form](https://react-hook-form.com/docs/usefieldarray)
- [Reactive forms — Angular](https://angular.dev/guide/forms/reactive-forms)

### 점진적 향상 폼과 서버 액션

Progressively Enhanced Forms (Form Actions)

<form method="post">가 JavaScript 없이도 동작하게 만들고, JavaScript가 로드되면 페이지 새로고침 없는 제출·대기 표시·낙관적 반영을 덧붙이는 방식이다. 느린 망이나 스크립트 오류에서도 폼이 동작한다.

언제 쓰나: SvelteKit·Remix(React Router)·Next.js처럼 서버 액션을 지원하는 프레임워크에서 기본으로 쓴다. 완전히 클라이언트에서만 도는 앱에서는 적용 범위가 좁다.

구현 요령:

- SvelteKit: +page.server.js에 actions를 정의하고 <form method="POST" use:enhance>로 향상한다
- React Router: <Form method="post">와 route action을 쓰고, 대기 상태는 useNavigation()으로 읽어 표시한다
- React 19: <form action={serverAction}>과 useActionState, useFormStatus
- Conform은 같은 원칙을 Zod 스키마와 연결해 서버·클라이언트 검증을 함께 처리한다

주의할 점:

- 클라이언트 전용 검증에만 의존하면 JavaScript가 없을 때 검증이 사라진다. 서버 검증이 기본이다

출처:

- [Form actions — SvelteKit](https://svelte.dev/docs/kit/form-actions)
- [Progressive Enhancement — Remix](https://v2.remix.run/docs/discussion/progressive-enhancement/)
- [Pending UI — React Router](https://reactrouter.com/start/framework/pending-ui)
- [Conform](https://conform.guide/)

### 네이티브 제약 검증 API

Constraint Validation API

required, type="email", pattern, min/max 같은 HTML 속성으로 브라우저가 기본 검증을 하고, JavaScript의 checkValidity·setCustomValidity·validity로 이를 확장하는 방법이다. 라이브러리 없이도 기본 검증을 얻는다.

언제 쓰나: 간단한 폼, 라이브러리를 쓰기 어려운 환경, 서버 렌더링 폼의 첫 방어선으로 쓴다. 브라우저 기본 말풍선의 디자인과 문구를 바꾸기 어려우므로 novalidate를 주고 직접 표시하는 경우가 많다.

구현 요령:

- <input type="email" required minlength="5">
- input.setCustomValidity('비밀번호가 일치하지 않습니다')로 사용자 정의 오류를 넣고, 빈 문자열로 해제한다
- input.validity.valueMissing / typeMismatch 등으로 오류 종류를 구분해 문구를 고른다
- <form novalidate>로 기본 말풍선을 끄고 같은 API로 직접 오류를 그린다
- :user-invalid로 상호작용 이후에만 오류 스타일을 준다

주의할 점:

- 브라우저마다 기본 오류 문구와 표시 방식이 달라 일관된 경험을 만들기 어렵다

출처:

- [Using HTML form validation and the Constraint Validation API — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)
- [Client-side form validation — MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)


## 접근성 구현 (13개)

### 포커스 트랩과 포커스 복귀

Focus Trap and Focus Return

모달이 열려 있는 동안 Tab 키 포커스가 모달 밖으로 나가지 않게 가두고, 닫히면 모달을 연 요소로 포커스를 되돌리는 구현이다. 키보드·스크린리더 사용자가 보이지 않는 뒤쪽 페이지를 헤매지 않게 한다.

언제 쓰나: 모달 다이얼로그, 전체 화면 메뉴, 모달형 시트에 쓴다. 비모달 팝오버나 툴팁에는 가두지 않는다.

구현 요령:

- 네이티브 <dialog>를 showModal()로 열면 나머지 페이지가 inert가 되어 포커스가 자동으로 갇히고 Esc로 닫힌다
- 직접 구현할 때는 열기 전에 document.activeElement를 저장하고, 닫은 뒤 그 요소의 focus()를 부른다
- 열 때 첫 포커스는 보통 첫 번째 포커스 가능한 요소에 두되, 긴 내용이면 제목이나 본문 시작에 tabindex="-1"을 주고 포커스한다(APG)
- React Aria의 FocusScope(contain, restoreFocus, autoFocus)나 focus-trap 라이브러리를 쓰면 경계 사례를 처리해 준다
- 모달 바깥 형제 요소에 inert를 주는 방식이 Tab 순환을 직접 가로채는 방식보다 단순하다

주의할 점:

- 모달을 연 요소가 닫힐 때 사라졌다면(삭제 버튼 등) 다음 논리적 위치로 포커스를 보낸다
- 포커스를 가두면서 Esc 닫기를 빼먹으면 키보드 사용자가 빠져나갈 수 없다

예시:

- [Modal Dialog Example — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/)

출처:

- [Dialog (Modal) Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- [<dialog> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog)
- [FocusScope — React Aria](https://react-aria.adobe.com/FocusScope)
- [focus-trap — GitHub](https://github.com/focus-trap/focus-trap)

### roving tabindex와 aria-activedescendant

Roving tabindex and aria-activedescendant

탭 목록·툴바·메뉴·그리드처럼 여러 항목으로 된 복합 위젯을 Tab 한 번으로 들어가고 방향키로 항목을 옮기게 하는 두 가지 방법이다. roving tabindex는 실제 DOM 포커스를 옮기고, aria-activedescendant는 포커스를 컨테이너에 둔 채 '활성 항목'만 가리킨다.

언제 쓰나: 복합 위젯 전반에 쓴다. 콤보박스처럼 입력창에 포커스를 유지해야 하면 aria-activedescendant가 맞고, 그 밖에는 브라우저가 스크롤까지 처리해 주는 roving tabindex가 더 단순하다.

구현 요령:

- roving: 활성 항목만 tabindex="0", 나머지는 tabindex="-1". 방향키를 누르면 두 값을 바꾸고 새 항목의 focus()를 부른다
- activedescendant: 컨테이너에 tabindex="0"과 aria-activedescendant="option-3"을 주고, 활성 항목을 시각적으로 표시하고 scrollIntoView를 직접 부른다
- Home/End로 처음·끝 이동, 문자 입력으로 해당 글자 항목 이동(typeahead)을 함께 지원한다
- Floating UI의 useListNavigation, Ariakit Composite가 두 방식을 모두 구현해 준다

주의할 점:

- aria-activedescendant는 스크린리더 지원이 고르지 않다. React Aria 팀은 VoiceOver가 여러 상황에서 변경을 읽지 않는 문제를 보고했다
- tabindex 값을 0보다 크게 주지 않는다. 전체 탭 순서가 꼬인다

출처:

- [Developing a Keyboard Interface — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
- [Creating an accessible autocomplete experience — React Aria blog](https://react-aria.adobe.com/blog/building-a-combobox)
- [useListNavigation — Floating UI](https://floating-ui.com/docs/uselistnavigation)
- [tabindex — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex)

### 건너뛰기 링크

Skip Link

페이지 맨 처음 포커스 가능한 요소로 '본문으로 건너뛰기' 링크를 두어, 키보드 사용자가 매 페이지 반복되는 헤더·내비게이션을 Tab으로 일일이 지나지 않게 하는 구현이다. WCAG 2.4.1(반복 블록 건너뛰기)을 충족하는 대표 기법이다.

언제 쓰나: 반복 내비게이션이 있는 모든 사이트에 둔다.

구현 요령:

- <a class="skip-link" href="#main">본문으로 건너뛰기</a> … <main id="main" tabindex="-1">
- 평소에는 visually-hidden으로 숨기고 :focus 때 화면에 보이게 한다
- SPA에서는 링크 클릭 시 main에 프로그램으로 focus()를 줘야 다음 Tab이 본문에서 시작한다
- <main>, <nav> 같은 랜드마크도 함께 써서 스크린리더의 랜드마크 이동을 돕는다

주의할 점:

- display:none으로 숨기면 포커스도 받지 못한다. 시각적으로만 숨긴다

예시:

- [Skip link — GOV.UK Design System](https://design-system.service.gov.uk/components/skip-link/)

출처:

- [G1: Adding a link at the top of each page that goes directly to the main content — W3C](https://www.w3.org/WAI/WCAG22/Techniques/general/G1)
- [Understanding SC 2.4.1 Bypass Blocks — W3C](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html)
- [Keyboard focus — web.dev Learn Accessibility](https://web.dev/learn/accessibility/focus)

### live region으로 상태 알리기

Announcing Updates with Live Regions

화면 일부가 페이지 이동 없이 바뀔 때(검색 결과 수, 저장됨, 장바구니 추가) 스크린리더가 그 변화를 읽게 하는 구현이다. aria-live 영역의 내용이 바뀌면 보조 기술이 읽어 준다.

언제 쓰나: 토스트, 폼 제출 결과, 검색 결과 개수, 진행 상황처럼 포커스를 옮기지 않고 알려야 하는 상태 메시지에 쓴다(WCAG 4.1.3). 즉시 행동이 필요한 경고에만 assertive나 role="alert"를 쓴다.

구현 요령:

- 대부분은 aria-live="polite"(또는 role="status")를 쓴다. 사용자가 쉬는 틈에 읽는다
- 영역은 비어 있는 상태로 페이지에 먼저 두고, 나중에 내용을 넣는다. JavaScript로 영역을 만들었다면 setTimeout으로 다음 작업에서 내용을 바꾼다
- aria-atomic="true"를 주면 일부만 바뀌어도 영역 전체를 다시 읽는다
- role="status"와 aria-live="polite"를 함께 쓰면 브라우저·보조 기술 조합 간 호환성이 높다(Inclusive Components)
- 앱 전역에 하나의 알림 영역을 두고 announce(message) 함수로 쓰면 중복 영역을 막는다

주의할 점:

- 영역을 내용과 함께 한꺼번에 삽입하면 읽지 않는 조합이 있다
- assertive를 남용하면 사용자가 듣고 있던 내용을 끊는다

출처:

- [ARIA live regions — MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions)
- [Understanding SC 4.1.3 Status Messages — W3C](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [Notifications — Inclusive Components](https://inclusive-components.design/notifications/)
- [Alert Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/alert/)

### 시각적으로 숨기기(visually-hidden)

Visually Hidden Content

화면에는 보이지 않지만 스크린리더는 읽을 수 있게 요소를 숨기는 CSS 기법이다. 아이콘 버튼의 이름, 표의 보조 설명, 건너뛰기 링크에 쓴다.

언제 쓰나: 시각적 맥락이 대신 전달하는 정보를 보조 기술에게도 알려야 할 때 쓴다. 모두에게서 숨길 때는 hidden이나 display:none을, 보조 기술에서만 숨길 때는 aria-hidden="true"를 쓴다.

구현 요령:

- .visually-hidden { clip: rect(0 0 0 0); clip-path: inset(50%); height: 1px; overflow: hidden; position: absolute; white-space: nowrap; width: 1px; }
- 포커스 가능한 요소에 쓰면 포커스를 받을 때 보여야 한다: .visually-hidden:not(:focus):not(:active)
- 아이콘 버튼은 <button><svg aria-hidden="true" /><span class="visually-hidden">메뉴 열기</span></button>나 aria-label로 이름을 준다
- Radix의 VisuallyHidden처럼 디자인 시스템 유틸리티 컴포넌트로 만들어 둔다

주의할 점:

- clip 패턴은 RTL에서도 동작하지만 text-indent 음수 방식은 RTL에서 깨진다
- 숨긴 텍스트와 보이는 텍스트가 어긋나면 음성 입력 사용자가 보이는 이름으로 버튼을 부를 수 없다

출처:

- [How-to: Hide content — The A11Y Project](https://www.a11yproject.com/posts/how-to-hide-content/)
- [Inclusively Hidden — Scott O'Hara](https://www.scottohara.me/blog/2017/04/14/inclusively-hidden.html)
- [Accessible Icon Buttons — Sara Soueidan](https://www.sarasoueidan.com/blog/accessible-icon-buttons/)

### 모달 다이얼로그 구현

Modal Dialog Implementation

분류: HTML <dialog>, a11y-dialog

모달은 열려 있는 동안 뒤쪽 콘텐츠와 상호작용을 막는 창이다. 네이티브 <dialog>의 showModal()이 포커스 이동, 배경 inert, Esc 닫기, ::backdrop을 기본으로 제공하므로 직접 구현할 몫이 크게 줄었다.

언제 쓰나: 확인·입력처럼 사용자의 응답이 필요한 짧은 작업에 쓴다. 단순 정보 표시나 가벼운 선택은 팝오버나 비모달 패널이 덜 방해된다.

구현 요령:

- dialog.showModal()로 열고 dialog.close(value)로 닫는다. Esc로 닫히면 cancel 이벤트가 먼저 발생한다
- <form method="dialog">의 제출 버튼은 대화상자를 닫고 returnValue를 남긴다
- 제목을 aria-labelledby로 연결하고, 열린 뒤 포커스 위치를 내용에 맞게 정한다
- 열기 전 포커스 요소를 저장했다가 닫힐 때 되돌린다(dialog도 대부분 처리하지만 SPA 라우팅과 섞이면 확인한다)
- 배경 스크롤 잠금은 body에 overflow: hidden을 주는 식으로 따로 처리한다

주의할 점:

- open 속성을 직접 넣어 열면 비모달로 열린다. 모달은 showModal()로만 연다
- 모달 안에서 또 모달을 열면 포커스 복귀 순서를 스택으로 관리해야 한다

예시:

- [Modal Dialog Example — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/)
- [Building a dialog component — web.dev](https://web.dev/articles/building/a-dialog-component)

출처:

- [Dialog (Modal) Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- [<dialog> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog)
- [a11y-dialog](https://a11y-dialog.netlify.app/)

### 메뉴 버튼 구현

Menu Button Implementation

버튼을 누르면 동작 목록(메뉴)이 열리는 위젯이다. ARIA menu 역할은 데스크톱 앱 메뉴처럼 방향키로 움직이는 동작 목록을 위한 것이어서, 내비게이션 링크 목록에는 쓰지 않는다.

언제 쓰나: '편집·복제·삭제' 같은 동작 묶음에 쓴다. 사이트 내비게이션 드롭다운은 disclosure 패턴(버튼 + aria-expanded + 링크 목록)이 맞다.

구현 요령:

- 버튼: aria-haspopup="true"(또는 menu), aria-expanded, aria-controls="메뉴 id"
- Enter·Space·아래 방향키로 열고 첫 항목에 포커스한다. 위 방향키는 마지막 항목으로 연다(선택 사항)
- 메뉴 안: role="menu", 항목 role="menuitem", 방향키로 이동, Esc로 닫고 버튼으로 포커스를 돌린다
- Popover API(popover 속성)와 CSS anchor positioning으로 위치 지정과 바깥 클릭 닫기를 브라우저에 맡길 수 있다

주의할 점:

- menu 역할을 붙이면 스크린리더가 읽기 모드를 바꾼다. 링크 목록에 쓰면 오히려 쓰기 어려워진다(Inclusive Components)

예시:

- [Actions Menu Button Example — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-actions/)

출처:

- [Menu Button Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/)
- [Disclosure (Show/Hide) Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)
- [Menus & Menu Buttons — Inclusive Components](https://inclusive-components.design/menus-menu-buttons/)
- [Popover API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)
- [Using CSS anchor positioning — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Using)

### 콤보박스(자동완성 입력) 구현

Combobox Implementation

입력창과 추천 목록이 결합된 위젯이다. 입력창이 DOM 포커스를 계속 갖고, 목록의 활성 항목은 aria-activedescendant로 가리킨다. 키보드·스크린리더·모바일에서 모두 동작하게 만들기가 가장 어려운 위젯 중 하나다.

언제 쓰나: 검색 자동완성, 주소·태그 입력, 긴 옵션 목록에서 고르기에 쓴다. 옵션이 몇 개뿐이면 네이티브 <select>가, 단순 제안이면 <datalist>가 낫다.

구현 요령:

- 입력: role="combobox", aria-expanded, aria-controls="listbox id", aria-autocomplete="list", aria-activedescendant
- 목록: role="listbox"와 role="option", 선택 항목에 aria-selected
- 아래 방향키로 목록을 열고 이동, Enter로 선택, Esc로 닫기(다시 누르면 입력 지우기)
- 결과 개수 변경은 live region으로 알린다("결과 5개")
- Downshift, React Aria useComboBox, Ariakit처럼 검증된 헤드리스 구현을 먼저 검토한다

주의할 점:

- 모바일 스크린리더와 VoiceOver에서 aria-activedescendant 읽기가 불안정하다. 실제 기기로 확인한다
- 입력할 때마다 포커스를 목록으로 옮기면 사용자가 계속 입력할 수 없다

예시:

- [Editable Combobox With List Autocomplete — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list/)

출처:

- [Combobox Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
- [useComboBox — React Aria](https://react-aria.adobe.com/ComboBox/useComboBox)
- [Creating an accessible autocomplete experience — React Aria blog](https://react-aria.adobe.com/blog/building-a-combobox)
- [<datalist> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

### 탭 구현

Tabs Implementation

탭 목록에서 하나를 고르면 해당 패널만 보이는 위젯이다. Tab 키로 탭 목록에 들어가 방향키로 탭을 옮기고, 다시 Tab을 누르면 패널로 이동한다.

언제 쓰나: 같은 수준의 내용을 전환해 보여 줄 때 쓴다. 순서대로 읽어야 하는 단계나 다른 페이지로의 이동이라면 탭이 아니라 단계 표시나 내비게이션이다.

구현 요령:

- role="tablist" > role="tab"(aria-selected, aria-controls) + role="tabpanel"(aria-labelledby)
- 선택된 탭만 tabindex="0", 나머지는 "-1"로 두는 roving tabindex를 쓴다
- 패널을 지연 없이 보여 줄 수 있으면 포커스만으로 활성화(자동), 패널 로딩이 느리면 Enter·Space로 활성화(수동)한다(APG)
- JavaScript 없이도 내용이 보이도록 링크+섹션 마크업에서 시작해 탭으로 향상하는 방식도 있다(web.dev, Inclusive Components)

주의할 점:

- 탭을 URL과 연결하지 않으면 새로고침하거나 링크를 공유할 때 첫 탭으로 돌아간다

예시:

- [Tabs with Automatic Activation — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-automatic/)
- [Building a Tabs component — web.dev](https://web.dev/articles/building/a-tabs-component)

출처:

- [Tabs Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
- [Tabbed Interfaces — Inclusive Components](https://inclusive-components.design/tabbed-interfaces/)

### inert로 영역 비활성화

Disabling Regions with inert

분류: HTML inert 전역 속성

inert 속성을 준 요소와 그 안의 모든 요소는 포커스·클릭을 받지 않고 접근성 트리에서도 빠진다. 모달 뒤 배경, 닫힌 서랍 메뉴, 캐러셀의 보이지 않는 슬라이드를 한 줄로 막을 수 있다.

언제 쓰나: 화면에는 남아 있지만 지금은 상호작용하면 안 되는 영역에 쓴다. 완전히 숨기는 경우에는 hidden을 쓴다.

구현 요령:

- <main inert>…</main> 또는 element.inert = true
- 직접 만든 모달·사이드 내비가 열리면 형제 영역에 inert를 주고, 닫을 때 제거한다
- showModal()로 연 <dialog>는 나머지 페이지를 자동으로 inert로 만든다
- inert 영역은 흐리게 표시해 비활성임을 눈으로도 알 수 있게 한다

주의할 점:

- inert는 시각적 표시를 하지 않는다. 사용자가 클릭이 안 되는 이유를 모르게 된다

출처:

- [inert — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert)
- [The inert attribute — web.dev](https://web.dev/articles/inert)

### 포커스 표시 스타일

Focus Indicator Styling

분류: :focus-visible, WCAG 2.2 SC 2.4.11·2.4.13

키보드 포커스 위치를 분명하게 보이게 하는 스타일이다. :focus-visible을 쓰면 마우스 클릭 때는 링을 숨기고 키보드 탐색 때만 보여 줄 수 있어, 디자인 때문에 outline: none을 쓰는 일을 막는다.

언제 쓰나: 모든 상호작용 요소에 적용한다. WCAG 2.4.7(포커스 표시)은 AA 필수이고, 2.4.11은 포커스된 요소가 고정 헤더 등에 완전히 가려지지 않을 것을 요구한다.

구현 요령:

- :focus-visible { outline: 2px solid var(--focus-color); outline-offset: 2px; }
- outline은 레이아웃을 밀지 않고 Windows 고대비 모드에서도 보인다. box-shadow만 쓰면 고대비 모드에서 사라진다
- 배경과 요소 양쪽에 대비가 나오도록 두 겹(밝은 색 + 어두운 색) 링을 쓰기도 한다
- 고정 헤더가 있으면 scroll-padding-top으로 포커스된 요소가 가려지지 않게 한다(WCAG 기법 C43)
- 포커스 링 색과 두께를 디자인 토큰으로 정해 컴포넌트마다 다르지 않게 한다

주의할 점:

- *:focus { outline: none }을 전역에 두면 키보드 사용자는 위치를 잃는다
- WCAG 2.4.13(Focus Appearance, AAA)은 2 CSS 픽셀 둘레 이상의 면적과 대비를 요구한다

출처:

- [:focus-visible — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:focus-visible)
- [A guide to designing accessible, WCAG-conformant focus indicators — Sara Soueidan](https://www.sarasoueidan.com/blog/focus-indicators/)
- [Understanding SC 2.4.7 Focus Visible — W3C](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
- [Understanding SC 2.4.11 Focus Not Obscured (Minimum) — W3C](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)

### 키보드 단축키 설계

Keyboard Shortcut Design

자주 쓰는 동작을 키 조합으로 실행하게 하는 구현이다. 전문 사용자의 속도를 높이지만, 한 글자 단축키는 음성 입력 사용자가 말한 단어를 키 입력으로 바꿀 때 오작동을 일으킬 수 있다.

언제 쓰나: 편집기·대시보드·메일처럼 반복 작업이 많은 앱에 쓴다. 한 글자(수정 키 없는) 단축키를 쓰면 끄거나 바꾸거나, 해당 요소에 포커스가 있을 때만 동작하게 해야 한다(WCAG 2.1.4).

구현 요령:

- 입력 요소(input, textarea, contenteditable)에 포커스가 있으면 전역 단축키를 무시한다
- e.key로 문자를 판별하고(키보드 배열 반영), 위치가 중요한 단축키(게임 WASD)만 e.code를 쓴다
- Mac은 metaKey, 그 밖은 ctrlKey를 쓰는 방식으로 플랫폼을 맞춘다: if ((e.metaKey || e.ctrlKey) && e.key === 'k')
- 단축키 목록을 ? 키나 도움말 메뉴로 보여 주고, 버튼 툴팁에 단축키를 함께 표기한다
- 브라우저·스크린리더 기본 단축키와 겹치지 않는지 확인한다

주의할 점:

- 한 글자 단축키를 끌 방법이 없으면 WCAG 2.1.4 위반이다
- preventDefault를 남용하면 브라우저 기본 기능(찾기, 새 탭)이 막힌다

출처:

- [Understanding SC 2.1.4 Character Key Shortcuts — W3C](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)
- [KeyboardEvent: key — MDN](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key)
- [Developing a Keyboard Interface — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)

### 아코디언·디스클로저 구현

Accordion and Disclosure Implementation

버튼으로 내용 영역을 펼치고 접는 위젯이다. 가장 단순한 형태는 버튼에 aria-expanded를 주고 연결된 영역을 보이거나 숨기는 것이며, 네이티브 <details>/<summary>로도 만들 수 있다.

언제 쓰나: FAQ, 긴 설정 화면, 내비게이션 하위 메뉴처럼 일부만 펼쳐 보는 내용에 쓴다. 핵심 정보를 접어 두면 사용자가 놓치므로 중요한 내용은 펼쳐 둔다.

구현 요령:

- <h3><button aria-expanded="false" aria-controls="sect1">배송 정보</button></h3><div id="sect1" hidden>…</div>
- 제목 요소 안에 버튼을 둬서 스크린리더의 제목 탐색으로도 찾을 수 있게 한다
- 머리글 버튼은 Enter·Space로 펼치고 접는다(APG)
- 펼침 애니메이션은 prefers-reduced-motion을 확인한다

주의할 점:

- div에 클릭 핸들러만 달면 키보드로 열 수 없다. 반드시 button을 쓴다

출처:

- [Accordion Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/)
- [Disclosure (Show/Hide) Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)


## 스타일링 구조 (8개)

### CSS 변수 디자인 토큰

Design Tokens as CSS Custom Properties

색·간격·글꼴 크기 같은 디자인 결정을 CSS 사용자 정의 속성(--color-primary)으로 정의하고, 컴포넌트는 변수만 참조하게 하는 구조다. 테마 전환이나 브랜드 변경 때 변수 값만 바꾸면 된다.

언제 쓰나: 디자인 시스템이 있는 모든 프로젝트의 기본이다. 값이 한 곳에서만 쓰이면 토큰으로 만들 필요는 없다.

구현 요령:

- 원시 토큰과 의미 토큰을 나눈다: --blue-600: #…; --color-action: var(--blue-600);
- :root에 기본값을, [data-theme="dark"]나 미디어 쿼리에 다크 값을 다시 정의한다
- var(--space-4, 16px)처럼 대체값을 줄 수 있다. 타입이 필요하면 @property로 문법과 초깃값을 선언한다
- JavaScript에서 element.style.setProperty('--x', value)로 동적 값을 넘기면 React 리렌더링 없이 스타일이 바뀐다
- Tailwind v4는 @theme 안의 변수(--color-mint-500)가 bg-mint-500 같은 유틸리티를 만든다

주의할 점:

- 사용자 정의 속성은 상속된다. 컴포넌트 안에서 같은 이름을 재정의하면 하위 전체에 영향을 준다
- 잘못된 값은 선언 시점이 아니라 사용 시점에 무효가 되어 디버깅이 어렵다

출처:

- [Using CSS custom properties — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)
- [How to use CSS variables with React — Josh W. Comeau](https://www.joshwcomeau.com/css/css-variables-for-react-devs/)
- [Theme variables — Tailwind CSS](https://tailwindcss.com/docs/theme)

### @layer로 캐스케이드 관리

Managing the Cascade with @layer

분류: CSS Cascade Layers

CSS 규칙을 이름 있는 레이어로 묶고 레이어 순서로 우선순위를 정하는 기능이다. 선택자 특이도 싸움 대신 '리셋 < 서드파티 < 컴포넌트 < 유틸리티' 같은 순서를 명시한다.

언제 쓰나: 리셋·디자인 시스템·서드파티 CSS·앱 스타일이 섞여 !important와 긴 선택자가 늘어난 프로젝트에 쓴다.

구현 요령:

- 맨 위에서 순서를 선언한다: @layer reset, vendor, components, utilities;
- 서드파티 CSS를 레이어에 넣는다: @import url('lib.css') layer(vendor);
- 레이어 밖(unlayered) 스타일은 모든 레이어보다 우선한다. 점진 도입할 때 기존 CSS를 그대로 두고 새 코드만 레이어에 넣을 수 있다
- Tailwind도 직접 쓴 컴포넌트 클래스를 @layer components에 넣으면 유틸리티 클래스로 덮어쓸 수 있다고 안내한다

주의할 점:

- !important는 레이어 순서를 뒤집는다. 앞쪽 레이어의 !important가 뒤쪽 레이어보다 우선한다
- Shadow DOM 안의 레이어는 바깥 문서의 레이어 순서와 섞이지 않는다

출처:

- [@layer — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer)
- [Cascade layers are coming to your browser — Chrome for Developers](https://developer.chrome.com/blog/cascade-layers)
- [Styling with utility classes — Tailwind CSS](https://tailwindcss.com/docs/styling-with-utility-classes)

### 유틸리티 퍼스트 CSS

Utility-first CSS

분류: Tailwind CSS

flex, pt-4, text-center처럼 한 가지 일만 하는 클래스를 마크업에 조합해 스타일을 입히는 방식이다. 클래스 이름 짓기와 CSS 파일 이동이 줄고, 미리 정한 값(디자인 토큰) 안에서만 고르게 된다.

언제 쓰나: 컴포넌트 단위로 개발하는 프로젝트, 디자인 토큰이 정해진 팀에 맞다. 마크업이 길어지므로 반복되는 조합은 컴포넌트나 variant 함수로 묶는다.

구현 요령:

- 상태와 반응형은 접두어로: hover:bg-sky-700 md:flex dark:bg-black
- Tailwind는 쓰인 클래스만 CSS로 생성해 CSS 크기가 기능 수에 비례해 늘지 않는다
- 반복 조합은 컴포넌트로 추출한다. @apply는 최소한으로 쓴다
- 인라인 스타일과 달리 제약된 값, hover·미디어 쿼리 지원, 클래스 재사용이 가능하다(Tailwind 문서의 비교)

주의할 점:

- 클래스 이름을 문자열 조합으로 동적으로 만들면(`bg-${color}-500`) 빌드 도구가 찾지 못해 CSS가 생성되지 않는다
- 같은 속성을 다루는 클래스가 충돌하면 클래스 순서가 아니라 CSS 정의 순서가 결과를 정한다

출처:

- [Styling with utility classes — Tailwind CSS](https://tailwindcss.com/docs/styling-with-utility-classes)

### CSS Modules

CSS Modules

분류: CSS Modules(ICSS)

CSS 파일의 클래스 이름이 기본으로 그 파일 안에만 적용되도록 빌드 도구가 고유 이름으로 바꿔 주는 방식이다. 일반 CSS 문법을 그대로 쓰면서 전역 이름 충돌을 피한다.

언제 쓰나: 기존 CSS 지식을 살리면서 컴포넌트 단위로 스타일을 나누고 싶을 때 쓴다. Vite·Next.js 등이 .module.css를 기본 지원한다.

구현 요령:

- import styles from './Button.module.css'; <button className={styles.primary}>
- 다른 클래스의 스타일을 가져올 때 composes: base from './base.module.css';
- 동적 값은 CSS 변수로 넘긴다: style={{ '--progress': `${p}%` }}
- 전역 스타일이 필요하면 :global(.class)로 명시한다

주의할 점:

- 클래스 이름이 해시로 바뀌므로 테스트나 외부 스크립트에서 클래스 이름으로 요소를 찾지 않는다

출처:

- [css-modules/css-modules — GitHub](https://github.com/css-modules/css-modules)

### 런타임 CSS-in-JS와 제로 런타임 CSS-in-JS

Runtime vs Zero-runtime CSS-in-JS

분류: styled-components, vanilla-extract, StyleX, Panda CSS. React 18 useInsertionEffect

JavaScript 안에서 스타일을 정의하는 방식은 두 갈래다. styled-components 같은 런타임 방식은 브라우저에서 스타일을 계산해 <style>을 삽입하고, vanilla-extract·StyleX·Panda 같은 제로 런타임 방식은 빌드할 때 정적 CSS 파일을 뽑아 낸다.

언제 쓰나: 새 프로젝트, 특히 React Server Components나 스트리밍 SSR을 쓰면 제로 런타임을 먼저 검토한다. 이미 런타임 라이브러리를 쓰는 앱은 성능 문제가 측정될 때 옮긴다.

구현 요령:

- 런타임: const Button = styled.button`color: ${p => p.primary ? 'white' : 'black'}`
- vanilla-extract: styles.css.ts에 style({...})를 쓰고 빌드 시 CSS 파일과 클래스 이름이 만들어진다. createTheme으로 타입 있는 토큰 계약을 만든다
- StyleX: stylex.create({...})를 컴파일러가 아토믹 CSS로 바꾼다. 같은 속성은 마지막에 적용한 스타일이 적용된다
- React 팀은 정적 스타일은 추출한 <link> 스타일시트로, 동적 값은 인라인 스타일로 처리하는 방식을 선호한다고 밝혔다

주의할 점:

- 런타임 방식은 렌더링 중 스타일 삽입 비용이 있고, React 18에서는 useInsertionEffect 같은 별도 처리가 필요해졌다
- 제로 런타임은 렌더링 중 props에 따라 임의 CSS를 만들 수 없다. variant나 CSS 변수로 표현해야 한다

출처:

- [Library Upgrade Guide: <style> (most CSS-in-JS libs) — reactwg/react-18](https://github.com/reactwg/react-18/discussions/110)
- [The Basics — styled-components](https://styled-components.com/docs/basics)
- [vanilla-extract](https://vanilla-extract.style/)
- [Introduction — StyleX](https://stylexjs.com/docs/learn/)
- [Why Panda — Panda CSS](https://panda-css.com/docs/get-started/why-panda)
- [Demystifying styled-components — Josh W. Comeau](https://www.joshwcomeau.com/react/demystifying-styled-components/)

### 깜빡임 없는 테마 전환

Flicker-free Theme Switching (Dark Mode)

저장된 테마 선택이나 OS 설정에 맞춰 첫 화면부터 올바른 색으로 그리는 구현이다. SSR·정적 생성 페이지는 HTML이 미리 만들어지므로, 클라이언트 JavaScript에서 테마를 적용하면 잠깐 잘못된 색이 보인다.

언제 쓰나: 다크 모드를 지원하는 모든 사이트에 쓴다. OS 설정만 따르고 토글이 없으면 CSS 미디어 쿼리만으로 충분하다.

구현 요령:

- <head>에 차단형 인라인 스크립트를 두어 본문을 그리기 전에 html에 클래스·data-theme을 정한다: localStorage.theme === 'dark' || (!('theme' in localStorage) && matchMedia('(prefers-color-scheme: dark)').matches)
- 색은 CSS 변수로 정의하고 [data-theme="dark"]에서 값만 바꾼다
- color-scheme: light dark를 선언하면 스크롤바·폼 컨트롤 같은 브라우저 UI도 테마를 따른다
- Tailwind v4: @custom-variant dark (&:where([data-theme=dark], [data-theme=dark] *));
- next-themes는 이 과정을 감싸고, 스크립트가 바꾸는 <html>에 suppressHydrationWarning을 붙이라고 안내한다

주의할 점:

- 토글 버튼의 현재 상태도 서버는 모른다. 테마가 정해지기 전에는 토글을 그리지 않거나 CSS로 상태를 보여 준다(Josh Comeau)
- light/dark/system 세 가지 선택지를 두고 system일 때 OS 변경을 구독해야 한다

예시:

- [Building a theme switch component — web.dev](https://web.dev/articles/building/a-theme-switch-component)

출처:

- [The Quest for the Perfect Dark Mode — Josh W. Comeau](https://www.joshwcomeau.com/react/dark-mode/)
- [Dark mode — Tailwind CSS](https://tailwindcss.com/docs/dark-mode)
- [pacocoursey/next-themes — GitHub](https://github.com/pacocoursey/next-themes)
- [color-scheme — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme)
- [prefers-color-scheme — web.dev](https://web.dev/articles/prefers-color-scheme)

### 컨테이너 쿼리 컴포넌트

Container Query Components

분류: CSS container size·style queries

뷰포트가 아니라 컴포넌트를 담은 부모의 크기에 따라 레이아웃을 바꾸는 CSS 기능이다. 같은 카드 컴포넌트가 사이드바에서는 세로로, 본문에서는 가로로 배치되도록 컴포넌트 스스로 반응한다.

언제 쓰나: 여러 위치에 들어가는 재사용 컴포넌트(카드, 위젯, 대시보드 패널)에 쓴다. 페이지 전체 레이아웃 전환은 미디어 쿼리가 여전히 맞다.

구현 요령:

- .card-wrap { container-type: inline-size; container-name: card; }
- @container card (min-width: 400px) { .card { display: grid; grid-template-columns: 1fr 2fr; } }
- 컨테이너 단위(cqi 등)로 글자·간격을 컨테이너 크기에 비례시킨다
- style() 컨테이너 쿼리로 부모의 사용자 정의 속성 값에 따라 스타일을 바꾼다(지원 확인 필요)

주의할 점:

- 컨테이너로 지정한 요소는 크기 격리(containment)가 걸려, 자식 내용으로 크기를 정할 수 없다(inline-size는 가로만)
- 컴포넌트가 자기 자신을 쿼리할 수는 없다. 감싸는 요소가 필요하다

출처:

- [Using container size and style queries — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_size_and_style_queries)

### 논리 속성과 RTL

Logical Properties and RTL Support

margin-left 같은 물리 방향 대신 margin-inline-start처럼 글 쓰는 방향 기준 속성을 써서, 아랍어·히브리어 같은 RTL 언어나 세로쓰기에서 레이아웃이 자동으로 뒤집히게 하는 방식이다.

언제 쓰나: 다국어 서비스, 특히 RTL 언어를 지원할 계획이 있으면 처음부터 쓴다. 지원 계획이 없어도 새 코드에 써 두면 나중 비용이 줄어든다.

구현 요령:

- margin-inline-start, padding-block, inset-inline-end, border-start-start-radius처럼 쓴다
- <html dir="rtl" lang="ar">로 방향을 정하고, 사용자 입력 텍스트는 dir="auto"로 방향을 자동 판정한다
- 방향이 있는 아이콘(화살표, 뒤로 가기)은 [dir="rtl"]에서 뒤집고, 시계·재생 아이콘은 뒤집지 않는다
- Flexbox와 Grid는 이미 논리 방향을 따른다

주의할 점:

- transform: translateX 같은 값은 논리 속성이 없어 직접 뒤집어야 한다

출처:

- [CSS logical properties and values — MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
- [dir — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)


## 라우팅·내비게이션 (8개)

### 중첩 라우트와 레이아웃

Nested Routes and Layouts

분류: React Router, Vue Router, Next.js App Router, SvelteKit

URL 경로 구조를 화면 구조에 대응시켜, 부모 라우트가 공통 레이아웃을 그리고 자식 라우트가 그 안의 빈자리(Outlet)를 채우는 방식이다. 하위 페이지를 이동해도 공통 레이아웃은 다시 그려지지 않는다.

언제 쓰나: 대시보드·설정처럼 사이드바나 탭을 공유하는 화면 묶음에 쓴다.

구현 요령:

- React Router: 부모 컴포넌트가 <Outlet />을 렌더링하고 자식 라우트가 그 자리에 그려진다
- Vue Router: routes에 children을 두고 부모 템플릿에 <RouterView />
- Next.js App Router: 폴더마다 layout.js를 두면 하위 page를 children으로 감싼다. 레이아웃은 이동 시 다시 렌더링되지 않는다
- SvelteKit: +layout.svelte가 하위 +page.svelte를 감싼다
- 라우트마다 로더·에러 경계를 붙이면 데이터와 오류도 화면 구조를 따라 나뉜다

주의할 점:

- Next.js 레이아웃은 이동 시 다시 렌더링되지 않으므로 레이아웃 안에서 현재 경로를 읽으면 오래된 값이 된다. usePathname을 쓰는 클라이언트 컴포넌트로 분리한다

출처:

- [Routing — React Router](https://reactrouter.com/start/framework/routing)
- [Nested Routes — Vue Router](https://router.vuejs.org/guide/essentials/nested-routes.html)
- [layout.js — Next.js](https://nextjs.org/docs/app/api-reference/file-conventions/layout)
- [Routing — SvelteKit](https://svelte.dev/docs/kit/routing)

### 라우트 단위 코드 분할과 로더

Route-based Code Splitting and Loaders

라우트마다 코드를 별도 청크로 나누고, 화면에 들어가기 전에 그 라우트의 코드와 데이터를 동시에 불러오는 방식이다. 첫 로딩을 가볍게 하면서 이동할 때 코드 로딩과 데이터 요청이 순차로 일어나지 않게 한다.

언제 쓰나: 라우트가 여러 개인 SPA라면 기본으로 쓴다. 아주 작은 앱에서는 청크를 나누는 이득이 적다.

구현 요령:

- React: const Settings = lazy(() => import('./Settings'))를 <Suspense>로 감싼다
- TanStack Router: autoCodeSplitting: true로 라우트 파일을 자동 분할하거나, .lazy.tsx 파일로 나눈다. 로더처럼 즉시 필요한 설정은 분할하지 않는다
- React Router 프레임워크 모드: 라우트 모듈의 loader가 렌더링 전에 실행되고 컴포넌트는 useLoaderData로 읽는다
- Vue: defineAsyncComponent(() => import('./Comp.vue')), Angular: @defer (on viewport) { <large-cmp /> }
- 링크 호버·뷰포트 진입 때 다음 라우트의 청크와 데이터를 프리페치한다

주의할 점:

- 컴포넌트 안에서 데이터를 요청하면 '코드 로딩 → 렌더링 → 요청' 워터폴이 생긴다. 요청은 로더로 올린다

출처:

- [Code Splitting — TanStack Router](https://tanstack.com/router/latest/docs/guide/code-splitting)
- [Data Loading — React Router](https://reactrouter.com/start/framework/data-loading)
- [Async Components — Vue.js](https://vuejs.org/guide/components/async.html)
- [Deferred loading with @defer — Angular](https://angular.dev/guide/templates/defer)

### 병렬 라우트

Parallel Routes

분류: Next.js App Router

한 레이아웃 안에서 여러 페이지를 동시에, 독립적으로 렌더링하는 라우팅 방식이다. 대시보드의 '팀' 영역과 '분석' 영역이 각자 로딩·에러 상태와 하위 이동을 가진다.

언제 쓰나: 대시보드, 분할 화면, 조건에 따라 다른 영역을 보여 주는 레이아웃에 쓴다. 영역이 독립적으로 이동하지 않는다면 일반 컴포넌트 배치로 충분하다.

구현 요령:

- Next.js: @team, @analytics 같은 @폴더가 슬롯이 되고, 부모 layout이 슬롯을 props로 받는다: export default function Layout({ children, team, analytics })
- 첫 로딩이나 새로고침 때 맞는 하위 경로가 없는 슬롯은 default.js가 대신 그려진다
- 슬롯마다 loading.js·error.js를 두면 영역별로 독립된 로딩·에러 화면이 된다
- 권한에 따라 다른 슬롯을 보여 주는 조건부 렌더링에도 쓴다

주의할 점:

- default.js가 없으면 새로고침 시 맞지 않는 슬롯이 404가 된다

출처:

- [Parallel Routes — Next.js](https://nextjs.org/docs/app/api-reference/file-conventions/parallel-routes)

### 인터셉트 라우트와 모달 라우트

Intercepting Routes (Modal Routes)

분류: Next.js App Router

목록에서 항목을 누르면 URL은 상세 주소(/photo/123)로 바뀌지만 화면은 목록 위에 모달로 띄우고, 그 URL로 직접 들어오거나 새로고침하면 상세 페이지 전체를 보여 주는 방식이다. 공유 가능한 URL과 맥락 유지를 동시에 얻는다.

언제 쓰나: 사진 피드, 상품 목록 미리보기, 로그인 모달처럼 목록 맥락을 잃지 않고 상세를 보여 주고 싶을 때 쓴다.

구현 요령:

- Next.js: (.)photo, (..)photo, (...)photo 규칙으로 같은 수준·한 단계 위·루트의 경로를 가로챈다. 병렬 라우트 슬롯(@modal)과 함께 쓴다
- 라우터 없이 구현할 때는 history.pushState에 배경 위치를 상태로 넣고, 그 상태가 있으면 모달, 없으면 전체 페이지를 그린다
- 모달을 닫으면 router.back()으로 목록 URL로 돌아간다
- 모달이 열리면 포커스 트랩과 포커스 복귀를 적용한다

주의할 점:

- (..) 규칙은 파일 시스템이 아니라 라우트 세그먼트 기준이다. @slot 폴더는 단계로 세지 않는다
- 직접 진입한 사용자는 '뒤로'를 누르면 사이트 밖으로 나간다. 닫기 버튼은 목록으로 이동하게 따로 처리한다

출처:

- [Intercepting Routes — Next.js](https://nextjs.org/docs/app/api-reference/file-conventions/intercepting-routes)
- [Working with the History API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API)

### 스크롤 복원

Scroll Restoration

SPA에서 다른 화면으로 갔다가 뒤로 오면 이전 스크롤 위치로 돌아가고, 새 화면으로 가면 맨 위에서 시작하게 하는 구현이다. 브라우저 기본 복원은 SPA의 비동기 렌더링과 맞지 않아 라우터가 대신 처리하는 경우가 많다.

언제 쓰나: 목록 → 상세 → 뒤로 흐름이 있는 모든 SPA에 쓴다. 특히 무한 스크롤 목록은 데이터와 스크롤을 함께 복원해야 한다.

구현 요령:

- history.scrollRestoration = 'manual'로 브라우저 자동 복원을 끄고 라우터가 위치별로 저장·복원한다
- React Router: 앱에 <ScrollRestoration />을 하나 두고, getKey로 경로별·항목별 복원 기준을 바꾼다
- Vue Router: scrollBehavior(to, from, savedPosition)에서 뒤로·앞으로 이동이면 savedPosition을 돌려준다
- 가상화된 목록은 TanStack Router의 useElementScrollRestoration처럼 스크롤 값을 받아 가상화 라이브러리 초기 오프셋으로 넘긴다
- 데이터가 캐시에 남아 있어야 복원 시점에 높이가 맞는다. 쿼리 캐시의 gcTime을 고려한다

주의할 점:

- 데이터가 비동기로 늦게 그려지면 복원 시점에 페이지 높이가 모자라 위치가 어긋난다

출처:

- [History: scrollRestoration — MDN](https://developer.mozilla.org/en-US/docs/Web/API/History/scrollRestoration)
- [ScrollRestoration — React Router](https://reactrouter.com/api/components/ScrollRestoration)
- [Scroll Behavior — Vue Router](https://router.vuejs.org/guide/advanced/scroll-behavior.html)
- [Scroll Restoration — TanStack Router](https://tanstack.com/router/latest/docs/guide/scroll-restoration)

### 뒤로 가기에서 화면 상태 보존

Preserving UI State on Back Navigation

뒤로 가기를 했을 때 입력값·펼친 항목·탭 선택·불러온 목록이 그대로 남아 있게 하는 방법들이다. 상태를 어디에 두느냐(URL, 캐시, 컴포넌트 캐시, 히스토리 상태)에 따라 구현이 갈린다.

언제 쓰나: 목록 필터, 긴 폼, 탐색 중인 목록처럼 다시 만들기 번거로운 화면 상태에 쓴다.

구현 요령:

- 공유할 만한 상태는 URL 쿼리에, 서버 데이터는 쿼리 캐시에 둔다
- Vue <KeepAlive include="..." :max="10">로 컴포넌트 인스턴스를 캐시한다(max를 넘으면 가장 오래 안 쓴 것부터 제거)
- SvelteKit snapshot의 capture/restore로 입력 중인 값을 히스토리 항목과 함께 저장한다
- MPA에서는 bfcache에 들어가도록 unload 리스너를 쓰지 않고, pageshow의 persisted로 복원 여부를 확인한다
- history.state에 작은 UI 상태를 저장하고 popstate에서 읽는다

주의할 점:

- 캐시한 컴포넌트가 오래된 데이터를 보여 줄 수 있다. 다시 보일 때(onActivated, pageshow) 갱신 여부를 판단한다

출처:

- [KeepAlive — Vue.js](https://vuejs.org/guide/built-ins/keep-alive.html)
- [Snapshots — SvelteKit](https://svelte.dev/docs/kit/snapshots)
- [Back/forward cache — web.dev](https://web.dev/articles/bfcache)
- [Working with the History API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API)

### 딥링크

Deep Linking

앱 안의 특정 화면·상태(필터가 걸린 목록, 열린 탭, 선택한 항목)를 URL 하나로 바로 열 수 있게 하는 설계다. 북마크·공유·새로고침·알림 링크가 모두 이 URL에 의존한다.

언제 쓰나: 사용자가 다른 사람에게 보내거나 다시 찾아올 만한 모든 화면 상태에 쓴다.

구현 요령:

- 의미 있는 상태는 경로(/orders/123)와 쿼리(?tab=history)로 표현하고 화면은 URL에서 상태를 읽는다
- 앱 시작 시 URL을 먼저 해석하고 필요한 데이터를 로더에서 불러온다. 홈 화면을 거쳐 이동하게 만들지 않는다
- 인증이 필요한 딥링크는 로그인 화면으로 보내면서 원래 URL을 redirect 파라미터로 보존하고, 로그인 후 돌려보낸다
- 모달 상세도 인터셉트 라우트로 URL을 갖게 한다

주의할 점:

- redirect 파라미터는 같은 출처 경로인지 검사해 열린 리다이렉트 취약점을 막는다

출처:

- [Search Params — TanStack Router](https://tanstack.com/router/latest/docs/guide/search-params)
- [Authenticated Routes — TanStack Router](https://tanstack.com/router/latest/docs/guide/authenticated-routes)
- [URLSearchParams — MDN](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams)

### 내비게이션 가드와 이탈 방지

Navigation Guards and Leave Confirmation

라우트에 들어가기 전에 권한을 확인해 리다이렉트하거나, 저장하지 않은 변경이 있을 때 이동을 막고 확인을 받는 구현이다.

언제 쓰나: 로그인 필요 페이지, 역할별 페이지, 긴 편집 화면에 쓴다. 가드는 UX를 위한 것이며 데이터 보안은 서버가 각 요청에서 확인해야 한다.

구현 요령:

- TanStack Router: route.beforeLoad에서 인증을 확인하고 throw redirect({ to: '/login', search: { redirect: location.href } })
- Vue Router: router.beforeEach((to, from) => { if (to.meta.requiresAuth && !auth) return '/login' }) — false를 돌려주면 이동 취소
- Angular: export const authGuard: CanActivateFn = () => inject(AuthService).isAuthenticated()
- 앱 내 이동 막기: React Router const blocker = useBlocker(useCallback(() => isDirty, [isDirty]))로 막고, blocker 상태에 따라 확인 UI를 직접 그린다
- 탭 닫기·새로고침은 beforeunload에서 e.preventDefault()로 브라우저 기본 확인창을 띄운다(문구는 바꿀 수 없음)

주의할 점:

- 클라이언트 가드만으로 데이터를 보호할 수 없다. TanStack Router 문서도 가드는 데이터 권한 경계가 아니라고 명시한다
- beforeunload를 항상 등록하면 bfcache를 막는다. 변경이 있을 때만 등록한다

출처:

- [Authenticated Routes — TanStack Router](https://tanstack.com/router/latest/docs/guide/authenticated-routes)
- [Navigation Guards — Vue Router](https://router.vuejs.org/guide/advanced/navigation-guards.html)
- [Control route access with guards — Angular](https://angular.dev/guide/routing/route-guards)
- [Navigation Blocking — React Router](https://reactrouter.com/how-to/navigation-blocking)
- [Window: beforeunload event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)


## 에러·복원력 (6개)

### 에러 경계

Error Boundaries

분류: React 에러 경계, react-error-boundary, Svelte 5.3 <svelte:boundary>, Next.js error.js

하위 컴포넌트 렌더링 중에 난 오류를 잡아 그 부분만 폴백 UI로 바꾸는 컴포넌트다. 위젯 하나의 오류가 앱 전체를 흰 화면으로 만드는 것을 막는다.

언제 쓰나: 라우트 단위, 그리고 독립적으로 실패해도 되는 위젯(댓글, 추천, 차트) 단위로 둔다. 모든 작은 컴포넌트마다 둘 필요는 없다.

구현 요령:

- React: 클래스 컴포넌트의 static getDerivedStateFromError + componentDidCatch로 만들거나 react-error-boundary를 쓴다(함수 컴포넌트로는 아직 만들 수 없음)
- <ErrorBoundary FallbackComponent={ErrorFallback} onReset={...} resetKeys={[userId]}>
- 이벤트 핸들러·setTimeout 같은 비동기 오류는 잡히지 않는다. useErrorBoundary로 넘기거나, React 19에서는 startTransition 안에서 던진 오류가 경계로 간다
- Svelte 5: <svelte:boundary>의 failed 스니펫(error, reset), Next.js: 라우트 폴더의 error.js
- componentDidCatch나 onError에서 오류 수집 서비스로 componentStack과 함께 보낸다

주의할 점:

- 경계 자신이 던진 오류와 SSR 오류는 잡지 못한다
- 너무 위에 하나만 두면 작은 오류에도 화면 전체가 폴백으로 바뀐다

출처:

- [Component (Catching rendering errors with an Error Boundary) — react.dev](https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary)
- [bvaughn/react-error-boundary — GitHub](https://github.com/bvaughn/react-error-boundary)
- [<svelte:boundary> — Svelte Docs](https://svelte.dev/docs/svelte/svelte-boundary)
- [Error Boundaries — React Router](https://reactrouter.com/how-to/error-boundary)

### 폴백 UI와 재시도 UI

Fallback and Retry UI

오류가 난 자리에 무엇이 잘못됐는지와 다음에 할 수 있는 일(다시 시도, 이전으로, 문의)을 보여 주는 화면이다. 재시도 버튼은 오류 상태를 초기화하고 데이터 요청을 다시 일으켜야 실제로 동작한다.

언제 쓰나: 에러 경계·쿼리 오류·라우트 오류의 화면으로 쓴다. 일시적 오류인지 영구적 오류(권한 없음, 없는 항목)인지에 따라 재시도 버튼을 보일지 정한다.

구현 요령:

- react-error-boundary의 resetErrorBoundary를 누르면 하위 트리를 다시 렌더링한다. 쿼리 오류였다면 QueryErrorResetBoundary의 reset과 함께 써야 쿼리가 다시 요청된다
- Next.js error.js는 retry()로 다시 가져와 렌더링한다(v16.3 안정화). reset()은 다시 가져오지 않고 상태만 지운다
- resetKeys에 의존 값을 넣으면 값이 바뀔 때 자동으로 경계가 초기화된다
- 오류 문구는 사용자의 말로 쓰고, 기술 정보는 접힌 영역이나 오류 ID로만 보여 준다
- 폴백이 나타나면 포커스를 폴백 제목으로 옮기거나 role="alert"로 알린다

주의할 점:

- 재시도가 같은 오류를 반복하면 무한 루프가 된다. 횟수 제한이나 다른 출구(새로고침, 홈)를 함께 둔다

출처:

- [bvaughn/react-error-boundary — GitHub](https://github.com/bvaughn/react-error-boundary)
- [error.js — Next.js](https://nextjs.org/docs/app/api-reference/file-conventions/error)
- [Error Handling — Next.js](https://nextjs.org/docs/app/getting-started/error-handling)
- [React Query Error Handling — TkDodo](https://tkdodo.eu/blog/react-query-error-handling)

### 오프라인 대응과 요청 큐잉

Offline Support and Request Queuing

연결이 끊겨도 읽기는 캐시로 보여 주고, 쓰기는 큐에 쌓아 두었다가 연결이 돌아오면 보내는 설계다. 모바일·지하철 같은 불안정한 환경에서 작업 손실을 막는다.

언제 쓰나: 현장 업무 앱, 메모·할 일 앱, 결제 이전 단계까지 오프라인에서 쓸 수 있어야 하는 앱에 쓴다. 실시간 정확성이 중요한 동작(재고 확정)은 오프라인에서 막는다.

구현 요령:

- navigator.onLine과 online/offline 이벤트로 상태를 표시하되, LAN만 연결돼도 online으로 나오는 등 믿을 수 없으므로 기능을 막는 근거로 쓰지 않는다(MDN)
- TanStack Query networkMode: 'online'(기본)은 오프라인이면 요청을 멈췄다가(fetchStatus: 'paused') 재연결 시 이어 간다
- 오프라인 중 mutation은 일시 정지되고, 영속화와 함께 쓰면 새로고침 후에도 재개할 수 있다
- 서비스 워커 Background Sync(registration.sync.register)로 탭이 닫혀도 재연결 시 전송한다(지원 브라우저 한정)
- 큐에 쌓인 변경은 커맨드 객체로 저장하고, 서버가 같은 요청을 두 번 받아도 안전하도록 멱등 키를 붙인다

주의할 점:

- 오프라인에서 쌓인 변경이 서버의 최신 상태와 충돌할 수 있다. 충돌 정책(마지막 쓰기 우선, 사용자 확인, CRDT)을 정한다
- 연결이 돌아왔을 때 큐를 한꺼번에 보내면 서버에 부담이 된다. 순서와 속도를 조절한다

출처:

- [Navigator: onLine — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/onLine)
- [Network Mode — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/network-mode)
- [Background Synchronization API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API)
- [Window: online event — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/online_event)

### 서비스 워커 캐시 전략

Service Worker Caching Strategies

분류: Service Worker, Workbox, Offline Cookbook

서비스 워커가 네트워크 요청을 가로채 캐시와 네트워크 중 어디서 응답할지 정하는 전략들이다. 캐시 우선, 네트워크 우선, stale-while-revalidate 등을 자원 종류별로 고른다.

언제 쓰나: PWA, 오프라인 지원, 반복 방문 속도 개선에 쓴다. 서비스 워커는 업데이트 주기가 까다로우므로 필요할 때만 도입한다.

구현 요령:

- 앱 셸(HTML·CSS·JS)은 install 때 미리 캐시하고, 버전이 바뀌면 activate에서 이전 캐시를 지운다
- 자주 바뀌지만 최신일 필요는 없는 자원(아바타)은 stale-while-revalidate: 캐시로 응답하고 뒤에서 갱신
- 기사·타임라인처럼 최신이 중요한 자원은 '네트워크 먼저, 실패하면 캐시'
- Workbox 같은 라이브러리가 전략과 캐시 만료를 제공한다

주의할 점:

- 서비스 워커는 한 번 설치되면 다음 방문까지 이전 버전이 살아 있다. 업데이트 안내 UI를 준비한다
- API 응답을 무분별하게 캐시하면 다른 사용자의 데이터나 오래된 권한 정보가 보일 수 있다

출처:

- [Common techniques to build offline applications (Offline Cookbook) — web.dev](https://web.dev/articles/offline-cookbook)
- [Using Service Workers — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)

### 기능 플래그

Feature Flags (Feature Toggles)

코드를 배포한 뒤 설정만으로 기능을 켜고 끄는 장치다. 미완성 기능 숨기기, 일부 사용자에게만 먼저 공개, A/B 실험, 장애 시 기능 차단에 쓴다.

언제 쓰나: 트렁크 기반 개발, 점진 공개, 실험이 필요한 팀에 쓴다. 플래그는 생긴 순간부터 부채이므로 목적과 제거 시점을 정해 둔다.

구현 요령:

- Martin Fowler 사이트 글의 분류: 출시(release), 실험(experiment), 운영(ops), 권한(permissioning) 토글 — 수명과 바뀌는 빈도가 다르다
- 판단 지점과 판단 로직을 분리한다: 컴포넌트는 features.isCheckoutV2Enabled()처럼 의미 있는 함수를 부르고, 플래그 이름은 한곳에서만 안다
- OpenFeature 같은 공급자 중립 SDK로 플래그 서비스 교체 비용을 줄인다
- 플래그 값은 앱 시작 시 한 번 불러와 캐시하고(staleTime: 'static'이 맞는 데이터), 서버 렌더링과 클라이언트가 같은 값을 쓰게 한다

주의할 점:

- 오래 남은 출시 토글이 쌓이면 테스트해야 할 조합이 늘어난다
- 클라이언트 플래그로 숨긴 기능도 코드는 번들에 있다. 보안상 숨겨야 하는 기능은 서버에서 막는다

출처:

- [Feature Toggles (aka Feature Flags) — martinfowler.com](https://martinfowler.com/articles/feature-toggles.html)
- [OpenFeature Introduction](https://openfeature.dev/docs/reference/intro/)
- [Important Defaults (staleTime 'static') — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults)

### 점진적 향상

Progressive Enhancement

HTML만으로 핵심 기능이 동작하게 만든 뒤 CSS와 JavaScript로 경험을 덧붙이는 방식이다. 스크립트 로딩 실패, 느린 망, 오래된 기기에서도 사용자가 할 일을 끝낼 수 있다.

언제 쓰나: 공공 서비스, 결제·신청처럼 반드시 완료돼야 하는 흐름에 쓴다. GOV.UK는 모든 정부 서비스에 이를 요구한다. 캔버스 편집기처럼 JavaScript 자체가 기능인 앱에는 적용 범위가 좁다.

구현 요령:

- 링크는 <a href>, 제출은 <form action>으로 먼저 동작하게 하고 JavaScript로 가로채 개선한다
- 기능 감지로 향상 여부를 정한다: if ('share' in navigator) { 공유 버튼 표시 }
- 서버 렌더링 + form actions(SvelteKit, React Router, Next.js)로 JavaScript 전 동작을 확보한다
- CSS는 @supports로 새 기능을 감싸 지원하지 않는 브라우저에서 기본 레이아웃이 남게 한다

주의할 점:

- hydration 전에 보이는 버튼이 눌러도 반응하지 않으면 오히려 혼란스럽다. JavaScript 없이도 동작하는 버튼이어야 한다

출처:

- [Building a robust frontend using progressive enhancement — GOV.UK Service Manual](https://www.gov.uk/service-manual/technology/using-progressive-enhancement)
- [Progressive enhancement — MDN Glossary](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement)
- [Progressive Enhancement — Remix](https://v2.remix.run/docs/discussion/progressive-enhancement/)
- [Progressively enhance your Progressive Web App — web.dev](https://web.dev/articles/progressively-enhance-your-pwa)


## 구현 아이디어·테스트 (20개)

### 가상 스크롤(리스트 가상화)

List Virtualization (Windowing)

분류: react-window, TanStack Virtual

수천~수만 행 목록에서 화면에 보이는 행과 그 주변 몇 행만 DOM에 렌더링하고, 전체 높이는 빈 공간으로 확보해 스크롤바를 유지하는 기법이다. 렌더링·스크롤 성능과 메모리 사용을 크게 줄인다.

언제 쓰나: 로그 뷰어, 큰 테이블, 채팅 기록처럼 행이 수백 개를 넘는 목록에 쓴다. 수십 행이면 일반 렌더링이 낫고, 페이지 내 찾기(Ctrl+F)·스크린리더 탐색이 중요하면 페이지네이션을 먼저 검토한다.

구현 요령:

- TanStack Virtual: const v = useVirtualizer({ count, getScrollElement: () => ref.current, estimateSize: () => 35 }); 바깥 div 높이는 v.getTotalSize(), 행은 v.getVirtualItems()를 absolute로 배치
- react-window: <FixedSizeList height={500} itemCount={n} itemSize={35}>{Row}</FixedSizeList>
- 빠르게 스크롤할 때 빈 공간이 보이지 않게 화면 밖 몇 행을 더 그린다(overscan)
- 행 높이가 제각각이면 측정 후 캐시하는 동적 크기 측정을 쓴다
- 무한 스크롤과 결합할 때 마지막 가상 행이 보이면 다음 페이지를 요청한다

주의할 점:

- DOM에 없는 행은 브라우저 찾기, 스크린리더, 탭 순서에서 빠진다. 그리드 형태라면 aria-rowcount와 aria-rowindex로 전체 행 수와 위치를 알린다(APG grid)
- 뒤로 가기 스크롤 복원은 가상화 라이브러리의 초기 오프셋으로 직접 넘겨야 한다

출처:

- [List Virtualization — patterns.dev](https://www.patterns.dev/vanilla/virtual-lists)
- [Introduction — TanStack Virtual](https://tanstack.com/virtual/latest/docs/introduction)
- [Virtualize large lists with react-window — web.dev](https://web.dev/articles/virtualize-long-lists-react-window)

### 드래그 앤 드롭 구현

Drag and Drop Implementation

목록 재정렬, 칸반 카드 이동, 파일 드롭을 구현하는 방법이다. 브라우저 HTML Drag and Drop API는 파일 드롭에 강하지만 터치·키보드 지원이 약해, 정렬 UI는 Pointer Events 기반 라이브러리를 쓰는 경우가 많다.

언제 쓰나: 순서 변경이나 공간 배치가 핵심인 화면에 쓴다. WCAG 2.5.7에 따라 드래그 없이도 같은 일을 할 수 있는 수단(위·아래 이동 버튼, 이동 메뉴)을 함께 제공한다.

구현 요령:

- HTML DnD: draggable="true", dragstart에서 e.dataTransfer.setData(), 대상의 dragover에서 preventDefault(), drop에서 읽는다
- Pointer Events + setPointerCapture로 직접 구현하면 마우스·터치·펜을 한 코드로 다룬다
- dnd kit은 마우스·터치·키보드 센서를 지원하고 React·Vue·Svelte·Solid용 패키지를 제공한다
- Pragmatic drag and drop(Atlassian)은 작은 코어(약 4.7kB)의 헤드리스 라이브러리로, 외부 파일·텍스트 드롭과 자동 스크롤을 지원한다
- 드롭 결과는 live region으로 알린다("항목 3을 2번째 위치로 옮겼습니다")

주의할 점:

- 드래그 중 레이아웃이 크게 움직이면 사용자가 목표를 놓친다. 자리 표시와 애니메이션을 둔다
- 순서 변경은 낙관적으로 반영하고 실패 시 원래 순서로 되돌린다

출처:

- [HTML Drag and Drop API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Drag_and_Drop_API)
- [Element: setPointerCapture() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture)
- [dnd kit](https://dndkit.com/)
- [Pragmatic drag and drop — Atlassian Design](https://atlassian.design/components/pragmatic-drag-and-drop/about)
- [Understanding SC 2.5.7 Dragging Movements — W3C](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

### 무한 캔버스

Infinite Canvas

화이트보드·다이어그램 도구처럼 끝없이 넓은 작업 공간을 이동·확대하며 도형을 다루는 UI다. 화면 좌표와 페이지(캔버스) 좌표를 카메라 변환으로 오가는 것이 구현의 중심이다.

언제 쓰나: 협업 화이트보드, 디자인 도구, 노드 기반 편집기에 쓴다. 직접 만들면 선택·스냅·실행 취소·협업까지 범위가 매우 커지므로 SDK를 먼저 검토한다.

구현 요령:

- 카메라 상태 { x, y, z }를 두고, 화면 좌표 → 페이지 좌표 변환 함수로 포인터 위치를 해석한다
- 보이는 영역 밖 도형은 그리지 않는다(culling). 도형이 많으면 Canvas 2D나 WebGL로 그린다
- 도형 데이터는 정규화된 레코드 저장소에 두고 실행 취소는 커맨드·히스토리로 관리한다
- tldraw SDK는 Editor 객체 하나로 도형 CRUD, 카메라, 히스토리, 협업, 접근성을 제공한다
- requestAnimationFrame으로 팬·줌 렌더링을 프레임에 맞춘다

주의할 점:

- 확대 배율이 바뀌면 선 두께·히트 영역도 함께 보정해야 클릭 정확도가 유지된다
- 캔버스로 그린 내용은 스크린리더가 읽지 못한다. 도형 목록 같은 대체 구조가 필요하다

예시:

- [tldraw](https://tldraw.dev/)

출처:

- [Editor — tldraw Docs](https://tldraw.dev/docs/editor)
- [Canvas API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)
- [OffscreenCanvas — MDN](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)
- [Window: requestAnimationFrame() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)

### 실시간 협업과 CRDT

Real-time Collaboration with CRDTs

분류: CRDT 연구(Shapiro 외 2011년 논문), Yjs, Automerge, Liveblocks

여러 사용자가 같은 문서를 동시에, 오프라인에서도 고칠 수 있게 하고 나중에 자동으로 합치는 자료구조가 CRDT다. 서버가 순서를 정하지 않아도 모든 사본이 같은 상태로 수렴하도록 설계돼 있다.

언제 쓰나: 공동 편집기, 화이트보드, 오프라인 우선 앱에 쓴다. 단순히 다른 사람의 변경을 실시간으로 보여 주기만 하면 서버 브로드캐스트와 쿼리 무효화로 충분하다.

구현 요령:

- Yjs: const ydoc = new Y.Doc(); const ymap = ydoc.getMap(); 공유 타입(Map·Array·Text)을 바꾸면 이벤트가 나고 다른 사본과 충돌 없이 합쳐진다
- 전송(WebSocket·WebRTC)과 저장(IndexedDB)은 provider로 분리돼 있어 바꿔 끼운다
- Automerge는 로컬 사본을 오프라인에서 고치고 연결되면 필요한 변경만 동기화하는 Git과 비슷한 모델을 제공한다
- 커서 위치·선택 영역 같은 일시적 상태는 문서가 아니라 awareness(presence) 채널로 보낸다
- Liveblocks 같은 호스팅 서비스는 동기화 인프라와 presence·댓글을 함께 제공한다

주의할 점:

- CRDT는 '충돌 없이 합친다'이지 '사용자 의도대로 합친다'가 아니다. 같은 필드를 동시에 바꾸면 한쪽 값이 남는다
- 변경 이력이 쌓이면 문서 크기가 커진다. 스냅샷·압축 정책을 둔다

예시:

- [Yjs demos](https://yjs.dev/)

출처:

- [About CRDTs — crdt.tech](https://crdt.tech/)
- [Introduction — Yjs Docs](https://docs.yjs.dev/)
- [Welcome to Automerge](https://automerge.org/docs/hello/)
- [Liveblocks Documentation](https://liveblocks.io/docs)

### 국제화: ICU 메시지와 복수형

i18n with ICU MessageFormat and Plurals

번역 문자열을 문장 조각을 이어 붙이지 않고, 변수·복수형·성별 분기를 담은 ICU MessageFormat 문장 하나로 관리하는 방식이다. 언어마다 복수형 규칙이 다르기 때문에(영어 기수는 2개, 중국어는 1개, 아랍어는 6개 형태) 코드에서 if로 처리하면 깨진다.

언제 쓰나: 두 개 이상의 언어를 지원하거나 지원할 계획이 있는 앱에 쓴다.

구현 요령:

- {count, plural, =0 {항목 없음} one {# item} other {# items}} — 범주 이름(zero, one, two, few, many, other)은 Intl.PluralRules가 언어별로 정한다
- {gender, select, female {…} male {…} other {…}}로 분기한다
- react-intl: <FormattedMessage id="cart.count" values={{ count }} /> 또는 intl.formatMessage({ id, defaultMessage })
- i18next는 키 접미사 방식을 쓴다: item_one, item_other + t('item', { count })
- 메시지 id 유니언 타입을 선언하면 없는 키를 컴파일 단계에서 잡는다

주의할 점:

- '총 ' + n + '개'처럼 조각을 이어 붙이면 어순이 다른 언어에서 번역할 수 없다
- 번역문 길이가 원문보다 길어질 수 있다. 버튼·표 레이아웃에 여유를 둔다

출처:

- [ICU Syntax — FormatJS](https://formatjs.github.io/docs/core-concepts/icu-syntax/)
- [Formatting Messages — ICU Documentation](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
- [Intl.PluralRules — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules)
- [React Intl — FormatJS](https://formatjs.github.io/docs/react-intl/)
- [Plurals — i18next](https://www.i18next.com/translation-function/plurals)

### Intl로 날짜·숫자·목록 형식화

Formatting with Intl APIs

날짜·시간·숫자·통화·상대 시간·목록을 사용자 로케일에 맞게 표시하는 브라우저 내장 API 묶음이다. 라이브러리 없이 '2일 전', '₩12,000', 'A, B 및 C' 같은 표현을 만든다.

언제 쓰나: 사용자에게 보이는 모든 날짜·숫자 표시에 쓴다. 서버와 클라이언트의 시간대·로케일이 다르면 SSR hydration 불일치가 나므로 둘을 맞춘다.

구현 요령:

- new Intl.DateTimeFormat('ko-KR', { dateStyle: 'long', timeZone: 'Asia/Seoul' }).format(date)
- new Intl.NumberFormat('ko-KR', { style: 'currency', currency: 'KRW' }).format(12000)
- new Intl.RelativeTimeFormat('ko', { numeric: 'auto' }).format(-1, 'day') → '어제'
- new Intl.ListFormat('ko', { type: 'conjunction' }).format(['A', 'B', 'C'])
- Intl.Segmenter로 이모지·결합 문자를 포함한 '보이는 글자' 단위로 자르거나 센다

주의할 점:

- 포맷터 생성은 비용이 크다. 렌더링이나 정렬 비교 함수 안에서 매번 만들지 말고 캐시한다(플라이웨이트)
- timeZone을 지정하지 않으면 실행 환경의 시간대를 쓴다. 서버 렌더링 결과와 달라질 수 있다

출처:

- [Intl.DateTimeFormat — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)
- [Intl.NumberFormat — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat)
- [Intl.RelativeTimeFormat — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)
- [Intl.ListFormat — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat)
- [Intl.Segmenter — MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)

### 검색 자동완성: 디바운스·취소·키보드

Search Autocomplete (Debounce, Cancel, Keyboard)

입력할 때마다 서버에 추천을 요청하는 검색창은 요청 폭주, 늦은 응답의 역전, 키보드 탐색, 스크린리더 안내를 함께 풀어야 한다. 디바운스로 요청 수를 줄이고, 취소나 키별 캐시로 순서 문제를 막고, 콤보박스 패턴으로 접근성을 확보한다.

언제 쓰나: 서버 검색 추천이 있는 모든 검색창에 쓴다. 데이터가 작으면 클라이언트에서 바로 필터링하고 디바운스 없이 즉시 보여 준다.

구현 요령:

- 입력값은 즉시 상태에 반영하고, 요청에 쓰는 값만 디바운스한다(지연 시간은 서비스 응답 속도와 사용성 테스트로 정한다)
- 디바운스된 값을 쿼리 키에 넣으면 키별 캐시와 자동 취소(signal)로 경쟁 조건이 사라진다: useQuery({ queryKey: ['search', q], queryFn: ({ signal }) => search(q, signal), enabled: q.length > 1 })
- React에서는 useDeferredValue로 결과 목록 렌더링을 늦춰 입력이 끊기지 않게 하고, 이전 결과를 흐리게 보여 준다
- 키보드: 위·아래로 추천 이동, Enter로 선택, Esc로 닫기 — APG 콤보박스 패턴을 따른다
- 결과 개수 변화는 live region으로, 결과 없음도 문구로 알린다

주의할 점:

- 디바운스만 하고 취소하지 않으면 느린 이전 응답이 최신 결과를 덮어쓴다
- <search> 요소나 role="search"로 검색 영역을 랜드마크로 표시한다

예시:

- [Editable Combobox With List Autocomplete — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list/)

출처:

- [Combobox Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
- [useDeferredValue — react.dev](https://react.dev/reference/react/useDeferredValue)
- [Query Cancellation — TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/query-cancellation)
- [<search> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

### 디바운스와 스로틀

Debounce and Throttle

자주 발생하는 이벤트의 처리 빈도를 줄이는 두 기법이다. 디바운스는 입력이 멈춘 뒤 한 번만, 스로틀은 일정 간격마다 최대 한 번 실행한다. 시각적 갱신은 requestAnimationFrame에 맞추는 것이 기본이다.

언제 쓰나: 검색 입력·자동 저장은 디바운스, 스크롤·리사이즈·드래그 중 계산은 스로틀이나 requestAnimationFrame을 쓴다.

구현 요령:

- function debounce(fn, ms) { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms) } }
- 입력 핸들러에서는 값만 저장하고 스타일 변경은 다음 requestAnimationFrame 콜백에서 한다(web.dev)
- React에서 디바운스 함수는 useMemo/useRef로 한 번만 만들고 언마운트 때 타이머를 지운다
- 크기 감지는 resize 이벤트 대신 ResizeObserver, 보임 감지는 scroll 대신 IntersectionObserver를 쓴다

주의할 점:

- 렌더링마다 새 debounce 함수를 만들면 타이머가 매번 초기화되어 동작하지 않는다
- 디바운스는 마지막 호출을 늦출 뿐 이미 보낸 요청을 취소하지 않는다

출처:

- [Debounce your input handlers — web.dev](https://web.dev/articles/debounce-your-input-handlers)
- [ResizeObserver — MDN](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver)
- [IntersectionObserver — MDN](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver)

### 토스트 큐

Toast Queue

여러 알림이 짧은 시간에 몰려도 겹치지 않게 쌓고, 일정 시간 뒤 사라지게 하며, 스크린리더에도 알리는 알림 관리 구조다. 앱 어디서나 toast()를 부를 수 있게 전역 큐와 렌더링 위치(Toaster)를 분리한다.

언제 쓰나: 저장됨·복사됨·작업 실패처럼 짧고 중요도가 낮은 상태 알림에 쓴다. 사용자가 반드시 읽고 행동해야 하는 오류는 토스트가 아니라 화면 안 메시지나 대화상자로 보여 준다.

구현 요령:

- 앱 루트에 <Toaster /> 하나를 두고, 어디서나 toast('저장했습니다')로 큐에 넣는다(Sonner의 API 형태)
- 큐는 옵저버 패턴의 스토어로 구현한다: toasts 배열 + subscribe, 컴포넌트는 useSyncExternalStore로 구독
- 컨테이너는 role="status"(또는 <output>) 영역으로 두고 pointer-events: none으로 뒤쪽 클릭을 막지 않게 한다(web.dev)
- 마우스 호버·포커스 중에는 자동 사라짐 타이머를 멈춘다
- 실행 취소 같은 버튼이 있는 토스트는 시간 제한을 늘리거나 키보드로 도달할 방법을 둔다(WCAG 2.2.1 시간 조절 취지)

주의할 점:

- 토스트 안에만 있는 동작 버튼은 키보드·스크린리더 사용자가 시간 안에 닿기 어렵다
- 같은 메시지가 반복되면 하나로 합치고 횟수만 표시한다

예시:

- [Building a toast component — web.dev](https://web.dev/articles/building/a-toast-component)
- [Sonner](https://sonner.emilkowal.ski/)

출처:

- [Building a toast component — web.dev](https://web.dev/articles/building/a-toast-component)
- [emilkowalski/sonner — GitHub](https://github.com/emilkowalski/sonner)
- [Notifications — Inclusive Components](https://inclusive-components.design/notifications/)
- [Understanding SC 2.2.1 Timing Adjustable — W3C](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html)

### 커맨드 팔레트 구현

Command Palette Implementation

분류: cmdk

⌘K/Ctrl+K로 여는 검색형 명령 입력창을 구현하는 방법이다. 구조는 모달 다이얼로그 안의 콤보박스이며, 명령 목록을 등록하는 레지스트리와 퍼지 검색, 키보드 탐색이 핵심이다.

언제 쓰나: 기능이 많은 생산성 도구·관리자 콘솔에 쓴다. 메뉴를 대신하는 유일한 진입점으로 두지 않는다.

구현 요령:

- cmdk: <Command.Dialog open={open} onOpenChange={setOpen} label="Global Command Menu"><Command.Input /><Command.List><Command.Empty>결과 없음</Command.Empty><Command.Group heading="이동">…</Command.Group></Command.List></Command.Dialog>
- 전역 단축키: if (e.key === 'k' && (e.metaKey || e.ctrlKey)) { e.preventDefault(); setOpen(o => !o) }
- 명령은 { id, title, keywords, shortcut, perform } 객체로 등록하는 커맨드 패턴으로 관리한다
- 현재 화면에 맞는 명령만 보이게 라우트별로 등록·해제한다
- 결과에 각 명령의 단축키를 함께 보여 줘 학습을 돕는다

주의할 점:

- 단축키가 입력창 안에서도 동작하면 사용자가 글자 k를 입력할 때 오작동한다. 수정 키 조합만 쓴다
- 열릴 때 입력창에 포커스, 닫힐 때 원래 위치로 포커스 복귀를 지킨다

예시:

- [cmdk — GitHub](https://github.com/dip/cmdk)

출처:

- [cmdk — GitHub](https://github.com/dip/cmdk)
- [Command Pattern — patterns.dev](https://www.patterns.dev/vanilla/command-pattern)
- [Dialog (Modal) Pattern — WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

### 이미지 업로드 미리보기

Image Upload Preview

사용자가 고른 이미지 파일을 서버에 올리기 전에 브라우저에서 바로 보여 주는 구현이다. 파일을 base64로 읽기보다 객체 URL(blob:)을 만드는 편이 빠르고 메모리를 덜 쓴다.

언제 쓰나: 프로필 사진, 첨부 이미지, 상품 사진 업로드에 쓴다.

구현 요령:

- const url = URL.createObjectURL(file); img.src = url; 다 쓰면 URL.revokeObjectURL(url)
- React: useEffect 안에서 URL을 만들고 정리 함수에서 revoke한다
- FileReader.readAsDataURL은 문자열이 필요할 때(로컬 저장 등)만 쓴다
- 미리보기 이미지에도 대체 텍스트를 주고, 선택 결과를 live region으로 알린다

주의할 점:

- revokeObjectURL을 빼먹으면 페이지를 닫을 때까지 메모리가 해제되지 않는다
- createObjectURL은 서비스 워커에서는 쓸 수 없다

출처:

- [URL: createObjectURL() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static)
- [FileReader: readAsDataURL() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsDataURL)
- [<input type="file"> — MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file)

### 클립보드 복사·붙여넣기

Clipboard Copy and Paste

분류: Async Clipboard API. writeText는 2020년 3월부터 주요 브라우저 지원(MDN)

비동기 Clipboard API로 텍스트나 이미지를 복사하고 붙여넣는 구현이다. 예전 document.execCommand('copy')와 달리 Promise 기반이고 권한 모델이 정해져 있다.

언제 쓰나: 코드 블록 복사 버튼, 공유 링크 복사, 이미지 붙여넣기 업로드에 쓴다.

구현 요령:

- await navigator.clipboard.writeText(text) — HTTPS 같은 보안 컨텍스트에서만 쓸 수 있다
- 쓰기는 clipboard-write 권한이나 사용자 활성화(클릭 직후)가 필요하므로 버튼 클릭 핸들러 안에서 부른다
- 복사 성공은 버튼 문구를 잠시 '복사됨'으로 바꾸고 role="status"로도 알린다
- 이미지 등은 navigator.clipboard.read()/write()로 ClipboardItem 배열을 다룬다(text/plain, text/html, image/png는 필수 지원 형식)
- 실패하면 텍스트를 선택 상태로 보여 주고 직접 복사하도록 안내한다

주의할 점:

- 읽기(read)는 권한 요청이 뜨고 브라우저마다 동작이 다르다. 사용자가 시작한 붙여넣기 이벤트를 우선 쓴다

출처:

- [Clipboard API — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard_API)
- [Clipboard: writeText() — MDN](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)
- [Unblocking clipboard access — web.dev](https://web.dev/articles/async-clipboard)

### discriminated union으로 UI 상태 표현

Modeling UI State with Discriminated Unions

공통 판별 필드(status, kind)를 가진 타입들의 유니언으로 화면 상태를 표현해, 불가능한 상태 조합을 타입 수준에서 막는 TypeScript 패턴이다. isLoading과 error와 data가 동시에 있는 상태가 아예 만들어지지 않는다.

언제 쓰나: 비동기 요청 상태, 다단계 흐름, 결제 결과처럼 상태별로 가진 데이터가 다른 모든 곳에 쓴다.

구현 요령:

- type Req<T> = { status: 'idle' } | { status: 'loading' } | { status: 'success'; data: T } | { status: 'error'; error: Error }
- switch (s.status)로 좁히면 각 분기에서 data나 error에 안전하게 접근한다
- default 분기에서 const _x: never = s로 처리하지 않은 상태가 생기면 컴파일 오류를 낸다(exhaustiveness check)
- reducer의 action도 같은 방식으로 타입을 정의한다: { type: 'add'; item } | { type: 'remove'; id }
- zod safeParse의 결과({ success: true, data } | { success: false, error })도 같은 구조다

주의할 점:

- 판별 필드를 선택적(?)으로 두거나 string으로 넓히면 좁히기가 동작하지 않는다

출처:

- [Narrowing (Discriminated unions, Exhaustiveness checking) — TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- [Make Impossible States Impossible — Kent C. Dodds](https://kentcdodds.com/blog/make-impossible-states-impossible)
- [Factory Pattern (discriminated union 비교) — patterns.dev](https://www.patterns.dev/vanilla/factory-pattern)

### satisfies와 템플릿 리터럴 타입으로 설정 검증

Typed Config with satisfies and Template Literal Types

분류: TypeScript 4.9 satisfies

라우트 표, 디자인 토큰, 아이콘 맵 같은 설정 객체가 정해진 형태를 따르는지 검사하면서도 구체적인 타입(리터럴 키 등)을 잃지 않게 하는 TypeScript 기법이다.

언제 쓰나: 키 목록이 코드 여러 곳에서 쓰이는 상수 객체(토큰, 라우트, 쿼리 키 팩토리)에 쓴다.

구현 요령:

- const palette = { red: [255, 0, 0], green: '#00ff00' } satisfies Record<Colors, string | RGB> — 검사는 하되 palette.green은 string으로 남는다
- as const로 배열·객체를 읽기 전용 리터럴 타입으로 고정한다: const sizes = ['sm', 'md', 'lg'] as const
- 템플릿 리터럴 타입으로 문자열 규칙을 표현한다: type Spacing = `space-${1 | 2 | 4 | 8}`
- keyof typeof tokens로 토큰 이름 유니언을 뽑아 컴포넌트 props 타입에 쓴다

주의할 점:

- as로 단언하면 검사가 꺼진다. 검사가 목적이면 satisfies를 쓴다

출처:

- [TypeScript 4.9 (satisfies) — TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html)
- [Template Literal Types — TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html)

### Testing Library의 사용자 관점 쿼리

User-centric Queries with Testing Library

분류: Testing Library, user-event

구현 세부(클래스 이름, 내부 상태)가 아니라 사용자가 보고 쓰는 방식(역할, 레이블, 텍스트)으로 요소를 찾고 조작하는 테스트 방식이다. 리팩터링해도 동작이 같으면 테스트가 깨지지 않고, 접근성 문제도 함께 드러난다.

언제 쓰나: 컴포넌트·통합 테스트의 기본 방식으로 쓴다. 쿼리로 요소를 찾을 수 없다면 그 UI가 접근성이 부족하다는 신호일 수 있다.

구현 요령:

- 쿼리 우선순위: getByRole('button', { name: /제출/i }) → getByLabelText → getByPlaceholderText → getByText … → getByTestId는 마지막
- screen을 써서 쿼리한다: screen.getByRole(...)
- 사용자 조작은 fireEvent 대신 user-event를 쓴다. 실제처럼 여러 이벤트를 차례로 발생시킨다: await user.type(input, 'hello')
- 비동기로 나타나는 요소는 waitFor(() => getBy…) 대신 findByRole을 쓴다
- 없음을 확인할 때만 queryBy…를 쓴다: expect(screen.queryByRole('alert')).not.toBeInTheDocument()

주의할 점:

- 컴포넌트 내부 상태나 메서드를 직접 검사하는 테스트는 구현 세부를 테스트하는 것이다(Kent C. Dodds)
- 테스트 ID를 기본으로 쓰면 접근성 문제를 놓친다

출처:

- [Guiding Principles — Testing Library](https://testing-library.com/docs/guiding-principles)
- [About Queries (Priority) — Testing Library](https://testing-library.com/docs/queries/about)
- [user-event Introduction — Testing Library](https://testing-library.com/docs/user-event/intro)
- [Common mistakes with React Testing Library — Kent C. Dodds](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library)
- [Testing Implementation Details — Kent C. Dodds](https://kentcdodds.com/blog/testing-implementation-details)

### 테스트 트로피와 통합 테스트 중심 전략

Testing Trophy / Integration-focused Testing

분류: Kent C. Dodds가 2018년 2월 제안

정적 검사(TypeScript·ESLint)를 바닥에 깔고, 단위 테스트보다 여러 컴포넌트가 함께 동작하는 통합 테스트에 가장 많이 투자하고, 핵심 흐름만 E2E로 확인하는 전략이다. 투자 대비 확신이 가장 큰 층에 비중을 둔다.

언제 쓰나: 프론트엔드 테스트 전략을 처음 세우거나, 단위 테스트는 많은데 버그가 계속 새는 프로젝트에 적용한다.

구현 요령:

- 정적: 타입 검사와 ESLint — 트로피 그림에 static 층이 따로 들어간 이유다
- 통합: 실제 자식 컴포넌트와 라우터·쿼리 클라이언트를 붙여 렌더링하고 네트워크만 MSW로 대체한다
- E2E: 로그인·결제 같은 핵심 흐름을 Playwright로 실제 브라우저에서 확인한다
- 커스텀 훅은 그 훅을 쓰는 컴포넌트를 통해 테스트하고, 꼭 필요할 때만 renderHook을 쓴다

주의할 점:

- mock을 너무 많이 쓰면 테스트는 통과하는데 실제 연결 부분이 깨진다

출처:

- [The Testing Trophy and Testing Classifications — Kent C. Dodds](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)
- [Write tests. Not too many. Mostly integration. — Kent C. Dodds](https://kentcdodds.com/blog/write-tests)
- [How to test custom React hooks — Kent C. Dodds](https://kentcdodds.com/blog/how-to-test-custom-react-hooks)

### 네트워크 수준 API 모킹(MSW)

Network-level API Mocking (MSW)

fetch나 axios를 직접 가짜로 바꾸지 않고, 네트워크 요청을 가로채 가짜 응답을 돌려주는 방식이다. 브라우저에서는 Service Worker로, Node에서는 요청 모듈 확장으로 동작해 같은 mock 정의를 테스트·Storybook·로컬 개발에서 함께 쓴다.

언제 쓰나: 백엔드가 준비되기 전 개발, 통합 테스트, 오류·지연 상태 재현에 쓴다.

구현 요령:

- 핸들러 정의: http.get('/api/user', () => HttpResponse.json({ name: 'Kim' }))
- 테스트별로 핸들러를 덮어써 500 오류·빈 목록·느린 응답을 재현한다
- Storybook 스토리에 같은 핸들러를 붙여 상태별 화면을 만든다
- 요청 라이브러리를 바꿔도 mock을 고칠 필요가 없다

주의할 점:

- mock 응답 형태가 실제 API와 어긋나면 테스트가 거짓으로 통과한다. API 스키마에서 타입을 생성해 맞춘다

출처:

- [Introduction — Mock Service Worker](https://mswjs.io/docs/)
- [Mock Service Worker](https://mswjs.io/)

### Storybook 주도 개발

Storybook-driven (Component-driven) Development

분류: Storybook, Component Driven 방법론

컴포넌트를 페이지와 분리해 상태별 스토리로 먼저 만들고, 작은 컴포넌트에서 화면으로 아래에서 위로 조립하는 개발 방식이다. 스토리는 문서이자 시각 테스트·상호작용 테스트·접근성 검사의 입력이 된다.

언제 쓰나: 디자인 시스템과 재사용 컴포넌트가 많은 프로젝트에 쓴다. 화면 하나짜리 앱에서는 유지 비용이 클 수 있다.

구현 요령:

- 스토리는 컴포넌트 옆 파일에 args(props)로 상태를 정의한다: export const Disabled = { args: { disabled: true } }
- 로딩·빈 상태·오류·긴 텍스트·RTL 같은 경계 상태를 스토리로 남긴다
- play 함수로 클릭·입력을 흉내 내고 결과를 검사하는 상호작용 테스트를 쓴다(Vitest addon으로 자동화)
- MSW 핸들러와 데코레이터로 데이터·테마·라우터 맥락을 주입한다

주의할 점:

- 스토리와 실제 앱의 provider 구성이 다르면 스토리에서만 동작하는 컴포넌트가 생긴다

출처:

- [How to write stories — Storybook](https://storybook.js.org/docs/writing-stories)
- [Interaction tests — Storybook](https://storybook.js.org/docs/writing-tests/interaction-testing)
- [Component Driven User Interfaces](https://www.componentdriven.org/)

### 시각 회귀 테스트

Visual Regression Testing

기준 스크린샷을 저장해 두고, 변경 후 다시 찍은 화면과 픽셀 단위로 비교해 의도하지 않은 시각 변화를 찾는 테스트다. CSS 변경이 다른 화면을 깨뜨리는 문제를 잡는다.

언제 쓰나: 디자인 시스템, 공통 레이아웃, 다크 모드처럼 시각적 일관성이 중요한 곳에 쓴다. 애니메이션·날짜처럼 매번 바뀌는 요소는 고정하거나 가린다.

구현 요령:

- Playwright: await expect(page).toHaveScreenshot() — 첫 실행에서 기준 이미지를 만들고 이후 비교한다
- Storybook + Chromatic: 모든 스토리를 자동으로 시각 테스트로 바꾸고 브라우저별로 비교한다
- 테마·뷰포트·RTL별로 스냅샷을 나눠 찍는다
- 의도한 변경은 기준 이미지를 갱신하는 리뷰 단계를 거친다

주의할 점:

- OS·브라우저 버전·폰트 렌더링 차이로 거짓 실패가 난다. 기준을 만든 환경과 같은 환경(CI 컨테이너)에서 돌린다

출처:

- [Visual comparisons — Playwright](https://playwright.dev/docs/test-snapshots)
- [Visual tests — Storybook](https://storybook.js.org/docs/writing-tests/visual-testing)

### 접근성 자동 검사

Automated Accessibility Testing

분류: axe-core, @axe-core/playwright, @storybook/addon-a11y

axe-core 같은 엔진으로 빠진 레이블, 잘못된 ARIA 속성, 낮은 명도 대비 같은 기계적으로 찾을 수 있는 문제를 개발·CI 단계에서 잡는 방법이다. 자동 검사가 찾는 것은 일부이므로 키보드·스크린리더 수동 확인과 함께 쓴다.

언제 쓰나: 모든 프로젝트의 CI에 기본으로 넣는다. axe-core는 WCAG 문제의 평균 57%를 자동으로 찾는다고 밝힌다.

구현 요령:

- Playwright: const results = await new AxeBuilder({ page }).analyze(); expect(results.violations).toEqual([])
- Storybook: @storybook/addon-a11y로 스토리마다 axe 검사를 돌린다
- axe가 '불완전(incomplete)'으로 돌려준 항목은 사람이 확인한다
- axe-core 팀은 더 이른 단계 검사로 VS Code용 axe-linter 확장을 권한다

주의할 점:

- 검사 통과가 접근성 보장이 아니다. 포커스 순서, 의미 있는 대체 텍스트, 키보드 동작은 수동으로 확인한다

출처:

- [dequelabs/axe-core — GitHub](https://github.com/dequelabs/axe-core)
- [Accessibility testing — Playwright](https://playwright.dev/docs/accessibility-testing)
- [Accessibility tests — Storybook](https://storybook.js.org/docs/writing-tests/accessibility-testing)


## 렌더링 패턴 (15개)

### 클라이언트 사이드 렌더링(CSR)

Client-Side Rendering (CSR)

분류: SPA 프레임워크(React·Vue·Angular)와 함께 주류가 됐다. 2026-01 갱신된 web.dev 글은 전체 리하이드레이션보다 SSR·정적 렌더링을 먼저 고려하라고 권한다.

브라우저가 JavaScript로 데이터를 가져오고 DOM을 만들어 화면을 그리는 방식이다. 서버는 거의 빈 HTML과 번들만 보낸다. 페이지 전환이 앱처럼 매끄럽지만, 첫 화면이 번들 다운로드와 실행을 기다려야 한다.

언제 쓰나: 로그인 뒤에만 보이는 대시보드, 편집기처럼 상호작용이 많고 검색 노출이 필요 없는 화면에 맞다. 콘텐츠 중심 페이지, 저사양 모바일 사용자가 많은 서비스에서는 피한다. 앱이 커질수록 JavaScript 양이 늘어 INP와 TBT가 나빠지기 쉽다.

구현 요령:

- 라우트 단위 코드 스플리팅으로 첫 번들을 줄인다 — web.dev는 CSR이라면 적극적인 코드 스플리팅을 권한다
- 첫 화면에 필요한 스크립트와 데이터는 <link rel="preload">로 일찍 받게 한다
- 앱 셸(app shell)을 서비스 워커로 캐시해 재방문 시 CacheStorage에서 즉시 띄운다
- Lighthouse는 JavaScript 실행이 2초를 넘으면 경고, 3.5초를 넘으면 실패로 본다 — 이 값을 번들 예산의 출발점으로 쓴다

주의할 점:

- 폴리필·서드파티 코드가 붙을수록 메인 스레드 경쟁이 커진다 — 번들 크기를 CI에서 감시한다
- 빈 HTML이 먼저 보이므로 FCP·LCP가 늦다. 검색 엔진 크롤링과 링크 미리보기도 약하다

예시:

- [patterns.dev — Client-side Rendering](https://www.patterns.dev/react/client-side-rendering)

출처:

- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)
- [patterns.dev — Client-side Rendering](https://www.patterns.dev/react/client-side-rendering)
- [web.dev Learn Performance — Code-split JavaScript](https://web.dev/learn/performance/code-split-javascript)

### 서버 사이드 렌더링(SSR)

Server-Side Rendering (SSR)

분류: 서버 템플릿 시절부터 있던 방식이다. 컴포넌트 SSR+하이드레이션은 Next.js·Nuxt 같은 프레임워크가 대중화했다.

요청이 올 때마다 서버가 완성된 HTML을 만들어 보낸다. 브라우저는 받자마자 내용을 그릴 수 있어 FCP가 빠르다. 대부분의 프레임워크는 그 뒤 하이드레이션(hydration)으로 이벤트를 붙여 상호작용을 살린다.

언제 쓰나: 개인화된 데이터, 자주 바뀌는 데이터를 검색 노출과 함께 보여 줘야 할 때 쓴다. 모든 사용자에게 같은 HTML이라면 SSG나 캐시가 더 싸다. 서버 렌더링 시간이 TTFB에 그대로 더해진다는 점을 감안한다.

구현 요령:

- React는 동기식 renderToString() 대신 스트리밍 API(renderToPipeableStream 등)를 쓴다 — 동기 렌더링은 단일 스레드라 느리다
- 자주 요청되는 페이지는 HTML 캐시를 둬 서버 렌더 시간을 줄인다
- 하이드레이션용으로 HTML에 박는 직렬화 데이터 크기를 확인한다 — 같은 데이터를 HTML과 JSON으로 두 번 보내게 된다
- Server-Timing 헤더로 DB 쿼리·렌더 시간을 쪼개 TTFB 원인을 필드에서 본다

주의할 점:

- 화면은 다 그려졌는데 하이드레이션이 끝나기 전까지 클릭이 먹지 않는 구간이 생긴다 — web.dev는 모바일에서 이 구간이 길어질 수 있다고 경고한다
- 서버와 클라이언트 렌더 결과가 다르면 하이드레이션 불일치 오류가 난다 — React 문서는 불일치를 버그로 취급하라고 한다

예시:

- [patterns.dev — Server-side Rendering](https://www.patterns.dev/react/server-side-rendering)

출처:

- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)
- [patterns.dev — Server-side Rendering](https://www.patterns.dev/react/server-side-rendering)
- [react.dev — hydrateRoot](https://react.dev/reference/react-dom/client/hydrateRoot)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)

### 정적 사이트 생성(SSG)

Static Site Generation / Static Rendering

분류: Jekyll·Hugo·11ty, 이후 Gatsby·Next.js export·Astro로 이어진다. 2026년 Astro·Next.js에서 기본 선택지 중 하나다.

빌드할 때 URL마다 HTML 파일을 미리 만들어 두고 CDN에서 그대로 내려준다. 요청마다 렌더링하지 않으므로 TTFB가 일정하게 빠르다. 클라이언트 JavaScript를 적게 두면 FCP·TBT·INP도 좋다.

언제 쓰나: 문서, 블로그, 마케팅 페이지처럼 모든 사용자에게 같은 내용을 보이는 페이지에 쓴다. URL을 미리 알 수 없거나 페이지 수가 매우 많으면 빌드 시간이 문제가 된다 — 이때는 ISR이나 SSR을 섞는다.

구현 요령:

- 정적 HTML을 여러 CDN 엣지에 배포해 엣지 캐시를 활용한다
- JavaScript를 끄고 페이지를 열어 본다 — 정적 렌더링이면 대부분의 기능이 남고, SPA를 빌드 때 찍어 둔 prerender라면 대부분 멈춘다(web.dev가 권하는 구분법)
- Next.js·Nuxt·SvelteKit은 페이지 단위로 SSG와 SSR을 고를 수 있다 — SvelteKit은 export const prerender = true
- 해시가 들어간 정적 자산은 Cache-Control: max-age=31536000, immutable로 길게 캐시한다

주의할 점:

- 개인화 데이터는 정적 HTML에 넣을 수 없다 — 클라이언트에서 따로 불러오거나 서버 아일랜드로 뺀다
- 빌드 시점 데이터가 낡는다 — 콘텐츠 갱신 주기를 배포 주기와 맞춰야 한다

예시:

- [patterns.dev — Static Rendering](https://www.patterns.dev/react/static-rendering)
- [SvelteKit docs — Page options (prerender, ssr, csr)](https://svelte.dev/docs/kit/page-options)

출처:

- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)
- [patterns.dev — Static Rendering](https://www.patterns.dev/react/static-rendering)
- [SvelteKit docs — Page options (prerender, ssr, csr)](https://svelte.dev/docs/kit/page-options)

### 점진적 정적 재생성(ISR)

Incremental Static Regeneration (ISR)

분류: Next.js가 처음 도입한 용어다(도입 버전 미확인). 2026-10 갱신된 Next.js 문서 기준 App Router의 revalidate·on-demand 방식이 정식이다.

정적으로 만든 페이지를 정해진 시간이나 이벤트에 맞춰 서버가 백그라운드에서 다시 만든다. 동작은 HTTP의 stale-while-revalidate와 같아서, 요청은 캐시된 HTML을 바로 받고 낡은 항목은 다음 방문자를 위해 뒤에서 갱신된다. 전체 재빌드 없이 정적 페이지를 최신으로 유지한다.

언제 쓰나: 상품 상세, 기사처럼 페이지는 많지만 바뀌는 빈도가 낮고 몇 분 정도 늦은 데이터가 허용되는 경우에 쓴다. 재고·가격처럼 즉시 맞아야 하는 값에는 쓰지 않거나 그 부분만 동적으로 뺀다.

구현 요령:

- Next.js App Router: export const revalidate = 3600 — 한 시간이 지난 뒤 첫 방문자는 낡은 페이지를 바로 받고, 그 사이 백그라운드 재생성이 시작된다
- CMS 웹훅에서 revalidatePath()나 revalidateTag()를 불러 이벤트 기준으로 즉시 무효화한다
- generateStaticParams로 인기 페이지만 빌드 때 만들고 나머지는 첫 요청에 생성한다(dynamicParams)
- Next.js는 ISR 페이지에 맞는 cache-control 헤더를 자동으로 붙인다

주의할 점:

- Next.js Edge Runtime에서는 ISR을 쓸 수 없다(공식 문서 Caveats)
- 재생성 직후 첫 방문자는 여전히 낡은 페이지를 본다 — "곧바로 반영"이 필요한 화면이면 on-demand 무효화를 쓴다

예시:

- [patterns.dev — Incremental Static Generation](https://www.patterns.dev/react/incremental-static-rendering)
- [Next.js docs — How to implement Incremental Static Regeneration (ISR)](https://nextjs.org/docs/app/guides/incremental-static-regeneration)

출처:

- [patterns.dev — Incremental Static Generation](https://www.patterns.dev/react/incremental-static-rendering)
- [Next.js docs — How to implement Incremental Static Regeneration (ISR)](https://nextjs.org/docs/app/guides/incremental-static-regeneration)
- [Next.js docs — Edge Runtime](https://nextjs.org/docs/app/api-reference/edge)

### 스트리밍 SSR

Streaming Server-Side Rendering

분류: React 18이 서버 API를 스트리밍 중심으로 다시 설계했고, Next.js App Router·Remix·SvelteKit·Nuxt가 지원한다.

서버가 HTML을 한 번에 다 만들 때까지 기다리지 않고 준비된 부분부터 조각(chunk)으로 흘려보낸다. 느린 부분은 Suspense 경계 안에 두고 같은 HTTP 응답의 뒷부분으로 보내 fallback을 교체한다. TTFB와 FCP가 앞당겨지고, 주요 콘텐츠가 첫 조각에 있으면 LCP도 줄어든다.

언제 쓰나: 페이지 일부가 느린 API(추천, 리뷰, 분석 차트)에 걸려 있을 때 쓴다. 모든 데이터가 빠르면 이득이 적다. 응답 상태 코드와 헤더는 첫 조각을 보낼 때 정해지므로, 뒤에서 404·리다이렉트를 결정해야 하는 페이지는 설계를 따로 한다.

구현 요령:

- React 18+: Node는 renderToPipeableStream, Web Streams 환경은 renderToReadableStream을 쓴다
- 셸(헤더·레이아웃·주요 콘텐츠)은 Suspense 밖에, 느린 위젯은 각각 <Suspense fallback>으로 감싼다
- Next.js App Router는 loading.js 파일로 라우트 단위 Suspense 경계를 만든다
- 스트리밍은 배포 어댑터·프록시가 응답을 버퍼링하지 않아야 동작한다 — CDN·리버스 프록시 설정을 확인한다

주의할 점:

- LCP 요소를 Suspense 안에 넣으면 오히려 늦어진다 — 주요 콘텐츠는 첫 조각에 둔다
- fallback과 실제 콘텐츠의 높이가 다르면 교체 순간 CLS가 생긴다

예시:

- [patterns.dev — Streaming Server-Side Rendering](https://www.patterns.dev/react/streaming-ssr)
- [Next.js docs — loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)

출처:

- [patterns.dev — Streaming Server-Side Rendering](https://www.patterns.dev/react/streaming-ssr)
- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)
- [web.dev — Client-side rendering of HTML and interactivity](https://web.dev/articles/client-side-rendering-of-html-and-interactivity)
- [Next.js docs — loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)

### 선택적 하이드레이션

Selective Hydration

분류: React 18에서 정식 도입됐고 React 19에서도 같은 모델을 쓴다.

React 18이 스트리밍 SSR과 함께 도입한 방식으로, Suspense 경계마다 따로 하이드레이션한다. 전체 JavaScript가 다 오기를 기다리지 않고, 스트리밍으로 도착한 컴포넌트부터 하이드레이션해 상호작용할 수 있다. 예를 들어 느린 댓글 영역이 오기 전에도 나머지 페이지는 이미 동작한다.

언제 쓰나: 큰 SSR 페이지에서 하이드레이션 한 번이 긴 작업이 되어 INP·TBT를 망칠 때 쓴다. Suspense 경계를 나눌 수 있는 구조여야 효과가 있다.

구현 요령:

- 독립적으로 상호작용할 UI 덩어리(댓글, 사이드바, 차트)를 각각 <Suspense>로 감싼다
- 무거운 클라이언트 컴포넌트는 React.lazy()로 코드도 분리해 하이드레이션과 다운로드를 함께 미룬다
- hydrateRoot(domNode, <App/>)로 서버 HTML 위에 하이드레이션한다 — createRoot를 쓰면 HTML을 버리고 다시 그린다

주의할 점:

- 경계가 하나뿐이면 결국 전체를 한 번에 하이드레이션하는 것과 같다
- 경계 안 컴포넌트는 그 코드가 도착하기 전까지 반응하지 않는다 — 첫 화면에서 바로 누를 버튼은 무거운 경계 밖에 둔다

예시:

- [patterns.dev — Selective Hydration](https://www.patterns.dev/react/react-selective-hydration)

출처:

- [patterns.dev — Selective Hydration](https://www.patterns.dev/react/react-selective-hydration)
- [react.dev — hydrateRoot](https://react.dev/reference/react-dom/client/hydrateRoot)
- [react.dev — <Suspense>](https://react.dev/reference/react/Suspense)

### 점진적·지연 하이드레이션

Progressive / Lazy Hydration

분류: Vue 3.5+에서 lazy hydration API를 제공하고, Astro는 client:* 지시자로 지원한다(client:idle timeout은 astro@4.15.0, client:visible rootMargin은 astro@4.1.0에서 추가).

서버가 HTML은 전부 그리되, 하이드레이션을 조각으로 나눠 필요한 순간(유휴 시간, 화면에 보일 때, 사용자가 건드릴 때)에 실행한다. 초기 메인 스레드 작업이 줄어 로딩 중 응답성이 좋아진다.

언제 쓰나: 접힌 영역(below the fold)에 무거운 인터랙티브 컴포넌트가 많은 SSR 페이지에 쓴다. 첫 화면에서 바로 눌러야 하는 버튼에는 쓰지 않는다 — 클릭 순간 다운로드·하이드레이션 지연이 INP로 드러난다.

구현 요령:

- Vue 3.5+: defineAsyncComponent({ loader, hydrate: hydrateOnVisible() }) — hydrateOnIdle·hydrateOnInteraction("click")·hydrateOnMediaQuery도 있다
- hydrateOnInteraction은 하이드레이션을 일으킨 이벤트를 하이드레이션이 끝난 뒤 다시 재생한다(Vue 문서)
- Astro: client:idle={{timeout: 500}}, client:visible={{rootMargin: "200px"}}로 시점을 조절한다
- rootMargin을 주면 보이기 조금 전에 하이드레이션을 시작해 CLS와 클릭 지연을 줄인다

주의할 점:

- 지연된 컴포넌트가 하이드레이션 전에 레이아웃이 바뀌면 CLS가 생긴다 — 서버 HTML과 같은 크기를 유지한다
- "보일 때" 전략은 빠르게 스크롤하는 사용자에게 빈 상호작용 구간을 만든다

예시:

- [patterns.dev — Progressive Hydration](https://www.patterns.dev/react/progressive-hydration)
- [Vue.js docs — Async Components (Lazy Hydration)](https://vuejs.org/guide/components/async.html)

출처:

- [patterns.dev — Progressive Hydration](https://www.patterns.dev/react/progressive-hydration)
- [Vue.js docs — Async Components (Lazy Hydration)](https://vuejs.org/guide/components/async.html)
- [Astro docs — Template directives reference (client:*)](https://docs.astro.build/en/reference/directives-reference/)
- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)

### 아일랜드 아키텍처

Islands Architecture

분류: Katie Sylor-Miller(Etsy)가 이름 붙이고 Jason Miller가 2020년에 알렸다. Astro·Fresh·Marko 6·Enhance가 지원한다.

페이지 대부분을 정적 HTML로 두고, 상호작용이 필요한 작은 영역(아일랜드)만 각자 JavaScript를 받아 따로 하이드레이션한다. 아일랜드끼리는 React 트리나 상태 저장소를 공유하지 않는다. 상호작용이 없는 부분에는 하이드레이션 비용 자체가 없다.

언제 쓰나: 문서, 블로그, 마케팅, 커머스처럼 콘텐츠가 대부분인 사이트에 맞다. 화면 대부분이 서로 얽힌 상태를 공유하는 앱(편집기, 대시보드)이라면 아일랜드 사이 상태 공유가 불편해진다 — patterns.dev는 이것을 "대부분 정적" 영역을 벗어났다는 신호로 본다.

구현 요령:

- Astro: <Comments client:visible />처럼 컴포넌트마다 하이드레이션 시점을 지정한다 — load(높음)·idle(중간)·visible·media(낮음)·only
- client:idle은 requestIdleCallback을 쓰고, 지원하지 않는 브라우저에서는 load 이벤트로 대신한다
- Fresh(Deno)는 islands/ 폴더에 둔 컴포넌트만 인터랙티브해진다 — 디렉터리가 곧 지시자다
- Astro 문서는 서로 다른 아일랜드도 상태를 공유하고 통신할 수 있다고 안내한다 — 프레임워크에 묶이지 않는 작은 저장소를 둔다

주의할 점:

- 한 페이지에 아일랜드가 아주 많으면 각자 런타임을 들고 와 오히려 무거워질 수 있다 — 같은 프레임워크로 맞춘다
- 정적 HTML 영역은 클라이언트에서 다시 그릴 수 없다 — 바뀌어야 할 부분은 처음부터 아일랜드로 설계한다

예시:

- [patterns.dev — Islands Architecture](https://www.patterns.dev/vanilla/islands-architecture)
- [Astro docs — Islands architecture](https://docs.astro.build/en/concepts/islands/)

출처:

- [patterns.dev — Islands Architecture](https://www.patterns.dev/vanilla/islands-architecture)
- [Astro docs — Islands architecture](https://docs.astro.build/en/concepts/islands/)
- [Astro docs — Template directives reference (client:*)](https://docs.astro.build/en/reference/directives-reference/)

### 서버 아일랜드

Server Islands (deferred server rendering)

분류: Astro가 2024년 말 도입했고 Astro 5에서 정식이 됐다. Next.js의 Partial Prerendering과 목적이 비슷하다.

정적·캐시된 페이지 안에서 개인화되거나 느린 컴포넌트만 서버에서 따로, 나중에 렌더링해 끼워 넣는다. 첫 HTML에는 fallback만 들어가고, 컴포넌트는 별도 요청으로 렌더링돼 교체된다. 본문은 길게 캐시하면서 사용자별 부분만 동적으로 둔다.

언제 쓰나: 상품 페이지의 사용자 아바타·장바구니 수·개인 추천처럼 페이지 대부분은 같고 일부만 사용자마다 다를 때 쓴다. 주요 콘텐츠(LCP 요소)를 서버 아일랜드로 빼면 LCP가 늦어진다.

구현 요령:

- Astro: <Avatar server:defer><GenericAvatar slot="fallback" /></Avatar>
- 페이지 본문은 CDN에 길게 캐시하고, 서버 아일랜드 응답은 별도 캐시 정책을 둔다
- fallback은 실제 컴포넌트와 같은 크기로 만들어 교체 시 CLS를 막는다

주의할 점:

- 아일랜드마다 요청이 하나씩 늘어난다 — 한 페이지에 많이 두면 요청 폭주가 된다
- 서버 아일랜드 데이터는 GET 요청으로 받고 props는 암호화된 문자열로 URL 쿼리에 실린다 — 넘길 수 있는 타입이 제한되고(plain object·number·string·Array·Map·Set·Date 등) 큰 props는 URL을 키운다

예시:

- [Astro docs — Server islands](https://docs.astro.build/en/guides/server-islands/)

출처:

- [Astro docs — Server islands](https://docs.astro.build/en/guides/server-islands/)
- [patterns.dev — Islands Architecture](https://www.patterns.dev/vanilla/islands-architecture)

### React Server Components(RSC)

React Server Components

분류: React 19에서 안정화됐다. 2026년 기준 Next.js App Router가 대표 구현이며, react.dev는 번들러 구현용 API가 semver를 따르지 않는다고 명시한다.

컴포넌트를 실행 위치로 나눈다. 기본은 서버 컴포넌트로, async로 데이터를 직접 가져오고 DB·비밀 키에 접근하며 클라이언트 번들에 들어가지 않는다. 상호작용이 필요한 파일만 'use client'로 표시해 클라이언트 컴포넌트로 만든다.

언제 쓰나: 데이터 조회가 많은 React 앱에서 클라이언트 번들과 하이드레이션 범위를 줄이려 할 때 쓴다. 상호작용이 대부분인 화면에서는 이득이 작다. 프레임워크(Next.js App Router 등) 없이 직접 구현하는 것은 권하지 않는다 — 번들러 연동 API가 마이너 버전 사이에서도 바뀔 수 있다.

구현 요령:

- 'use client' 경계를 트리 아래쪽 잎(leaf)으로 내린다 — 경계 위 파일은 전부 서버에 남는다
- 마크다운 파서·코드 하이라이터·큰 날짜 라이브러리는 서버 컴포넌트에서 import한다 — patterns.dev 예시대로 클라이언트 바이트가 0이다
- 서버 컴포넌트에서 await로 데이터를 가져오고, 느린 부분은 <Suspense>로 감싸 스트리밍한다
- 쓰기 작업은 'use server' 파일의 Server Action으로 두고 클라이언트 컴포넌트에서 async 함수처럼 부른다(React 19 안정화)

주의할 점:

- 서버 컴포넌트에서는 훅과 이벤트 핸들러를 쓸 수 없다
- 서버→클라이언트로 넘기는 props는 직렬화 가능해야 한다
- 컴포넌트마다 await를 연달아 두면 서버 쪽 요청 워터폴이 생긴다 — 병렬 조회를 설계한다

예시:

- [patterns.dev — React Server Components](https://www.patterns.dev/react/react-server-components)

출처:

- [patterns.dev — React Server Components](https://www.patterns.dev/react/react-server-components)
- [react.dev — Server Components](https://react.dev/reference/rsc/server-components)

### Partial Prerendering(PPR)

Partial Prerendering

분류: 처음에는 실험 기능으로 나왔고(도입 버전 미확인), 2026-11 Next.js 문서 기준 cacheComponents 옵션 아래 Cache Components 모델의 일부로 설명된다.

한 라우트 안에서 정적으로 미리 만들 수 있는 부분은 빌드 때 정적 셸(static shell)로 만들고, 요청 시점 데이터가 필요한 부분은 Suspense fallback으로 남겨 스트리밍으로 채운다. 정적 셸은 CDN에서 즉시 나가므로 TTFB·FCP는 정적 사이트 수준이 되고, 동적 부분은 같은 응답 안에서 이어서 도착한다.

언제 쓰나: 대부분 정적이지만 장바구니·로그인 상태·재고 같은 일부만 동적인 페이지에 쓴다. 페이지 전체가 사용자마다 다르면 이득이 없다.

구현 요령:

- Next.js: next.config에 cacheComponents: true를 켜면 Suspense 경계가 정적 셸이 끝나고 스트리밍이 시작되는 지점이 된다
- 캐시해도 되는 함수·컴포넌트에는 'use cache' 지시자를 붙이고 cacheLife로 수명을 짝지어 정한다(문서 권장)
- 요청 시점 API(cookies, headers)를 읽는 컴포넌트는 <Suspense fallback>으로 감싼다 — 감싸지 않으면 개발 오버레이가 blocking-route 경고와 고치는 법을 보여 준다
- fallback을 실제 UI와 같은 크기의 스켈레톤으로 만들어 교체 시 CLS를 막는다

주의할 점:

- Suspense 경계를 너무 위에 두면 정적 셸이 거의 비어 이득이 사라진다
- Next.js의 캐시 설정 이름과 기본값은 버전마다 달라질 수 있다 — 프로젝트가 쓰는 버전의 문서를 확인한다

예시:

- [Next.js docs — Caching (Cache Components·use cache)](https://nextjs.org/docs/app/getting-started/caching)

출처:

- [Next.js docs — Caching (Cache Components·use cache)](https://nextjs.org/docs/app/getting-started/caching)
- [Next.js docs — Glossary (Partial Prerendering, static shell)](https://nextjs.org/docs/app/glossary)
- [patterns.dev — Rendering Patterns](https://www.patterns.dev/vanilla/rendering-patterns)

### 재개 가능성(Resumability, Qwik)

Resumability

분류: patterns.dev는 아일랜드·RSC와 함께 하이드레이션 비용을 줄이는 세 갈래 중 하나로 다룬다.

서버에서 실행을 멈춘 상태(리스너 위치, 컴포넌트 상태)를 HTML에 직렬화해 두고, 클라이언트는 하이드레이션 없이 그 자리에서 실행을 이어 간다. 기존 프레임워크가 클라이언트에서 컴포넌트를 다시 실행해 리스너를 찾는 것(replay)과 다르다. 이벤트가 일어나면 그 핸들러 코드만 내려받아 실행한다.

언제 쓰나: 첫 로드 JavaScript를 거의 0에 가깝게 유지해야 하는 대형 커머스·콘텐츠 사이트에 맞다. 생태계가 React보다 작고, 직렬화 제약을 따라야 한다는 점을 감안한다.

구현 요령:

- Qwik은 리스너, 내부 자료 구조, 앱 상태를 서버에서 HTML에 직렬화해 넘긴다
- 앱을 아주 작은 지연 로딩 청크로 쪼갠다 — 기존 프레임워크는 현재 렌더 트리에 있는 컴포넌트를 지연 로딩할 수 없고 이벤트 핸들러를 컴포넌트와 함께 받아야 한다는 것이 Qwik 문서의 설명이다
- 상태는 HTML에 직렬화되므로 직렬화할 수 없는 값(DOM 참조 등)을 상태에 두지 않는다

주의할 점:

- 첫 상호작용 시 네트워크 요청이 생길 수 있다 — 프리페치가 실패하면 클릭 응답이 늦어진다
- 하이드레이션 모델에 익숙한 팀은 사고방식 전환 비용이 크다

예시:

- [Qwik docs — Resumable vs. Hydration](https://qwik.dev/docs/concepts/resumable/)

출처:

- [Qwik docs — Resumable vs. Hydration](https://qwik.dev/docs/concepts/resumable/)
- [Qwik docs — Think Qwik](https://qwik.dev/docs/concepts/think-qwik/)
- [Qwik docs — Progressive (lazy loading)](https://qwik.dev/docs/concepts/progressive/)
- [patterns.dev — Islands Architecture](https://www.patterns.dev/vanilla/islands-architecture)

### 엣지 렌더링

Edge Rendering (Edge Runtime)

분류: 2026-02 갱신 Next.js 문서는 Edge Runtime을 렌더링 기본이 아닌 Proxy용으로 안내한다.

사용자와 가까운 CDN 엣지 서버에서 HTML을 렌더링하거나 응답을 조립한다. 원본 서버까지 왕복하지 않으므로 TTFB를 줄일 수 있다. 대신 실행 환경이 Web API 위주로 제한된다.

언제 쓰나: A/B 분기, 지역별 리다이렉트, 인증 검사, 가벼운 개인화처럼 데이터 원본에 자주 가지 않는 처리에 맞다. 렌더링 중 원본 DB를 여러 번 조회한다면 엣지와 DB 사이 왕복이 늘어 오히려 느려진다.

구현 요령:

- Next.js는 Node.js Runtime(기본, 렌더링용)과 Edge Runtime(Proxy용, 제한된 API)을 둔다
- 엣지에서는 캐시된 정적 셸을 내보내고 개인화 조각만 붙이는 구조가 효과가 크다
- Server-Timing으로 엣지 캐시 hit/miss를 기록해 실제 효과를 확인한다

주의할 점:

- Edge Runtime은 Node.js API를 전부 지원하지 않고 일부 패키지가 동작하지 않는다
- Next.js Edge Runtime은 ISR을 지원하지 않는다

예시:

- [Next.js docs — Edge Runtime](https://nextjs.org/docs/app/api-reference/edge)

출처:

- [Next.js docs — Edge Runtime](https://nextjs.org/docs/app/api-reference/edge)
- [web.dev — Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)

### MPA와 SPA 선택 기준

MPA vs SPA: choosing

분류: cross-document View Transitions(Chrome 126·Safari 18.2)와 Speculation Rules(Chrome 109, Safari 27.3 베타) 확산으로 MPA의 선택지가 넓어졌다(MDN BCD 2026-11 기준).

멀티 페이지 앱(MPA)은 페이지마다 서버에서 새 문서를 받고, 싱글 페이지 앱(SPA)은 한 문서 안에서 JavaScript가 화면을 바꾼다. 2026년에는 Speculation Rules·cross-document View Transitions·bfcache 덕분에 MPA도 즉시 전환과 애니메이션을 낼 수 있게 되어, "전환이 매끄러워야 하니 SPA"라는 근거가 약해졌다.

언제 쓰나: 콘텐츠 사이트, 커머스, 문서는 MPA(+SSG/SSR)를 기본으로 두고, 화면 상태를 오래 유지해야 하는 편집기·메신저·대시보드는 SPA를 고른다. 혼합도 흔하다 — Netflix는 랜딩 페이지를 서버 렌더링하고 상호작용이 많은 페이지의 JavaScript를 미리 받아 둔다(web.dev 사례).

구현 요령:

- MPA 전환 속도: <script type="speculationrules">로 다음 페이지를 prerender한다
- MPA 전환 애니메이션: 두 문서 모두에 @view-transition { navigation: auto; }
- MPA 뒤로 가기: unload 핸들러를 없애고 Cache-Control: no-store를 남발하지 않아 bfcache 대상이 되게 한다
- SPA라면 soft navigation 측정(Chrome 151부터 기본 활성)을 켜서 라우트 전환별 LCP·INP를 따로 본다

주의할 점:

- SPA는 라우트 전환마다 Core Web Vitals가 따로 잡히지 않아 필드 지표가 실제보다 좋아 보일 수 있다
- MPA라도 페이지마다 같은 큰 번들을 다시 실행하면 이점이 사라진다 — 페이지별 JavaScript를 줄인다

예시:

- [patterns.dev — View Transitions](https://www.patterns.dev/vanilla/view-transitions)
- [Chrome for Developers — Cross-document view transitions for multi-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)

출처:

- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)
- [Chrome for Developers — Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages)
- [Chrome for Developers — Cross-document view transitions for multi-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- [web.dev — Back/forward cache](https://web.dev/articles/bfcache)
- [Chrome for Developers — Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations)

### Cross-document View Transitions로 MPA 전환

Cross-document View Transitions for MPAs

분류: MDN BCD(2026-11-19) 기준 @view-transition navigation: Chrome·Edge 126, Safari 18.2, Firefox 프리뷰. 같은 문서 전환(startViewTransition)은 Firefox 144부터 지원.

같은 출처의 페이지 이동 사이에 브라우저가 이전 화면과 새 화면의 스냅숏으로 전환 애니메이션을 만든다. 라우터나 JavaScript 프레임워크 없이 MPA에서도 SPA 같은 화면 전환을 낼 수 있다.

언제 쓰나: 콘텐츠 사이트·커머스에서 목록→상세처럼 이어지는 이동에 연속성을 주고 싶을 때 쓴다. 다른 출처로 가는 이동, 브라우저 UI(주소창 등)로 시작한 이동에는 적용되지 않는다. 모션을 줄이길 원하는 사용자에게는 끈다.

구현 요령:

- 두 문서 모두: @view-transition { navigation: auto; }
- 같은 요소를 이어 붙이려면 양쪽에서 같은 view-transition-name을 준다(한 페이지에서 이름은 고유해야 한다)
- 전환 직전·직후 조정은 pageswap(떠나는 문서)·pagereveal(들어오는 문서) 이벤트에서 event.viewTransition으로 한다
- 새 페이지의 핵심 요소가 파싱되기 전에 전환이 시작되지 않게 <link rel="expect" href="#hero" blocking="render">를 쓴다(MDN BCD 기준 Chrome 124, Safari 18.2)
- @media (prefers-reduced-motion: reduce)에서 애니메이션을 끄거나 줄인다

주의할 점:

- 렌더 블로킹을 과하게 걸면 LCP가 늦어진다 — 꼭 필요한 요소만 기다리게 한다
- Firefox는 2026-11 기준 프리뷰 단계라 점진적 향상으로만 쓴다

예시:

- [Chrome for Developers — Cross-document view transitions for multi-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- [Astro docs — View transitions](https://docs.astro.build/en/guides/view-transitions/)

출처:

- [Chrome for Developers — Cross-document view transitions for multi-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [MDN — Using the View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)


## Core Web Vitals (10개)

### Core Web Vitals 기준값과 75퍼센타일 평가

Core Web Vitals thresholds (p75)

분류: INP는 FID의 후속 지표다. 2025~2026년 Safari 26.2·Firefox가 LCP와 Event Timing(interactionId)을 지원하면서 Chrome 밖에서도 측정할 수 있게 됐다(MDN BCD 기준).

Google이 사용자 경험 핵심 지표로 정한 LCP(로딩), INP(응답성), CLS(시각 안정성)다. 페이지 로드의 75퍼센타일을 모바일·데스크톱으로 나눠 평가하고, 세 지표가 모두 "좋음"이어야 통과다. 진단용 보조 지표로 TTFB·FCP·TBT를 함께 본다.

언제 쓰나: 성능 목표를 정할 때 출발점으로 쓴다. 평균이 아니라 p75를 봐야 느린 사용자 4명 중 1명의 경험이 드러난다. 랩 도구(Lighthouse) 점수만으로 통과 여부를 판단하지 않는다 — 판정은 필드 데이터 기준이다.

구현 요령:

- LCP ≤ 2.5초, INP ≤ 200ms, CLS ≤ 0.1이 "좋음"이다(web.dev)
- INP는 200~500ms "개선 필요", 500ms 초과 "나쁨"
- 보조 지표: FCP ≤ 1.8초(3.0초 초과 나쁨), TTFB ≤ 0.8초(1.8초 초과 나쁨) — TTFB는 Core Web Vital이 아니므로 LCP를 해치지 않으면 꼭 맞출 필요는 없다
- TBT는 랩 지표로, 평균 모바일 하드웨어에서 200ms 미만을 목표로 한다
- Web Almanac 2025: Core Web Vitals를 통과한 사이트는 모바일 48%, 데스크톱 56%

주의할 점:

- Lighthouse는 INP를 잴 수 없다(사용자 입력이 없음) — 랩에서는 TBT를 INP 대신 본다
- 페이지 유형마다 p75가 다르다 — 사이트 전체 평균만 보면 나쁜 템플릿이 가려진다

예시:

- [web.dev — Web Vitals](https://web.dev/articles/vitals)

출처:

- [web.dev — Web Vitals](https://web.dev/articles/vitals)
- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)
- [web.dev — First Contentful Paint (FCP)](https://web.dev/articles/fcp)
- [web.dev — Time to First Byte (TTFB)](https://web.dev/articles/ttfb)
- [web.dev — Total Blocking Time (TBT)](https://web.dev/articles/tbt)
- [web.dev — How the Core Web Vitals metrics thresholds were defined](https://web.dev/articles/defining-core-web-vitals-thresholds)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)

### LCP 하위 구간 분해 진단

LCP subparts breakdown

분류: web.dev optimize-lcp 가이드에서 정리됐고, 2025-02부터 CrUX에도 LCP 리소스 유형·하위 구간 데이터가 들어갔다.

LCP를 TTFB, 리소스 로드 지연(resource load delay), 리소스 로드 시간(load duration), 요소 렌더 지연(render delay) 네 구간으로 나눠 어디서 시간이 새는지 찾는다. 네 구간은 겹치거나 빈틈 없이 더해져 LCP가 된다.

언제 쓰나: LCP가 나쁠 때 무엇부터 고칠지 정하는 첫 단계로 쓴다. 이미지 압축부터 하는 습관을 피하게 해 준다 — web.dev 분석에 따르면 대부분의 사이트에서 로드 시간보다 TTFB와 로드 지연이 더 크다.

구현 요령:

- 잘 최적화된 페이지의 비율: TTFB ~40%, 로드 지연 <10%, 로드 시간 ~40%, 렌더 지연 <10%
- CrUX p75 중앙값(LCP "나쁨" 사이트): TTFB 2,270ms, 이미지 로드 지연 1,290ms, 로드 시간 350ms, 렌더 지연 360ms
- DevTools Performance 패널의 LCP 인사이트, Lighthouse, web-vitals attribution 빌드가 구간을 바로 보여 준다
- 한 구간만 줄이면 시간이 다른 구간으로 옮겨갈 수 있다 — 이미지를 줄였는데 렌더 지연이 늘어나는지 확인한다

주의할 점:

- 비율을 절대 시간 목표로 바꾸지 않는다 — web.dev는 구간끼리 상대적으로만 의미가 있다고 경고한다

예시:

- [web.dev blog — Common misconceptions about how to optimize LCP](https://web.dev/blog/common-misconceptions-lcp)

출처:

- [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)
- [web.dev blog — Common misconceptions about how to optimize LCP](https://web.dev/blog/common-misconceptions-lcp)
- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)

### LCP 리소스를 HTML에서 바로 발견되게 하기

Make the LCP resource discoverable

분류: preload scanner는 모든 주요 브라우저에 있다. web.dev는 리소스 로드 지연 제거를 LCP 최적화의 첫 단계로 둔다.

LCP 이미지가 CSS 배경이나 JavaScript로만 참조되면 브라우저의 preload scanner가 HTML을 읽을 때 찾지 못해 다운로드가 늦게 시작된다. HTML 안에 <img src> 또는 srcset으로 두거나 preload로 미리 알려 리소스 로드 지연을 0에 가깝게 만든다.

언제 쓰나: 히어로 이미지·대표 썸네일이 LCP 요소인 페이지 전부에 적용한다. LCP가 텍스트라면 웹폰트와 렌더 블로킹 CSS 쪽을 본다.

구현 요령:

- <img src="hero.avif" fetchpriority="high" width="1200" height="600" alt="..."> — HTML에 직접 둔다
- CSS 배경·JS로만 넣는 경우: <link rel="preload" as="image" href="hero.avif" fetchpriority="high">
- 반응형이면 preload에 imagesrcset·imagesizes를 함께 준다
- LCP 이미지에는 절대 loading="lazy"를 붙이지 않는다 — Web Almanac 2025 기준 모바일 페이지 17%가 LCP 이미지를 지연 로딩한다

주의할 점:

- 클라이언트 렌더링으로 <img>를 나중에 만들면 preload scanner가 볼 수 없다 — SSR/SSG로 HTML에 넣는다
- preload만 하고 fetchpriority="high"를 빼면 as 유형의 기본 우선순위로 받는다(web.dev)

예시:

- [Harry Roberts — Optimising Largest Contentful Paint](https://csswizardry.com/2022/03/optimising-largest-contentful-paint/)

출처:

- [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)
- [web.dev — Preload responsive images](https://web.dev/articles/preload-responsive-images)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)
- [Harry Roberts — Optimising Largest Contentful Paint](https://csswizardry.com/2022/03/optimising-largest-contentful-paint/)

### fetchpriority로 리소스 우선순위 조정

Fetch Priority API (fetchpriority)

분류: MDN BCD 기준 img fetchpriority: Chrome 101, Safari 17.2, Firefox 132 — 2024년 말부터 주요 브라우저 모두 지원.

img·link·script·iframe에 fetchpriority="high|low|auto"를 달아 같은 유형 안에서 상대적 우선순위를 알려 준다. 이미지는 기본 우선순위가 낮아 LCP 이미지도 늦게 받는 경우가 많은데, high로 올리면 LCP가 앞당겨진다.

언제 쓰나: LCP 이미지에 high를, 캐러셀의 보이지 않는 슬라이드나 중요하지 않은 async 스크립트에 low를 준다. 여러 요소에 high를 남발하면 의미가 없다.

구현 요령:

- <img src="hero.webp" fetchpriority="high"> — Google Flights 테스트에서 LCP가 2.6초→1.9초로 줄었다(web.dev)
- fetch("/api", { priority: "low" })로 분석용 요청 같은 비핵심 fetch를 뒤로 미룬다
- <link rel="preload" ... fetchpriority="high">처럼 preload와 함께 쓴다 — preload만으로는 높은 우선순위가 보장되지 않는다(Web Almanac 2025)
- Web Almanac 2025: LCP 이미지가 있는 모바일 페이지의 17%가 fetchpriority="high"를 쓴다(2024년 15%)

주의할 점:

- LCP 이미지가 화면 크기마다 다르면 잘못된 요소에 high를 줄 수 있다 — Philip Walton은 과거 방문의 LCP 데이터로 동적으로 정하는 방법을 소개한다
- fetchpriority="low"를 LCP 이미지에 실수로 다는 사례가 0.3% 있다(Web Almanac 2025)

예시:

- [Philip Walton — Dynamic LCP Priority: Learning from Past Visits](https://philipwalton.com/articles/dynamic-lcp-priority/)

출처:

- [web.dev — Optimize resource loading with the Fetch Priority API](https://web.dev/articles/fetch-priority)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)
- [MDN — <img> element (fetchpriority, loading, decoding)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img)
- [Philip Walton — Dynamic LCP Priority: Learning from Past Visits](https://philipwalton.com/articles/dynamic-lcp-priority/)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### TTFB 줄이기

Reduce Time to First Byte

분류: TTFB 자체는 오래된 지표이고, web.dev가 "좋음 0.8초 이하, 나쁨 1.8초 초과"를 대략적 기준으로 제시한다.

TTFB는 내비게이션 요청부터 응답 첫 바이트까지의 시간으로, 리다이렉트·DNS·TLS·서버 처리가 모두 들어간다. FCP·LCP 같은 이후 지표에 그대로 더해지므로 TTFB가 크면 LCP를 맞추기 어렵다.

언제 쓰나: LCP 하위 구간에서 TTFB 비중이 클 때 먼저 손댄다. 필드 TTFB가 랩보다 훨씬 크면 리다이렉트·캐시 미스·네트워크 차이를 의심한다.

구현 요령:

- Server-Timing: db;dur=53, ssr;dur=120 형식으로 백엔드 단계별 시간을 응답 헤더에 실어 RUM에서 본다
- 광고·단축 URL 같은 교차 출처 리다이렉트와 http→https, 슬래시 리다이렉트를 줄인다
- HTML도 CDN 엣지 캐시에 둔다 — 개인화가 필요하면 PPR·서버 아일랜드로 그 부분만 뺀다
- 서비스 워커가 있으면 Navigation Preload를 켜 워커 부팅과 네트워크 요청을 병렬로 돌린다
- Web Almanac 2025: 좋은 TTFB 비율은 데스크톱 55%, 모바일 44%

주의할 점:

- 랩 도구는 최종 URL로 측정해 리다이렉트 지연을 놓친다 — 필드 데이터를 기준으로 본다

예시:

- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)

출처:

- [web.dev — Time to First Byte (TTFB)](https://web.dev/articles/ttfb)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)
- [web.dev Learn Performance — General HTML performance](https://web.dev/learn/performance/general-html-performance)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)

### INP 구간 분해: 입력 지연·처리 시간·표시 지연

INP phases: input delay, processing, presentation delay

분류: INP는 FID를 이은 Core Web Vital이다. MDN BCD 기준 Event Timing interactionId: Chrome 96, Firefox 144, Safari 26.2.

하나의 상호작용 지연을 세 구간으로 나눈다. 입력 지연은 핸들러가 시작되기 전까지(다른 긴 작업 때문), 처리 시간은 핸들러 실행, 표시 지연은 핸들러가 끝난 뒤 다음 프레임이 그려지기까지다. INP는 대체로 가장 느린 상호작용이며, 상호작용 50번마다 가장 느린 1개를 빼고 계산한다.

언제 쓰나: INP가 200ms를 넘을 때 어느 구간이 원인인지 먼저 확인한다. 구간마다 처방이 다르다 — 입력 지연은 다른 작업 쪼개기, 처리 시간은 핸들러 줄이기, 표시 지연은 DOM과 렌더 범위 줄이기.

구현 요령:

- 입력 지연: 로딩 중 하이드레이션·서드파티 스크립트·setInterval 타이머가 만드는 긴 작업을 찾는다
- 처리 시간: 핸들러에서 화면 갱신만 먼저 하고 나머지는 scheduler.yield() 뒤로 미룬다
- 표시 지연: 큰 innerHTML 갱신, 큰 DOM의 레이아웃·스타일 재계산을 줄인다
- web-vitals/attribution의 onINP가 inputDelay·processingDuration·presentationDelay와 LoAF 스크립트 정보를 준다

주의할 점:

- 클릭 한 번에 pointerdown·pointerup·click 핸들러가 모두 같은 프레임에 들어간다 — 하나만 보면 원인을 놓친다
- 랩에서는 재현되지 않는 경우가 많다 — 필드 attribution 수집이 먼저다

예시:

- [web.dev — Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp)

출처:

- [web.dev — Interaction to Next Paint (INP)](https://web.dev/articles/inp)
- [web.dev — Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp)
- [web.dev — Optimize input delay](https://web.dev/articles/optimize-input-delay)
- [web.dev — Client-side rendering of HTML and interactivity](https://web.dev/articles/client-side-rendering-of-html-and-interactivity)
- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)

### 긴 작업 쪼개기와 scheduler.yield()

Break up long tasks with scheduler.yield()

분류: MDN BCD(2026-11-19) 기준 scheduler.yield: Chrome·Edge 129, Firefox 142, Safari 미지원.

메인 스레드에서 50ms를 넘는 작업을 긴 작업이라 하며, 실행 중에는 브라우저가 입력에 응답하지 못한다. 작업 중간에 메인 스레드로 양보(yield)하면 그 사이에 입력 처리와 렌더링이 끼어들 수 있다. scheduler.yield()는 양보한 뒤 이어지는 작업을 다른 대기 작업보다 먼저 실행해 순서도 지킨다.

언제 쓰나: 큰 배열 처리, 여러 함수를 잇달아 부르는 핸들러, 앱 초기화처럼 50ms를 넘는 작업에 쓴다. 한 작업 단위가 원래 짧다면 쪼갤 필요가 없다.

구현 요령:

- async function save(){ updateUI(); await scheduler.yield(); saveToDB(); sendAnalytics(); }
- 반복문: 마지막 양보 후 50ms가 지났을 때만 await scheduler.yield()를 넣어 오버헤드를 줄인다(web.dev 예시 패턴)
- 폴백: globalThis.scheduler?.yield ? scheduler.yield() : new Promise(r => setTimeout(r, 0))
- setTimeout을 다섯 번 넘게 중첩하면 브라우저가 최소 5ms 지연을 붙인다 — 잦은 양보에는 scheduler.yield가 낫다

주의할 점:

- setTimeout(0)으로 양보하면 이어지는 작업이 큐 맨 뒤로 가서 다른 스크립트에 밀린다
- Safari는 2026-11 기준 scheduler.yield를 지원하지 않는다 — 폴백 필수

예시:

- [web.dev — Optimize long tasks](https://web.dev/articles/optimize-long-tasks)

출처:

- [web.dev — Optimize long tasks](https://web.dev/articles/optimize-long-tasks)
- [Chrome for Developers — Use scheduler.yield() to break up long tasks](https://developer.chrome.com/blog/use-scheduler-yield)
- [MDN — Scheduler: yield() method](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 이벤트 핸들러에서 화면 갱신 먼저 하기

Prioritize visual feedback in event handlers

분류: INP 도입과 함께 web.dev optimize-inp 가이드로 정리됐다.

클릭 핸들러가 저장, 분석 전송, 다른 컴포넌트 갱신까지 한 번에 하면 다음 프레임이 늦어져 INP가 나빠진다. 사용자가 볼 결과(버튼 상태, 스피너, 선택 표시)를 먼저 그리고 나머지는 다음 작업으로 미룬다.

언제 쓰나: 폼 제출, 필터 적용, 장바구니 추가처럼 핸들러가 여러 일을 하는 곳에 쓴다. 미룬 작업이 실패할 수 있다면 실패를 사용자에게 다시 알리는 경로도 만든다.

구현 요령:

- requestAnimationFrame(() => setTimeout(work, 0)) 또는 await scheduler.yield()로 다음 페인트 뒤에 무거운 일을 실행한다
- React: 급하지 않은 상태 갱신은 startTransition으로 감싸 입력 반응을 막지 않게 한다
- 분석 전송은 navigator.sendBeacon이나 requestIdleCallback으로 보낸다
- 스타일을 바꾼 직후 offsetHeight 같은 레이아웃 값을 읽지 않는다(강제 동기 레이아웃)

주의할 점:

- 미룬 작업이 나중에 다시 긴 작업이 되면 다음 상호작용의 입력 지연으로 옮겨갈 뿐이다 — 미룬 작업도 쪼갠다

예시:

- [web.dev — Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp)

출처:

- [web.dev — Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp)
- [web.dev — Optimize long tasks](https://web.dev/articles/optimize-long-tasks)
- [react.dev — useTransition](https://react.dev/reference/react/useTransition)
- [web.dev — Debounce your input handlers](https://web.dev/articles/debounce-your-input-handlers)

### 레이아웃 이동 막기: 이미지·임베드 크기 예약

Reserve space for images and embeds (CLS)

분류: CLS는 session window(이동 간격 1초 미만, 창 최대 5초) 방식으로 계산한다. aspect-ratio와 width·height 기반 비율 계산은 주요 브라우저가 모두 지원한다.

크기를 모르는 이미지·iframe·임베드가 늦게 로드되면 아래 콘텐츠가 밀려 CLS가 생긴다. width·height 속성이나 aspect-ratio로 공간을 미리 잡아 두면 로드 전후 레이아웃이 같다.

언제 쓰나: 모든 이미지·동영상·iframe에 기본으로 적용한다. CLS는 페이지 수명 전체에서 1초 간격·최대 5초 창(session window)으로 묶인 이동 중 가장 큰 묶음으로 계산된다는 점을 기억한다.

구현 요령:

- <img width="640" height="360" style="width:100%;height:auto"> — 브라우저가 속성에서 aspect-ratio를 계산해 공간을 잡는다
- 반응형 임베드: .embed { aspect-ratio: 16 / 9; width: 100%; }
- <picture>에서 아트 디렉션으로 비율이 바뀌면 <source>마다 width·height를 준다
- 사용자 입력 후 500ms 안의 이동은 CLS에서 빠진다 — 그보다 긴 SPA 전환은 포함된다

주의할 점:

- Lighthouse는 첫 로드만 보므로 스크롤 후 지연 로딩으로 생기는 이동을 놓친다 — 필드 CLS를 본다

예시:

- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)

출처:

- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)
- [web.dev — Cumulative Layout Shift (CLS)](https://web.dev/articles/cls)
- [web.dev — Setting height and width on images is important again (aspect-ratio)](https://web.dev/articles/aspect-ratio)
- [MDN — aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/aspect-ratio)

### 레이아웃 이동 막기: 광고·동적 콘텐츠 공간 예약

Reserve space for ads and late-loading content

분류: web.dev optimize-cls 가이드(Osmani·Pollard)가 계속 갱신 중이다.

광고, 쿠키 배너, 추천 위젯처럼 나중에 끼어드는 콘텐츠가 흔한 CLS 원인이다. 들어올 자리를 min-height나 aspect-ratio로 미리 잡고, 공간을 잡을 수 없는 콘텐츠는 화면 아래쪽이나 사용자 행동 뒤로 옮긴다.

언제 쓰나: 광고 슬롯, A/B 테스트로 삽입되는 배너, 무한 스크롤로 붙는 목록에 쓴다. 상단 고정 알림 바를 로드 뒤에 끼워 넣는 패턴은 피한다.

구현 요령:

- .ad-slot { min-height: 250px; } 처럼 슬롯이 받을 크기로 예약하고, 광고가 오지 않아도 공간을 접지 말고 자리표시자를 남긴다
- 들어올 콘텐츠를 예약할 수 없으면 뷰포트 위쪽이 아니라 아래쪽에 넣는다 — 위쪽 삽입일수록 이동량이 크다
- 알림·배너는 레이아웃을 밀지 않는 오버레이(position: fixed)나 미리 잡은 스켈레톤 자리에 띄운다
- 애니메이션은 top·height 대신 transform으로 해서 레이아웃 이동으로 잡히지 않게 한다

주의할 점:

- 예약한 공간을 없애는 것도 넣는 것만큼 CLS를 만든다(web.dev)
- 자리표시자가 너무 크면 빈 공간이 생긴다 — 슬롯별 실제 크기 분포를 보고 정한다

예시:

- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)

출처:

- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)
- [web.dev — Cumulative Layout Shift (CLS)](https://web.dev/articles/cls)


## 로딩 최적화 (28개)

### 라우트 단위 코드 스플리팅

Route-based code splitting

분류: 2010년대 중반 webpack의 동적 import 지원으로 정착했다. 2026년 주요 메타 프레임워크는 라우트 분할을 기본으로 한다.

앱 전체를 하나의 번들로 보내지 않고 라우트(페이지)마다 청크를 나눠, 지금 연 페이지에 필요한 코드만 받게 한다. 시작 시 파싱·컴파일·실행할 JavaScript가 줄어 TBT와 로딩 중 INP가 좋아진다.

언제 쓰나: 라우트가 여러 개인 SPA·SSR 앱 전부에 기본으로 적용한다. Next.js·SvelteKit·Nuxt 같은 파일 기반 라우터는 이미 라우트별로 나눈다 — 이때는 라우트 안의 큰 컴포넌트를 더 쪼갤지를 본다.

구현 요령:

- React Router 등 수동 라우팅: const Settings = lazy(() => import("./Settings")) + <Suspense>
- DevTools Coverage 패널로 로드 중 쓰이지 않는 코드 비율을 보고 쪼갤 후보를 찾는다
- Lighthouse "JavaScript 실행 시간" 감사는 2초에서 경고, 3.5초에서 실패한다 — 라우트별 실행 시간을 이 기준과 비교한다
- SvelteKit은 기본으로 코드 스플리팅·자산 preload·파일 해싱을 해 준다(공식 문서)

주의할 점:

- 청크를 너무 잘게 나누면 요청 수와 압축 효율이 나빠진다 — 큰 번들 하나가 작은 번들 여러 개보다 압축이 잘 된다(patterns.dev)
- 다음 라우트 청크를 미리 받아 두지 않으면 전환 순간 대기가 생긴다 — prefetch와 짝을 짓는다

예시:

- [patterns.dev — Bundle Splitting](https://www.patterns.dev/vanilla/bundle-splitting)

출처:

- [web.dev Learn Performance — Code-split JavaScript](https://web.dev/learn/performance/code-split-javascript)
- [patterns.dev — Bundle Splitting](https://www.patterns.dev/vanilla/bundle-splitting)
- [SvelteKit docs — Performance](https://svelte.dev/docs/kit/performance)
- [react.dev — lazy](https://react.dev/reference/react/lazy)

### 컴포넌트 단위 동적 import

Component-level dynamic import

분류: import()는 ES2020 표준이며 모든 현대 브라우저가 지원한다.

import()는 모듈을 실행 중에 비동기로 불러 Promise를 돌려주는 표준 문법이다. 번들러는 import() 지점마다 별도 청크를 만든다. 모달, 에디터, 차트처럼 처음에 보이지 않는 무거운 컴포넌트를 필요할 때 받는다.

언제 쓰나: 첫 화면에 없는 큰 컴포넌트, 특정 사용자만 쓰는 기능(관리자 패널), 큰 라이브러리를 감싼 컴포넌트에 쓴다. 첫 화면에 바로 보이는 컴포넌트를 동적으로 불러오면 오히려 LCP·CLS가 나빠진다.

구현 요령:

- React: const Chart = lazy(() => import("./Chart")); <Suspense fallback={<ChartSkeleton/>}><Chart/></Suspense>
- Next.js: const Map = dynamic(() => import("./Map"), { ssr: false }) — next/dynamic은 React.lazy와 Suspense를 합친 것이다
- Next.js App Router에서 서버 컴포넌트는 자동으로 코드 분할된다 — 지연 로딩은 클라이언트 컴포넌트에 적용한다
- 이름 붙은 export는 lazy(() => import("./x").then(m => ({ default: m.Named })))로 감싼다

주의할 점:

- lazy()를 컴포넌트 함수 안에서 호출하면 렌더마다 새 컴포넌트가 되어 상태가 초기화된다 — 모듈 최상위에서 선언한다(react.dev)
- fallback 크기가 실제 컴포넌트와 다르면 CLS가 생긴다

예시:

- [patterns.dev — Dynamic Import](https://www.patterns.dev/vanilla/dynamic-import)
- [Next.js docs — Lazy Loading](https://nextjs.org/docs/app/guides/lazy-loading)

출처:

- [MDN — import()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)
- [patterns.dev — Dynamic Import](https://www.patterns.dev/vanilla/dynamic-import)
- [react.dev — lazy](https://react.dev/reference/react/lazy)
- [Next.js docs — Lazy Loading](https://nextjs.org/docs/app/guides/lazy-loading)

### 트리 셰이킹과 sideEffects

Tree shaking & sideEffects

분류: Rollup이 처음 대중화했고 webpack 2+, esbuild, Vite, Turbopack이 모두 지원한다. optimizePackageImports는 2026-10 Next.js 문서 기준 experimental 옵션이다.

번들러가 ES 모듈의 정적 import/export 구조를 분석해 쓰지 않는 export를 번들에서 빼는 것이다. 모듈 최상위에서 부수 효과(전역 수정, 폴리필 등록)가 있으면 번들러는 안전을 위해 지우지 못한다. 패키지가 부수 효과가 없음을 선언하면 더 많이 지워진다.

언제 쓰나: 라이브러리를 고를 때, 그리고 사내 공용 패키지를 배포할 때 확인한다. CommonJS(require)로만 배포된 패키지는 트리 셰이킹이 잘 되지 않는다.

구현 요령:

- import { debounce } from "lodash-es"처럼 ESM 배포판에서 이름으로 가져온다 — 전체 기본 export(import _ from)는 피한다
- 패키지 package.json에 "sideEffects": false, 또는 CSS 등 부수 효과 파일만 배열로 적는다
- 아이콘·유틸리티처럼 export가 수백 개인 패키지는 Next.js experimental.optimizePackageImports: ["icon-library"]로 import 해석을 최적화한다(일부 라이브러리는 자동 적용)
- 번들 분석기로 실제로 빠졌는지 확인한다 — 트리 셰이킹은 프로덕션 빌드·minify 단계에서 일어난다

주의할 점:

- sideEffects: false를 잘못 선언하면 필요한 CSS import나 폴리필이 사라진다
- 동적으로 키를 골라 쓰는 코드(obj[name])는 번들러가 사용 여부를 판단할 수 없다

예시:

- [patterns.dev — Tree Shaking](https://www.patterns.dev/vanilla/tree-shaking)

출처:

- [patterns.dev — Tree Shaking](https://www.patterns.dev/vanilla/tree-shaking)
- [MDN Glossary — Tree shaking](https://developer.mozilla.org/en-US/docs/Glossary/Tree_shaking)
- [Next.js docs — Optimizing package bundling](https://nextjs.org/docs/app/guides/package-bundling)

### 번들 분석

Bundle analysis

분류: Web Almanac 2024 기준 중앙값 JavaScript는 모바일 558KB, 데스크톱 613KB로 매년 늘고 있다.

번들에 어떤 모듈이 얼마나 들어 있는지 트리맵 등으로 보여 줘, 큰 의존성·중복 패키지·실수로 들어간 코드를 찾게 한다. 성능 예산을 넘겼을 때 무엇을 뺄지 정하는 근거가 된다.

언제 쓰나: 새 의존성을 추가할 때, 번들 크기가 갑자기 늘었을 때, 정기 점검 때 쓴다. 분석 결과의 크기는 압축 전(stat)·minify 후(parsed)·gzip/brotli 후 크기가 다르다는 점을 구분해 읽는다.

구현 요령:

- Next.js 16.1+: npx next analyze(Turbopack 모듈 그래프 기반), webpack 빌드는 @next/bundle-analyzer
- webpack: webpack-bundle-analyzer 플러그인 — stat·parsed·gzip 크기를 트리맵으로 보여 준다
- Vite/Rollup: rollup-plugin-visualizer로 treemap·sunburst·network 그림을 만든다
- 같은 라이브러리의 버전이 둘 이상 들어갔는지, 날짜·국제화 라이브러리의 로케일 파일이 통째로 들어갔는지 먼저 본다

주의할 점:

- 분석은 한 번 하고 끝내면 다시 늘어난다 — size-limit 같은 CI 감시와 묶는다

예시:

- [GitHub — webpack/webpack-bundle-analyzer](https://github.com/webpack/webpack-bundle-analyzer)
- [GitHub — btd/rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer)

출처:

- [Next.js docs — Optimizing package bundling](https://nextjs.org/docs/app/guides/package-bundling)
- [GitHub — webpack/webpack-bundle-analyzer](https://github.com/webpack/webpack-bundle-analyzer)
- [GitHub — btd/rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer)
- [HTTP Archive Web Almanac 2024 — JavaScript](https://almanac.httparchive.org/en/2024/javascript)

### 플랫폼 기능으로 의존성 덜어내기

Replace dependencies with Baseline platform features

분류: 2026-08 Smashing Magazine 글 기준. Baseline 표시는 MDN·web.dev 문서의 브라우저 지원 상자에서 볼 수 있다.

브라우저가 기본으로 제공하게 된 기능(Intl 포맷터, structuredClone, 네이티브 dialog·popover 등)으로 라이브러리를 대체해 번들 자체를 줄인다. Baseline은 WebDX Community Group이 주요 브라우저(Chrome·Edge·Firefox·Safari)에서 기능을 안전하게 쓸 수 있는지 알려 주는 표시다.

언제 쓰나: 오래된 프로젝트의 의존성을 정기적으로 다시 볼 때 쓴다. 지원해야 하는 브라우저 범위가 Baseline보다 넓으면(구형 iOS 등) 폴리필 비용과 비교한다.

구현 요령:

- timeago.js(1KB gz) → Intl.RelativeTimeFormat, numeral(3.9KB gz) → Intl.NumberFormat, humanize-duration(6.6KB gz) → Intl.DurationFormat
- Smashing 글 기준 중간 규모 앱에서 플랫폼이 대신할 수 있는 의존성이 60~90KB(minify+gzip) 정도 나온다
- new Intl.NumberFormat("en", { notation: "compact" }).format(1200000) // "1.2M"
- browserslist 대상을 Baseline 기준으로 좁혀 트랜스파일·폴리필 양도 줄인다

주의할 점:

- Intl 출력 형식이 라이브러리와 미세하게 다를 수 있다 — 스냅숏 테스트로 확인한다

예시:

- [Smashing Magazine — How Baseline Can Help You Ship Less JavaScript (Jad Joubran, 2026-08)](https://www.smashingmagazine.com/2026/08/how-baseline-can-help-ship-less-javascript/)

출처:

- [Smashing Magazine — How Baseline Can Help You Ship Less JavaScript (Jad Joubran, 2026-08)](https://www.smashingmagazine.com/2026/08/how-baseline-can-help-ship-less-javascript/)

### 상호작용 시 import

Import on interaction

분류: Addy Osmani의 patterns.dev(2021~) 글로 정리된 이름이다.

채팅 위젯, 동영상 플레이어, 이모지 피커처럼 사용자가 버튼을 눌러야 쓰는 기능의 코드를 그 클릭 순간에 받는다. 첫 로드에서 해당 JavaScript가 빠져 TBT가 줄어든다.

언제 쓰나: 사용 빈도가 낮고 크기가 큰 기능에 쓴다. 클릭 후 다운로드가 체감될 만큼 크다면 hover·focus 때 미리 받기 시작하거나 파사드로 첫 반응을 즉시 보여 준다.

구현 요령:

- button.addEventListener("click", async () => { const { openChat } = await import("./chat.js"); openChat(); }, { once: true })
- pointerenter·focus에서 import()를 먼저 시작해 클릭 시점의 대기를 줄인다
- 로딩 중에는 버튼에 즉시 스피너·비활성 상태를 보여 INP 체감을 지킨다
- patterns.dev가 정리한 로딩 단계: 즉시(eager) → 라우트 지연 → 상호작용 시 → 뷰포트 진입 시 → prefetch → preload

주의할 점:

- 오프라인이거나 느린 네트워크에서 클릭이 실패할 수 있다 — import() 실패를 잡아 다시 시도 UI를 보여 준다

예시:

- [patterns.dev — Import On Interaction](https://www.patterns.dev/vanilla/import-on-interaction)

출처:

- [patterns.dev — Import On Interaction](https://www.patterns.dev/vanilla/import-on-interaction)
- [MDN — import()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)

### 뷰포트 진입 시 import

Import on visibility

분류: IntersectionObserver는 모든 현대 브라우저가 지원한다.

처음에는 화면 밖에 있는 컴포넌트를 IntersectionObserver로 지켜보다가, 뷰포트 근처에 오면 코드를 받아 렌더링한다. 스크롤하지 않는 사용자는 그 코드를 받지 않는다.

언제 쓰나: 긴 페이지 아래쪽의 리뷰, 추천 상품, 지도처럼 무겁고 접힌 영역에 있는 컴포넌트에 쓴다. 첫 화면 안의 컴포넌트에는 쓰지 않는다.

구현 요령:

- new IntersectionObserver(([e], obs) => { if (e.isIntersecting) { import("./Reviews.js"); obs.disconnect(); } }, { rootMargin: "200px" })
- rootMargin으로 보이기 조금 전에 시작해 빈 화면 구간을 줄인다
- Astro는 client:visible, Vue는 hydrateOnVisible로 같은 일을 선언적으로 한다
- 자리 표시용 스켈레톤에 실제 높이를 줘서 로드 뒤 CLS를 막는다

주의할 점:

- 빠른 스크롤에서는 콘텐츠가 비어 보이는 순간이 생긴다

예시:

- [patterns.dev — Import On Visibility](https://www.patterns.dev/vanilla/import-on-visibility)

출처:

- [patterns.dev — Import On Visibility](https://www.patterns.dev/vanilla/import-on-visibility)
- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Astro docs — Template directives reference (client:*)](https://docs.astro.build/en/reference/directives-reference/)

### preload

rel=preload

분류: MDN BCD 기준 Chrome 50, Firefox 85, Safari 11.1부터 지원.

<link rel="preload">는 브라우저가 늦게 발견할 리소스(CSS 안의 폰트, JS가 넣는 히어로 이미지 등)를 지금 바로 받으라고 지시한다. 받아 두기만 하고 실행·적용은 하지 않는다.

언제 쓰나: 현재 페이지에서 반드시 쓰이고 늦게 발견되는 리소스에만 쓴다. HTML에서 이미 보이는 리소스, 다음 페이지용 리소스(prefetch 대상)에는 쓰지 않는다.

구현 요령:

- <link rel="preload" href="/fonts/x.woff2" as="font" type="font/woff2" crossorigin> — 폰트는 같은 출처여도 crossorigin이 필요하다
- as 속성은 필수다 — 우선순위 결정과 캐시 매칭에 쓰인다
- HTTP 헤더로도 보낼 수 있다: Link: </app.css>; rel=preload; as=style
- 이미지 preload는 fetchpriority="high"를 함께 준다

주의할 점:

- 과용하면 LCP·FCP에 필요한 리소스와 대역폭을 다툰다 — patterns.dev는 상호작용을 위해 히어로 이미지·폰트를 늦추는 일을 경고한다
- preload하고 몇 초 안에 쓰지 않으면 콘솔 경고가 뜬다 — 쓰지 않는 preload는 낭비다

예시:

- [patterns.dev — Preload](https://www.patterns.dev/vanilla/preload)

출처:

- [MDN — rel=preload](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload)
- [web.dev — Preload critical assets to improve loading speed](https://web.dev/articles/preload-critical-assets)
- [patterns.dev — Preload](https://www.patterns.dev/vanilla/preload)
- [web.dev Learn Performance — Resource hints](https://web.dev/learn/performance/resource-hints)

### modulepreload

rel=modulepreload

분류: MDN BCD 기준 Chrome 66, Firefox 115, Safari 17 — 2023년부터 주요 브라우저 모두 지원.

ES 모듈은 받은 뒤에야 다음 의존성을 알 수 있어 import 체인이 깊으면 요청이 차례로 이어진다. <link rel="modulepreload">는 모듈과 의존성을 미리 받아 파싱·컴파일까지 해 둬 이 워터폴을 줄인다.

언제 쓰나: 번들러 없이 네이티브 ESM을 쓰거나, Vite처럼 모듈 청크를 많이 만드는 빌드에서 첫 화면에 필요한 청크에 쓴다. 번들러가 modulepreload를 자동으로 넣어 주는지 먼저 확인한다(Vite 등 도구별 동작은 미확인).

구현 요령:

- <link rel="modulepreload" href="/js/app.js">
- preload as=script와 달리 모듈 맵에 등록되고 crossorigin 처리를 맞춰 준다 — preload로 모듈을 받으면 crossorigin 불일치로 두 번 받을 수 있다(web.dev)
- 의존성 트리 전체를 다 나열하지 말고 첫 화면에 필요한 상위 모듈 위주로 둔다

주의할 점:

- 과용하면 preload와 같은 대역폭 경쟁 문제가 생긴다

예시:

- [web.dev — Preload modules](https://web.dev/articles/modulepreload)

출처:

- [web.dev — Preload modules](https://web.dev/articles/modulepreload)
- [MDN — rel=modulepreload](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/modulepreload)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### preconnect와 dns-prefetch

preconnect & dns-prefetch

분류: MDN BCD 기준 preconnect: Chrome 46, Firefox 39, Safari 11.1.

preconnect는 곧 쓸 다른 출처와 DNS 조회·TCP·TLS 연결을 미리 맺어 둔다. dns-prefetch는 DNS 조회만 미리 하는 더 가벼운 힌트다. 이미지 CDN·폰트 서버·API 도메인처럼 중요한 교차 출처 리소스의 연결 시간을 줄인다.

언제 쓰나: 첫 화면에 꼭 쓰는 교차 출처 2~3곳에만 preconnect를 쓰고, 나머지는 dns-prefetch로 둔다. 자기 출처에는 의미가 없다.

구현 요령:

- <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin> — CORS로 받는 폰트는 crossorigin을 빼면 연결을 다시 맺는다
- <link rel="dns-prefetch" href="https://analytics.example.com">
- 사례: Andy Davies가 이미지 CDN에 preconnect를 걸어 중앙값 400ms, 95퍼센타일 1초 이상 빨라졌다(patterns.dev 인용)
- 103 Early Hints로 보내면 서버가 HTML을 만드는 동안 연결을 시작할 수 있다

주의할 점:

- 브라우저는 10초 안에 쓰지 않은 연결을 닫는다 — 쓰지 않는 preconnect는 CPU·소켓 낭비다(web.dev)

예시:

- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)

출처:

- [web.dev — Establish network connections early (preconnect, dns-prefetch)](https://web.dev/articles/preconnect-and-dns-prefetch)
- [web.dev Learn Performance — Resource hints](https://web.dev/learn/performance/resource-hints)
- [MDN — rel=preconnect](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preconnect)
- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)

### prefetch

rel=prefetch

분류: MDN BCD(2026-11) 기준 Chrome·Firefox 지원, Safari는 플래그 뒤.

다음 페이지에서 쓸 가능성이 높은 리소스를 낮은 우선순위로 미리 받아 HTTP 캐시에 둔다. 현재 페이지 로딩과 경쟁하지 않도록 브라우저가 여유 있을 때 받는다.

언제 쓰나: 다음 단계가 거의 확실한 흐름(장바구니→결제, 목록→상세)의 청크나 데이터에 쓴다. 페이지 전체를 미리 렌더링하려면 Speculation Rules가 낫다. 데이터 절약 모드 사용자에게는 끈다.

구현 요령:

- <link rel="prefetch" href="/checkout.js"> 또는 HTTP 헤더 Link: </js/chat-widget.js>; rel=prefetch
- quicklink: 뷰포트 안 링크를 IntersectionObserver로 찾아 requestIdleCallback 시점에, 느린 연결·saveData가 아니면 prefetch한다
- patterns.dev 설명대로 HTML, HTTP 헤더, 서비스 워커, Webpack 같은 번들러 설정 중 한 곳에서 prefetch를 건다

주의할 점:

- Safari는 rel=prefetch를 기본으로 켜지 않는다(MDN BCD 기준 플래그 뒤) — Safari에서는 효과가 없다고 보고 설계한다
- 쓰지 않을 리소스를 많이 받으면 사용자 데이터를 낭비한다

예시:

- [patterns.dev — Prefetch](https://www.patterns.dev/vanilla/prefetch)
- [GitHub — GoogleChromeLabs/quicklink](https://github.com/GoogleChromeLabs/quicklink)

출처:

- [MDN — rel=prefetch](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prefetch)
- [patterns.dev — Prefetch](https://www.patterns.dev/vanilla/prefetch)
- [GitHub — GoogleChromeLabs/quicklink](https://github.com/GoogleChromeLabs/quicklink)
- [web.dev Learn Performance — Prefetching, prerendering, and service worker precaching](https://web.dev/learn/performance/prefetching-prerendering-precaching)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### Speculation Rules API

Speculation Rules API (prefetch / prerender)

분류: MDN BCD(2026-11-19) 기준 Chrome·Edge 109+, Safari 27.3(베타), Firefox 프리뷰(부분). WordPress·Shopify 등 플랫폼 기본 탑재가 늘고 있다(규모 미확인).

<script type="speculationrules">에 JSON으로 다음에 갈 가능성이 높은 URL을 적으면, 브라우저가 문서를 미리 받거나(prefetch) 보이지 않는 탭에서 통째로 렌더링해 둔다(prerender). prerender된 페이지로 이동하면 거의 즉시 뜨고 LCP가 0에 가깝다.

언제 쓰나: MPA에서 다음 페이지 이동을 즉시로 만들고 싶을 때 쓴다. 로그아웃·장바구니 추가처럼 GET으로 상태가 바뀌는 URL은 반드시 제외한다. prerender는 메모리와 대역폭을 더 쓴다.

구현 요령:

- 문서 규칙: { "prerender": [{ "where": { "and": [{ "href_matches": "/*" }, { "not": { "href_matches": "/logout" } }] }, "eagerness": "moderate" }] }
- eagerness — conservative: pointerdown/touchstart, moderate: 데스크톱에서 링크 위 200ms hover(모바일은 2025-08부터 뷰포트 휴리스틱), eager: 데스크톱 10ms hover(Chrome 143부터), immediate: 규칙을 보자마자
- Chrome 한도: immediate는 prefetch 50·prerender 10, 그 외는 FIFO로 2개(모바일 eager·moderate prefetch는 6개)
- 분석 스크립트는 document.prerendering을 확인하고 prerenderingchange 이벤트 뒤에 페이지뷰를 보낸다
- 목록 규칙의 기본 eagerness는 immediate, 문서 규칙의 기본은 conservative

주의할 점:

- prerender 중에도 서버 요청과 일부 스크립트가 실행된다 — 서버 측 부수 효과와 노출 집계를 점검한다
- Safari는 27.3 베타, Firefox는 프리뷰 단계(URL 목록 prefetch만)라 2026-11 기준 Chromium 중심 기능이다

예시:

- [Chrome for Developers — Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages)

출처:

- [Chrome for Developers — Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages)
- [MDN — Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation_Rules_API)
- [Chrome for Developers — Speculation rules improvements](https://developer.chrome.com/blog/speculation-rules-improvements)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 103 Early Hints

103 Early Hints

분류: MDN BCD 기준 Chrome 103, Firefox 120, Safari 17. HTTP/2 Server Push(Chrome 106에서 기본 비활성)의 대안으로 자리 잡았다.

서버가 최종 HTML을 만드는 동안(server think-time) 먼저 103 상태 코드로 preconnect·preload 힌트를 보낸다. 브라우저는 그 사이 연결을 맺고 중요 리소스를 받기 시작한다. Shopify·Cloudflare 관측에서 LCP가 수백 ms, 테스트 사이트에서 최대 1초 빨라졌다(Chrome 문서).

언제 쓰나: SSR이 느려 TTFB가 긴 페이지에 맞다. HTML이 CDN에서 즉시 나가는 정적 페이지에서는 이득이 작다 — 그때는 일반 Link 헤더나 <link>로 충분하다.

구현 요령:

- HTTP/1.1 103 Early Hints + Link: <https://cdn.example.com>; rel=preconnect, </hero.avif>; rel=preload; as=image
- HTML의 preload를 그대로 옮기지 말고, preload scanner가 늦게 찾는 리소스(폰트, CSS 배경 이미지)를 고른다
- 보안·호환성 때문에 HTTP/2 이상에서만 보내는 것을 권한다(MDN)
- 랜딩 페이지 트래픽 상위 페이지부터 적용해 효과를 RUM으로 확인한다

주의할 점:

- 브라우저는 첫 번째 103 응답만 처리하고, 교차 출처 리다이렉트가 일어나면 버린다(MDN)
- 최종 응답이 다른 페이지(리다이렉트·오류)가 되면 미리 받은 리소스가 낭비된다

예시:

- [Chrome for Developers — Faster page loads using server think-time with Early Hints](https://developer.chrome.com/docs/web-platform/early-hints)

출처:

- [Chrome for Developers — Faster page loads using server think-time with Early Hints](https://developer.chrome.com/docs/web-platform/early-hints)
- [MDN — 103 Early Hints](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103)
- [Chrome for Developers — Removing HTTP/2 Server Push from Chrome](https://developer.chrome.com/blog/removing-push)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 이미지·iframe 네이티브 지연 로딩

Native lazy loading (loading="lazy")

분류: MDN BCD 기준 img loading: Chrome 77, Firefox 75, Safari 15.4 / iframe loading: Firefox 121, Safari 16.4.

img·iframe에 loading="lazy"를 주면 브라우저가 뷰포트에서 일정 거리 안으로 들어올 때까지 다운로드를 미룬다. JavaScript 라이브러리 없이 접힌 영역의 이미지와 임베드 비용을 없앤다.

언제 쓰나: 첫 화면 밖의 이미지, 댓글·지도·동영상 iframe에 쓴다. 첫 화면 안 이미지, 특히 LCP 이미지에는 절대 쓰지 않는다.

구현 요령:

- <img src="a.avif" loading="lazy" width="400" height="300" alt="">
- Chrome의 거리 기준: 4G 이상 1250px, 3G 이하 2500px(2020년 조정) — 4G에서 지연 로딩 이미지의 97.5%가 보이기 10ms 안에 로드 완료
- <iframe src="..." loading="lazy" width="600" height="400"> — 예시에서 즉시 로딩은 3MB를 받는다(web.dev)
- video에도 loading="lazy"가 생겨 poster·autoplay까지 뷰포트 근처로 미룬다 — MDN BCD 기준 Chrome 150+ 실험 기능, 미지원 브라우저는 속성을 무시한다

주의할 점:

- width·height를 함께 주지 않으면 로드 순간 CLS가 생긴다
- Web Almanac 2025: 모바일 페이지의 17%가 LCP 이미지를 지연 로딩한다 — CMS가 모든 이미지에 자동으로 붙이는지 확인한다

예시:

- [web.dev — Browser-level image lazy loading for the web](https://web.dev/articles/browser-level-image-lazy-loading)
- [web.dev — It's time to lazy-load offscreen iframes!](https://web.dev/articles/iframe-lazy-loading)

출처:

- [web.dev Learn Performance — Lazy load images and iframes](https://web.dev/learn/performance/lazy-load-images-and-iframe-elements)
- [web.dev — Browser-level image lazy loading for the web](https://web.dev/articles/browser-level-image-lazy-loading)
- [web.dev — It's time to lazy-load offscreen iframes!](https://web.dev/articles/iframe-lazy-loading)
- [MDN — Lazy loading](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 서드파티 스크립트 로딩 전략

Third-party script loading strategy

분류: 2026-10 Next.js 문서 기준 worker 전략은 여전히 실험 기능이다.

분석·광고·채팅·A/B 테스트 스크립트는 직접 제어할 수 없으면서 메인 스레드와 네트워크를 크게 쓴다. 필요성 점검 → 지연 실행 → 연결 미리 맺기 → 대체(파사드·워커) 순서로 줄인다.

언제 쓰나: 모든 서드파티 추가 시 성능 예산 검토를 거치게 한다. 쿠키 동의 관리자·봇 탐지처럼 페이지 전체에 먼저 필요한 것만 앞에 둔다.

구현 요령:

- <script defer>를 기본으로 쓰고, 독립적인 스크립트만 async — defer는 파싱이 끝난 뒤 순서대로, async는 받는 즉시 실행돼 파서를 멈춘다
- Next.js <Script strategy>: beforeInteractive(동의 관리자·봇 탐지), afterInteractive(기본), lazyOnload(유휴 시간), worker(실험적, Partytown)
- 중요한 서드파티 도메인에 preconnect, 나머지는 dns-prefetch
- 태그 매니저 안의 오래된 태그를 정기적으로 지운다

주의할 점:

- async 스크립트도 실행되는 순간 긴 작업을 만들어 INP를 해친다 — 실행 시점까지 미룬다
- 자체 호스팅으로 옮기면 업데이트를 놓칠 수 있다 — 버전 관리 계획이 필요하다

예시:

- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)

출처:

- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)
- [web.dev — Loading Third-Party JavaScript](https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript)
- [web.dev — Efficiently load third-party JavaScript](https://web.dev/articles/efficiently-load-third-party-javascript)
- [Next.js docs — Script Component](https://nextjs.org/docs/app/api-reference/components/script)

### 서드파티 임베드 파사드

Third-party facades

분류: lite-youtube-embed(Paul Irish)가 대표 구현이다.

파사드는 실제 임베드(YouTube 플레이어, 채팅 위젯, 지도)처럼 보이는 정적 요소다. 사용자가 클릭하기 전까지 진짜 iframe·스크립트를 받지 않아 첫 로드 비용이 거의 없다. Lighthouse가 "파사드로 지연 로딩할 수 있는 서드파티" 감사로 찾아 준다.

언제 쓰나: 동영상 임베드, 고객 지원 채팅, 소셜 임베드처럼 클릭해야 쓰는 위젯에 쓴다. 자동 재생이 필요한 히어로 동영상에는 맞지 않는다.

구현 요령:

- <lite-youtube videoid="ogfYd705cRs"></lite-youtube> — lite-youtube-embed는 일반 iframe 대비 약 224배 빠르게 렌더링한다고 밝힌다
- 파사드 클릭 시 실제 iframe을 넣고 autoplay로 재생해 클릭 한 번으로 이어지게 한다
- 채팅 위젯은 버튼 모양 파사드를 두고 클릭 시 import()로 SDK를 받는다
- pointerover 때 preconnect를 걸어 클릭 후 대기를 줄인다

주의할 점:

- 파사드의 접근성(버튼 역할, 키보드 조작, 대체 텍스트)을 실제 위젯 수준으로 맞춘다
- 첫 클릭에 위젯이 늦게 떠 사용자가 다시 누르지 않도록 로딩 표시를 즉시 보인다

예시:

- [GitHub — paulirish/lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed)

출처:

- [Chrome for Developers — Lazy load third-party resources with facades](https://developer.chrome.com/docs/lighthouse/performance/third-party-facades)
- [GitHub — paulirish/lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed)
- [patterns.dev — Import On Interaction](https://www.patterns.dev/vanilla/import-on-interaction)

### Partytown

Partytown (third-party scripts in a web worker)

분류: 현재 문서는 partytown.qwik.dev에 있다. 공식 문서 스스로 모든 시나리오 동작을 보장하지 않는다고 밝힌다.

서드파티 스크립트를 웹 워커에서 실행해 메인 스레드를 앱 코드에 남겨 두는 라이브러리다. 워커에서 DOM에 동기식으로 접근하는 것처럼 보이게 하려고 서비스 워커·동기 XHR 또는 Atomics와 Proxy로 통신 계층을 만든다.

언제 쓰나: 분석 픽셀·태그 매니저처럼 DOM을 적게 건드리고 실행 시점이 덜 중요한 스크립트에 시험해 볼 만하다. DOM을 많이 조작하거나 사용자 입력에 즉시 반응해야 하는 스크립트에는 맞지 않는다.

구현 요령:

- 대상 스크립트를 <script type="text/partytown">으로 바꾼다 — 이 속성이 없으면 Partytown은 아무것도 옮기지 않는다
- Next.js <Script strategy="worker">, Astro·Nuxt 통합으로도 쓴다
- 교차 출처 스크립트가 CORS를 허용하지 않으면 프록시 설정이 필요하다

주의할 점:

- 워커 안의 DOM 작업은 일부러 느리게(throttle) 처리되고, 동기 접근마다 수 ms가 걸린다(Partytown 문서)
- 네트워크 탭에 proxytown 요청이 수백 개 보일 수 있다 — 서비스 워커가 가로채는 로컬 처리다
- Partytown 스스로 모든 경우에 동작한다고 보장하지 않는다 — 스크립트별로 검증한다

예시:

- [Partytown docs](https://partytown.qwik.dev/)

출처:

- [Partytown docs](https://partytown.qwik.dev/)
- [Partytown — How does Partytown work](https://partytown.qwik.dev/how-does-partytown-work/)
- [Partytown — Trade-Offs](https://partytown.qwik.dev/trade-offs)
- [Partytown — Partytown Scripts (type="text/partytown")](https://partytown.qwik.dev/partytown-scripts)
- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)

### HTTP/2·HTTP/3

HTTP/2 & HTTP/3

분류: HTTP/2는 RFC 9113, HTTP/3은 RFC 9114(MDN). 브라우저별 HTTP/3 지원 버전은 이번 조사에서 확인하지 못했다.

HTTP/2는 이진 프로토콜이자 한 연결에서 여러 요청을 동시에 주고받는 다중화(multiplexing) 프로토콜이다. HTTP/1.1에서는 각 리소스 다운로드를 기다려야 다음 요청을 보낼 수 있었다(head-of-line 블로킹). HTTP/3은 같은 의미 체계를 유지하면서 전송 계층을 TCP 대신 UDP 위의 QUIC으로 바꿔 지연을 줄이고 HTTP 계층의 head-of-line 블로킹을 없앤다.

언제 쓰나: CDN·호스팅에서 HTTP/2와 HTTP/3을 켜는 것이 기본이다. 패킷 손실이 잦은 모바일 네트워크에서 HTTP/3의 이득이 크다고 알려져 있다(수치 미확인).

구현 요령:

- CDN 설정에서 HTTP/3(QUIC)을 켠다 — 브라우저는 Alt-Svc 같은 방법으로 HTTP/3 엔드포인트를 알게 된다(MDN은 Alt-Svc를 2016년에 생긴 확장으로 소개한다)
- HTTP/1.1 시절의 우회(여러 도메인으로 나누기, 과도한 파일 합치기)를 계속 쓸지 다시 본다 — 다중화 환경에서는 이득이 줄어든다(일반 권고, 수치 미확인)
- HTTP/2 Server Push는 쓰지 않는다 — Chrome 106부터 기본 비활성, 사용률은 HTTP/2 사이트의 0.7%까지 줄었다. 대신 103 Early Hints를 쓴다
- DevTools Network 패널 Protocol 열에서 h2·h3를 확인한다

주의할 점:

- 다중화가 있어도 리소스 우선순위는 여전히 중요하다 — fetchpriority·preload를 함께 쓴다

예시:

- [MDN — Evolution of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP)

출처:

- [MDN — Evolution of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP)
- [MDN Glossary — HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP_3)
- [Chrome for Developers — Removing HTTP/2 Server Push from Chrome](https://developer.chrome.com/blog/removing-push)

### 텍스트 압축: Brotli·zstd

Text compression: Brotli & Zstandard

분류: MDN BCD 기준 br: Chrome 50, Firefox 44, Safari 11 / zstd: Chrome 123, Firefox 126, Safari 26.3.

HTML·CSS·JS·JSON·SVG 같은 텍스트 응답을 압축해 전송 크기를 줄인다. Brotli는 비슷한 압축 수준에서 gzip보다 압축률이 높고, Zstandard(zstd)는 서버 압축 CPU 비용이 적어 동적 응답에 유리하다.

언제 쓰나: 모든 텍스트 응답에 기본으로 적용한다. 이미 압축된 형식(JPEG·AVIF·WOFF2·MP4)은 다시 압축하지 않는다.

구현 요령:

- 정적 자산은 빌드 때 최고 수준으로 미리 압축(.br)해 두고, 동적 HTML은 서버에서 낮은 수준으로 실시간 압축한다(patterns.dev의 정적·동적 압축 구분)
- 사례: Oyo는 gzip에서 Brotli로 바꿔 15~20%, Wix는 21~25% 줄였다(patterns.dev 인용)
- Content-Encoding: br / zstd — 서버는 요청의 Accept-Encoding을 보고 고른다
- 많은 호스팅·CDN이 기본으로 Brotli를 켜 준다 — 먼저 설정을 확인한다

주의할 점:

- 압축 효율은 묶음이 클수록 좋다 — 청크를 지나치게 잘게 나누면 압축 이득이 줄어든다

예시:

- [patterns.dev — Compressing JavaScript](https://www.patterns.dev/vanilla/compression)
- [web.dev — Codelab: Minify and compress network payloads with brotli](https://web.dev/articles/codelab-text-compression-brotli)

출처:

- [patterns.dev — Compressing JavaScript](https://www.patterns.dev/vanilla/compression)
- [web.dev — Codelab: Minify and compress network payloads with brotli](https://web.dev/articles/codelab-text-compression-brotli)
- [Chrome for Developers — New in Chrome 123 (zstd)](https://developer.chrome.com/blog/new-in-chrome-123)
- [MDN — Content-Encoding](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 공유 사전 압축(Compression Dictionary Transport)

Compression Dictionary Transport (shared dictionaries)

분류: MDN BCD(2026-11) 기준 Chrome·Edge 130, Firefox 프리뷰, Safari 미지원. 실험 기능 표시.

이전에 받은 리소스(예: 이전 버전 번들)를 압축 사전으로 써서, 새 버전과의 차이만 보내는 방식이다. 자주 배포하는 사이트에서 Chrome 팀은 경우에 따라 90% 이상의 압축률을 보고했다. Brotli(dcb)와 Zstandard(dcz) 두 형식이 있다.

언제 쓰나: 배포가 잦고 재방문 사용자가 많은 앱의 JS·CSS에 시험해 볼 만하다. 2026-11 기준 Chromium만 지원하므로 다른 브라우저에는 일반 Brotli/zstd가 그대로 나간다.

구현 요령:

- 응답에 Use-As-Dictionary: match="/js/app.*.js" 를 붙여 사전으로 등록한다
- 다음 요청에 브라우저가 Available-Dictionary 헤더를 보내면 서버는 Content-Encoding: dcb 또는 dcz로 차이만 압축해 보낸다
- MDN의 Compression Dictionary Transport 가이드에 최신 문법이 있다(Chrome 블로그 안내)

주의할 점:

- 서버·CDN이 사전 버전별 캐시 키를 관리해야 한다 — Vary 처리 실수 시 잘못된 응답이 캐시될 수 있다(구현 세부는 MDN 가이드 확인)

예시:

- [Chrome for Developers — Supercharge compression efficiency with shared dictionaries](https://developer.chrome.com/blog/shared-dictionary-compression)

출처:

- [Chrome for Developers — Supercharge compression efficiency with shared dictionaries](https://developer.chrome.com/blog/shared-dictionary-compression)
- [MDN — Content-Encoding](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Encoding)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### HTTP 캐시: 해시 파일명 + 긴 max-age

HTTP caching with fingerprinted URLs

분류: Cache-Control은 HTTP/1.1부터 있고 RFC 9111로 정리됐다.

파일 내용 해시를 이름에 넣고(app.x234dff.css) 1년 동안 캐시하게 하면, 내용이 바뀔 때만 URL이 바뀌어 새로 받는다. HTML은 짧게 캐시하거나 매번 재검증해 새 해시 파일을 가리키게 한다. 재방문 시 네트워크 요청 자체가 사라진다.

언제 쓰나: 빌드 도구가 해시를 붙이는 모든 정적 자산(JS·CSS·폰트·이미지)에 쓴다. 해시가 없는 URL에 긴 max-age를 주면 긴급 수정이 사용자에게 전달되지 않는다.

구현 요령:

- 해시 자산: Cache-Control: public, max-age=31536000, immutable
- HTML: Cache-Control: no-cache — "캐시하지 말라"가 아니라 "쓰기 전에 매번 재검증하라"는 뜻이다(Harry Roberts)
- 민감 정보 페이지만 no-store — no-store는 bfcache 대상에서도 빠지게 할 수 있다
- CDN과 브라우저 수명을 다르게: max-age=60, s-maxage=3600
- 쿼리 문자열(?v=1.2)보다 파일명 해시가 캐시 무효화에 안전하다

주의할 점:

- immutable은 새로고침 시 재검증을 생략하게 하지만 MDN BCD 기준 Chrome은 이 지시어를 지원하지 않는다(Firefox·Safari 지원) — 해시 파일명이 핵심이고 immutable은 덤이다
- must-revalidate를 빼면 캐시가 원본과 끊겼을 때 낡은 응답을 줄 수 있다

예시:

- [Harry Roberts — Cache-Control for Civilians](https://csswizardry.com/2019/03/cache-control-for-civilians/)

출처:

- [web.dev — Prevent unnecessary network requests with the HTTP Cache](https://web.dev/articles/http-cache)
- [Harry Roberts — Cache-Control for Civilians](https://csswizardry.com/2019/03/cache-control-for-civilians/)
- [MDN — Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### stale-while-revalidate

Cache-Control: stale-while-revalidate

분류: RFC 5861. MDN BCD 기준 Chrome 75, Firefox 68, Safari 14.

max-age가 지난 뒤에도 정해진 시간 동안은 낡은 캐시를 즉시 쓰고, 그 사이 백그라운드에서 재검증해 다음 요청에 새 응답을 쓰게 한다. 즉시성과 최신성의 균형을 잡는다.

언제 쓰나: 자주 갱신되지만 몇 분 늦어도 괜찮은 API 응답, 서드파티 라이브러리, 아바타 이미지에 쓴다. 가격·재고처럼 정확해야 하는 값에는 쓰지 않는다.

구현 요령:

- Cache-Control: max-age=1, stale-while-revalidate=59 — 1초까지는 신선, 2~60초는 낡은 응답을 즉시 쓰고 재검증
- 지원하지 않는 브라우저는 이 값을 조용히 무시하고 max-age만 따른다
- CDN도 같은 지시어를 지원하는지 확인한다 — 엣지에서 쓰면 원본 지연이 사용자에게 보이지 않는다
- 서비스 워커에서는 Workbox의 StaleWhileRevalidate 전략이 같은 동작을 한다

주의할 점:

- 재검증 실패 시 얼마나 오래 낡은 응답을 허용할지 stale-if-error로 따로 정한다

예시:

- [web.dev — Keeping things fresh with stale-while-revalidate](https://web.dev/articles/stale-while-revalidate)

출처:

- [web.dev — Keeping things fresh with stale-while-revalidate](https://web.dev/articles/stale-while-revalidate)
- [MDN — Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)
- [Harry Roberts — Cache-Control for Civilians](https://csswizardry.com/2019/03/cache-control-for-civilians/)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### ETag와 조건부 요청

ETag & conditional requests

분류: HTTP/1.1부터 있는 표준(RFC 9110).

ETag는 응답 내용의 식별자다. 캐시가 낡으면 브라우저가 If-None-Match로 ETag를 보내고, 서버는 내용이 같으면 본문 없이 304 Not Modified를 돌려준다. Last-Modified/If-Modified-Since는 같은 일을 시각으로 한다.

언제 쓰나: HTML·API처럼 짧게 캐시하거나 no-cache로 매번 재검증하는 응답에 쓴다. 해시 파일명 자산은 재검증 자체가 필요 없게 만드는 편이 낫다.

구현 요령:

- ETag: "33a64df5" → 다음 요청 If-None-Match: "33a64df5" → 304
- 여러 서버가 같은 파일에 다른 ETag를 만들지 않게 내용 해시 기반으로 생성한다
- 약한 검증자 W/"..."는 의미상 같은 내용(압축 차이 등)에 쓴다

주의할 점:

- 304도 왕복 1회는 든다 — 재방문 속도의 핵심은 재검증이 아니라 긴 max-age다

예시:

- [MDN — ETag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag)

출처:

- [MDN — ETag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag)
- [web.dev — Prevent unnecessary network requests with the HTTP Cache](https://web.dev/articles/http-cache)

### 서비스 워커 캐싱 전략

Service worker caching strategies

분류: Jake Archibald의 Offline Cookbook이 전략 이름을 정리했고 Workbox가 그 이름을 그대로 쓴다.

서비스 워커는 페이지의 네트워크 요청을 가로채 캐시와 네트워크 중 어디서 응답할지 코드로 정한다. 요청 유형마다 Cache only, Network only, Cache first, Network first, Stale-while-revalidate 중 맞는 전략을 고른다.

언제 쓰나: 재방문이 많은 앱, 오프라인 지원이 필요한 PWA, 앱 셸 구조에 쓴다. HTTP 캐시만으로 충분한 단순 사이트에는 복잡도만 늘 수 있다.

구현 요령:

- 해시 정적 자산·폰트: Cache first(캐시에 없으면 네트워크 후 저장)
- HTML·API: Network first(실패 시 캐시) 또는 Stale-while-revalidate
- 설치 단계에서 앱 셸을 precache한다(Offline Cookbook의 "on install" 패턴)
- Workbox 같은 라이브러리로 전략·만료·캐시 크기 제한을 선언적으로 설정한다
- 요청 처리 순서: 서비스 워커 캐시 → HTTP 캐시 → 네트워크

주의할 점:

- 서비스 워커 캐시와 HTTP 캐시의 만료 정책이 다르면 어느 쪽 데이터가 나가는지 헷갈린다 — 한 곳에서 수명을 관리한다
- 서비스 워커 부팅 시간이 내비게이션에 더해질 수 있다 — Navigation Preload를 켠다

예시:

- [web.dev — The Offline Cookbook](https://web.dev/articles/offline-cookbook)

출처:

- [Chrome for Developers — Strategies for service worker caching (Workbox)](https://developer.chrome.com/docs/workbox/caching-strategies-overview)
- [web.dev — The Offline Cookbook](https://web.dev/articles/offline-cookbook)
- [web.dev — Service worker caching and HTTP caching](https://web.dev/articles/service-worker-caching-and-http-caching)
- [MDN — Using Service Workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)

### Navigation Preload

Service worker Navigation Preload

분류: Facebook의 요청으로 Chrome 59에 들어갔고 현재 주요 브라우저가 지원한다(web.dev, Safari·Firefox 버전은 미확인).

서비스 워커가 꺼져 있다가 깨어나는 데 시간이 걸리면, 그동안 내비게이션 요청이 시작되지 못해 TTFB가 늘어난다. Navigation Preload를 켜면 워커가 부팅되는 동안 브라우저가 네트워크 요청을 병렬로 시작한다.

언제 쓰나: 서비스 워커가 HTML 요청을 Network first로 처리하는 사이트에서 켠다. HTML을 항상 캐시에서 내보내는 앱 셸 구조라면 필요성이 낮다.

구현 요령:

- activate 이벤트에서 self.registration.navigationPreload.enable()
- fetch 핸들러에서 const r = await event.preloadResponse; if (r) return r;
- 서버는 Service-Worker-Navigation-Preload 요청 헤더를 보고 다른 응답(예: 본문만)을 줄 수 있다

주의할 점:

- preloadResponse를 쓰지 않으면 요청이 두 번 나간다

예시:

- [web.dev blog — Speed up service worker with navigation preloads](https://web.dev/blog/navigation-preload)

출처:

- [web.dev blog — Speed up service worker with navigation preloads](https://web.dev/blog/navigation-preload)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)

### CDN·엣지 캐시 설정

CDN & edge cache configuration

분류: web.dev CDN 가이드 기준 일반 원칙이며, 설정 이름은 CDN마다 다르다.

CDN은 사용자와 가까운 PoP(point of presence)에서 응답해 왕복 시간을 줄이고 원본 부하를 덜어 준다. 성능은 캐시 적중률(CHR)과 지연의 균형으로 정해지며, 일부 CDN은 엣지 캐시 뒤에 중앙 캐시를 두는 계층형 캐시로 적중률을 높인다.

언제 쓰나: 정적 자산은 물론 HTML·API까지 캐시 가능한 응답은 CDN에 둔다. 사용자별 응답은 캐시 키에 개인 정보가 섞이지 않게 분리한다.

구현 요령:

- 불필요한 쿼리 파라미터(referral_id 등)를 캐시 키에서 빼고, 파라미터 순서를 정렬해 같은 리소스가 따로 캐시되지 않게 한다
- Vary 헤더는 꼭 필요한 요청 헤더에만 건다 — Vary가 넓으면 적중률이 떨어진다
- 대량 무효화가 필요하면 캐시 태그(surrogate key)로 묶어 지운다
- CDN 캐시 분석에서 적중률이 낮은 경로부터 고친다

주의할 점:

- 쿠키가 붙은 요청을 그대로 캐시하면 다른 사용자에게 개인 정보가 노출될 수 있다

예시:

- [web.dev — Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)

출처:

- [web.dev — Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)

### bfcache 대상 유지

Back/forward cache eligibility

분류: 모든 주요 브라우저에 있다(Chrome은 96부터). notRestoredReasons는 MDN BCD 기준 Chrome·Edge 125만 지원(실험 기능).

bfcache는 사용자가 떠난 페이지를 메모리에 통째로 보관해, 뒤로·앞으로 가기 때 즉시 복원한다. Chrome 데이터로 데스크톱 내비게이션 10번 중 1번, 모바일 5번 중 1번이 뒤로·앞으로 가기다. 페이지가 bfcache 대상이 되지 못하면 이 이득을 잃는다.

언제 쓰나: MPA와 SPA 모두 해당한다. 특히 목록↔상세를 오가는 커머스·뉴스 사이트에서 효과가 크다.

구현 요령:

- unload 이벤트를 절대 쓰지 않는다 — 대신 pagehide, 저장 확인이 필요할 때만 beforeunload를 조건부로 등록
- Cache-Control: no-store는 민감한 페이지에만 쓴다 — 붙이면 bfcache에서 빠질 수 있다
- window.addEventListener("pageshow", e => { if (e.persisted) refreshStaleData(); }) 로 복원 시 데이터를 갱신한다
- IndexedDB 트랜잭션·Web Locks·WebSocket처럼 다른 탭에 영향을 주는 작업이 진행 중이면 브라우저가 캐시하지 않는다 — pagehide에서 정리한다
- DevTools에서 bfcache를 시험하고(web.dev 영상 안내), PerformanceNavigationTiming.notRestoredReasons(Chrome 125+)로 필드 원인을 수집한다

주의할 점:

- bfcache 복원은 페이지 로드 이벤트가 다시 일어나지 않는다 — 분석 도구가 페이지뷰를 놓치지 않게 pageshow에서 처리한다

예시:

- [web.dev — Back/forward cache](https://web.dev/articles/bfcache)

출처:

- [web.dev — Back/forward cache](https://web.dev/articles/bfcache)
- [HTTP Archive Web Almanac 2025 — Performance](https://almanac.httparchive.org/en/2025/performance)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### PRPL 패턴과 앱 셸

PRPL pattern & app shell

분류: Google Polymer 팀이 제안한 이름으로 알려져 있다(제안 시기 미확인). web.dev와 patterns.dev가 정리해 둔다.

PRPL은 Preload(늦게 발견되는 리소스 미리 받기), Render(첫 라우트를 최대한 빨리 그리기), Pre-cache(남은 자산을 서비스 워커로 미리 캐시), Lazy load(나머지 라우트·자산 지연 로딩)의 약자다. 첫 방문과 이후 이동 모두를 빠르게 하는 로딩 순서를 묶어 부른다.

언제 쓰나: PWA·SPA의 로딩 전략을 한 장으로 설명할 때 쓴다. 개별 기법(preload, critical CSS, 서비스 워커, 코드 스플리팅)을 각각 적용하는 것과 같다.

구현 요령:

- 첫 라우트에 필요한 CSS·JS는 인라인 또는 preload, 나머지는 지연
- 첫 HTML은 SSR로 내보내 First Paint를 앞당긴다
- 서비스 워커가 설치되면 다음 라우트 청크를 precache한다
- 라우트별 청크는 import()로 나눈다

주의할 점:

- precache 목록이 크면 첫 방문 사용자의 데이터를 많이 쓴다 — 실제 다음 이동 확률로 범위를 정한다

예시:

- [patterns.dev — PRPL Pattern](https://www.patterns.dev/vanilla/prpl)

출처:

- [web.dev — Apply instant loading with the PRPL pattern](https://web.dev/articles/apply-instant-loading-with-prpl)
- [patterns.dev — PRPL Pattern](https://www.patterns.dev/vanilla/prpl)
- [web.dev — Rendering on the Web (Osmani·Miller, 2026-01 갱신)](https://web.dev/articles/rendering-on-the-web)


## 이미지·미디어·폰트 (10개)

### AVIF·WebP와 <picture> 폴백

AVIF & WebP with <picture> fallback

분류: <picture>는 MDN BCD 기준 Chrome 38, Firefox 38, Safari 9.1부터 지원. AVIF·WebP는 2026년 주요 브라우저 모두 디코딩한다(버전별 수치는 미확인).

AVIF와 WebP는 JPEG·PNG보다 같은 화질에서 파일이 작은 이미지 형식이다. web.dev 인용 사례에서 AVIF는 JPEG 대비 50% 넘게 줄었다. 지원하지 않는 환경을 위해 <picture>로 형식별 소스를 나열하고 마지막에 JPEG를 둔다.

언제 쓰나: 사진·히어로 이미지·썸네일 전부에 쓴다. 아이콘·로고처럼 단순한 그래픽은 SVG가 낫다. 무손실이 꼭 필요한 스크린숏은 PNG나 무손실 WebP/AVIF를 비교해 고른다.

구현 요령:

- <picture><source type="image/avif" srcset="a.avif"><source type="image/webp" srcset="a.webp"><img src="a.jpg" width="800" height="600" alt="..."></picture>
- MDN은 AVIF를 쓸 때 지원 범위가 넓은 형식으로 <picture> 폴백을 두라고 권한다
- 이미지 CDN이 Accept 헤더를 보고 형식을 자동으로 고르게 하면 마크업을 단순하게 유지할 수 있다
- Web Almanac 2024: AVIF 사용량은 2년 전보다 386% 늘었지만 전체 이미지 요청의 1.0%에 그친다(WebP 12%)

주의할 점:

- AVIF 인코딩은 느리다 — 빌드 시간이나 이미지 CDN 비용을 감안한다
- 형식을 바꿔도 LCP가 안 줄 수 있다 — 로드 시간보다 로드 지연이 원인인 경우가 많다(web.dev LCP 분석)

예시:

- [web.dev — Serve images in AVIF format (compress-images-avif)](https://web.dev/articles/compress-images-avif)

출처:

- [MDN — Image file type and format guide](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types)
- [web.dev — Serve images in AVIF format (compress-images-avif)](https://web.dev/articles/compress-images-avif)
- [web.dev Learn Performance — Image performance](https://web.dev/learn/performance/image-performance)
- [HTTP Archive Web Almanac 2024 — Media](https://almanac.httparchive.org/en/2024/media)
- [web.dev blog — Common misconceptions about how to optimize LCP](https://web.dev/blog/common-misconceptions-lcp)

### 반응형 이미지 srcset·sizes

Responsive images: srcset & sizes

분류: srcset·sizes는 주요 브라우저가 모두 지원한다(버전은 이번 조사에서 확인하지 않음).

srcset에 너비별 이미지 후보를, sizes에 레이아웃상 실제 표시 너비를 적으면 브라우저가 화면 크기와 픽셀 밀도(DPR)에 맞는 파일을 고른다. 작은 화면에 큰 원본을 보내는 낭비를 막는다.

언제 쓰나: 레이아웃 너비가 뷰포트에 따라 바뀌는 모든 콘텐츠 이미지에 쓴다. 고정 크기 아이콘은 1x·2x 밀도 서술자로 충분하다.

구현 요령:

- <img srcset="a-500.jpg 500w, a-1000.jpg 1000w, a-1500.jpg 1500w" sizes="(min-width: 768px) 500px, 100vw" src="a-500.jpg" width="500" height="500" alt="">
- 고정 크기: srcset="a.jpg 1x, a@2x.jpg 2x, a@3x.jpg 3x"
- sizes를 빼면 브라우저는 이미지가 뷰포트 전체 너비라고 가정한다 — Next.js <Image fill>도 sizes가 없으면 deviceSizes 전체로 srcset을 만든다
- Web Almanac 2024: 모바일 크롤러(360px, DPR 3) 기준 중앙값 이미지가 2년 전보다 약 25% 커졌다 — 반응형 마크업으로 막을 수 있는 낭비다

주의할 점:

- sizes 값이 실제 CSS 너비와 다르면 너무 크거나 흐린 이미지를 받는다 — 레이아웃이 바뀌면 sizes도 함께 고친다
- LCP 이미지를 preload할 때는 imagesrcset·imagesizes를 img와 똑같이 맞춘다

예시:

- [web.dev — Serve responsive images](https://web.dev/articles/serve-responsive-images)

출처:

- [web.dev Learn Performance — Image performance](https://web.dev/learn/performance/image-performance)
- [web.dev — Serve responsive images](https://web.dev/articles/serve-responsive-images)
- [MDN — Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)
- [Next.js docs — Image Component](https://nextjs.org/docs/app/api-reference/components/image)
- [HTTP Archive Web Almanac 2024 — Media](https://almanac.httparchive.org/en/2024/media)

### 이미지 CDN

Image CDNs

분류: web.dev 가이드 기준 일반 원칙.

이미지 CDN은 URL 파라미터로 크기·형식·화질을 지정하면 그 자리에서 변환·최적화해 캐시하고 내려준다. web.dev는 이미지 CDN으로 바꾸면 이미지 파일 크기를 40~80% 줄일 수 있다고 한다.

언제 쓰나: 이미지가 많고 원본이 사용자·CMS에서 계속 올라오는 서비스에 맞다. 이미지가 몇 장뿐인 정적 사이트라면 빌드 때 최적화로 충분하다.

구현 요령:

- URL에 크기·형식·화질을 넣는다: /image.jpg?w=800&format=auto&q=75 (파라미터 이름은 CDN마다 다르다)
- srcset 후보를 같은 원본의 너비별 URL로 만든다
- Next.js <Image>는 loader·loaderFile 설정으로 외부 이미지 CDN을 쓸 수 있다
- 이미지 CDN 도메인에 preconnect를 건다

주의할 점:

- 자동 형식 선택은 Vary: Accept로 캐시를 나눈다 — 중간 캐시 설정을 확인한다
- 변환 비용·트래픽 요금을 미리 계산한다

예시:

- [web.dev — Use image CDNs to optimize images](https://web.dev/articles/image-cdns)

출처:

- [web.dev — Use image CDNs to optimize images](https://web.dev/articles/image-cdns)
- [Next.js docs — Image Component](https://nextjs.org/docs/app/api-reference/components/image)
- [web.dev — Establish network connections early (preconnect, dns-prefetch)](https://web.dev/articles/preconnect-and-dns-prefetch)

### LQIP·블러 플레이스홀더

LQIP & blur placeholders

분류: Next.js는 placeholder="empty"(기본)·"blur"·data URL 세 방식을 지원한다(2026 문서). Next.js 16부터 priority 대신 preload 속성을 쓴다.

실제 이미지가 오기 전에 아주 작은 저화질 이미지(LQIP)나 블러 처리한 이미지·대표색을 먼저 보여 준다. 빈 상자 대신 대략의 모습이 보여 기다림이 덜 느껴진다. 공간은 width·height로 미리 잡아 CLS를 막는다.

언제 쓰나: 갤러리·상품 목록·기사 썸네일처럼 이미지가 큰 비중을 차지하는 화면에 쓴다. LCP 이미지에 큰 플레이스홀더를 인라인하면 HTML이 커져 오히려 늦어질 수 있다.

구현 요령:

- Next.js: <Image placeholder="blur" blurDataURL="data:image/..."> — 정적 import한 이미지는 width·height를 자동으로 알고, blurDataURL도 자동으로 정해질 수 있다(next/image 문서)
- 대표색만 쓰려면 배경색을 이미지 평균색으로 지정한다
- 플레이스홀더용 data URL은 작게 유지한다 — data URL은 캐시되지 않고 디코딩 비용이 든다(web.dev LCP 가이드의 주의)

주의할 점:

- 플레이스홀더가 LCP 후보로 잡히면 LCP 측정이 예상과 달라질 수 있다(브라우저가 저해상도 이미지를 LCP 후보에서 빼는 규칙의 세부는 미확인)

예시:

- [Next.js docs — Image Component](https://nextjs.org/docs/app/api-reference/components/image)

출처:

- [Next.js docs — Image Component](https://nextjs.org/docs/app/api-reference/components/image)
- [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)

### GIF를 동영상으로 바꾸기·동영상 지연 로딩

Replace GIFs with video & lazy-load video

분류: web.dev Learn Performance의 동영상 모듈 기준.

애니메이션 GIF는 매우 크다. 같은 내용을 MP4·WebM 동영상으로 바꾸면 web.dev 예시에서 3.7MB GIF가 MP4 551KB, WebM 341KB로 줄었다. 자동 재생하지 않는 동영상은 preload="none"과 poster로 첫 로드 비용을 없앤다.

언제 쓰나: GIF 애니메이션, 배경 동영상, 페이지 아래쪽 동영상에 쓴다. 자동 재생 배경 동영상이 LCP 후보라면 poster 이미지를 최적화한다.

구현 요령:

- GIF 대체: <video autoplay loop muted playsinline poster="p.jpg"><source src="a.webm" type="video/webm"><source src="a.mp4" type="video/mp4"></video>
- 소리가 필요 없으면 오디오 트랙을 지운다: ffmpeg -i input.mov -an output.webm
- <source>는 효율 높은 형식을 먼저 둔다 — MP4를 먼저 두면 브라우저가 WebM 지원 여부와 관계없이 MP4를 고른다
- 자동 재생하지 않는 동영상: <video controls preload="none" poster="...">

주의할 점:

- preload="none"은 사용자가 재생을 누른 뒤 시작이 느려진다(SvelteKit 문서의 주의)
- HTTP Archive 2022 기준 동영상의 20%가 autoplay를 쓴다 — 자동 재생은 데이터와 CPU를 쓰므로 꼭 필요한 곳에만 둔다

예시:

- [web.dev — Replace animated GIFs with video for faster page loads](https://web.dev/articles/replace-gifs-with-videos)

출처:

- [web.dev — Replace animated GIFs with video for faster page loads](https://web.dev/articles/replace-gifs-with-videos)
- [web.dev Learn Performance — Video performance](https://web.dev/learn/performance/video-performance)
- [web.dev — Lazy loading video](https://web.dev/articles/lazy-loading-video)
- [SvelteKit docs — Performance](https://svelte.dev/docs/kit/performance)

### 웹폰트: WOFF2·서브셋·preload

Web fonts: WOFF2, subsetting, preload

분류: Web Almanac 2024 기준 웹폰트는 웹사이트의 약 87%에서 쓰인다.

폰트 파일은 크고, CSS를 받아 파싱한 뒤에야 발견되므로 텍스트 렌더링과 LCP를 늦춘다. WOFF2만 쓰고, 쓰는 글자만 남기는 서브셋을 만들고, 첫 화면 폰트는 preload나 @font-face 인라인으로 일찍 발견되게 한다.

언제 쓰나: 웹폰트를 쓰는 모든 사이트에 적용한다. 굵기·스타일 수를 줄이는 것이 가장 먼저다.

구현 요령:

- WOFF2만 쓴다 — 구형 브라우저 지원이 필요할 때만 다른 형식을 더한다(web.dev)
- <link rel="preload" as="font" type="font/woff2" href="/f/x.woff2" crossorigin> — 같은 출처여도 crossorigin 필수
- @font-face 선언을 <head>의 <style>에 인라인하면 외부 CSS를 기다리지 않고 폰트를 발견한다
- 서드파티 폰트는 CSS 출처와 폰트 파일 출처 둘 다 preconnect(폰트 파일 쪽은 crossorigin)
- Web Almanac 2024: 폰트 preload를 쓰는 페이지는 11%뿐이다 — 저자들은 가장 효과적인 단일 조치로 본다

주의할 점:

- preload를 남발하면 현재 페이지에서 안 쓰는 굵기까지 받는다 — SvelteKit이 폰트를 기본 preload하지 않는 이유다
- Harry Roberts의 실험처럼 서드파티 폰트 서비스는 요청 체인이 길어진다 — 자체 호스팅하면 preload·캐시 헤더를 직접 정할 수 있다

예시:

- [Harry Roberts — The Fastest Google Fonts](https://csswizardry.com/2020/05/the-fastest-google-fonts/)

출처:

- [web.dev Learn Performance — Optimize web fonts](https://web.dev/learn/performance/optimize-web-fonts)
- [web.dev — Best practices for fonts](https://web.dev/articles/font-best-practices)
- [HTTP Archive Web Almanac 2024 — Fonts](https://almanac.httparchive.org/en/2024/fonts)
- [Harry Roberts — The Fastest Google Fonts](https://csswizardry.com/2020/05/the-fastest-google-fonts/)
- [SvelteKit docs — Performance](https://svelte.dev/docs/kit/performance)

### font-display 값 고르기

Choosing font-display

분류: MDN BCD 기준 Chrome 60, Firefox 58, Safari 11.1부터 지원.

font-display는 웹폰트가 아직 오지 않았을 때 텍스트를 숨길지(block 기간), 대체 폰트로 보여 줄지(swap 기간), 결국 포기할지(failure 기간)를 정한다. swap은 텍스트를 즉시 보여 주지만 폰트 교체 순간 레이아웃이 흔들릴 수 있고, optional은 첫 레이아웃 전에 폰트가 없으면 그 페이지에서 쓰지 않아 이동이 없다.

언제 쓰나: 본문 텍스트는 swap이나 optional, 브랜드 로고 텍스트처럼 반드시 그 폰트여야 하는 짧은 텍스트는 block을 검토한다. CLS가 문제라면 optional + 메트릭 맞춘 폴백을 쓴다.

구현 요령:

- block: 짧은 block 기간 + 무한 swap 기간 / swap: 아주 짧은 block + 무한 swap / fallback: 아주 짧은 block + 짧은 swap / optional: 아주 짧은 block + swap 없음(MDN)
- font-display를 지정하지 않으면 Chromium·Firefox는 최대 3초까지 텍스트를 숨긴 뒤 폴백을 쓴다(web.dev)
- Google Fonts는 URL에 &display=swap을 붙인다
- font-display: optional은 폰트가 첫 레이아웃까지 준비된 경우에만 쓰여 재배치가 없다(web.dev optimize-cls)

주의할 점:

- swap은 대체 폰트와 웹폰트의 글자 폭이 다르면 CLS를 만든다 — size-adjust로 폴백을 맞춘다
- optional은 첫 방문 사용자가 웹폰트를 못 볼 수 있다(캐시된 뒤 방문부터 보인다)

예시:

- [Harry Roberts — The Fastest Google Fonts](https://csswizardry.com/2020/05/the-fastest-google-fonts/)

출처:

- [MDN — font-display (@font-face)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-display)
- [web.dev Learn Performance — Optimize web fonts](https://web.dev/learn/performance/optimize-web-fonts)
- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)
- [Harry Roberts — The Fastest Google Fonts](https://csswizardry.com/2020/05/the-fastest-google-fonts/)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### size-adjust로 폴백 폰트 맞추기

Font fallback matching with size-adjust & metric overrides

분류: MDN BCD 기준 size-adjust: Chrome 92, Firefox 92, Safari 17.

대체 폰트(Arial 등)의 크기와 세로 메트릭을 웹폰트에 맞춰 두면, 폰트가 교체될 때 줄바꿈과 높이가 거의 바뀌지 않아 CLS가 사라진다. @font-face의 size-adjust, ascent-override, descent-override, line-gap-override를 쓴다.

언제 쓰나: font-display: swap을 쓰면서 폰트 교체 CLS가 보이는 사이트에 쓴다. 프레임워크가 자동으로 해 주는지 먼저 확인한다.

구현 요령:

- @font-face { font-family: "Poppins Fallback"; src: local("Arial"); size-adjust: 112%; ascent-override: 105%; descent-override: 35%; line-gap-override: 10%; } (값은 도구로 계산)
- font-family: "Poppins", "Poppins Fallback", sans-serif; 순서로 폴백을 둔다
- next/font는 Next 13부터 메트릭 오버라이드와 size-adjust로 폴백을 자동 생성한다. Nuxt는 @nuxtjs/fontaine, 프레임워크 밖에서는 Fontaine·Capsize
- 오버라이드 값은 소수가 아니라 105%처럼 백분율로 쓴다

주의할 점:

- local() 대체 폰트가 운영체제마다 다르다 — Arial이 없는 환경(일부 Android)에서는 다른 값이 필요할 수 있다
- 한글 폰트는 영문 폴백과 글자 폭 특성이 달라 맞추기 어렵다(정량 검증 사례 미확인)

예시:

- [Chrome for Developers — Improved font fallbacks](https://developer.chrome.com/blog/font-fallbacks)

출처:

- [Chrome for Developers — Improved font fallbacks](https://developer.chrome.com/blog/font-fallbacks)
- [web.dev — CSS size-adjust for @font-face](https://web.dev/articles/css-size-adjust)
- [MDN — size-adjust (@font-face)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/size-adjust)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 가변 폰트

Variable fonts

분류: web.dev 기준 2020-05 시점 대부분 브라우저 지원. MDN BCD 기준 font-variation-settings: Chrome 62, Firefox 62, Safari 11.

하나의 폰트 파일에 굵기(wght)·너비(wdth) 같은 축을 담아 여러 스타일을 표현한다. Regular·Bold와 이탤릭 네 개 파일만으로도 500KB가 넘을 수 있는데, 가변 폰트는 요청 수와 전체 크기를 줄일 수 있다.

언제 쓰나: 한 페이지에서 굵기를 3개 이상 쓰거나 굵기 애니메이션이 필요할 때 쓴다. 굵기를 하나만 쓰면 정적 폰트 하나가 더 작을 수 있다 — 파일 크기를 비교해 고른다.

구현 요령:

- @font-face { font-family: "Pretendard Variable"; src: url(...woff2) format("woff2-variations"); font-weight: 45 920; } — Pretendard 배포 CSS의 실제 선언 형식
- font-weight: 650처럼 중간값을 쓸 수 있다. 세부 축은 font-variation-settings: "wdth" 85
- Web Almanac 2024: 웹의 가변 폰트 중 데스크톱 42%, 모바일 34%가 Noto CJK 계열이다 — CJK에서 이미 널리 쓰인다
- 한글 가변 폰트는 다이나믹 서브셋과 함께 쓰면 크기 부담을 줄일 수 있다(Pretendard Variable 다이나믹 서브셋)

주의할 점:

- 축이 많은 가변 폰트는 정적 폰트 하나보다 크다

예시:

- [web.dev — Introduction to variable fonts on the web](https://web.dev/articles/variable-fonts)

출처:

- [web.dev — Introduction to variable fonts on the web](https://web.dev/articles/variable-fonts)
- [HTTP Archive Web Almanac 2024 — Fonts](https://almanac.httparchive.org/en/2024/fonts)
- [GitHub — orioncactus/pretendard (다이나믹 서브셋)](https://github.com/orioncactus/pretendard)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 한글 웹폰트 unicode-range 분할(다이나믹 서브셋)

Korean web font slicing with unicode-range

분류: Google Fonts가 한국어 분할 전송을 먼저 도입하고 일본어로 넓혔다(Google Developers Blog, 날짜 미확인). Pretendard v1.3.9 기준 정적·가변 다이나믹 서브셋을 jsDelivr·cdnjs·UNPKG로 배포한다.

한글 폰트는 글자 수가 많아 전체 파일이 수 MB에 이른다. 글자 사용 빈도에 따라 폰트를 수십 조각으로 나누고 조각마다 @font-face의 unicode-range를 지정하면, 브라우저는 페이지에 실제로 나온 글자가 든 조각만 받는다. Google Fonts가 한국어에 이 방식을 쓰고, Pretendard도 같은 방식의 다이나믹 서브셋을 제공한다.

언제 쓰나: 한글 본문 폰트를 웹폰트로 쓸 때 기본으로 고려한다. 글자가 정해진 짧은 제목·로고라면 그 글자만 남긴 정적 서브셋 하나가 더 단순하다.

구현 요령:

- Pretendard Variable 다이나믹 서브셋 CSS: @font-face 92개, 각 조각에 font-weight: 45 920과 unicode-range가 붙고 font-display: swap
- <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
- unicode-range 범위의 글자가 페이지에 하나도 없으면 그 조각은 받지 않고, 하나라도 있으면 그 조각 파일 전체를 받는다(MDN)
- Google Fonts는 수백만 페이지의 글자 빈도 데이터로 조각을 나눴고, 한국어 사용자는 이전 방식보다 평균 30% 넘게 적은 바이트를 받는다고 밝혔다
- 사용자가 여러 페이지를 방문할수록 조각이 캐시돼 점점 빨라진다

주의할 점:

- 조각이 나뉘면 커닝·합자처럼 조각을 넘나드는 글자 조합 기능이 깨질 수 있다(Google Fonts 블로그가 일본어 지원 때 언급한 문제)
- 조각 수만큼 요청이 생긴다 — HTTP/2 이상과 CDN 캐시가 전제다
- 첫 화면에 필요한 조각을 미리 알 수 없어 preload가 어렵다 — font-display와 폴백 메트릭으로 보완한다

예시:

- [GitHub — orioncactus/pretendard (다이나믹 서브셋)](https://github.com/orioncactus/pretendard)
- [Pretendard Variable dynamic subset CSS (jsDelivr, v1.3.9)](https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css)

출처:

- [MDN — unicode-range (@font-face)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
- [Google Developers Blog — Google Fonts launches Japanese support (한국어 분할 전송 언급)](https://developers.googleblog.com/en/google-fonts-launches-japanese-support/)
- [GitHub — orioncactus/pretendard (다이나믹 서브셋)](https://github.com/orioncactus/pretendard)
- [Pretendard Variable dynamic subset CSS (jsDelivr, v1.3.9)](https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.css)
- [HTTP Archive Web Almanac 2024 — Fonts](https://almanac.httparchive.org/en/2024/fonts)


## 런타임 성능 (13개)

### 리스트 가상화(windowing)

List virtualization (windowing)

분류: react-virtualized(Brian Vaughn) → react-window로 이어졌고, TanStack Virtual이 여러 프레임워크용으로 널리 쓰인다.

수천 개 항목 중 뷰포트에 보이는 항목과 약간의 여유분만 DOM에 렌더링하고, 스크롤에 따라 그 창(window)을 옮긴다. DOM 노드 수가 일정하게 유지돼 초기 렌더·메모리·스크롤 중 레이아웃 비용이 줄어든다.

언제 쓰나: 수백~수만 행의 표, 피드, 로그 뷰어, 셀이 많은 그리드에 쓴다. 항목이 수십 개라면 오히려 복잡도만 늘어난다. 높이가 제각각인 항목은 측정 비용이 생기므로 라이브러리 지원을 확인한다.

구현 요령:

- react-window: <List> 필수 props는 rowComponent(행 렌더 컴포넌트) 등이며, Grid는 List와 달리 셀 크기를 미리 알아야 한다(README)
- TanStack Virtual: 프레임워크 무관 headless 가상화 — 예측할 수 없는 항목 크기를 측정하며 스크롤을 유지한다
- overscan(보이는 영역 밖 여유 행)을 조금 둬 빠른 스크롤에서 빈칸을 줄인다
- 가벼운 대안: 항목 묶음에 content-visibility: auto를 주면 DOM은 유지하고 렌더링만 건너뛴다

주의할 점:

- 화면에 없는 항목은 DOM에 없어 Ctrl+F 페이지 내 검색, 스크린 리더 탐색이 안 된다 — 목록 전체 개수(aria-rowcount 등)와 검색 기능을 따로 제공한다
- 스크롤 위치 복원과 키보드 포커스 이동을 직접 관리해야 한다

예시:

- [patterns.dev — List Virtualization](https://www.patterns.dev/vanilla/virtual-lists)
- [TanStack Virtual](https://tanstack.com/virtual/latest)

출처:

- [patterns.dev — List Virtualization](https://www.patterns.dev/vanilla/virtual-lists)
- [web.dev — Virtualize large lists with react-window](https://web.dev/articles/virtualize-long-lists-react-window)
- [GitHub — bvaughn/react-window](https://github.com/bvaughn/react-window)
- [TanStack Virtual](https://tanstack.com/virtual/latest)
- [web.dev — How large DOM sizes affect interactivity](https://web.dev/articles/dom-size-and-interactivity)

### 메모이제이션(memo·useMemo)과 그 한계

Memoization (memo, useMemo) and its limits

분류: 오래된 API이며, 2026 react.dev 문서는 React Compiler가 memo에 해당하는 처리를 자동으로 한다고 안내한다.

memo는 props가 바뀌지 않으면 컴포넌트 리렌더를 건너뛰고, useMemo는 의존성이 같으면 계산 결과를 재사용한다. 부모 리렌더가 큰 하위 트리로 퍼지는 것을 막지만, 비교 비용과 코드 복잡도가 든다.

언제 쓰나: 측정해서 느린 컴포넌트·계산에만 쓴다. react.dev는 수천 개 객체를 만들거나 반복하는 정도가 아니면 대개 비싸지 않다고 본다. React Compiler를 쓰면 대부분 자동으로 처리된다.

구현 요령:

- 비싼지 확인: console.time()으로 재고, 느린 기기를 흉내 내려 CPU 스로틀링을 켠다(react.dev 권장)
- memo는 props를 Object.is로 얕게 비교한다 — 렌더마다 새로 만드는 객체·함수 props는 메모를 깨뜨린다
- props를 줄이고 원시값으로 넘기거나, 상태를 쓰는 곳 가까이로 내려 리렌더 범위 자체를 줄이는 것이 먼저다
- React DevTools Profiler로 어떤 컴포넌트가 왜 렌더됐는지 본다

주의할 점:

- 메모이제이션은 성능 최적화일 뿐이다 — 이것 없이 동작이 틀리면 메모로 가리지 말고 버그를 고친다(react.dev)
- context 값이 바뀌면 memo 컴포넌트도 다시 렌더된다

예시:

- [react.dev — memo](https://react.dev/reference/react/memo)

출처:

- [react.dev — memo](https://react.dev/reference/react/memo)
- [react.dev — useMemo](https://react.dev/reference/react/useMemo)
- [react.dev — Introduction to React Compiler](https://react.dev/learn/react-compiler/introduction)

### React Compiler

React Compiler

분류: 2025-10-07 v1.0 정식(첫 안정 릴리스).

빌드 단계에서 컴포넌트와 훅을 분석해 memo·useMemo·useCallback에 해당하는 메모이제이션을 자동으로 넣는 도구다. 연쇄 리렌더와 반복되는 비싼 계산을 건너뛰게 해 업데이트 성능을 높인다. Rules of React를 지키는 코드라면 다시 쓰지 않아도 된다.

언제 쓰나: 수동 메모이제이션이 많거나 리렌더 문제가 반복되는 React 앱에 적용을 검토한다. Rules of React를 어기는 코드(렌더 중 변경 등)가 많으면 먼저 린트로 정리한다.

구현 요령:

- Babel 플러그인 등 빌드 도구에 붙여 쓴다(설치 방법은 react.dev 가이드)
- eslint-plugin-react-hooks의 recommended 프리셋에 컴파일러 기반 린트 규칙이 들어 있다 — 먼저 린트로 위반을 찾는다
- Meta Quest Store에서 초기 로드·페이지 간 이동이 최대 12%, 일부 상호작용은 2.5배 넘게 빨라졌다(React 팀 발표)
- 기존 useMemo·useCallback은 무엇을 메모할지 직접 정하는 수단으로 계속 쓸 수 있다

주의할 점:

- 초기 로드 속도보다는 리렌더(업데이트) 성능을 겨냥한 도구다 — 번들 크기·네트워크 문제는 해결하지 않는다
- 프로덕션 적용 여부는 코드베이스가 Rules of React를 얼마나 지키는지에 달려 있다(react.dev)

예시:

- [react.dev blog — React Compiler v1.0 (2025-10-07)](https://react.dev/blog/2025/10/07/react-compiler-1)

출처:

- [react.dev — Introduction to React Compiler](https://react.dev/learn/react-compiler/introduction)
- [react.dev blog — React Compiler v1.0 (2025-10-07)](https://react.dev/blog/2025/10/07/react-compiler-1)
- [react.dev — memo](https://react.dev/reference/react/memo)

### useTransition·useDeferredValue로 렌더 우선순위 나누기

Concurrent rendering: useTransition & useDeferredValue

분류: React 18에서 도입된 동시성 렌더링 API.

급한 업데이트(입력창 글자)와 덜 급한 업데이트(검색 결과 목록 렌더)를 나눠, 덜 급한 렌더는 백그라운드에서 하고 새 입력이 오면 중단할 수 있게 한다. 무거운 렌더가 입력 반응을 막지 않아 INP가 좋아진다.

언제 쓰나: 타이핑마다 큰 목록·차트를 다시 그리는 화면, 탭 전환처럼 렌더가 무거운 상태 전환에 쓴다. 네트워크 요청 자체를 줄이지는 않는다 — 요청 횟수는 디바운스로 따로 줄인다.

구현 요령:

- const [isPending, startTransition] = useTransition(); startTransition(() => setTab(next));
- const deferredQuery = useDeferredValue(query); <Results query={deferredQuery}/> — 먼저 옛 값으로 렌더하고 새 값 렌더를 백그라운드에서 시도한다
- isPending이나 query !== deferredQuery로 "갱신 중" 표시를 준다
- Transition 중에는 이미 보이는 Suspense 콘텐츠를 fallback으로 숨기지 않는다

주의할 점:

- useDeferredValue에 렌더 중 새로 만든 객체를 넘기면 매번 다른 값이라 불필요한 백그라운드 렌더가 계속 생긴다(react.dev)
- 자식 컴포넌트가 memo되어 있지 않으면 백그라운드 렌더 이득이 줄어든다

예시:

- [react.dev — useDeferredValue](https://react.dev/reference/react/useDeferredValue)

출처:

- [react.dev — useTransition](https://react.dev/reference/react/useTransition)
- [react.dev — useDeferredValue](https://react.dev/reference/react/useDeferredValue)
- [react.dev — <Suspense>](https://react.dev/reference/react/Suspense)

### 디바운스·스로틀과 입력 핸들러

Debounce, throttle & input handlers

분류: 오래된 기법이며 web.dev 렌더링 성능 가이드(Paul Lewis)가 원칙을 정리했다.

디바운스는 이벤트가 멈춘 뒤 한 번만, 스로틀은 일정 간격에 최대 한 번만 처리하게 한다. scroll·touchmove·input처럼 초당 수십 번 오는 이벤트에서 무거운 작업이 매번 돌지 않게 한다.

언제 쓰나: 검색 자동완성 요청, 창 크기 변경 계산, 스크롤 위치 기반 처리에 쓴다. 입력 글자 자체의 화면 반영은 디바운스하지 않는다 — 사용자가 친 글자는 즉시 보여야 한다.

구현 요령:

- 검색 요청: 입력이 250~300ms 멈췄을 때 요청(값은 서비스에 맞게 조정 — 근거 수치 미확인)
- 시각 갱신이 필요한 스크롤 처리는 requestAnimationFrame으로 프레임당 한 번만 한다
- 스크롤 핸들러에서 스타일을 바꾼 뒤 rAF 콜백 앞부분에서 시각 속성을 읽으면 강제 동기 레이아웃이 생긴다 — 핸들러는 값만 저장하고 rAF에서 읽기→쓰기 순서를 지킨다(web.dev)
- 입력 핸들러 안에서 스타일을 바꾸지 말고 값만 저장한 뒤 rAF에서 반영한다(web.dev 요약)

주의할 점:

- touchstart·touchmove 핸들러가 있으면 preventDefault를 호출하지 않아도 컴포지터가 기다려 스크롤이 버벅일 수 있다(web.dev)

예시:

- [web.dev — Debounce your input handlers](https://web.dev/articles/debounce-your-input-handlers)

출처:

- [web.dev — Debounce your input handlers](https://web.dev/articles/debounce-your-input-handlers)
- [web.dev — Optimize input delay](https://web.dev/articles/optimize-input-delay)

### 웹 워커로 연산 분리

Offload work to Web Workers

분류: 웹 워커는 모든 주요 브라우저가 오래전부터 지원한다.

웹 워커는 메인 스레드와 별개의 스레드에서 JavaScript를 실행한다. 파싱·정렬·이미지 처리·암호화처럼 오래 걸리는 계산을 옮기면 메인 스레드가 입력과 렌더링에 집중해 INP가 좋아진다. 워커는 DOM에 접근할 수 없고 postMessage로만 통신한다.

언제 쓰나: 긴 작업을 쪼갤 수 없는 순수 계산에 쓴다. DOM을 자주 읽고 쓰는 작업, 아주 짧은 작업에는 맞지 않는다 — 메시지 전달 비용이 이득보다 크다.

구현 요령:

- const w = new Worker(new URL("./worker.js", import.meta.url), { type: "module" }); w.postMessage(data); w.onmessage = e => render(e.data);
- Comlink 같은 라이브러리로 워커 함수를 일반 async 함수처럼 부른다
- ArrayBuffer 같은 큰 데이터는 transferable로 넘겨 복사를 피한다: w.postMessage(buf, [buf])
- web.dev Learn Performance의 워커 데모로 메인 스레드와 워커 처리의 차이를 확인한다

주의할 점:

- postMessage는 Structured Clone Algorithm으로 데이터를 깊은 복사한다 — 데이터 크기에 비례하는 동기·블로킹 작업이라 큰 객체를 자주 보내면 메인 스레드가 다시 막힌다(Smashing 2026-07)
- 기기 자원이 부족하면 스레드가 나뉘어도 영향이 메인 스레드까지 미칠 수 있다(web.dev)

예시:

- [web.dev Learn Performance — Web worker demo](https://web.dev/learn/performance/web-worker-demo)

출처:

- [web.dev Learn Performance — Web worker overview](https://web.dev/learn/performance/web-worker-overview)
- [web.dev — Use web workers to run JavaScript off the main thread](https://web.dev/articles/off-main-thread)
- [MDN — Using Web Workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
- [Smashing Magazine — When It Makes Sense To “Block” The Main Thread (Victor Ayomipo, 2026-07)](https://www.smashingmagazine.com/2026/07/when-makes-sense-block-main-thread/)

### requestIdleCallback과 Idle Until Urgent

requestIdleCallback & idle-until-urgent

분류: MDN BCD 기준 Chrome 47, Firefox 55, Safari 미지원(플래그). 2018년 Walton 글.

requestIdleCallback은 브라우저가 프레임 끝이나 사용자 비활성 시간에 여유가 있을 때 콜백을 실행한다. 분석 전송, 미리 계산 같은 급하지 않은 일을 사용자 입력과 겹치지 않게 미룬다. Philip Walton의 "Idle Until Urgent"는 유휴 시간에 미뤄 두되 값이 필요해지는 순간 즉시 실행하는 방식이다.

언제 쓰나: 앱 초기화 중 당장 필요 없는 객체 생성, 로그 전송에 쓴다. 화면에 바로 보여야 하는 DOM 변경에는 쓰지 않는다. Safari가 지원하지 않으므로 폴백을 둔다.

구현 요령:

- requestIdleCallback(work, { timeout: 2000 }) — 반드시 해야 하는 일에는 timeout을 준다(MDN 강력 권장)
- function work(deadline){ while (deadline.timeRemaining() > 0 && queue.length) run(queue.shift()); }
- Idle Until Urgent: 비싼 값(Intl.DateTimeFormat 생성 등)을 유휴 시간에 만들어 두고, 먼저 필요해지면 그 자리에서 동기로 만든다 — Walton은 이렇게 99퍼센타일 FID를 254ms에서 100ms 미만으로 낮췄다
- DOM 변경을 유휴 콜백 안에서 하면 레이아웃 계산이 무효화된다 — DOM 변경은 rAF로 넘긴다(Chrome 블로그)

주의할 점:

- MDN BCD 기준 Safari는 2026-11에도 플래그 뒤다 — setTimeout 폴백 필수
- timeout 없이 쓰면 바쁜 페이지에서 수 초 동안 실행되지 않을 수 있다

예시:

- [Philip Walton — Idle Until Urgent](https://philipwalton.com/articles/idle-until-urgent/)

출처:

- [MDN — Window: requestIdleCallback() method](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback)
- [Chrome for Developers — Using requestIdleCallback](https://developer.chrome.com/blog/using-requestidlecallback)
- [Philip Walton — Idle Until Urgent](https://philipwalton.com/articles/idle-until-urgent/)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### content-visibility

CSS content-visibility

분류: MDN BCD 기준 content-visibility: Chrome 85, Firefox 125, Safari 18(auto 값은 Safari 26).

content-visibility: auto를 준 요소는 화면 밖에 있는 동안 브라우저가 내부의 레이아웃·페인트를 건너뛴다. web.dev 여행 블로그 예시에서 초기 렌더링이 232ms에서 30ms로 줄었다. 화면 밖 콘텐츠도 DOM과 접근성 트리에는 남는다.

언제 쓰나: 긴 문서, 섹션이 많은 랜딩 페이지, 긴 댓글 목록처럼 첫 화면 밖 콘텐츠가 많은 페이지에 쓴다. 첫 화면 안 요소에는 효과가 없다.

구현 요령:

- .story { content-visibility: auto; contain-intrinsic-size: auto 1000px; } — 예상 높이를 줘서 스크롤바가 튀지 않게 한다
- auto 키워드를 붙이면 한 번 렌더된 뒤 실제 크기를 기억한다
- content-visibility: auto는 layout·style·paint containment를 함께 적용한다
- 화면 밖에서 display:none·visibility:hidden인 랜드마크도 접근성 트리에 나타날 수 있다 — 필요하면 aria-hidden="true"를 준다(web.dev)

주의할 점:

- contain-intrinsic-size가 실제 높이와 크게 다르면 스크롤 위치가 갑자기 바뀐다
- content-visibility: hidden은 DOM에서 렌더링을 숨기는 다른 동작이다 — auto와 구분한다

예시:

- [web.dev — content-visibility: the new CSS property that boosts your rendering performance](https://web.dev/articles/content-visibility)

출처:

- [web.dev — content-visibility: the new CSS property that boosts your rendering performance](https://web.dev/articles/content-visibility)
- [MDN — content-visibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content-visibility)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### CSS containment

CSS containment (contain)

분류: MDN BCD 기준 contain: Chrome 52, Firefox 69, Safari 15.4.

contain 속성으로 요소 안의 변화가 바깥 레이아웃·페인트에 영향을 주지 않는다고 브라우저에 알린다. 기본적으로 레이아웃은 문서 전체 범위라, 한 요소가 바뀌면 브라우저가 문서 전체를 다시 확인해야 할 수 있다. contain: content를 주면 그 요소 안만 다시 계산한다.

언제 쓰나: 서로 독립적인 카드·위젯·기사 블록이 반복되는 페이지, 자주 바뀌는 위젯에 쓴다. size containment는 내용이 크기에 영향을 주지 않게 하므로 크기를 따로 지정할 수 있을 때만 쓴다.

구현 요령:

- article { contain: content; } — layout paint style의 축약이다
- contain: layout은 독립된 서식 문맥(formatting context)을 만든다
- container-type·container-name을 쓰면 style·layout containment가 자동으로 적용된다(MDN) — 컨테이너 쿼리는 이 containment를 전제로 동작한다
- contain: strict는 size까지 포함하므로 크기를 지정해야 한다

주의할 점:

- paint containment는 넘치는 내용을 잘라 낸다 — 드롭다운·툴팁이 잘리는지 확인한다

예시:

- [MDN — Using CSS containment](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Using)

출처:

- [MDN — Using CSS containment](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Using)
- [web.dev — content-visibility: the new CSS property that boosts your rendering performance](https://web.dev/articles/content-visibility)
- [MDN — Container size and style queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 레이아웃 스래싱 피하기

Avoid layout thrashing (forced synchronous layout)

분류: web.dev 렌더링 성능 가이드의 오래된 원칙이다.

스타일을 바꾼 직후 offsetHeight·getBoundingClientRect 같은 레이아웃 값을 읽으면 브라우저는 그 자리에서 레이아웃을 다시 계산해야 한다(강제 동기 레이아웃). 반복문 안에서 읽기와 쓰기를 번갈아 하면 레이아웃이 매번 반복돼 프레임과 INP를 망친다.

언제 쓰나: 목록 항목 크기를 맞추는 코드, 애니메이션 루프, 스크롤 핸들러를 검토할 때 쓴다. DevTools Performance 패널에서 스크립트 실행 안에 레이아웃(보라색 렌더링 활동)이 반복되면 의심한다.

구현 요령:

- 읽기를 먼저 모으고 쓰기를 나중에: const h = box.offsetHeight; box.classList.add("big");
- 프레임 시작 시 읽을 값은 rAF 콜백 맨 앞에서 읽는다 — 이전 프레임의 레이아웃 값을 쓸 수 있다
- 레이아웃을 일으키는 속성 목록(Paul Irish gist)을 참고해 반복문 안의 읽기를 찾는다
- 크기 변화 감지는 ResizeObserver로 바꿔 직접 측정 루프를 없앤다

주의할 점:

- DOM이 클수록 레이아웃 한 번의 비용이 커진다 — 스래싱과 큰 DOM이 겹치면 피해가 커진다

예시:

- [web.dev — Avoid large, complex layouts and layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)

출처:

- [web.dev — Avoid large, complex layouts and layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)
- [web.dev — Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp)
- [web.dev — How large DOM sizes affect interactivity](https://web.dev/articles/dom-size-and-interactivity)

### 합성 속성 애니메이션과 레이어 관리

Compositor-only animations & layer count

분류: web.dev 렌더링 성능 가이드(Paul Lewis 등)의 원칙이 2026년에도 그대로 쓰인다.

transform과 opacity만 바꾸는 애니메이션은 레이아웃·페인트 없이 합성 단계에서 처리할 수 있다. 움직일 요소를 별도 레이어로 올리면(will-change) 시작 시 끊김이 줄지만, 레이어마다 메모리와 관리 비용이 든다.

언제 쓰나: 이동·크기·회전·페이드 애니메이션은 transform·opacity로 바꿔 쓴다. width·top·left·box-shadow를 직접 애니메이션해야 하면 FLIP 기법으로 transform으로 바꿀 수 있는지 본다. 1차 조사의 "합성 속성만 애니메이션" 항목과 이어진다.

구현 요령:

- @keyframes slide { from { transform: translateY(-100%); } to { transform: none; } }
- 움직이기 직전에 will-change: transform을 주고, 끝나면 제거한다 — MDN은 will-change를 이미 있는 성능 문제의 최후 수단으로 쓰라고 경고한다
- DevTools Performance 패널의 레이어 보기(View layers)로 레이어 구성을 확인한다
- 60fps를 목표로 하며, 레이아웃을 일으키면 대개 페인트가 뒤따르고 페인트가 더 비싸다(web.dev)

주의할 점:

- 레이어를 남발하면 메모리가 적은 기기에서 이득보다 손해가 크다(web.dev)
- 스크롤 연동 애니메이션을 JavaScript scroll 이벤트로 하면 메인 스레드가 바쁠 때 함께 끊긴다 — CSS scroll-driven animations를 검토한다

예시:

- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)

출처:

- [web.dev — Stick to Compositor-Only Properties and Manage Layer Count](https://web.dev/articles/stick-to-compositor-only-properties-and-manage-layer-count)
- [web.dev — How to create high-performance CSS animations](https://web.dev/articles/animations-guide)
- [web.dev — Animations and performance](https://web.dev/articles/animations-and-performance)
- [MDN — will-change](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)

### 페이지네이션 대 무한 스크롤 구현

Pagination vs infinite scroll implementation

분류: TanStack Query v5 문서 기준(maxPages 옵션). 사용성 측면 근거는 1차 조사의 UX 항목을 함께 본다.

긴 목록을 페이지 단위로 나눌지, 스크롤 끝에서 다음 묶음을 이어 붙일지는 성능과 사용성 모두에 영향을 준다. 무한 스크롤은 DOM이 계속 커지고 푸터에 닿기 어렵고 뒤로 가기 위치 복원이 어렵다. 페이지네이션은 URL이 남고 DOM이 일정하다.

언제 쓰나: 검색 결과·상품 목록처럼 특정 위치로 돌아와야 하는 목록은 페이지네이션이나 "더 보기" 버튼을, 피드처럼 탐색 위주 목록은 무한 스크롤 + 가상화를 고른다.

구현 요령:

- TanStack Query useInfiniteQuery: getNextPageParam으로 커서를 넘기고 fetchNextPage·hasNextPage·isFetchingNextPage로 상태를 다룬다
- 끝 감지는 scroll 이벤트 대신 마지막 항목 근처 센티넬을 IntersectionObserver로 본다
- 항목이 수천 개로 늘면 가상화하거나 maxPages로 메모리에 둘 페이지 수를 제한한다(TanStack Query 옵션)
- 새 묶음이 붙을 자리를 스켈레톤으로 미리 잡아 CLS를 막는다 — 스크롤 뒤 지연 로딩으로 생긴 이동도 CLS에 들어간다
- 오프셋보다 커서 기반 API가 중간 삽입·삭제에도 중복·누락이 적다

주의할 점:

- 무한 스크롤 페이지는 푸터 링크를 누를 수 없게 된다 — 푸터를 따로 두거나 "더 보기" 버튼을 쓴다
- 목록 URL이 바뀌지 않으면 bfcache가 없을 때 뒤로 가기에서 위치를 잃는다

예시:

- [TanStack Query — Infinite Queries](https://tanstack.com/query/latest/docs/framework/react/guides/infinite-queries)

출처:

- [TanStack Query — Infinite Queries](https://tanstack.com/query/latest/docs/framework/react/guides/infinite-queries)
- [MDN — Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)
- [patterns.dev — List Virtualization](https://www.patterns.dev/vanilla/virtual-lists)

### 메모리 누수 찾기

Finding memory leaks

분류: fuite는 Nolan Lawson의 도구다.

SPA는 페이지를 새로 고치지 않으므로 제거되지 않은 이벤트 리스너, 타이머, 전역 캐시, 분리된(detached) DOM 트리가 쌓이면 메모리가 계속 늘어 점점 느려진다. Chrome DevTools와 자동화 도구로 반복 시나리오에서 늘어나는 객체를 찾는다.

언제 쓰나: 오래 켜 두는 앱(대시보드, 메신저, 관리 화면)과 라우트 전환이 잦은 SPA에서 정기적으로 점검한다.

구현 요령:

- Chrome 작업 관리자로 탭 메모리를 실시간으로 본다
- Memory 패널 Heap snapshot을 시나리오 전후로 찍어 비교하고 Detached 요소를 검색한다
- Allocation timeline 기록으로 언제 새 메모리가 할당되는지 본다
- fuite: npx fuite https://example.com — Puppeteer로 링크 클릭→뒤로 가기를 기본 7회 반복하고 7배수로 늘어난 객체를 누수로 보고한다
- React useEffect·Vue onUnmounted에서 리스너·구독·타이머를 해제한다

주의할 점:

- 개발 모드는 추가 객체를 많이 만든다 — 프로덕션 빌드로 측정한다

예시:

- [GitHub — nolanlawson/fuite](https://github.com/nolanlawson/fuite)

출처:

- [Chrome for Developers — Fix memory problems](https://developer.chrome.com/docs/devtools/memory-problems)
- [GitHub — nolanlawson/fuite](https://github.com/nolanlawson/fuite)


## 체감 성능 구현 (6개)

### 스켈레톤 UI 구현

Skeleton screens implementation

분류: 1차 조사 "지각 성능 기법"의 구현 편이다. Next.js App Router loading.js는 2026 문서 기준.

콘텐츠가 들어올 자리에 같은 크기의 회색 블록(스켈레톤)을 먼저 그려, 무엇이 어디에 나올지 보여 주고 레이아웃 이동도 막는다. 스트리밍 SSR에서는 Suspense fallback으로, 클라이언트 렌더링에서는 로딩 상태로 구현한다.

언제 쓰나: 로딩이 수백 ms 이상 걸리는 목록·카드·상세 화면에 쓴다. 아주 빠른 응답(수십 ms)에 스켈레톤을 띄우면 깜빡임만 생긴다 — 지연 표시를 둔다.

구현 요령:

- Next.js: app/feed/loading.tsx에서 스켈레톤 컴포넌트를 내보내면 라우트 세그먼트가 스트리밍되는 동안 서버가 즉시 보여 준다
- 스켈레톤은 실제 콘텐츠와 같은 높이·간격으로 만든다 — 교체 순간 CLS가 0이어야 한다
- React는 Suspense 콘텐츠를 마지막 공개 시점부터 최대 300ms에 한 번씩 드러낸다 — 그 사이 준비된 경계는 함께 나타나 깜빡임이 줄어든다
- 반짝임(shimmer) 애니메이션은 transform으로 하고 prefers-reduced-motion에서 멈춘다

주의할 점:

- 스켈레톤만 있고 진행이 멈추면 사용자는 고장으로 본다 — 오래 걸리면 상태 문구·재시도를 보인다
- 스크린 리더에 의미 없는 블록이 읽히지 않게 aria-busy·숨김 처리를 한다(구현 세부는 접근성 지침 참고)

예시:

- [Next.js docs — loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)

출처:

- [Next.js docs — loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)
- [react.dev — <Suspense>](https://react.dev/reference/react/Suspense)
- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)

### 낙관적 업데이트

Optimistic updates (useOptimistic)

분류: useOptimistic은 React 19 정식 API(2026 react.dev).

서버 응답을 기다리지 않고 성공을 가정해 UI를 먼저 바꾸고, 실패하면 원래 상태로 되돌린다. 좋아요·체크·메시지 전송처럼 대부분 성공하는 작업의 체감 지연을 없앤다.

언제 쓰나: 성공률이 높고 되돌리기 쉬운 작업에 쓴다. 결제·삭제처럼 실패 비용이 크거나 서버 검증이 필수인 작업에는 쓰지 않는다.

구현 요령:

- React 19: const [optimisticLikes, addOptimistic] = useOptimistic(likes, (state, delta) => state + delta);
- Action(startTransition 또는 form action) 안에서 addOptimistic(1)을 먼저 부르고 서버 함수를 await한다 — Action이 끝나면 optimistic 값은 실제 값으로 돌아간다
- 보류 중인 항목은 흐리게 표시해 아직 확정 전임을 알린다
- 실패 시 토스트로 알리고 재시도 수단을 준다

주의할 점:

- 서버가 다른 결과(정렬 순서, 생성 ID)를 돌려주면 화면이 한 번 바뀐다 — 최종 값으로 매끄럽게 맞춘다
- 동시에 여러 요청이 나가면 순서가 뒤바뀔 수 있다 — reducer로 누적 상태를 계산한다

예시:

- [react.dev — useOptimistic](https://react.dev/reference/react/useOptimistic)

출처:

- [react.dev — useOptimistic](https://react.dev/reference/react/useOptimistic)
- [react.dev — useTransition](https://react.dev/reference/react/useTransition)

### hover·뷰포트 프리페치

Prefetch on hover / viewport

분류: instant.page·quicklink 이후 Astro·SvelteKit·Next.js가 프레임워크 기본 기능으로 넣었다.

사용자가 링크 위에 마우스를 올리거나 링크가 화면에 들어오면 다음 페이지를 미리 받아, 클릭 시 거의 즉시 뜨게 한다. instant.page에 따르면 65ms 동안 hover하면 클릭할 확률이 절반이고, 이때 시작하면 평균 300ms 넘게 미리 받을 시간이 생긴다.

언제 쓰나: 콘텐츠 사이트·커머스의 내부 링크에 쓴다. 로그아웃·장바구니 담기처럼 GET으로 상태가 바뀌는 링크, 데이터 절약 모드 사용자는 제외한다.

구현 요령:

- Astro: data-astro-prefetch="hover|tap|viewport|load" — 기본은 hover, 데이터 절약·느린 연결이면 tap으로 자동 전환
- SvelteKit: <body data-sveltekit-preload-data="hover"> — 모바일에서는 touchstart에 시작, 자주 바뀌는 데이터 링크는 "tap"
- quicklink: 뷰포트 안 링크를 유휴 시간에 prefetch, 옵션으로 Speculation Rules prerender
- Speculation Rules의 eagerness: "moderate"가 데스크톱 200ms hover 기준으로 같은 일을 브라우저 차원에서 한다

주의할 점:

- hover가 없는 터치 기기에서는 효과가 줄어든다 — 뷰포트 기준이나 touchstart를 함께 쓴다
- 프리페치한 데이터가 클릭 전에 낡을 수 있다 — 캐시 수명을 짧게 둔다

예시:

- [instant.page](https://instant.page/)
- [GitHub — GoogleChromeLabs/quicklink](https://github.com/GoogleChromeLabs/quicklink)

출처:

- [instant.page](https://instant.page/)
- [Astro docs — Prefetch](https://docs.astro.build/en/guides/prefetch/)
- [SvelteKit docs — Link options (data-sveltekit-preload-*)](https://svelte.dev/docs/kit/link-options)
- [GitHub — GoogleChromeLabs/quicklink](https://github.com/GoogleChromeLabs/quicklink)
- [Chrome for Developers — Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages)

### 즉시 전환(Instant navigation)

Instant navigation (prefetch + client-side transitions)

분류: 2026-11 Next.js 문서 기준.

다음 라우트의 코드와 데이터를 미리 받아 두고, 클릭하면 전체 페이지를 다시 받지 않고 클라이언트에서 바로 화면을 바꾼다. 미리 받지 못한 동적 부분은 로딩 상태를 즉시 보여 준 뒤 스트리밍으로 채운다.

언제 쓰나: SPA·하이브리드 앱(Next.js App Router 등)의 내부 이동에 쓴다. MPA라면 Speculation Rules prerender가 같은 역할을 한다.

구현 요령:

- Next.js <Link>는 링크가 뷰포트에 들어오면 라우트를 자동으로 prefetch한다
- 동적 라우트는 loading.tsx를 둬서 prefetch 단계에서 로딩 셸까지 받게 한다 — 없으면 서버 응답을 기다리는 동안 앱이 멈춘 듯 보인다
- Next.js는 동적 라우트를 건너뛰거나 부분만 prefetch해 서버 부담을 줄인다(Prefetching 가이드에서 링크별 제어)
- 느린 네트워크에서는 next/link의 useLinkStatus() 훅이 주는 pending으로 클릭 즉시 진행 표시를 보여 준다(Next.js 문서의 slow networks 절)

주의할 점:

- 뷰포트의 모든 링크를 prefetch하면 서버 부하와 데이터 사용이 커진다 — 링크별로 끄거나 hover 기준으로 바꾼다
- SPA 전환은 Core Web Vitals에 따로 잡히지 않는다 — soft navigation 측정을 켠다

예시:

- [Next.js docs — Linking and Navigating](https://nextjs.org/docs/app/getting-started/linking-and-navigating)

출처:

- [Next.js docs — Linking and Navigating](https://nextjs.org/docs/app/getting-started/linking-and-navigating)
- [Next.js docs — Prefetching guide](https://nextjs.org/docs/app/guides/prefetching)
- [Next.js docs — loading.js](https://nextjs.org/docs/app/api-reference/file-conventions/loading)
- [Chrome for Developers — Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations)

### Suspense 경계 설계

Designing Suspense boundaries

분류: React 18 이후 SSR 스트리밍과 함께 핵심 설계 단위가 됐다.

Suspense 경계는 "어디까지 함께 기다리고 어디부터 따로 보여 줄지"를 정하는 단위다. 경계가 하나면 가장 느린 데이터가 전체를 막고, 너무 잘게 나누면 조각이 제각각 튀어나와 화면이 어수선해진다. 사용자가 한 덩어리로 인식하는 영역 단위로 나눈다.

언제 쓰나: 스트리밍 SSR, PPR, 클라이언트 데이터 로딩을 쓰는 React 앱에서 화면 구조를 정할 때 쓴다.

구현 요령:

- 함께 보여야 하는 것(제목+본문)은 한 경계에, 독립적인 것(댓글, 추천)은 각자 경계에 둔다
- 중첩 경계로 점진적으로 드러낸다: 바깥 경계는 페이지 골격, 안쪽 경계는 세부 위젯
- React는 공개를 최대 300ms 간격으로 묶어 연쇄 깜빡임을 줄인다
- 이미 보이는 콘텐츠를 다시 fallback으로 숨기지 않으려면 업데이트를 startTransition으로 감싼다
- 라우트 이동 시 상태를 초기화하려면 경계에 key를 준다(react.dev "Resetting Suspense boundaries")

주의할 점:

- LCP 요소를 느린 경계 안에 두면 LCP가 늦어진다
- fallback 크기와 실제 콘텐츠 크기가 다르면 CLS가 생긴다

예시:

- [react.dev — <Suspense>](https://react.dev/reference/react/Suspense)

출처:

- [react.dev — <Suspense>](https://react.dev/reference/react/Suspense)
- [patterns.dev — Streaming Server-Side Rendering](https://www.patterns.dev/react/streaming-ssr)
- [Next.js docs — Glossary (Partial Prerendering, static shell)](https://nextjs.org/docs/app/glossary)

### 같은 문서 View Transition으로 상태 전환 잇기

Same-document View Transitions in SPAs

분류: MDN BCD 기준 startViewTransition: Chrome 111, Safari 18, Firefox 144.

document.startViewTransition(callback)에서 DOM을 바꾸면 브라우저가 이전·이후 화면의 스냅숏으로 전환 애니메이션을 만든다. 목록에서 상세로 갈 때 같은 이미지가 이어지는 듯한 연결을 라이브러리 없이 구현한다.

언제 쓰나: SPA의 라우트 전환, 탭·필터 전환, 목록 재정렬에 쓴다. 모션을 줄이길 원하는 사용자에게는 끄고, 전환이 입력 응답을 늦추지 않게 짧게 둔다.

구현 요령:

- if (!document.startViewTransition) return update(); document.startViewTransition(() => update());
- 이어 붙일 요소에 view-transition-name: hero 를 준다(페이지 안에서 고유)
- React: <ViewTransition>은 startTransition·Suspense·useDeferredValue로 일어난 업데이트에만 동작한다(일반 setState는 즉시 반영) — 2026-11 react.dev 예제는 canary 빌드 기준
- Astro는 <ClientRouter />로 같은 문서 전환을 감싸 준다

주의할 점:

- 전환 중에는 스냅숏이 화면을 덮어 사용자 입력이 잠시 막힐 수 있다 — 지속 시간을 짧게 둔다(체감 기준 수치 미확인)

예시:

- [Chrome for Developers — Same-document view transitions for single-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/same-document)
- [patterns.dev — View Transitions](https://www.patterns.dev/vanilla/view-transitions)

출처:

- [Chrome for Developers — Same-document view transitions for single-page applications](https://developer.chrome.com/docs/web-platform/view-transitions/same-document)
- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [react.dev — <ViewTransition>](https://react.dev/reference/react/ViewTransition)
- [Astro docs — View transitions](https://docs.astro.build/en/guides/view-transitions/)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)


## 측정·운영 (11개)

### 랩 데이터와 필드 데이터 구분

Lab vs field data

분류: Philip Walton의 web.dev 글이 기준 설명이다.

랩 데이터는 정해진 기기·네트워크 조건에서 재현 가능하게 잰 값이고(Lighthouse, DevTools), 필드 데이터는 실제 사용자 방문에서 모은 값이다(CrUX, RUM). 두 값은 같은 페이지라도 자주 다르다 — 캐시 상태, 기기, 네트워크, 로그인 여부, 사용자 행동이 다르기 때문이다.

언제 쓰나: 목표 판정과 우선순위는 필드 데이터로, 원인 분석과 수정 검증은 랩 데이터로 한다. 랩 점수가 좋다고 Core Web Vitals를 통과했다고 보지 않는다.

구현 요령:

- 필드: CrUX(공개 사이트 집계)와 자체 RUM(web-vitals 등)을 둘 다 둔다
- 랩: Lighthouse, DevTools Performance 패널, CI에서의 반복 측정
- 필드 TTFB가 랩보다 훨씬 크면 리다이렉트·서버 캐시·네트워크 차이를 의심한다(web.dev)
- INP·스크롤 후 CLS는 랩에서 잘 드러나지 않는다 — 필드 attribution 수집이 필요하다

주의할 점:

- 랩 측정은 캐시 없는 첫 방문을 가정하는 경우가 많아 재방문 사용자 경험과 다르다

예시:

- [web.dev — Why lab and field data can be different](https://web.dev/articles/lab-and-field-data-differences)

출처:

- [web.dev — Why lab and field data can be different](https://web.dev/articles/lab-and-field-data-differences)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)
- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)

### Lighthouse와 성능 점수 가중치

Lighthouse performance score

분류: Lighthouse 10부터 TTI가 빠지고 CLS 비중이 25%가 됐다(가중치 표 기준).

Lighthouse는 Chrome DevTools, 명령줄, Node 모듈로 실행하는 랩 감사 도구다. 성능 점수는 지표 점수의 가중 평균이며, 각 지표 점수는 HTTP Archive 실제 사이트 데이터에서 만든 로그 정규 분포로 정한다.

언제 쓰나: 배포 전 회귀 확인과 원인 진단에 쓴다. 점수 자체를 목표로 삼으면 필드 경험과 어긋날 수 있다 — 지표별 값과 진단 감사를 본다.

구현 요령:

- Lighthouse 10 가중치: FCP 10%, Speed Index 10%, LCP 25%, TBT 30%, CLS 25%
- Lighthouse 8 가중치(참고): FCP 10%, SI 10%, LCP 25%, TTI 10%, TBT 30%, CLS 15%
- 점수 계산기(Lighthouse scoring calculator)로 지표가 점수에 주는 영향을 확인한다
- 로드 이후 흐름은 Lighthouse user flows로 잰다 — 기본 감사는 첫 로드만 본다

주의할 점:

- 한 번 실행 값은 변동이 크다 — 여러 번 돌려 중앙값을 쓴다(Lighthouse CI autorun이 그렇게 한다)
- TBT 가중치가 가장 크므로 JavaScript 실행이 점수에 가장 큰 영향을 준다

예시:

- [Chrome for Developers — Lighthouse performance scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring)

출처:

- [Chrome for Developers — Introduction to Lighthouse](https://developer.chrome.com/docs/lighthouse/overview)
- [Chrome for Developers — Lighthouse performance scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring)
- [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls)

### CrUX(Chrome UX Report)

Chrome UX Report (CrUX)

분류: 2026 기준 CrUX API는 28일 롤링 평균, History API는 6개월 데이터를 준다.

CrUX는 실제 Chrome 사용자가 공개 사이트에서 겪은 경험을 집계한 Google의 데이터셋이다. 페이지·출처(origin) 단위로 LCP·INP·CLS 등 분포를 제공하며, PageSpeed Insights가 이 데이터를 보여 준다. 공개적으로 발견 가능하고 방문자가 충분한 페이지만 포함된다.

언제 쓰나: 내 사이트와 경쟁 사이트의 필드 상태를 무료로 확인할 때 쓴다. 트래픽이 적은 페이지, 로그인 뒤 페이지는 데이터가 없을 수 있다 — 자체 RUM이 필요하다.

구현 요령:

- CrUX API: 페이지·출처의 지난 28일 롤링 평균을 조회한다 — 매일 04:00 UTC 무렵 갱신
- CrUX History API: 페이지·출처의 지난 6개월 시계열을 받아 추세와 회귀 시점을 본다
- API 사용에는 Chrome UX Report API용 Google Cloud API 키가 필요하다
- DevTools Performance 패널에서 CrUX 필드 데이터를 불러와 내 로컬 측정과 나란히 본다
- 2025-02부터 LCP 리소스 유형·하위 구간 데이터, soft navigation 지표(실험)도 제공한다

주의할 점:

- 28일 평균이라 수정 효과가 바로 보이지 않는다 — 배포 직후 판단은 RUM으로 한다
- Chrome 사용자만 대상이다

예시:

- [Chrome for Developers — CrUX History API](https://developer.chrome.com/docs/crux/history-api)

출처:

- [Chrome for Developers — CrUX methodology](https://developer.chrome.com/docs/crux/methodology)
- [Chrome for Developers — CrUX API](https://developer.chrome.com/docs/crux/api)
- [Chrome for Developers — CrUX History API](https://developer.chrome.com/docs/crux/history-api)
- [Chrome for Developers — Performance panel: Analyze your website's performance](https://developer.chrome.com/docs/devtools/performance/overview)
- [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)
- [Chrome for Developers — Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations)

### web-vitals 라이브러리로 RUM 수집

Real-user monitoring with the web-vitals library

분류: Google Chrome 팀이 관리한다. web.dev 문서에는 ~2KB, GitHub README에는 ~3K(brotli)로 적혀 있다 — README가 최신.

web-vitals는 실제 사용자 환경에서 Core Web Vitals를 Chrome·Google 도구와 같은 방식으로 재는 작은 라이브러리다(brotli 기준 약 3K). attribution 빌드는 약 1.5K 더 크지만 느린 원인(LCP 요소, INP를 만든 스크립트 등)을 함께 준다.

언제 쓰나: 상용 RUM 도구가 없거나, 기존 분석 도구에 Web Vitals를 붙이고 싶을 때 쓴다. CrUX에 잡히지 않는 로그인 페이지·저트래픽 페이지도 볼 수 있다.

구현 요령:

- import { onLCP, onINP, onCLS } from "web-vitals/attribution"; onINP(m => queue(m));
- 전송은 navigator.sendBeacon으로, 페이지가 hidden이 될 때 대기열을 한 번에 보낸다 — CLS·INP는 visibilityState가 hidden으로 바뀔 때마다 다시 보고될 수 있다
- metric.id로 같은 페이지 로드의 여러 보고를 묶어 마지막 값을 쓴다
- reportAllChanges: true는 지표 값이 바뀔 때마다 보고한다(입력마다가 아니라)
- 수집한 값은 p75로 집계하고 기기·페이지 유형·국가로 나눠 본다

주의할 점:

- web-vitals가 지원하지 않는 브라우저(일부 지표 API 미지원)에서는 값이 빠진다 — 브라우저 비율을 함께 기록한다
- 단일 페이지 앱에서는 soft navigation을 고려하지 않으면 페이지별 값이 섞인다

예시:

- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)

출처:

- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)
- [web.dev — Getting started with measuring Web Vitals](https://web.dev/articles/vitals-measurement-getting-started)

### DevTools Performance 패널

Chrome DevTools Performance panel

분류: live metrics·Insights는 최근 추가된 기능이다(추가 시기는 이번 조사에서 확인하지 않음).

Performance 패널은 페이지의 CPU 활동을 기록해 메인 스레드 작업, 렌더링, 네트워크를 시간축으로 보여 준다. 기록 없이도 LCP·INP·CLS를 실시간으로 보여 주고(live metrics), CrUX 필드 데이터를 불러와 내 측정과 비교할 수 있다. 기록 뒤에는 LCP 하위 구간, INP 구간 등을 Insights로 정리해 준다.

언제 쓰나: INP·LCP 원인을 찾을 때, 수정 전후를 비교할 때 쓴다. 개발자 기기는 사용자 기기보다 빠르므로 CPU·네트워크 스로틀링을 켜고 잰다.

구현 요령:

- Next steps > Field data > Set up으로 CrUX 데이터를 가져온다 — 개발·운영 출처 매핑도 설정할 수 있다
- 긴 작업의 50ms 초과 차단 구간(빨간 빗금)과 그 안의 함수 호출을 따라가 원인 스크립트를 찾는다
- LCP 인사이트에서 TTFB·로드 지연·로드 시간·렌더 지연 구간을 확인한다
- CPU 스로틀링으로 사용자 기기를 흉내 낸다 — 배수는 실제 사용자 기기 분포에 맞춰 고른다

주의할 점:

- 확장 프로그램이 측정에 끼어든다 — 시크릿 창이나 깨끗한 프로필에서 잰다

예시:

- [Chrome for Developers — Performance panel: Analyze your website's performance](https://developer.chrome.com/docs/devtools/performance/overview)

출처:

- [Chrome for Developers — Performance panel: Analyze your website's performance](https://developer.chrome.com/docs/devtools/performance/overview)
- [Chrome for Developers — Performance features reference](https://developer.chrome.com/docs/devtools/performance/reference)
- [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)

### Long Animation Frames API(LoAF)

Long Animation Frames API

분류: MDN BCD 기준 Chrome·Edge 123부터, Firefox·Safari 미지원(실험 기능 표시).

LoAF는 50ms를 넘는 렌더링 프레임을 관찰하는 API로, Long Tasks API를 대체한다. 프레임 안에서 어떤 스크립트가(파일·함수·호출 유형) 얼마나 오래 돌았는지 알려 줘, 필드에서 INP를 만든 원인 스크립트를 찾게 한다.

언제 쓰나: RUM에서 INP가 나쁜데 원인을 모를 때 쓴다. 서드파티 스크립트 영향을 사이트별로 증명할 때도 쓸모 있다. Chromium만 지원하므로 원인 분석용으로 쓴다.

구현 요령:

- new PerformanceObserver(l => l.getEntries().forEach(report)).observe({ type: "long-animation-frame", buffered: true });
- blockingDuration은 프레임 안 50ms 초과 작업 시간의 합(가장 긴 작업 안의 렌더 시간 포함) — 예: 55ms+65ms 작업과 20ms 렌더면 duration ≈ 140ms, blockingDuration 40ms
- entry.scripts[]의 sourceURL·invoker·duration으로 원인 스크립트를 집계한다
- web-vitals attribution의 onINP가 INP와 겹친 LoAF 항목(longAnimationFrameEntries)을 함께 준다

주의할 점:

- 교차 출처 스크립트는 정보가 제한될 수 있다(세부 규칙은 Chrome 문서 확인)
- 모든 LoAF를 전송하면 데이터가 많아진다 — INP와 겹친 프레임만 보내는 식으로 거른다

예시:

- [Chrome for Developers — Long Animation Frames API](https://developer.chrome.com/docs/web-platform/long-animation-frames)

출처:

- [Chrome for Developers — Long Animation Frames API](https://developer.chrome.com/docs/web-platform/long-animation-frames)
- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)
- [MDN — PerformanceObserver](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### Soft navigation 측정

Measuring soft navigations (SPA)

분류: Chrome 151에서 두 개의 새 성능 API와 함께 기본 활성화(Chrome 문서).

SPA는 라우트 이동을 JavaScript로 처리해(soft navigation) 브라우저가 새 페이지 로드로 보지 않는다. 그래서 LCP·CLS·INP가 첫 로드 기준으로만 잡혀 라우트별 경험이 보이지 않았다. Chrome은 사용자 행동으로 시작된 URL 변경과 화면 변경을 soft navigation으로 정의하고 별도 성능 항목을 낸다.

언제 쓰나: SPA·하이브리드 앱의 라우트별 성능을 RUM으로 보고 싶을 때 쓴다. 2026-11 기준 Chrome 전용이다.

구현 요령:

- Chrome 151부터 soft navigation 기능이 기본으로 켜진다
- soft-navigation 항목에 navigationId, 새 URL(name), 시작 상호작용의 interactionId가 들어 있다
- 상호작용 뒤 내용이 그려지면 interaction-contentful-paint 항목이 나온다 — 예전 origin trial의 largestInteractionContentfulPaint를 대체
- CrUX에도 soft navigation 지표가 실험 지표로 들어갔다

주의할 점:

- 정의(사용자 행동 + URL 변경 + 화면 변경)에 맞지 않는 전환은 잡히지 않는다 — 라우터 구현을 확인한다
- 기존 RUM 도구가 soft navigation을 지원하는지 확인해야 한다

예시:

- [Chrome for Developers — Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations)

출처:

- [Chrome for Developers — Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations)
- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)

### 성능 예산

Performance budgets

분류: web.dev Performance budgets 101 기준.

성능 예산은 사이트 성능에 영향을 주는 지표에 거는 상한이다. 수량 기반(페이지 무게, 스크립트 크기, 웹폰트 수, 서드파티 수), 마일스톤 시간(FCP, LCP 등), 규칙 기반(Lighthouse 점수) 예산을 섞어 쓴다. 디자인·기술·기능 추가 결정의 기준점이 된다.

언제 쓰나: 팀이 기능을 계속 더하는 제품이라면 처음부터 둔다. 예산을 넘으면 무엇을 빼거나 최적화할지 정하는 절차까지 함께 정해야 의미가 있다.

구현 요령:

- 수량 예산(라우트당 JS 크기 등)과 사용자 지표 예산(LCP p75 ≤ 2.5초 등)을 함께 둔다 — 구체 값은 팀이 현재 값과 경쟁 사이트를 보고 정한다
- 이미지 최대 크기, 웹폰트 최대 개수, 서드파티 스크립트 최대 개수처럼 세부 항목으로 나눈다
- size-limit·Lighthouse CI assertions로 CI에서 자동으로 막는다
- 예산은 경쟁 사이트 측정값이나 현재 값에서 출발해 정한다

주의할 점:

- 수량 예산만 있으면 사용자 경험과 어긋날 수 있다 — 마일스톤 시간 예산을 함께 둔다(web.dev)

예시:

- [web.dev — Performance budgets 101](https://web.dev/articles/performance-budgets-101)

출처:

- [web.dev — Performance budgets 101](https://web.dev/articles/performance-budgets-101)
- [GitHub — ai/size-limit](https://github.com/ai/size-limit)
- [web.dev — Performance monitoring with Lighthouse CI](https://web.dev/articles/lighthouse-ci)

### CI에서 Lighthouse 돌리기(Lighthouse CI)

Lighthouse CI

분류: 2026-11 README 기준 @lhci/cli 0.16.x.

Lighthouse CI는 커밋·PR마다 Lighthouse를 여러 번 돌려 중앙값 보고서를 만들고, 기준을 넘으면 빌드를 실패시키거나 경고하는 도구 모음이다. 보고서를 저장해 시간에 따른 변화를 비교할 수 있다.

언제 쓰나: 배포 전에 성능 회귀를 잡고 싶은 모든 프로젝트에 쓴다. 랩 측정이므로 필드 회귀(서드파티 변경, 데이터 증가)는 RUM으로 따로 본다.

구현 요령:

- npm install -g @lhci/cli → 저장소 루트 lighthouserc.js → lhci autorun(여러 번 실행해 중앙값 보고서 선택·업로드)
- assert.assertions: { 'categories:performance': ['warn', { minScore: 0.9 }] } — 수준은 off·warn·error, error는 0이 아닌 종료 코드로 빌드를 멈춘다
- upload.target: "temporary-public-storage"로 시작하고, 기록을 남기려면 Lighthouse CI Server를 둔다
- GitHub Actions: actions/checkout → setup-node → npm run build → lhci autorun (README 예시)

주의할 점:

- CI 머신 성능 변동으로 점수가 흔들린다 — 실행 횟수를 늘리고 점수보다 지표 단위 assertion을 쓴다
- temporary-public-storage는 보고서가 공개 URL로 올라간다 — 비공개 서비스는 자체 서버를 쓴다

예시:

- [GitHub — GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)

출처:

- [web.dev — Performance monitoring with Lighthouse CI](https://web.dev/articles/lighthouse-ci)
- [GitHub — GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)

### 번들 크기 감시(size-limit)

Bundle size monitoring with size-limit

분류: GitHub ai/size-limit(MIT). 2026-11 기준 별 7.1k.

size-limit은 커밋마다 JS 번들의 실제 크기(와 선택적으로 내려받아 실행하는 시간)를 계산하고, 한도를 넘으면 오류를 내 PR에 표시한다. 큰 의존성이 슬쩍 들어오는 것을 막는다.

언제 쓰나: 라이브러리와 앱 모두에 쓴다. 처음 설정할 때는 현재 크기에 25%를 더한 값을 한도로 잡는 것을 README가 권한다.

구현 요령:

- npm install --save-dev size-limit @size-limit/file
- package.json: "size-limit": [{ "path": "dist/app-*.js", "limit": "35 kB" }]
- "test": "vitest && eslint . && npm run size"처럼 테스트에 묶거나 GitHub Actions로 PR마다 돌린다
- 번들 분석기와 함께 써서 한도를 넘긴 원인을 바로 찾는다

주의할 점:

- 한도를 자주 올려 주기만 하면 의미가 없다 — 올릴 때 이유를 PR에 남긴다

예시:

- [GitHub — ai/size-limit](https://github.com/ai/size-limit)

출처:

- [GitHub — ai/size-limit](https://github.com/ai/size-limit)
- [web.dev — Performance budgets 101](https://web.dev/articles/performance-budgets-101)

### 성능 회귀 감지

Performance regression detection

분류: 여러 도구를 묶는 운영 방식이며 단일 표준은 없다.

회귀는 배포(코드), 콘텐츠(이미지·데이터 증가), 외부(서드파티·CDN) 세 곳에서 온다. 랩 CI로 코드 회귀를, RUM과 CrUX 추세로 나머지를 잡는다. 지표마다 기준값과 알림 조건을 미리 정해 둔다.

언제 쓰나: 배포가 잦은 서비스에서 기본으로 둔다. 알림이 너무 잦으면 무시되므로 p75 변화 폭과 표본 수 기준을 함께 둔다.

구현 요령:

- PR 단계: Lighthouse CI assertions + size-limit
- 배포 직후: RUM p75를 배포 버전 태그로 나눠 이전 버전과 비교한다
- 주간: CrUX History API로 6개월 추세를 보고 회귀 시점을 찾는다
- LoAF·web-vitals attribution을 함께 모아 회귀 원인 스크립트를 바로 특정한다

주의할 점:

- CrUX는 28일 평균이라 회귀가 늦게, 희석되어 보인다

예시:

- [GitHub — GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)
- [Chrome for Developers — CrUX History API](https://developer.chrome.com/docs/crux/history-api)

출처:

- [GitHub — GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci)
- [GitHub — ai/size-limit](https://github.com/ai/size-limit)
- [Chrome for Developers — CrUX History API](https://developer.chrome.com/docs/crux/history-api)
- [Chrome for Developers — CrUX API](https://developer.chrome.com/docs/crux/api)
- [GitHub — GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals)


## CSS·HTML 성능 (6개)

### 크리티컬 CSS 인라인

Inline critical CSS

분류: web.dev 가이드(Milica Mihajlija) 기준. 고급 기법으로 분류된다.

첫 화면(above-the-fold)에 필요한 CSS만 뽑아 <head>에 인라인하고 나머지 CSS는 비동기로 받는다. 외부 CSS 왕복을 기다리지 않아 FCP가 빨라진다. TCP slow-start 때문에 첫 화면 콘텐츠를 압축 후 14KB 안에 두라고 web.dev는 권한다.

언제 쓰나: FCP가 나쁘고 Lighthouse가 "렌더링 차단 리소스 제거"를 지적할 때 검토한다. web.dev는 대부분의 사이트가 이 기법 없이도 목표를 달성할 수 있고, 잘못 구현하면 버그가 생긴다고 경고한다.

구현 요령:

- Critical·Penthouse·CriticalCSS 같은 도구(web.dev 글 소개)로 뷰포트 기준 CSS를 추출한다
- 나머지 CSS: <link rel="preload" href="styles.css" as="style" onload="this.onload=null;this.rel='stylesheet'"><noscript><link rel="stylesheet" href="styles.css"></noscript>
- 인라인 CSS 크기를 감시한다 — HTML이 커지면 캐시되지 않는 바이트가 매 페이지 늘어난다
- CSP가 인라인 onload를 막으면 스크립트로 rel을 바꾸는 방식을 쓴다

주의할 점:

- 뷰포트·페이지 템플릿마다 크리티컬 CSS가 달라 유지 비용이 크다
- 비동기 CSS가 도착할 때 스타일이 바뀌면 CLS가 생긴다

예시:

- [web.dev — Extract critical CSS](https://web.dev/articles/extract-critical-css)

출처:

- [web.dev — Extract critical CSS](https://web.dev/articles/extract-critical-css)
- [web.dev — Defer non-critical CSS](https://web.dev/articles/defer-non-critical-css)
- [web.dev Learn Performance — Understanding the critical path](https://web.dev/learn/performance/understanding-the-critical-path)

### 렌더 블로킹 CSS·JS 줄이기

Reduce render-blocking CSS & JavaScript

분류: web.dev Learn Performance 모듈 기준.

<head>의 CSS와 동기 스크립트는 렌더링을 막는다. 브라우저는 첫 렌더 전에 HTML 일부, <head>의 렌더 블로킹 CSS·JS만 기다리고 폰트·이미지·<body> 끝 스크립트는 기다리지 않는다. 블로킹 리소스를 줄이고 작게 만들어 첫 페인트를 앞당긴다.

언제 쓰나: 모든 페이지에 적용한다. 특히 FCP와 LCP의 렌더 지연이 클 때 먼저 본다.

구현 요령:

- CSS를 용도별로 나누고 media로 조건을 준다: <link rel="stylesheet" href="print.css" media="print"> 는 렌더를 막지 않는다
- 스크립트는 defer가 기본, 독립 스크립트만 async, 모듈 스크립트(type="module")는 기본적으로 defer처럼 동작한다
- 쓰지 않는 CSS를 지운다(Coverage 패널)
- CSS 안의 @import 체인은 직렬 요청을 만든다 — <link>로 나란히 둔다(널리 알려진 권고, 이번 조사 출처에서는 미확인)

주의할 점:

- 렌더를 막지 않게 바꾼 CSS가 늦게 적용되면 FOUC·CLS가 생긴다 — 첫 화면 스타일은 블로킹으로 남긴다

예시:

- [web.dev Learn Performance — Understanding the critical path](https://web.dev/learn/performance/understanding-the-critical-path)

출처:

- [web.dev Learn Performance — Understanding the critical path](https://web.dev/learn/performance/understanding-the-critical-path)
- [MDN — CSS performance optimization](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS)
- [patterns.dev — Third Party](https://www.patterns.dev/vanilla/third-party)
- [web.dev Learn Performance — Optimize resource loading](https://web.dev/learn/performance/optimize-resource-loading)

### 선택자 복잡도·스타일 재계산 범위

Selector complexity & style recalculation scope

분류: web.dev 가이드는 Chromium 엔지니어 Rune Lillesveen의 설명을 인용한다.

스타일 계산은 각 요소에 맞는 선택자를 찾고(매칭), 최종 스타일을 만든다. Blink에서는 계산 시간의 약 절반이 선택자 매칭이다. 선택자를 단순하게 하고, 무엇보다 변경 시 다시 스타일을 계산해야 하는 요소 수를 줄인다.

언제 쓰나: 큰 DOM에서 클래스 토글 한 번에 Recalculate Style이 길게 잡힐 때 본다. 보통의 사이트에서는 선택자 미세 최적화보다 영향받는 요소 수를 줄이는 것이 효과가 크다(web.dev).

구현 요령:

- .box:nth-last-child(-n+1) .title 대신 .final-box-title 처럼 클래스 하나로 매칭한다(web.dev 예시)
- body div#main-content article.post h2.headline 대신 .headline — 파일 크기·파싱·유지보수 모두 낫다(MDN)
- 상위 요소에 클래스를 붙여 하위 전체를 바꾸는 방식은 영향 범위가 넓다 — 바뀌는 요소에 직접 붙인다
- @layer는 캐스케이드 순서를 정리하는 도구다 — 성능 효과에 대한 측정 자료는 이번 조사에서 찾지 못했다

주의할 점:

- :has() 같은 관계 선택자를 큰 범위에 쓰면 변경마다 검사 범위가 넓어질 수 있다(정량 자료 미확인)

예시:

- [web.dev — Reduce the scope and complexity of style calculations](https://web.dev/articles/reduce-the-scope-and-complexity-of-style-calculations)

출처:

- [web.dev — Reduce the scope and complexity of style calculations](https://web.dev/articles/reduce-the-scope-and-complexity-of-style-calculations)
- [MDN — CSS performance optimization](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS)
- [MDN — @layer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer)

### 컨테이너 쿼리와 containment 비용

Container queries and containment

분류: MDN BCD 기준 @container: Chrome 105, Firefox 110, Safari 16.

컨테이너 쿼리는 뷰포트가 아니라 부모 컨테이너 크기에 따라 스타일을 바꾼다. container-type을 주면 브라우저가 그 요소에 style·layout containment(inline-size는 크기 방향 containment 포함)를 적용해, 바깥과 독립적으로 계산할 수 있게 된다. containment 덕분에 순환 계산을 피하지만, 컨테이너의 크기가 내용으로 정해지지 않는다는 제약이 생긴다.

언제 쓰나: 여러 위치에 재사용되는 카드·위젯에 쓴다. 모든 요소를 컨테이너로 만들지 말고, 쿼리 기준이 필요한 래퍼에만 둔다.

구현 요령:

- .card-wrap { container-type: inline-size; } @container (min-width: 400px) { .card { display: grid; } }
- container-type·container-name을 쓰면 style·layout containment가 자동 적용된다(MDN)
- inline-size 컨테이너는 가로 크기가 내용에 따라 늘지 않는다 — 부모가 너비를 정해 주는 위치에 둔다
- 컨테이너 안 변경이 바깥 레이아웃에 퍼지지 않는 효과도 함께 얻는다(containment의 일반 효과)

주의할 점:

- container-type: size는 높이도 내용과 분리하므로 높이를 지정하지 않으면 0이 될 수 있다
- 컨테이너 쿼리 자체의 렌더링 비용에 대한 정량 자료는 이번 조사에서 확인하지 못했다

예시:

- [MDN — Container size and style queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)

출처:

- [MDN — Container size and style queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)
- [MDN — Using CSS containment](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Using)
- [MDN browser-compat-data 8.1.10 (2026-11-19) — 브라우저 지원 확인용](https://unpkg.com/@mdn/browser-compat-data@8.1.10/data.json)

### 큰 DOM 줄이기

Reduce DOM size

분류: web.dev DOM 크기 가이드와 Lighthouse 감사 기준.

DOM이 크면 스타일·레이아웃 계산과 메모리 사용이 늘어 상호작용 후 화면 갱신(INP 표시 지연)이 느려진다. Lighthouse는 DOM이 800개 노드를 넘으면 경고하고 1,400개를 넘으면 과도하다고 본다.

언제 쓰나: 긴 목록, 숨긴 메뉴·탭·모달 마크업이 처음부터 다 렌더링된 페이지, 깊게 중첩된 래퍼가 많은 컴포넌트 라이브러리를 쓸 때 점검한다.

구현 요령:

- 긴 목록은 가상화하거나 페이지네이션한다
- 처음에 보이지 않는 탭·모달 내용은 열 때 렌더링한다(지연 렌더) — 단, 검색 노출이 필요한 내용은 남긴다
- 의미 없는 래퍼 div를 줄이고 CSS Grid·Flex로 구조를 평평하게 만든다
- 화면 밖 섹션은 content-visibility: auto로 렌더링을 건너뛴다
- document.querySelectorAll("*").length 로 대략의 요소 수를 확인한다

주의할 점:

- DOM이 클수록 레이아웃 비용이 대체로 커진다(관계가 엄밀히 비례하지는 않는다 — web.dev) — 큰 DOM과 레이아웃 스래싱이 겹치면 피해가 커진다

예시:

- [web.dev — How large DOM sizes affect interactivity](https://web.dev/articles/dom-size-and-interactivity)

출처:

- [web.dev — How large DOM sizes affect interactivity](https://web.dev/articles/dom-size-and-interactivity)
- [web.dev — Avoid large, complex layouts and layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)
- [web.dev — content-visibility: the new CSS property that boosts your rendering performance](https://web.dev/articles/content-visibility)

### HTML 응답 최적화: 리다이렉트·압축·스트리밍

HTML document delivery: redirects, compression, streaming

분류: web.dev Learn Performance "General HTML performance" 모듈 기준.

HTML 문서는 모든 하위 리소스 발견의 출발점이다. 리다이렉트를 없애고, HTML을 압축하고, 서버가 준비된 부분부터 스트리밍해 보내면 브라우저가 파싱과 하위 리소스 요청을 더 일찍 시작한다.

언제 쓰나: 모든 사이트에 적용한다. 특히 광고·단축 URL·로그인 게이트웨이를 거쳐 들어오는 트래픽이 많은 랜딩 페이지에서 효과가 크다.

구현 요령:

- 같은 출처 리다이렉트(http→https, 끝 슬래시)는 서버 설정으로 없애고, 링크를 최종 URL로 바꾼다
- HTML은 짧게 캐시하거나 no-cache로 재검증한다
- HTML 스트리밍을 쓰면 파싱과 렌더링, 사용자 상호작용 처리가 문서 도착과 동시에 진행된다(web.dev)
- innerHTML로 큰 HTML을 한 번에 넣으면 그 파싱이 긴 작업이 된다 — 서버 HTML이나 스트리밍을 쓴다

주의할 점:

- 교차 출처 리다이렉트(광고·단축 URL)는 직접 제어할 수 없다 — 필드 TTFB로 영향을 확인한다

예시:

- [web.dev Learn Performance — General HTML performance](https://web.dev/learn/performance/general-html-performance)

출처:

- [web.dev Learn Performance — General HTML performance](https://web.dev/learn/performance/general-html-performance)
- [web.dev — Client-side rendering of HTML and interactivity](https://web.dev/articles/client-side-rendering-of-html-and-interactivity)
- [web.dev — Optimize Time to First Byte](https://web.dev/articles/optimize-ttfb)
