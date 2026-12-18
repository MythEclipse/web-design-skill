# Spacing and the responsive break

"Things are touching" and "it is not responsive" are usually one complaint with two causes: a vertical gap nobody owns, and a grid that stretches or stacks on the wrong rule. Both are measured. Adding margins until it looks better leaves the pattern broken on the next page.

## Measure first: the gap walk

Walk every parent/child pair and report the vertical distance between consecutive visible siblings. Anything under 8px is suspect. Run it at 1440 / 1024 / 900 / 768 / 600 / 430 / 390 / 360 / 320 in one loop, printing the width next to the result:

```js
(() => {
  const tight = [];
  const walk = (parent) => {
    const kids = [...parent.children].filter(el => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return r.height > 0 && r.width > 0 && cs.position !== 'absolute' && cs.display !== 'none';
    });
    for (let i = 1; i < kids.length; i++) {
      const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
      const gap = Math.round(b.top - a.bottom);
      if (gap >= 0 && gap < 8) tight.push(
        (parent.className || parent.tagName).toString().split(' ')[0] + ': ' +
        (kids[i - 1].className || kids[i - 1].tagName).toString().split(' ')[0] + '→' +
        (kids[i].className || kids[i].tagName).toString().split(' ')[0] + ' ' + gap);
    }
    for (const el of kids) {
      if (el.children.length && !['P','H1','H2','H3','LI','A','BUTTON','CODE','STRONG','SMALL','UL','TR','TD','TH'].includes(el.tagName)) walk(el);
    }
  };
  walk(document.body);
  return [...new Set(tight)];
})()
```

At each width also assert `document.scrollingElement.scrollWidth - innerWidth <= 0` and that no element's `getBoundingClientRect().right` exceeds `innerWidth`. A page can have perfect gaps and still be broken by one element hanging off the right edge.

## Zero-gap pairs that are correct

Do not "fix" these, and say so when reporting, so the next pass does not churn them:

- a heading and its status badge or chip;
- items inside a list;
- rows inside a table;
- the internals of a compact alert;
- the boundary between two sections — their boxes touch because each carries its own `padding-block`. Judge those by content-to-content distance, not box-to-box.

## A gap has one owner

**The block above owns the distance to the block below.** Section head: `margin-bottom` (3rem, 2rem under 900px). A section's closing note: `margin-top` 1.5rem. A page header: `margin-bottom` to whatever follows. An `h2` inside a document: 0.6rem to its paragraph.

Never leave it to the grid's own `margin-top` on one instance: that is exactly how one grid gets space and its neighbour gets none. When you introduce the owner rule, delete the instance-level margin in the same edit, so the two rules do not add up later.

## The grid choice is the responsive decision

- **`auto-fit`** collapses empty tracks and stretches the surviving items to fill the row. Right for a fixed set that must fill (three cards that are always three).
- **`auto-fill`** keeps the track size and leaves holes. Right for a catalogue of unknown length: with `auto-fit`, a single item becomes the full page width — a 1116px card on a 1440px page.
- **A floor beats a breakpoint for tiles and fields.** `repeat(auto-fit, minmax(180px, 1fr))` keeps three metric tiles three-across on a tablet; a fixed `repeat(3, minmax(0,1fr))` collapsed to `1fr` at a generic 900px breakpoint stacks them far too early. Same for a two- or three-field form row: `minmax(200px, 1fr)`.

## Mobile costs padding, not type

Stacked cards are tall because of their padding, so drop card padding one step (2rem → 1.5rem) under 600px. Never shrink a heading or wordmark to an undocumented size to buy horizontal room — the ramp is scored by the detector and the size returns as a finding.

## Pitfalls

- **An empty data grid hides the geometry you are judging.** With the API down or the mock not running, `.product-grid` renders no cards, so the stretched-card defect is invisible and the measurement reads clean. Confirm the endpoint answers (`curl` the same path the app calls) before drawing any conclusion about grid widths.
- **Proving it on the dev server is not proof.** Re-run the same gap walk and the overflow check against the deployed URL after the pipeline lands, and quote the numbers at two widths.
- **Section-level `padding-block` can mask a missing inner gap** in a box measurement — 128px between section boxes means nothing if the head inside is flush on its grid.
- **A card inside a card** shows up as `nested-cards`; inside a panel the separator is a hairline top border plus a padding step, not a second bordered box.
