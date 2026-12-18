
# GSAP with Vue, Svelte, and Other Frameworks

## When to Use This Skill

Apply when writing or reviewing GSAP code in Vue (or Nuxt), Svelte (or SvelteKit), or other frameworks with lifecycle hooks. For **React** specifically, use `gsap-react`.

**Related skills:** For tweens use `gsap-core` and `gsap-timeline`; for scroll use `gsap-scrolltrigger`; for React use `gsap-react`.

## Principles (All Frameworks)

- **Create** tweens and ScrollTriggers **after** DOM is available (onMounted, onMount).
- **Kill or revert** them on unmount to avoid running on detached nodes.
- **Scope selectors** to the component root so selectors only match elements inside that component.

## Vue 3 (Composition API)

```javascript
import { onMounted, onUnmounted, ref } from "vue";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

export default {
  setup() {
    const container = ref(null);
    let ctx;

    onMounted(() => {
      if (!container.value) return;
      ctx = gsap.context(() => {
        gsap.to(".box", { x: 100, duration: 0.6 });
        gsap.from(".item", { autoAlpha: 0, y: 20, stagger: 0.1 });
      }, container.value);
    });

    onUnmounted(() => {
      ctx?.revert();
    });

    return { container };
  },
};
```

## Vue 3 (script setup)

```vue
<script setup>
import { onMounted, onUnmounted, ref } from "vue";
const container = ref(null);
let ctx;

onMounted(() => {
  if (!container.value) return;
  ctx = gsap.context(() => {
    gsap.to(".box", { x: 100 });
  }, container.value);
});

onUnmounted(() => {
  ctx?.revert();
});
</script>

<template>
  <div ref="container">
    <div class="box">Box</div>
    <div class="item">Item</div>
  </div>
</template>
```

## Nuxt 4

Use a composable to register plugins:

```typescript
// composables/useGSAP.ts
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

export default function () {
  gsap.registerPlugin(ScrollTrigger);

  async function lazyLoadPlugin(plugin) {
    const m = await import(`gsap/${plugin}`);
    gsap.registerPlugin(m[plugin]);
    return m[plugin];
  }

  return { gsap, ScrollTrigger, lazyLoadPlugin };
}
```

```javascript
const { gsap, lazyLoadPlugin } = useGSAP();
```

## Svelte

```javascript
<script>
  import { onMount } from "svelte";
  let container;

  onMount(() => {
    if (!container) return;
    const ctx = gsap.context(() => {
      gsap.to(".box", { x: 100 });
      gsap.from(".item", { autoAlpha: 0, stagger: 0.1 });
    }, container);
    return () => ctx.revert();
  });
</script>

<div bind:this={container}>
  <div class="box">Box</div>
  <div class="item">Item</div>
</div>
```

## Scoping Selectors

Always pass the scope (container element or ref) as the second argument to `gsap.context(callback, scope)`:

```javascript
// Scoped — .box only inside container
gsap.context(() => { gsap.to(".box", ...) }, containerRef);

// Not scoped — can affect elements outside component
gsap.to(".box", ...);
```

## ScrollTrigger Cleanup

ScrollTriggers are included in `gsap.context()` and reverted when calling `ctx.revert()`. Create ScrollTriggers inside the same context callback. Call `ScrollTrigger.refresh()` after layout changes.

## When to Create vs Kill

| Lifecycle | Action |
|-----------|--------|
| **Mounted** | Create tweens and ScrollTriggers inside `gsap.context(scope)`. |
| **Unmount / Destroy** | Call `ctx.revert()` so animations and ScrollTriggers are killed and inline styles reverted. |

## Do Not

- Create tweens or ScrollTriggers before the component is mounted.
- Use selector strings without a scope.
- Skip cleanup — always call `ctx.revert()`.
- Register plugins inside a component body that runs every render.

## Learn More

https://gsap.com/docs/v3/React/

---

## Original frontmatter (pre-merge)

```yaml
name: gsap-frameworks
description: GSAP with Vue, Svelte, Nuxt — lifecycle, scoping, cleanup.
license: MIT
author: GreenSock, Hermes Agent
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gsap, vue, svelte, nuxt, animation, frontend]
    related_skills: [gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-react]
```
