# Stepper

Lead people through a task in steps, like a checkout or an onboarding, with each step a button and the arrow keys between them.

Use a Stepper for a task split into steps, like a checkout, a sign up or a setup wizard. The steps are a list of buttons with one tab stop. The current step has `aria-current="step"`, and Next and Back move one step at a time.

```ts title="demo.ts"
import "@ui-sdk/web/stepper"
import { Check, createElement } from "lucide"

const steps = [
  {
    value: "address",
    title: "Address",
    description: "Where it ships",
    content: "Enter the shipping address.",
  },
  {
    value: "shipping",
    title: "Shipping",
    description: "How fast it comes",
    content: "Choose standard or express delivery.",
  },
  {
    value: "payment",
    title: "Payment",
    description: "How you pay",
    content: "Add a card or pay on delivery.",
  },
  {
    value: "review",
    title: "Review",
    description: "Check and place it",
    content: "Check the order, then place it.",
  },
]

function mount(root: HTMLElement) {
  const check = createElement(Check, { "aria-hidden": "true" }).outerHTML
  root.innerHTML = `
    <ui-stepper aria-label="Checkout">
      <ui-stepper-list>
        ${steps
          .map(
            (step, index) => `
              <ui-stepper-item value="${step.value}">
                <ui-stepper-trigger>
                  <button type="button">
                    <ui-stepper-indicator><span>${index + 1}</span>${check}</ui-stepper-indicator>
                  </button>
                </ui-stepper-trigger>
                <ui-stepper-title>${step.title}</ui-stepper-title>
                <ui-stepper-description>${step.description}</ui-stepper-description>
                ${index < steps.length - 1 ? "<ui-stepper-separator></ui-stepper-separator>" : ""}
              </ui-stepper-item>`
          )
          .join("")}
      </ui-stepper-list>
      ${steps
        .map(
          (step) =>
            `<ui-stepper-panel value="${step.value}">${step.content}</ui-stepper-panel>`
        )
        .join("")}
      <div data-slot="row">
        <ui-stepper-previous><button type="button">Back</button></ui-stepper-previous>
        <ui-stepper-next><button type="button" data-variant="solid">Next</button></ui-stepper-next>
      </div>
    </ui-stepper>
  `
}

export { mount }
```

Payment is out of reach until Shipping is current. Choose Next, then Tab to the steps and press Left and Enter to go back to Address.

## Installation

```bash
npm install @ui-sdk/web @ui-sdk/core
```

## Composition

Use the following composition to build Stepper:

```text
ui-stepper
├── ui-stepper-list
│   ├── ui-stepper-item
│   │   ├── ui-stepper-trigger
│   │   │   └── ui-stepper-indicator
│   │   ├── ui-stepper-title
│   │   ├── ui-stepper-description
│   │   └── ui-stepper-separator
│   └── ui-stepper-item
├── ui-stepper-panel
├── ui-stepper-previous
└── ui-stepper-next
```

Each `ui-stepper-item` takes a `value`, and the `ui-stepper-panel` with the same `value` shows while that step is current. Every part inside an item is optional. `ui-stepper-separator` is the line to the next step, hidden from screen readers.

## Usage

Import the parts and put them together:

```html
<script type="module">
  import "@ui-sdk/web/stepper"
</script>

<ui-stepper aria-label="Checkout">
  <ui-stepper-list>
    <ui-stepper-item value="address">
      <ui-stepper-trigger>
        <button><ui-stepper-indicator>1</ui-stepper-indicator></button>
      </ui-stepper-trigger>
      <ui-stepper-title>Address</ui-stepper-title>
      <ui-stepper-description>Where it ships</ui-stepper-description>
      <ui-stepper-separator></ui-stepper-separator>
    </ui-stepper-item>
    <ui-stepper-item value="payment">
      <ui-stepper-trigger>
        <button><ui-stepper-indicator>2</ui-stepper-indicator></button>
      </ui-stepper-trigger>
      <ui-stepper-title>Payment</ui-stepper-title>
    </ui-stepper-item>
  </ui-stepper-list>
  <ui-stepper-panel value="address"
    >Enter the shipping address.</ui-stepper-panel
  >
  <ui-stepper-panel value="payment">Add a card.</ui-stepper-panel>
  <ui-stepper-previous><button>Back</button></ui-stepper-previous>
  <ui-stepper-next><button>Next</button></ui-stepper-next>
</ui-stepper>
```

`ui-stepper` holds a list with the `list` role, and each `ui-stepper-item` is a `listitem`. Put a `<button>` inside `ui-stepper-trigger`, `ui-stepper-previous` and `ui-stepper-next`: the parts bind to it. The other steps' `ui-stepper-panel`s stay in the page, hidden, so what people typed in them stays.

When focus lands on a step, screen readers read its title as its name, then its description. The first step is current unless you set `default-value`. Read or set the `value` property to follow or move it, and listen for `valuechange`.

Put Back and Next after the list. On the server, parts before the list don't know the steps yet, so they render as if there were none.

### Checking a Step

Every change goes through `valuechange` first, with a `reason`: `item-press`, `next-press`, `previous-press`, `item-removed` when the current step leaves the page, or `imperative`. To keep people on a step until its fields are valid, call `event.preventDefault()`:

```js
stepper.addEventListener("valuechange", (event) => {
  if (event.detail.reason === "next-press" && !addressValid) {
    event.preventDefault()
  }
})
```

## Linear

A stepper is linear by default: people reach the steps before the current one and the next one, but not the steps further ahead. A step out of reach gets `aria-disabled` and stays focusable, so people still hear what's ahead. Mark a step `completed` to let people jump past it, and `disabled` to keep it out of reach.

The element's `api` property moves it from script. Its `setValue()` moves to a step people can reach, and `next()` and `previous()` move like the buttons.

```ts title="vertical.ts"
import "@ui-sdk/web/stepper"
import { log } from "./log"

const steps = [
  { value: "account", title: "Account", description: "Your name and email" },
  {
    value: "workspace",
    title: "Workspace",
    description: "Name it and pick a region",
    completed: true,
  },
  { value: "invite", title: "Invite", description: "Bring your team" },
  {
    value: "billing",
    title: "Billing",
    description: "Not on the free plan",
    disabled: true,
  },
]

function mount(root: HTMLElement) {
  root.innerHTML = `
    <div data-slot="stack">
      <div data-slot="controls">
        <button type="button">Skip to Invite</button>
      </div>
      <ui-stepper aria-label="Setup" orientation="vertical" loop="false" default-value="account">
        <ui-stepper-list>
          ${steps
            .map(
              (step, index) => `
                <ui-stepper-item value="${step.value}"${step.completed ? " completed" : ""}${step.disabled ? " disabled" : ""}>
                  <ui-stepper-trigger>
                    <button type="button"><ui-stepper-indicator>${index + 1}</ui-stepper-indicator></button>
                  </ui-stepper-trigger>
                  <ui-stepper-title>${step.title}</ui-stepper-title>
                  <ui-stepper-description>${step.description}</ui-stepper-description>
                  ${index < steps.length - 1 ? "<ui-stepper-separator></ui-stepper-separator>" : ""}
                </ui-stepper-item>`
            )
            .join("")}
        </ui-stepper-list>
        ${steps
          .map(
            (step) =>
              `<ui-stepper-panel value="${step.value}">${step.title} settings.</ui-stepper-panel>`
          )
          .join("")}
        <div data-slot="row">
          <ui-stepper-previous><button type="button">Back</button></ui-stepper-previous>
          <ui-stepper-next><button type="button" data-variant="solid">Next</button></ui-stepper-next>
        </div>
      </ui-stepper>
    </div>
  `
  const stepper = root.querySelector("ui-stepper")!
  stepper.addEventListener("valuechange", (event) => {
    const { value, reason } = event.detail
    log(root, `value: ${value} (${reason})`)
  })
  root
    .querySelector('[data-slot="controls"] button')!
    .addEventListener("click", () => stepper.api.setValue("invite"))
}

export { mount }
```

Choose Skip to Invite: Workspace is completed, so Invite is in reach. Billing is disabled, so Next stops at Invite.

Set `orientation="vertical"` for a column of steps. Up and Down move between them instead of Left and Right. Set `loop="false"` to stop at either end.

## Non-Linear

Set `linear="false"` to let people choose any step, in any order. Disabled steps stay out of reach.

```ts title="free.ts"
import "@ui-sdk/web/stepper"

const steps = [
  { value: "basics", title: "Basics" },
  { value: "details", title: "Details" },
  { value: "media", title: "Media" },
  { value: "publish", title: "Publish" },
]

function mount(root: HTMLElement) {
  root.innerHTML = `
    <ui-stepper aria-label="New listing" linear="false" default-value="details">
      <ui-stepper-list>
        ${steps
          .map(
            (step, index) => `
              <ui-stepper-item value="${step.value}">
                <ui-stepper-trigger>
                  <button type="button">
                    <ui-stepper-indicator>${index + 1}</ui-stepper-indicator>
                  </button>
                </ui-stepper-trigger>
                <ui-stepper-title>${step.title}</ui-stepper-title>
                ${index < steps.length - 1 ? "<ui-stepper-separator></ui-stepper-separator>" : ""}
              </ui-stepper-item>`
          )
          .join("")}
      </ui-stepper-list>
      ${steps
        .map(
          (step) =>
            `<ui-stepper-panel value="${step.value}">${step.title} of the listing.</ui-stepper-panel>`
        )
        .join("")}
    </ui-stepper>
  `
}

export { mount }
```

Tab to the steps, press Right twice and Enter to open Publish.

## Styling

The parts have no styles. Every part of a step shows its status with `data-complete`, `data-current` or `data-upcoming`, so the indicator, the title and the separator can each follow it. `data-orientation` on every part says which way the steps run.

Each part has a `data-slot`, such as `stepper-indicator`, and its state attributes are listed under [Data Attributes](#data-attributes).

## Data Attributes

### Stepper
`[data-slot="stepper"]`

- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.

### StepperList
`[data-slot="stepper-list"]`

- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.

### StepperItem
`[data-slot="stepper-item"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperTrigger
`[data-slot="stepper-trigger"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperIndicator
`[data-slot="stepper-indicator"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperSeparator
`[data-slot="stepper-separator"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperTitle
`[data-slot="stepper-title"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperDescription
`[data-slot="stepper-description"]`

- `data-complete`: Present on a step before the current one, or one marked `completed`.
- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.
- `data-current`: Present on the current step.
- `data-upcoming`: Present on a step after the current one that isn't marked `completed`.
- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperPanel
`[data-slot="stepper-panel"]`

- `data-orientation` (`horizontal`, `vertical`): Which way the steps run.

### StepperPrevious
`[data-slot="stepper-previous"]`

- `data-disabled`: Present on a step that can't be chosen, disabled or out of reach in a linear stepper, and on Previous or Next when there's no step to move to.

### StepperNext
## API Reference

### Stepper

- `value?` (`T | null`): The current step's value. Pass it to control the stepper. `null` makes the first step current.
- `defaultValue?` (`T | null`): The step current at first, when uncontrolled. Defaults to the first step, which never calls `valuechange`.
- `valuechange event`: Runs when the current step wants to change. `details.reason` says why, and `details.cancel()` stops it.
- `orientation?` (`StepperOrientation`): Which arrow keys move between steps: left and right, or up and down.
- `linear?` (`boolean`): Whether steps are taken in order. A person can go back to any step, and forward only to the next one, or past steps marked `completed`.
- `loop?` (`boolean`): Whether arrow keys wrap from the last step to the first.
- `controller?` (`object`): Moves the stepper from anywhere. Create one with `createStepperController()`.
- `debug?` (`boolean`): Logs every state change with its reason to the console, in development builds.

Props are attributes in kebab case: `"false"` is false, as in `linear="false"`.

### StepperItem

- `value` (`string`): Names the step. The current step's value is the stepper's `value`.
- `disabled?` (`boolean`): Whether the step can't be chosen. Next and previous skip it.
- `completed?` (`boolean`): Marks a step after the current one as done, which a linear stepper lets people jump past. Steps before the current one are done without it.

### StepperPanel

- `value` (`string`): The step whose content this is. It's in the page while that step is current.
- `keepMounted?` (`boolean`): Whether the panel stays in the page, hidden, while its step isn't current, so what people typed in it stays.

`ui-stepper-list`, `ui-stepper-trigger`, `ui-stepper-indicator`, `ui-stepper-separator`, `ui-stepper-title`, `ui-stepper-description`, `ui-stepper-previous` and `ui-stepper-next` take no props of their own.

### State

The same state shows as data attributes on each part. On `ui-stepper`:

- `value` (`T | null`): The current step's value, or null when the first step is current by default.
- `orientation` (`StepperOrientation`): Which way the steps run.
- `hasNext` (`boolean`): Whether there is an enabled step after the current one. False on the server, where the root renders before its steps: `StepperNext`'s own `disabled` is right from the start.
- `hasPrevious` (`boolean`): Whether there is an enabled step before the current one. False on the server, like `hasNext`.

On `ui-stepper-item` and the trigger, indicator, separator, title and description inside it:

- `status` (`StepperStatus`): Where the step stands.
- `disabled` (`boolean`): Whether the step can't be chosen now: disabled, or out of reach in a linear stepper.
- `orientation` (`StepperOrientation`): Which way the steps run.

### Controller

- `getValue()` (`() => T | null`): The current step's value, or null before one is chosen, when the first step is current.
- `setValue(value, options?)` (`(value: T, options?: StepperChangeOptions | undefined) => boolean`): Makes a step current. Disabled steps, steps out of reach in a linear stepper and values that name no step never do. Returns false when it doesn't change.
- `next(options?)` (`(options?: StepperChangeOptions | undefined) => boolean`): Moves to the next enabled step. Returns false at the last one or when canceled.
- `previous(options?)` (`(options?: StepperChangeOptions | undefined) => boolean`): Moves to the previous enabled step. Returns false at the first one or when canceled.
- `focus()` (`() => void`): Moves focus to the step that holds the tab stop, the current one unless focus moved.

## Accessibility

The stepper is a `group`, named with `aria-label`. Its steps are a `list` of `listitem`s, each holding a button. Each step's button is named by its title through `aria-labelledby` and described by its description through `aria-describedby`. The current step has `aria-current="step"`, and its panel is labelled by the step's title. Steps out of reach, and Previous or Next with no step to move to, have `aria-disabled="true"`.

### Keyboard

The steps have one tab stop, a roving focus. Tab enters on the current step.

| Key                        | Action                                           |
| -------------------------- | ------------------------------------------------ |
| `ArrowRight` / `ArrowLeft` | Move focus between steps in a horizontal stepper |
| `ArrowDown` / `ArrowUp`    | Move focus between steps in a vertical stepper   |
| `Home` / `End`             | Focus the first or last step                     |
| `Enter` / `Space`          | Make the focused step current, if it's in reach  |

In right-to-left text, Left and Right swap.

### Tested Behavior

Every line below is an automated test.

**A stepper**

- The steps are a list of buttons named by their titles.
- Tab lands on the current step only, then leaves the list.
- Arrow keys move between every step, and a step out of reach stays disabled.
- Pressing a step makes it current and shows its panel.
- A step out of reach is disabled and pressing it does nothing.
- Next and Back move a step at a time and stop at the ends.
- After Next, Tab from the list's start lands on the new current step.
- A controller jumps to a step it can reach.

**Options**

- Steps marked completed let a linear stepper jump past them.
- A stepper that isn't linear reaches any step, but never a disabled one.
- A vertical stepper moves with the up and down arrows.

Runs in React, Vue and web components.
