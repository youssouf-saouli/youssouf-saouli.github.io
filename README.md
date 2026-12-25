# Youssouf SAOULI, portfolio

**[Open the site](https://youssouf-saouli.github.io/)** · [Français](README.fr.md)

One page that introduces my projects. Each band uses the colours of the project it shows, and the side panel follows. In English and French.

![The home page](docs/home-en.png)

## How it works
Plain HTML, CSS and 15 lines of JavaScript, with no framework. A Python script writes both languages from one list, so a project is described in a single place.

| Folder | Content |
|---|---|
| `scripts/projects.py` | Every text, colour and link |
| `scripts/build.py` | Writes the two pages, the sitemap and `llms.txt` |
| `site/` | What goes online |

## Change it
1. Edit `scripts/projects.py`.
2. Run `python scripts/build.py` (Python 3, nothing to install).
3. See the result: `python -m http.server -d site`, then open http://localhost:8000

Each push to `main` publishes the site with GitHub Actions.

## License
Code: [MIT](LICENSE). Font: Schibsted Grotesk, [SIL Open Font License](site/fonts/OFL.txt).
