# Header chrome: geometry, anchors, and how many pages the links need

The header is the one element on every route, so a small geometry error repeats everywhere and the owner sees it before any other defect. Measure it, do not eyeball it.

## Geometry

- **One control height across the whole row.** Brand, text links, sign-in pill, language pill, icon button: all the same measured height (44px is the target). Mixed heights (36 / 43 / 46) read as a ragged bar even when each element is centred, because the eye reads the row's silhouette.
- **The pill is arithmetic.** A bordered pill's height is `button + 2×padding + 2×border`. Size the inner buttons from that equation, not from taste: buttons at 38px inside 3px padding and a 1px border make a 46px pill next to a 44px icon button. Adjust the inner height, not the padding, and re-measure both.
- **Group the links with the tools.** Wrap `nav` + tools in one `.nav-right` container that owns `margin-left: auto`. With three siblings and `space-between`, the link cluster floats in the middle with equal holes on both sides; with one right cluster it sits where a nav belongs.
- **Wrapping must move the cluster, not one orphan.** When the row breaks, the group breaks together and stays flush right. A language pill that drops alone onto a second row, left-aligned under the brand, looks like a bug.
- **Buy the width back with padding, not with type.** Before shrinking the wordmark to a size off the ramp, tighten the sign-in pill's horizontal padding, the language buttons' `min-width`, and the row gap at the narrow breakpoint. Off-ramp sizes come back as detector findings; padding does not.
- **The wordmark is one token.** Splitting a brand into `Myth<span>Eclipse</span>` — different colour, or any inline element between the halves — makes it read as two words. One word, one colour, no inner span; the small uppercase tag beside it may stay.
- **Anchors are router links with a hash.** `<a href="#products">` is dead on every route except the one that owns the id. Use the router's link (`to="/" hash="products"`) so the same control works from the dashboard or a legal page.

Measure with one script per width: nav height, each child's box, the gap between the brand and the right cluster, and `scrollWidth - innerWidth`. A row that fits at 390 and breaks at 375 is normal; what is not acceptable is the broken state looking accidental.

## How many pages the links need

- **Three short answers are one section, not three routes.** Support, privacy and terms are usually a checklist, a paragraph and a paragraph: fold them into one section on the landing page (`#help`) as cards on the existing grid, and cut the nav down to the destinations that actually differ. Owners ask for this consolidation; do it before they ask twice.
- **Retire addresses with redirects, never 404s.** Old bookmarks, docs and third-party links keep working: a route whose whole body is `beforeLoad: () => { throw redirect({ to: "/", hash: "help" }) }` costs three lines. Confirm the redirect lands on the section, not just the home page.
- **Binding documents keep their own URLs.** Per-entity legal text stays at its own path (`/apps/$slug/privacy`), because each platform registration must point at its own pair. The collection-level summary moves into the section; the documents do not.
- **Update every inbound pointer in the same pass**: nav, footer, breadcrumbs, not-found body, and any card that linked to the retired page. Grep the old paths after the change and expect zero hits outside the redirect table.
- **Delete the dead surface**: the page component, its export, and the strings only it used. Unused dictionary keys survive typecheck silently and re-invite the page back.

## Pitfalls

- **A card inside a card.** Moving page content into a landing section often nests a bordered block (an email box) inside a bordered card; the detector reports `nested-cards`. Inside a panel, a separator is a hairline top border and a padding step, not a second card.
- **Removing the section's only interactive element is a design decision, not a cleanup.** If a lookup or form was the only thing on the page, say what replaced it (or why nothing did) rather than leaving a gap the next pass fills with something invented.
- **Re-check contrast in both themes for the new section.** Cards reuse the panel ground, so the section's own headings and links need the per-theme measurement too.
