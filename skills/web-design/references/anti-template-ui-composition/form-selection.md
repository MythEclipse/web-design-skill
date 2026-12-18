# Form selection: from question to markup

Every entry here is the same three-part decision: **the question the surface
answers**, **the form that answers it**, and **the case where that form is
wrong**. If you cannot write the question as a sentence, you are not ready to
choose a form.

---

## 1. Share of the whole

> "What share of the population is each part?"

**Form:** one horizontal bar, full width, segments sized by share, a legend of
percentages beneath it.

```html
<div class="share-bar" role="img" aria-label="Clean 82%, Deleted 12%, Errored 4%, No verdict 2%">
  <div class="share-seg share-seg--clean" style="--share: 82"></div>
  <div class="share-seg share-seg--deleted" style="--share: 12"></div>
  <div class="share-seg share-seg--error" style="--share: 4"></div>
  <div class="share-seg share-seg--none" style="--share: 2"></div>
</div>
```

```css
.share-bar { display: flex; gap: 2px; height: 3.25rem; }
.share-seg { flex: var(--share, 1) 1 0; min-width: 3px; }
```

**Wrong when:** the categories are not parts of one whole (then it is a ranking,
not a share), or there are more than ~6 parts (the small ones become slivers —
group them).

**Details that matter:**

- A segment whose value is zero is **not rendered at all**. A 1px sliver claims
a category exists.
- The "no data" segment is hatched, never a colour:
  `repeating-linear-gradient(135deg, currentColor 0 1.5px, transparent 1.5px 6px)`.
- The accessible name must carry the numbers. A `role="img"` bar with no label
is a picture of a fact nobody can read.
- State the percentages in the legend as well; a bar alone cannot be read to the
point.

---

## 2. Position on a path

> "Where does work pile up, and what stage is it at?"

**Form:** stations along a line, each carrying its own count. Hollow at zero,
filled when occupied.

```html
<ol class="path">
  <span class="path-line" aria-hidden="true"></span>
  <li><span class="path-node path-node--live" aria-hidden="true"></span>
      <p class="num">419</p><p class="label">Queued</p><p class="gloss">Waiting for the model</p></li>
  …
</ol>
```

```css
.path { position: relative; display: grid; grid-template-columns: repeat(6, 1fr); gap: 1rem; }
.path-line { position: absolute; inset: 0.5rem 0.5rem auto; border-top: 2px dashed; opacity: 0.5; }
.path-node { display: block; width: 1rem; height: 1rem; border-radius: 50%;
             border: 2px solid currentColor; background: var(--canvas); }
.path-node--live { background: var(--accent); border-color: var(--accent-ink); }
```

**Wrong when:** the stages are independent categories rather than positions on a
route — then it is a ranking.

**Details that matter:**

- Draw the connecting line **only** at the breakpoint where all stations share
one row. Otherwise the line runs through the gap between wrapped rows.
- The terminal bad state ("gave up, will never be processed") must be named in
**words** below the path. Folding it into a healthy-looking backlog hides the
one failure worth interrupting for.
- A hollow node at zero means a quiet pipeline reads as an empty line, not as a
row of green ticks.

---

## 3. Ranking

> "Which one is biggest?"

**Form:** a ledger — the bar is the row's own background, so the label and the
magnitude share one baseline.

```css
.rank-row { position: relative; display: flex; align-items: center; gap: 0.75rem;
            min-height: 2.25rem; padding: 0 0.5rem; overflow: hidden;
            border-bottom: 1px solid var(--hairline); }
.rank-fill { position: absolute; inset: 0 auto 0 0; width: var(--meter, 0%);
             background: color-mix(in oklab, var(--accent) 26%, transparent);
             border-right: 2px solid var(--accent); pointer-events: none; }
```

**Wrong when:** the question is a proportion or a path (see above), or when the
list has one dominant item — a single 97% bar plus four 1% bars communicates
nothing beyond "one is big", and a sentence would be better.

**Details that matter:**

- Rank numerals as outlines (`-webkit-text-stroke`), not filled — the rank is
architecture, the value is content.
- Abbreviated numbers (`49.7k`) need the exact value in `title` and in `sr-only`
text. A compact suffix is a comprehension barrier at a glance.
- Zero-value rows: drop them, or the empty state renders as five empty bars.

---

## 4. Change over time

> "How does it change over time, and how does a second series compare?"

**Form:** columns (or an area) with **one lane per series**, each lane labelled
with its own scale.

```css
.lane { display: flex; align-items: flex-end; gap: 0.25rem; height: var(--lane-h, 8rem);
        border-bottom: 1px solid var(--rule); }
.cell { position: relative; flex: 1 1 0; height: 100%; display: flex; align-items: flex-end; }
.bar { width: 100%; height: var(--bar-h, 2px); min-height: 2px; background: var(--ink); }
.bar--accent { background: var(--accent); }
```

**Wrong when:** you are about to put a second y-axis on the same plot. Do not.
Two series of different magnitude go in two lanes; the price is that the second
lane needs its own label and its own scale stated in words.

**Details that matter:**

- A second series that is 1–2% of the first is a flat line on the first series'
axis: drawn, and unreadable. Own lane, own peak, stated.
- If the plot cannot carry axis text (a stretched SVG, a sparkline), state the
peak as text beneath it — the peak is the only number that stays legible.
- Fill sparse series before plotting. An API that returns only non-empty buckets
will shift every later value into the wrong slot of a fixed-width chart.

---

## 5. Progress against a threshold

> "How far along is it, and is it past the line?"

**Form:** a gauge with a filled track and a tick at the threshold.

```css
.gauge { position: relative; height: 0.625rem;
         background: repeating-linear-gradient(90deg, var(--hairline) 0 1px, transparent 1px 10%),
                     color-mix(in oklab, var(--ink) 10%, transparent); }
.gauge-fill { position: absolute; inset: 0 auto 0 0; width: var(--gauge-pos, 0%); background: var(--ink); }
.gauge-mark { position: absolute; top: -0.3rem; bottom: -0.3rem;
              left: var(--gauge-threshold, 0%); width: 2px; background: var(--danger); }
```

**Wrong when:** there is no threshold and no scale — then it is just a number and
should be set as type, not drawn as a bar.

---

## 6. Distribution across a cycle

> "When during the day does this happen?"

**Form:** a dial of 24 fixed spokes (length = count) or a 24-slot heat strip.
Fixed slots, never a ranked list of the hours that happen to have data.

**Wrong when:** the cycle is not fixed-length (then it is a time series).

---

## 7. Sequence of events

> "What happened, in order, and what was the verdict on each?"

**Form:** a wire — a vertical line with a node per event. The node carries the
verdict colour, the gutter carries the time, the body is plain type. No card per
event.

```css
.wire-node { position: absolute; left: -0.4375rem; top: 0.45rem;
             width: 0.8125rem; height: 0.8125rem; border-radius: 50%;
             border: 2px solid var(--faint); background: var(--canvas); }
.wire-node--deleted { background: var(--danger); border-color: var(--danger); }
.wire-node--clean { background: var(--canvas); border-color: var(--success); }
```

**Wrong when:** the events are independent and unordered, or there is exactly
one — a line with a single node is a decoration.

**Details that matter:** a hollow node means "no action was taken", which is a
different fact from a filled node meaning "deleted". Keep the fill vocabulary
consistent with every other chart on the page.

---

## 8. One fact about the whole page

> "Is this happening, and how much?"

**Form:** one number at poster scale, a second figure beside it in outline, and
one sentence that says what they are.

```html
<p class="label">Messages watched</p>
<p class="mega">49,724</p>
<p class="gloss">captured from the guild, <span class="marker">812 today</span></p>
```

**Wrong when:** there is no single dominant figure — then the page's statement is
a sentence, not a number.

**Details that matter:** the number must be a **link** to the list it is a claim
about. A headline figure that goes nowhere is a dead end; and a figure that is
not a link must not be dressed as one.

---

## 9. Nothing has happened yet

> "There is no data."

**Form:** a ruled strip with one sentence, set left. Not a card. Not a chart of
zeros. Not a spinner forever.

```html
<div class="strip"><p>Nothing captured yet.</p></div>
```

**Details that matter:**

- Distinguish "nothing has happened" from "we could not load it". The second
one
  always pairs with a retry control — an error with no retry strands the reader
  until they reload the page by hand.
- Never render an absence in a colour that reads as healthy. Hatched, outlined or
  plain text.

---

## The decision procedure

1. Write the question as a sentence.
2. Ask: is it *which is biggest*, *what share*, *where in a path*, *how over
time*, *how far to a threshold*, *when in a cycle*, *what happened in order*, or
*one fact*?
3. Take the form above. If two forms seem plausible, the question is really two
questions — split the panel.
4. Only then pick a component. If the component you have cannot express the form,
the component is the thing that changes, not the question.
