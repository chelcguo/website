"""Builds the website into the _site folder.

Run:   python3 build.py
Then:  python3 -m http.server --directory _site   (open http://localhost:8000)

You shouldn't need to edit this file. Text lives in content.yaml,
blog posts live in posts/, and the design lives in theme/.
"""

import datetime
import html
import re
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
OUT = ROOT / "_site"


def inline(text):
    """Bold, italics and links inside a line of markdown."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", text)
    return text


def markdown(source):
    """A small markdown converter: headings, paragraphs, lists, quotes, links."""
    out, para, items, kind = [], [], [], None

    def flush():
        nonlocal para, items, kind
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
        if items:
            out.append(f"<{kind}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{kind}>")
        para, items, kind = [], [], None

    for raw in source.splitlines():
        line = raw.strip()
        if not line:
            flush()
            continue
        heading = re.match(r"(#{2,4})\s+(.*)", line)
        bullet = re.match(r"[-*]\s+(.*)", line)
        number = re.match(r"\d+[.)]\s+(.*)", line)
        if heading:
            flush()
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif line.startswith(">"):
            flush()
            out.append("<blockquote><p>" + inline(line.lstrip("> ")) + "</p></blockquote>")
        elif bullet or number:
            if para:
                flush()
            new_kind = "ul" if bullet else "ol"
            if kind and kind != new_kind:
                flush()
            kind = new_kind
            items.append((bullet or number).group(1))
        else:
            if items:
                flush()
            para.append(line)
    flush()
    return "\n".join(out)


def load_posts():
    posts = []
    for path in sorted((ROOT / "posts").glob("*.md")):
        if path.name.startswith("_"):
            continue  # files starting with _ are templates or drafts
        text = path.read_text(encoding="utf-8")
        meta, body = {}, text
        if text.startswith("---"):
            _, front, body = text.split("---", 2)
            meta = yaml.safe_load(front) or {}
        date = meta.get("date") or datetime.date.today()
        if isinstance(date, str):
            date = datetime.date.fromisoformat(date)
        posts.append({
            "title": meta.get("title", path.stem.replace("-", " ").capitalize()),
            "summary": meta.get("summary", ""),
            "date": date,
            "date_label": f"{date:%B} {date.day}, {date.year}",
            "slug": path.stem,
            "html": markdown(body),
        })
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def main():
    site = yaml.safe_load((ROOT / "content.yaml").read_text(encoding="utf-8"))
    posts = load_posts()
    env = Environment(
        loader=FileSystemLoader(ROOT / "theme"),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    shared = {"site": site, "posts": posts, "year": datetime.date.today().year}

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    def write(template, dest, root, **extra):
        dest = OUT / dest
        dest.parent.mkdir(parents=True, exist_ok=True)
        on_home = root == ""
        links = {
            "home": "./" if on_home else root,
            "anchor": "" if on_home else root,  # prefix for #about, #services, #contact
            "book": site.get("booking_link") or ("#contact" if on_home else root + "#contact"),
            "book_external": bool(site.get("booking_link")),
        }
        page = env.get_template(template).render(root=root, **links, **shared, **extra)
        dest.write_text(page, encoding="utf-8")

    write("home.html", "index.html", "")
    write("blog.html", "blog/index.html", "../")
    for post in posts:
        write("post.html", f"blog/{post['slug']}/index.html", "../../", post=post)

    shutil.copy(ROOT / "theme" / "styles.css", OUT / "styles.css")
    shutil.copy(ROOT / "theme" / "favicon.svg", OUT / "favicon.svg")
    shutil.copytree(ROOT / "images", OUT / "images", ignore=shutil.ignore_patterns(".gitkeep"))
    if (ROOT / "CNAME").exists():
        shutil.copy(ROOT / "CNAME", OUT / "CNAME")

    print(f"Built {2 + len(posts)} pages into _site/")


if __name__ == "__main__":
    main()
