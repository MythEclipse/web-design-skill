
# gsap.utils

## When to Use This Skill

Apply when writing or reviewing code that uses `gsap.utils` for math, array handling, unit parsing, or value mapping in animations (e.g. mapping scroll to a value, randomizing, snapping to a grid, normalizing inputs).

**Related skills:** Use with `gsap-core`, `gsap-timeline`, and `gsap-scrolltrigger`; easing utilities are in `gsap-plugins`.

## Overview

`gsap.utils` provides pure helpers; no registration needed. Many accept the value as the **last** argument; omit it to get a reusable **function**:

```javascript
gsap.utils.clamp(0, 100, 150); // 100

let c = gsap.utils.clamp(0, 100); // function form
c(150); // 100
c(-10); // 0
```

**Exception:** `random()` — pass `true` as last arg for the function form.

## Clamping and Ranges

### clamp(min, max, value?)

```javascript
gsap.utils.clamp(0, 100, 150);  // 100
gsap.utils.clamp(0, 100, -10);  // 0
```

### mapRange(inMin, inMax, outMin, outMax, value?)

Maps value from one range to another (scroll/progress conversion):

```javascript
gsap.utils.mapRange(0, 100, 0, 500, 50);  // 250
gsap.utils.mapRange(0, 1, 0, 360, 0.5);   // 180
```

### normalize(min, max, value?)

Normalizes to 0–1:

```javascript
gsap.utils.normalize(0, 100, 50);   // 0.5
gsap.utils.normalize(100, 300, 200); // 0.5
```

### interpolate(start, end, progress?)

Interpolates numbers, colors, objects:

```javascript
gsap.utils.interpolate(0, 100, 0.5);               // 50
gsap.utils.interpolate("#ff0000", "#0000ff", 0.5); // mid color
gsap.utils.interpolate({x:0,y:0}, {x:100,y:50}, 0.5); // {x:50,y:25}
```

## Random and Snap

### random(min, max[, snapInc, returnFunction]) / random(array)

```javascript
gsap.utils.random(-100, 100);         // e.g. 42.7
gsap.utils.random(0, 500, 5);         // snapped to nearest 5
let fn = gsap.utils.random(-200, 500, 10, true);
fn(); // new random each call

gsap.utils.random(["red", "blue"]);   // pick one
```

String form in tween vars: `"random(-100, 100)"`, `"random([0, 100, 200])"`.

### snap(snapTo, value?)

```javascript
gsap.utils.snap(10, 23);              // 20
gsap.utils.snap([0, 100, 200], 150);  // nearest array value
// in tween: gsap.to(".x", { x: 200, snap: { x: 20 } });
```

### shuffle(array)

Returns new shuffled copy:

```javascript
gsap.utils.shuffle([1, 2, 3, 4]); // e.g. [3, 1, 4, 2]
```

### distribute(config)

Returns function assigning values per target position:

```javascript
gsap.to(".class", {
  scale: gsap.utils.distribute({ base: 0.5, amount: 2.5, from: "center" })
});
```

Config: `base`, `amount`/`each`, `from` (`"center"`, `"edges"`, `"random"`, index), `grid` ([rows, cols]), `axis`, `ease`.

## Units and Parsing

### getUnit(value) / unitize(value, unit)

```javascript
gsap.utils.getUnit("100px");     // "px"
gsap.utils.unitize(100, "px");   // "100px"
gsap.utils.unitize("2rem", "px"); // "2rem" unchanged
```

### splitColor(color, returnHSL?)

```javascript
gsap.utils.splitColor("red");     // [255, 0, 0]
gsap.utils.splitColor("#6fb936", true); // HSL array
```

## Arrays and Collections

### selector(scope)

Scoped selector function for components:

```javascript
const q = gsap.utils.selector(containerRef);
q(".box"); // only .box inside container
```

### toArray(value, scope?)

Converts selector/NodeList/element to real array:

```javascript
gsap.utils.toArray(".item");
gsap.utils.toArray(nodeList);
gsap.utils.toArray(".item", container); // scoped
```

### pipe(...fns)

Composes functions left-to-right:

```javascript
const fn = gsap.utils.pipe(
  v => gsap.utils.normalize(0, 100, v),
  v => gsap.utils.snap(0.1, v)
);
fn(50);
```

### wrap(min, max, value?) / wrapYoyo(min, max, value?)

```javascript
gsap.utils.wrap(0, 360, 370);      // 10
gsap.utils.wrapYoyo(0, 100, 150);  // 50 (bounces back)
```

## Best Practices

- Omit the value arg to get a reusable function for repeated configs (handlers, callbacks).
- Use `snap` for grid-aligned values; `toArray` when a real array is needed.
- Use `selector(scope)` in components for scoped selection.

## Do Not

- Assume `mapRange`/`normalize` handle units — they work on numbers; use `getUnit`/`unitize`.
- Rely on undocumented behavior.

## Learn More

https://gsap.com/docs/v3/GSAP/UtilityMethods

---

## Original frontmatter (pre-merge)

```yaml
name: gsap-utils
description: gsap.utils helpers — clamp, mapRange, snap, toArray.
license: MIT
author: GreenSock, Hermes Agent
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gsap, utils, helpers, animation, frontend]
    related_skills: [gsap-core, gsap-timeline, gsap-scrolltrigger]
```
