# Ensō 円相: enso.yoso.one

One plain page for Yoso's Enso hanging scrolls. HTML and CSS, no build tool, hosted on GitHub Pages.

| Path | What it is |
|---|---|
| `index.html` | The page |
| `assets/works.json` | **The list of scrolls.** Edit this to add or correct a work |
| `assets/site.css` | Styles and colours |
| `images/` | Each scroll whole (`.webp`, transparent background) and its paper close up (`.jpg`) |

This site is public: never add owners, prices, locations or folder paths.

## Add or correct a scroll

1. Put the two pictures in `images/`. If the scroll has no cut-out picture, ask Claude to make one.
2. Edit `assets/works.json`. Sizes go in `size`, height first: `Paper 43 × 31 cm, mounted 110 × 50 cm`. Leave it out if not known. `status` says 'Private collection' or 'Available, open to offers'; `offer` is the page the 'Make an offer' button opens, with the title and `ref` (the catalogue number) filled in. When a scroll sells, change `status` and remove `offer`.
3. Run `python3 sitemap.py`. It writes the works into the page and the sitemap.
4. Publish with `python3 release.py "What changed"`.

## Publish, check, undo

`python3 release.py "What changed"` moves the beta number up, runs `check.py`, commits and pushes. If the check fails, nothing is published. To undo the last change: `git revert HEAD`, then `git push`.

## Hosting

GitHub Pages, from branch `main`, folder `/ (root)`. The address comes from `CNAME` here and a CNAME record at the DNS provider for yoso.one: name `enso`, value `yosoone.github.io`.

## Still to confirm

- The medium of Enso 2 and Enso 3, and their sizes
- Whether 'Enso 2' and 'Enso 3' are the final titles
- A photograph of Enso 3 in true colour: this one has a pink cast

## Mailing list

The form offers all of Yoso's newsletters. Enso has none of its own, so Shinsei is ticked.
