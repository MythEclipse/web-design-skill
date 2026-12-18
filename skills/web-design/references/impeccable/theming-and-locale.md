# Adding a second theme or a second locale

Both are system changes: the surface must render correctly in every combination, and a value that only exists in one mode is a missing token or a missing key, never a second stylesheet.

## Theme

- **Split the accent into roles before you add the light ladder.** One accent token gets used for fills, text, borders, rings, and carets at once, and it only clears contrast in the mode it was picked for. Give the accent two names: a fill token (buttons, swatches, selection) paired with an on-fill ink token, and a text token (links, status labels, focus rings, caret) that the light theme can deepen. Then replace every text/outline use with the text token; the fill token keeps the original hue.
- **Every colour is a token and every token has a light value.** A component that looks wrong in one theme is a missing token, not a local override.
- **Per-item accent colours need mixing, not a second palette.** A hue stored in data (a per-entity brand colour from the API) was chosen for one ground. On paper, mix it toward the ink with `color-mix(in oklab, var(--accent) 42%, var(--ink))` and measure the result; hand-picking a second palette per item does not survive new data.
- **Cool the light ground toward the product's own family.** The reflex warm off-white is both generic and a detector finding; a green- or blue-cast neutral reads as the same world as a dark olive or slate ground.
- **Resolve the theme before first paint.** An inline script in the document head sets the attribute from `localStorage` and then the OS preference; the framework reads the resolved value back off the root element instead of deciding a second time. Also update the `theme-color` meta and `color-scheme` so browser chrome and form controls follow.
- **A toggle is a control, not a link.** Real button, 44px target, an accessible name that states the theme it switches *to*, and the glyph marked decorative.
- **Scan per theme** — see [detector-findings.md](detector-findings.md); the light run is where the palette and placeholder findings live.

## Locale

- **Type the dictionary against the source locale.** The source file exports the message type and every other locale is declared as that type, so a missing or misspelled key fails the build instead of leaking the source language into a translated page.
- **Detect in a fixed order**: stored choice, then the browser's language tags (match the primary subtag, not the full tag), then the source locale. Persist under one namespaced key per concern.
- **Keep the switch in the chrome and expose state**: a segmented control with `aria-pressed` on the active option, `lang` on each option's label, and the document `lang` kept in sync — screen readers switch voice from that attribute, not from the copy.
- **Edit dictionary entries as whole entries.** Deleting a key line-by-line leaves the continuation lines of a multi-line value behind and the file stops parsing; match the full entry instead, then run the typecheck, which is the real oracle for a dictionary edit.
- **Write the second locale as a native speaker, not as a mapping.** A dictionary that mirrors the source sentence word for word produces copy nobody would say out loud ("Yang diketik booster. Bot yang membuat role-nya; izin tidak pernah lepas dari staf."). Translate the intent, then read the line as a sentence in that language; if it cannot be said in conversation, it is a defect even though the key exists and the typecheck is green. The owner of the product reads the second locale first and will send back the lines that read like a translation.
- **Use the platform's own localized labels when pointing at its settings.** A path like Server Settings → Roles is "Pengaturan Server → Role" in that locale's client; mixing the English path into translated prose reads as a half-done translation. Same for permission names and product nouns the platform translates (Guild → Server).
- **Strings that arrive from the server or a shared contract go through one mapping table** keyed by the contract's stable identifier. An unknown identifier renders raw rather than falling back to a similar-looking label: wrong advice is worse than untranslated advice.
- **Binding text stays in its source language.** Legal terms, policies, and anything the user is agreeing to are not machine-translated; a translated page states that the document is in its original language and links it.
- **Locale changes date and number formatting too** — route them through the locale's formatter rather than formatting once and translating labels around it.

## Verification for N themes × M locales

- Render every combination of the routes that matter and check contrast per theme; a ratio that passes in one mode is the usual regression in the other.
- Re-run the detector once per theme, and the source scan once, after the last change.
- Sweep widths (320/360/390/768/1024/1440) plus 200% text zoom: new chrome widens the header, so re-check where the nav collapses. Collapsing redundant text links earlier beats shrinking targets below 44px.
- Walk the tab order and confirm every new control takes the visible focus ring, and that the ring colour itself passes contrast on both grounds.
