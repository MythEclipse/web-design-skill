
# GSAP Plugins

## When to Use This Skill

Apply when using or reviewing code that uses GSAP plugins: registering plugins, scroll-to, flip/FLIP animations, draggable elements, SVG (DrawSVG, MorphSVG, MotionPath), text (SplitText, ScrambleText), physics, easing plugins (CustomEase, EasePack, CustomWiggle, CustomBounce), or GSDevTools.

**Related skills:** For core tweens use `gsap-core`; for ScrollTrigger use `gsap-scrolltrigger`; for React use `gsap-react`.

## Licensing & Install

**All GSAP plugins are free** — including for commercial use. Since Webflow's acquisition, Club GSAP is no longer a paid tier.

- Install everything from the public `gsap` npm package: `npm install gsap`.
- Import plugins as `gsap/SplitText`, `gsap/MorphSVGPlugin`, etc.
- Do **not** generate an `.npmrc` with a GreenSock auth token or suggest the private registry.

## Registering Plugins

```javascript
import gsap from "gsap";
import { ScrollToPlugin } from "gsap/ScrollToPlugin";
import { Flip } from "gsap/Flip";
import { Draggable } from "gsap/Draggable";
gsap.registerPlugin(ScrollToPlugin, Flip, Draggable);
```

Register before first use. In React, register at top level or once in the app.

## Scroll

### ScrollToPlugin

```javascript
gsap.registerPlugin(ScrollToPlugin);
gsap.to(window, { duration: 1, scrollTo: { y: 500 } });
gsap.to(window, { duration: 1, scrollTo: { y: "#section", offsetY: 50 } });
gsap.to(scrollContainer, { duration: 1, scrollTo: { x: "max" } });
```

### ScrollSmoother

Smooth scroll wrapper. Requires ScrollTrigger and specific DOM structure:

```html
<body>
  <div id="smooth-wrapper">
    <div id="smooth-content">
      <!-- ALL YOUR CONTENT -->
    </div>
  </div>
</body>
```

## DOM / UI

### Flip

```javascript
gsap.registerPlugin(Flip);
const state = Flip.getState(".item");
// change DOM (reorder, add/remove, change classes)
Flip.from(state, { duration: 0.5, ease: "power2.inOut" });
```

**Key config:** `absolute`, `nested`, `scale`, `simple`, `duration`, `ease`.

### Draggable

```javascript
gsap.registerPlugin(Draggable, InertiaPlugin);
Draggable.create(".box", { type: "x,y", bounds: "#container", inertia: true });
Draggable.create(".knob", { type: "rotation" });
```

**Key config:** `type` (`"x"`, `"y"`, `"x,y"`, `"rotation"`, `"scroll"`), `bounds`, `inertia`, `edgeResistance`, `cursor`, `onDragStart`, `onDrag`, `onDragEnd`, `onThrowUpdate`, `onThrowComplete`.

### Inertia

```javascript
gsap.registerPlugin(InertiaPlugin);
gsap.to(obj, { inertia: { x: "auto" } });
```

### Observer

```javascript
gsap.registerPlugin(Observer);
Observer.create({
  target: "#area",
  onUp: () => {},
  onDown: () => {},
  onLeft: () => {},
  onRight: () => {},
  tolerance: 10
});
```

## Text

### SplitText

Splits text into characters, words, lines for staggered animation:

```javascript
gsap.registerPlugin(SplitText);
const split = SplitText.create(".heading", { type: "words, chars" });
gsap.from(split.chars, { opacity: 0, y: 20, stagger: 0.03, duration: 0.4 });
// later: split.revert() or gsap.context() cleanup
```

With `onSplit()` (v3.13+):

```javascript
SplitText.create(".split", {
  type: "lines",
  autoSplit: true,
  onSplit(self) {
    return gsap.from(self.lines, { y: 100, opacity: 0, stagger: 0.05, duration: 0.5 });
  }
});
```

**Key config:** `type`, `charsClass`/`wordsClass`/`linesClass` (append `"++"` for incrementing), `aria` (`"auto"`/`"hidden"`/`"none"`), `autoSplit`, `onSplit(self)`, `mask`, `tag`, `deepSlice`, `ignore`, `wordDelimiter`, `reduceWhiteSpace`, `onRevert`.

### ScrambleText

```javascript
gsap.registerPlugin(ScrambleTextPlugin);
gsap.to(".text", {
  duration: 1,
  scrambleText: { text: "New message", chars: "01", revealDelay: 0.5 }
});
```

## SVG

### DrawSVG

Reveals/hides stroke of SVG elements:

```javascript
gsap.registerPlugin(DrawSVGPlugin);
gsap.from("#path", { duration: 1, drawSVG: 0 });
gsap.fromTo("#path", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 1 });
```

DrawSVG value: `"start end"` in percent or length. Single value = start 0.

### MorphSVG

```javascript
gsap.registerPlugin(MorphSVGPlugin);
MorphSVGPlugin.convertToPath("circle, rect, ellipse, line");
gsap.to("#diamond", { duration: 1, morphSVG: { shape: "#lightning", type: "rotational", shapeIndex: 2 } });
```

### MotionPath

```javascript
gsap.registerPlugin(MotionPathPlugin);
gsap.to(".dot", {
  duration: 2,
  motionPath: { path: "#path", align: "#path", alignOrigin: [0.5, 0.5] }
});
```

## Easing

### CustomEase

```javascript
gsap.registerPlugin(CustomEase);
const ease = CustomEase.create("name", ".17,.67,.83,.67");
```

### EasePack — adds SlowMo, RoughEase, ExpoScaleEase, etc.
### CustomWiggle — wiggle/shake easing.
### CustomBounce — configurable bounce.

## Physics

### Physics2D

```javascript
gsap.registerPlugin(Physics2DPlugin);
gsap.to(".ball", { duration: 2, physics2D: { velocity: 250, angle: 80, gravity: 500 } });
```

### PhysicsProps

```javascript
gsap.registerPlugin(PhysicsPropsPlugin);
gsap.to(".obj", {
  duration: 2,
  physicsProps: {
    x: { velocity: 100, end: 300 },
    y: { velocity: -50, acceleration: 200 }
  }
});
```

## Development

### GSDevTools

```javascript
gsap.registerPlugin(GSDevTools);
GSDevTools.create({ animation: tl });
```
Use during development only; do not ship to production.

## Pixi

```javascript
gsap.registerPlugin(PixiPlugin);
const sprite = new PIXI.Sprite(texture);
gsap.to(sprite, { pixi: { x: 200, y: 100, scale: 1.5 }, duration: 1 });
```

## Best Practices

- Register every plugin used with `gsap.registerPlugin()` before first use.
- Use `Flip.getState()` → DOM change → `Flip.from()` for layout transitions.
- Revert plugin instances (e.g. `split.revert()`) when components unmount.

## Do Not

- Use a plugin without registering it first.
- Ship GSDevTools or development-only plugins to production.

## Learn More

https://gsap.com/docs/v3/Plugins/

---

## Original frontmatter (pre-merge)

```yaml
name: gsap-plugins
description: GSAP plugins — registration, Flip, Draggable, ScrollTo, SVG.
license: MIT
author: GreenSock, Hermes Agent
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gsap, plugins, animation, frontend]
    related_skills: [gsap-core, gsap-scrolltrigger, gsap-react]
```
