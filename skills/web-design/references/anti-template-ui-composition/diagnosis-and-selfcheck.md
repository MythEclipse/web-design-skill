# Diagnosis: spotting a template

## The diagnosis: seven symptoms of a template

1. Every surface is the same rounded rectangle with a title bar.
2. The biggest number on the page is ~28px. Nothing answers first, so the eye
   has no entry point and reads the page in DOM order.
3. The page opens with 4–8 equal tiles. Equal weight is a page that makes no
   statement.
4. Every panel is a horizontal bar chart. Ranking is the only form in the
   vocabulary, so every different question gets flattened into "which is
   biggest".
5. Empty, loading and error states are cards too — a smaller card inside a
   bigger one.
6. Spacing is uniform: the same padding inside every box. Structure comes from
   borders instead of from rhythm, so removing the borders would leave nothing.
7. You could swap the labels and it would still be a plausible dashboard for an
   unrelated product.

**Three or more true means the problem is structural, not chromatic.** Retinting
the tokens, changing the accent colour, or adding a gradient does not move any of
these seven. That is the most common way a redesign ships and still looks like
the old thing.

## The self-check before the first edit

Name the page's **primary block** — the one thing a reader must be able to answer
from a glance. Then ask: after this redesign, is the primary block still the
component that was there before?

If it is still "a KPI strip over a data table", the structure did not move, no
matter how the palette looks. Fix the primary block first; the tokens are
incidental and can ship alongside.
