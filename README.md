# Secret Santa picker

Two pages, built from one source file:

- **`organizer.html`**: for the organizer only. Type everyone's names, press **Draw names** once, then copy each person's message (a private link plus a short code) and send it to them privately. The draw is saved in that browser.
- **`index.html`**: the family page. It can only reveal a match: open your private link (or type your code), tap the gift, and see who you're buying for. It has no way to draw or redraw names.

Nobody draws themselves, and the codes hide the names, so the organizer can send them without seeing who got whom.

## Editing

Edit `santa.src.html`, then run `python3 build.py` to rebuild both pages. In the source, `<!--org-->…<!--/org-->` and `/*org*/…/*/org*/` blocks appear only in the organizer page; `fam` blocks appear only in the family page.
