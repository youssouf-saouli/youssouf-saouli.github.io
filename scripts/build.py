"""Write the two pages (English, French), the sitemap and llms.txt from projects.py."""
import json
from datetime import date
from html import escape as e
from pathlib import Path

from projects import PROJECTS, SITES, SMALL, TEXT

SITE = Path(__file__).resolve().parent.parent / "site"
URL = "https://youssouf-saouli.github.io/"
GITHUB, LINKEDIN = "https://github.com/youssouf-saouli", "https://www.linkedin.com/in/youssouf-saouli"


def link(slug, lang=None):
    """Address of a project, in one language if asked."""
    if slug in SITES:
        return SITES[slug].format(lang=lang) if lang else "/".join(SITES[slug].split("/")[:3]) + "/"
    return f"{URL}{slug}/" + (f"?lang={lang}" if lang else "")


def page(lang):
    t, i = TEXT[lang], int(lang == "fr")
    root, here = ("../" if i else ""), URL + ("fr/" if i else "")
    other = "../" if i else "fr/"
    person = {"@type": "Person", "@id": URL + "#me", "name": "Youssouf SAOULI", "url": URL, "description": t["role"],
              "sameAs": [LINKEDIN, GITHUB], "address": {"@type": "PostalAddress", "addressLocality": "Paris", "addressCountry": "FR"},
              "knowsAbout": ["Machine learning", "Deep learning", "Data science", "Python", "SQL"]}
    works = [{"@type": "WebApplication", "name": n, "url": link(s), "description": d[i], "applicationCategory": "EducationalApplication",
              "operatingSystem": "Web", "author": {"@id": URL + "#me"}, "sameAs": f"{GITHUB}/{s}"} for s, n, _, _, _, _, d, _, _ in PROJECTS]
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "ProfilePage", "@id": here, "url": here, "name": t["title"], "inLanguage": lang, "mainEntity": {"@id": URL + "#me"}}, person, *works]}, ensure_ascii=False)
    index = "\n".join(f'<li><a href="#{s}">{n}</a></li>' for s, n, *_ in PROJECTS)
    bands = "\n".join(f'''<article id="{s}" class="band" style="--bg:{bg};--ink:{ink};--acc:{acc}">
<div class="words">
<p class="name"><img src="{root}logos/{s}.svg" alt="" width="34" height="34">{n}</p>
<h2>{e(q[i])}</h2>
<p>{e(d[i])}</p>
<p class="go"><a class="open" href="{link(s, lang)}">{e(go[i])}</a> <a href="{GITHUB}/{s}">{t["code"]}<span class="sr"> {n}</span></a></p>
<p class="stack">{e(stack if not i else stack.replace("French open data", "données publiques").replace("BM25 search", "recherche BM25").replace("Onisep open data", "données ouvertes Onisep").replace("text classifier", "classifieur de texte").replace("rules", "règles"))}</p>
</div>
<a class="shot" href="{link(s, lang)}" tabindex="-1" aria-hidden="true"><img src="{root}shots/{s}-{lang}.webp" alt="{e(t["shot"].format(n))}" width="1280" height="800"{"" if k < 1 else ' loading="lazy"'}></a>
</article>''' for k, (s, n, bg, ink, acc, q, d, go, stack) in enumerate(p for p in PROJECTS if p[0] not in SMALL))
    small = "\n".join(f'''<article id="{s}">
<p class="name"><img src="{root}logos/{s}.svg" alt="" width="34" height="34">{n}</p>
<h3>{e(q[i])}</h3>
<p>{e(d[i])}</p>
<p class="go"><a href="{link(s, lang)}">{e(go[i])}</a> <a href="{GITHUB}/{s}">{t["code"]}<span class="sr"> {n}</span></a></p>
<p class="stack">{e(stack)}</p>
</article>''' for s, n, _, _, _, q, d, go, stack in PROJECTS if s in SMALL)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta name="author" content="Youssouf SAOULI">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="fr" href="{URL}fr/"><link rel="alternate" hreflang="x-default" href="{URL}">
<link rel="me" href="{LINKEDIN}"><link rel="me" href="{GITHUB}">
<meta property="og:type" content="profile"><meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{here}"><meta property="og:image" content="{URL}og-{lang}.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{root}fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#projects">{t["skip"]}</a>
<header id="side">
<div>
<h1>Youssouf<br>SAOULI</h1>
<p class="role">{e(t["role"])}</p>
<p class="intro">{e(t["intro"])}</p>
</div>
<nav aria-label="{t["projects"]}"><ol>
{index}
</ol></nav>
<p class="links"><a href="{LINKEDIN}">LinkedIn</a> <a href="{GITHUB}">GitHub</a> <a href="{other}" lang="{"en" if i else "fr"}" hreflang="{"en" if i else "fr"}">{t["other"]}</a></p>
</header>
<main id="projects">
{bands}
<section id="small" class="small" style="--bg:#fff;--ink:#111">
<h2>{t["small"]}</h2>
<div>
{small}
</div>
</section>
<section id="about" class="about" style="--bg:#fff;--ink:#111">
<h2>{t["me"]}</h2>
<p>{e(t["about"])}</p>
<p>{e(t["contact"])}</p>
<p class="go"><a class="open" href="{LINKEDIN}">LinkedIn</a> <a href="{GITHUB}">GitHub</a></p>
</section>
</main>
<script src="{root}site.js"></script>
</body>
</html>
'''


(SITE / "index.html").write_text(page("en"), encoding="utf-8")
(SITE / "fr" / "index.html").write_text(page("fr"), encoding="utf-8")
today = date.today().isoformat()
urls = [URL, URL + "fr/"] + [f"{URL}{p[0]}/" for p in PROJECTS if p[0] not in SITES]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
(SITE / "llms.txt").write_text(f"# Youssouf SAOULI\n\n> {TEXT['en']['role']} {TEXT['en']['intro']}\n\nLinkedIn: {LINKEDIN}\nGitHub: {GITHUB}\n\n## Projects\n"
    + "".join(f"- [{n}]({link(s)}): {d[0]} Built with {st}. Code: {GITHUB}/{s}\n" for s, n, _, _, _, _, d, _, st in PROJECTS), encoding="utf-8")
print("2 pages,", len(PROJECTS), "projects")
