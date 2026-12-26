# Rohan Sachdeva

[Website](https://r800360.github.io/) · [Project directory](https://r800360.github.io/projects/) · [Engineering notes](https://r800360.github.io/writing/)

The public site uses Python's standard library to generate static HTML. The project directory works without a client-side framework. JavaScript adds filters, color preferences and the invitation flow.

## Build

1. Edit the public records in `projects.json` or the articles in `writing/`.
2. Run `python build.py` with Python 3.10 or newer.
3. Run `python -m http.server 8000 --bind 127.0.0.1 --directory docs` and open the local site.
4. Review the generated diff before publishing. GitHub Pages serves `docs/` on `main`.

The downloadable résumé comes from `resume.tex`. Rebuild it with Tectonic and Calibri, then copy the PDF to `docs/rohan-sachdeva.pdf`. The DM Sans and Source Serif 4 licenses are bundled with the fonts.

## Publication boundary

Only reviewed public content belongs in this repository, including its history. Every public mirror uses the same static files. Invitations resolve on a dedicated Firebase origin. The invitation page contains no selection data. An individual document can be read only after the verified address and deadline pass the database rules. The portfolio has no authority to change permissions at any linked destination.

Status tags describe the last HTTP check of a specific link. A working landing page cannot guarantee that every application feature is available.
