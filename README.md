# Christmas Gift (private edition)

> **PRIVATE USE ONLY.** This edition contains copyrighted books for personal reading.
> - Keep the GitHub repository **Private** and never make it public.
> - **Do not enable GitHub Pages.** A Pages site is reachable on the public internet even when the repository is private.
> - Read it by cloning the repo (or downloading the ZIP) and opening `index.html` in Chrome/Edge. It works fully offline.
> - Do not share the files or links with anyone else.


A 3D gift box that opens to a bookshelf, plus a small tool that turns any PDF into an offline page-flip book.

```
index.html                  Gift page (entry point, GitHub Pages serves this)
books/                      Personal flipbooks (The Idiot is public domain; the other two are not)
assets/covers/              Cover images used by the flipbook
tools/
  make_flipbook.py          PDF -> single-file flipbook generator
  template.html             Reader template
  vendor/                   pdf.js (Apache-2.0) and StPageFlip (MIT)
```

## Run locally
Open `index.html` in Chrome or Edge. No build step, no server needed.

## Push to your private repo
```bash
git remote add origin https://github.com/<username>/<repo>.git
git branch -M main
git push -u origin main
```
Create the repository as **Private** first. Do not turn on Pages for this edition.

## Make a flipbook from a PDF
Python 3 is enough (Pillow is optional and only shrinks cover images).

```bash
python tools/make_flipbook.py my-book.pdf --title "My Book" --out books/my-book.html
# with covers
python tools/make_flipbook.py my-book.pdf --title "My Book" --out books/my-book.html \
    --front assets/covers/front.png --back assets/covers/back.png
```

Then add an entry to the `BOOKS` array in `index.html`:
```js
{c:'idiot', t:'Title', a:'Author', s:'SPINE TEXT', m:'read', f:'./books/my-book.html', blurb:'One line about the book.'}
```
(`c` picks the cover colour class, `m:'read'` shows Read + Download buttons.)

## Content and licensing
- The code in this repository is MIT licensed (see `LICENSE`).
- Only publish books you have the right to distribute, for example public-domain works (Project Gutenberg and similar). Source PDFs are git-ignored, and `private/` is there for flipbooks that are for your own reading only and should never be pushed.
- Third-party libraries in `tools/vendor/` keep their own licences.
