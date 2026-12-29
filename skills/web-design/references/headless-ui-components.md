---
name: headless-ui-components
description: "Unstyled accessible UI behavior primitives across stacks."
---

# Build with ui-sdk

ui-sdk is a library of UI behaviors: keyboard navigation, focus, selection, dismissal, popups, drag and drop and the ARIA they need. Its components are built from those behaviors and render no styles of their own, in React, Vue, Svelte, Solid and web components. `@ui-sdk/core/web.css` gives them an optional default look. When a component is missing, you build it from the same behaviors in `@ui-sdk/core`, and it gets the same keyboard, focus, server rendering and right to left support.

## Read first

The docs for the installed version ship in each package, as Markdown:

- `node_modules/@ui-sdk/<framework>/docs/llms.txt` is the index. Read it first. `<framework>` is `react`, `vue`, `svelte`, `solid` or `web`.
- Then read only the pages your task needs, like `docs/components/select.md`. Don't read the whole `docs/` folder; it's large.
- An interface built from our components doesn't need `docs/core.md`. Only path 2 below does, and even then you search it by heading: it's over 300 KB. `docs/rendering.md` sits next to it in the same `docs/` folder.
- Don't read compiled JavaScript in `dist/*.js`, even to debug. The docs and the `.d.ts` types are the API; when they don't answer, write a small test that tries it.

The same docs are bundled flat in this skill under `references/headless-ui-components/` (`web.md`, `web.css`, `web-components.md`, `build-interface.md`, `styles.md`, plus prefixed upstream pages like `core-compose-behaviors.md` and `web-components-parts-and-composition.md`); prefer the installed copy when a project has one: it matches the version in the project. Relative links inside the upstream docs are route-style URLs from the docs site (`../core/kernel/…`, `../web-components/…`) and do not resolve on disk — navigate by file name in `references/headless-ui-components/`.

A page with no build step, like an Artifact, installs nothing: it loads `https://ui-sdk.dev/web.js` and `web.css` with two tags. Read `references/headless-ui-components/web.md` instead of `llms.txt` — the bundled copy of the web components docs in one file, for that page, and [references/headless-ui-components/web-components.md](references/headless-ui-components/web-components.md#without-a-bundler) has the rest.

Otherwise, if no `@ui-sdk` package is installed yet, install `@ui-sdk/core` and the framework's package with the project's package manager. In a Nuxt 4 or newer app using `@ui-sdk/vue`, also add `"@ui-sdk/vue"` to `modules` in `nuxt.config.ts`.

## Pick your path

1. **Build an interface from our components**, like a settings page, a form or a command palette: read [references/headless-ui-components/build-interface.md](references/headless-ui-components/build-interface.md).
2. **Build a component or behavior ui-sdk doesn't ship**, or extend one of ours: read [references/headless-ui-components/create-component.md](references/headless-ui-components/create-component.md).

Most interfaces only need path 1. When one part of it needs a component we don't have, follow path 2 for that part.

Every path ends the same way:

3. **Make it agent-ready**: [references/headless-ui-components/agent-ready.md](references/headless-ui-components/agent-ready.md).
4. **Test it**: [references/headless-ui-components/testing.md](references/headless-ui-components/testing.md).

## Rules for every path

- **Import from entries.** Each component has its own entry, like `@ui-sdk/react/select`. Import components from there, not from a package root. Never import `@ui-sdk/core/internal/*`.
- **One shape everywhere.** A root and its parts, nested as the component page's Composition shows. Change a part's element with `render`, never an `as` prop.
- **Default or controlled.** `defaultValue` to start, or `value` with `onValueChange(value, details)` to control it (each framework's idiom: `v-model` in Vue, `bind:value` in Svelte, properties and events in web components). `details` has `reason`, `source` and `cancel()`.
- **Name every control.** Use the component's label part (`FieldLabel`, `SelectLabel`, `DialogTitle`), or `aria-label` when there's no visible text. People using screen readers and agents both find controls by name.
- **Style from state.** Target `data-slot` and state attributes like `data-open` or `data-pressed`, and the CSS variables each component lists. Never inline styles for state, and never generated ids. When the app uses `web.css`, read [references/headless-ui-components/styles.md](references/headless-ui-components/styles.md) first: it draws icons and sets sizes you can't see in the markup.
- **Declare the ui-sdk layer.** Put `@layer ui-sdk;` at the top of the global stylesheet, above `@import "tailwindcss"` if there is one.
- **Check color.** Text needs 4.5:1 against what's behind it, and control edges, focus rings and state fills 3:1. jsdom can't see color, so check it in a real browser.
- **Key lists by value or id**, never by index.
- **Right to left needs no provider.** Components read the direction from the page.
- **Comments are rare.** Write one only when a reader would get the code wrong without it, like a browser quirk or a trade-off, in one or two lines. Never comment what the code does, what a value is, or which section starts here, and no JSDoc blocks on app code.
- **Don't hand-roll what we ship.** Before you write any `role=` attribute, look for the component in the table in [references/headless-ui-components/build-interface.md](references/headless-ui-components/build-interface.md). A `div` with `role="listbox"`, `"menu"`, `"dialog"`, `"tablist"`, `"separator"`, `"switch"`, `"slider"`, `"radiogroup"`, `"toolbar"` or `"tree"` next to an installed ui-sdk package is almost always a bug.

## When you're done

1. **Typecheck.** If the root `tsconfig.json` has `"files": []` and `references`, `npx tsc --noEmit` checks nothing: run `npx tsc -b` or `npx tsc --noEmit -p <app config>`. For Svelte, run `svelte-check`; for Vue, `vue-tsc`.
2. **Write and run tests** (see testing.md). Every task gets tests, and every interface gets at least the agent test from agent-ready.md. If a test finds a bug in code you were asked only to test, mark it `test.fails` (or `it.fails`) with a one-line reason, report the bug, and leave the suite green.
3. **Read every comment in your diff.** Delete it unless it names a browser quirk, an APG rule or a trade-off, and cut what's left to two lines. Turn JSDoc on app code into a plain comment or delete it. Never tell the reader to replace something.
4. **Report** each command you ran with its exit code, anything you couldn't check, and anything the docs or types got wrong or left out.

---

## Hermes notes (local addition — kept here in the skill; edit this section directly)

These are fleet rules on top of the upstream skill. They win where they conflict.

### ui-sdk is the house component layer

This fleet does not use **shadcn/ui**, Radix, Base UI, Headless UI, Ark, Mantine, Chakra,
MUI, Ant Design, DaisyUI, Flowbite, HeroUI, Park UI, Kobalte, Bits UI, Melt UI, Zag,
PrimeReact or Quasar, and does not copy component templates from anywhere. ui-sdk replaces
all of them: same behaviors (focus, keyboard, selection, popups, drag, ARIA), no styles, no
provider, no portal, one framework-free core.

- Building a new UI → ui-sdk. Never `npx shadcn@latest add …`, never paste a component
  template, never hand-write `div role="listbox"` / `role="dialog"` / `role="menu"` markup.
- Touching a file that already imports from one of the banned libraries → say so and port
  that component to ui-sdk rather than extending it.
- A component ui-sdk does not ship (stepper, splitter, transfer list, emoji picker, kanban,
  data grid) → build it from `@ui-sdk/core` behaviors per `references/headless-ui-components/create-component.md`.
  Do not reach for a third-party library.

### Gotchas the component docs leave out

- **`Button` has no `variant` prop.** Its props are `disabled`, `focusableWhenDisabled`, `type`,
  `pendingAnnouncement`, `onClick` and `render`; the look comes from `data-variant` on the
  element. Keep an app-level `<Button variant="solid|ghost|danger">` skin that maps the prop to a
  class and sets `data-variant`, so call sites do not all have to change.
- **A Promise is the pending state.** When `onClick` (or an `AlertDialogClose`'s `action`)
  returns a promise, ui-sdk sets `data-pending`/`aria-busy` and keeps the dialog open. Do not add
  your own `busy` flag for that — a destructive confirm gets its spinner for free.
- **`[data-slot="file-input"]` is `width:100%; max-width:24rem`.** Every placement outside a
  24rem column needs an explicit override — a toolbar trigger wants `w-auto`, a full-width drop
  panel wants `max-w-none` — or it silently stretches a button or caps a panel.
- **Only the `FileInput` dropzone accepts a drop.** The surrounding card does not, so copy that
  says "drop files anywhere on this panel" is a lie the user will test. Point at the drop area.
- **`data-variant`/`data-slot` beat classes.** When an override looks ignored, check whether
  `web.css` targets the element through a state or slot attribute at a specificity your class
  cannot reach; override through the same attribute instead of adding `!important`.

### Where the docs are

The docs ship inside the installed package, at the version in use:

```
node_modules/@ui-sdk/<framework>/docs/llms.txt     # index — read this first
node_modules/@ui-sdk/<framework>/docs/components/<name>.md
node_modules/@ui-sdk/core/docs/core.md             # 300+ KB, search it by heading
node_modules/@ui-sdk/<framework>/docs/rendering.md # next to core.md
```

`<framework>` is `react`, `vue`, `svelte`, `solid` or `web`. Do not read all of `docs/`;
read the index, then the two or three pages the task needs. Do not read `dist/*.js`.

### When there is no shell

`omarchy` has no `terminal` toolset. Read the same references with the file-reading tool, relative to this skill's directory:

```
references/headless-ui-components/build-interface.md    # picking and composing shipped components
references/headless-ui-components/create-component.md   # a component we do not ship
references/headless-ui-components/agent-ready.md        # createAgent, agentTools, WebMCP
references/headless-ui-components/styles.md             # data-slot, state attributes, web.css tokens
references/headless-ui-components/testing.md            # keyboard, focus, ARIA, SSR, RTL
references/headless-ui-components/patterns.md           # grid arrows, typeahead, stepper
references/headless-ui-components/web-components.md     # @ui-sdk/web, and no-build pages
```

Without a shell the framework's own `docs/` may not exist either (nothing is installed
yet), so answer from these references and say which one you used.

### Setup, when a project has no `@ui-sdk` yet

```bash
npm install @ui-sdk/react @ui-sdk/core   # React 19+, react-dom 19+, @types/react >= 19.2.10
```

Then declare the layer once, at the top of the global stylesheet, above
`@import "tailwindcss"` if there is one:

```css
@layer ui-sdk;
```

With Tailwind, import the default look after it so it sits below utilities:

```css
@import "@ui-sdk/core/web.css" layer(components);
```

Add to the project's `AGENTS.md`: before using ui-sdk, follow the `ui-sdk` skill and read
`node_modules/@ui-sdk/react/docs/llms.txt`.

### A page with no build step

An artifact, a single HTML file, a static demo — no install, two tags:

```html
<script type="module" src="https://ui-sdk.dev/web.js"></script>
<link rel="stylesheet" href="https://ui-sdk.dev/web.css" />
```

Read `references/headless-ui-components/web.md` (one file, the whole web-components API) and
`references/headless-ui-components/web-components.md`. Tag names are the component name in kebab case, so
`<ui-dialog>`, `<ui-select>`, `<ui-tabs>`.

### Pinned version on this fleet

Upstream ref `926dab872d1f2aa23df4bd9b5cf21c879c9abac9` (`vercel-labs/ui`). The docs bundled in the package are the authority
for a given project's version; the pinned ref only decides what this skill file says.
