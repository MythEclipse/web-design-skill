# Auditing a surface for invented data

Run this before shipping a public surface, and any time the owner asks whether something is made up. The owner usually spots the first one; the job is to find the rest before they do.

## The frontend is rarely the liar — the fixture is

Copy is easy to police and rarely where fiction lives. Phantom products, tenants, plans, and stats sit in the backend: a catalogue array in the request handler, a demo store behind a lookup route, seed rows, a static fixture the UI reads as if it were a record. Every honest string on top of those is still a lie to the visitor, and no amount of copy review finds it.

## Procedure

1. **Enumerate every user-facing string.** Dictionary/locale files, JSX text nodes, and attribute strings (`placeholder`, `title`, `aria-label`, meta description), plus policy/legal components. Script it: regex each dictionary entry, grep markup for text nodes, grep everything for digits. Do this per locale — a claim can exist in one dictionary only.
2. **Classify each string** as structural copy or a claim. A claim is anything a visitor could try to verify: a count, a rank, a name, a colour value, a verdict, a capability, a price, a date, a guarantee, a ship status.
3. **Name the source of every claim.** If the honest answer is "I wrote it", it is not data — rewrite it as a rule or a description, or delete it.
4. **Follow each claim past the component into the backend.** Fetch the public endpoint and read the payload; then find the array or table it came from. Check whether every entity in it exists in code. This is the step that catches the phantom product and the demo tenant.
5. **Check policy claims against the code that would make them true**: stored columns against the schema, requested permissions against the bot/app config, retention wording against the cleanup job. A policy describing data that is never stored is the same lie with worse consequences.
6. **Label approximations where they are displayed.** An estimate presented to the digit is a claim the data cannot support.
7. **Pin it with a test** asserting the public catalogue equals the set that actually ships, so a phantom entry cannot return quietly in a later change.
8. **Verify on the deployed page, not the diff**: dump `document.body.innerText`, count cards and forms, and grep for the names you removed.

## Pitfalls

- **Ornament is the usual home of fiction.** A hero or empty-state card showing an invented record — a rank, a hex value, a verdict chip — reads as product output. Show the real artifact instead: the actual command, the real payload, the live record.
- **"Coming soon" is not a licence.** A roadmap entity with invented capabilities and a link to a waitlist nobody runs is the same lie with a status badge. A `status` field in the contract is not permission to describe features nothing implements.
- **A lookup route with no table behind it always answers from fiction.** If the entity table does not exist yet, remove the route and its section; a record labelled "demo" is indistinguishable from a real one to the visitor.
- **Removing the fake may empty a section.** Prefer deleting the section to inventing a replacement, and record in the product doc why it is gone so a later pass does not restore it.
- **Sweep prose for entities, not just cards.** Copy that advertises an adjacent product ("…and moderation companions") reintroduces exactly the fiction the catalogue no longer contains.
- **Report the sweep as a table of claim → source → verdict**, including the claims you checked and found honest. "Clean" is a measurement, not a claim.
