# How to edit your website

You don't need to touch code. Here's where everything lives:

| What you want to change | Where it is |
|---|---|
| Any words on the site (headline, About, prices, results, button text) | `content.yaml` |
| Blog posts | `posts/` folder, one file per post |
| Your photo | `images/` folder, then its file name goes in `content.yaml` under `photo` |
| Colours, fonts, spacing | `theme/styles.css` (ask Claude, and say which part of the page) |

## The easy way: ask Claude Code

1. Open Claude Code (claude.ai/code or the Claude app).
2. Start a new session and pick your website's repository.
3. Say what you want in plain English. Some examples:
   - "Change the supplemental essay price to $90."
   - "Add Duke to the results list."
   - "Here's my Calendly link: … put it on all the Book buttons."
   - "Write a blog post from these notes: …" (Claude should show you the draft before publishing.)
   - "Add this testimonial from Maya R.: …"
4. Ask Claude to **commit and push** the change. The live site updates within about two minutes.

A useful rule to give Claude each time: *"Only change what I asked for and keep the design the same."*

## Editing directly on GitHub (no Claude needed)

1. Go to your repository on github.com and click `content.yaml`.
2. Click the pencil icon (Edit).
3. Change the text between the quotes. Keep the quotes and the spacing at the start of each line.
4. Click **Commit changes**. The site updates within about two minutes.

If the site stops updating after an edit, a quote or space probably went missing. Ask Claude: "My last edit to content.yaml broke the site, please fix it."

## Writing a blog post

1. In the `posts` folder, copy `_template.md`.
2. Give it a new name with no underscore and dashes between words, e.g. `three-weeks-left.md`.
3. Fill in the title, date and summary at the top, then write the post below.
4. Commit it. The **Blog** link shows up in the menu by itself once there's at least one post.

Files that start with `_` are never published, so you can keep drafts that way, e.g. `_draft-interview-tips.md`.

## Things to finish before you share the site

- [ ] **Calendly:** make a free account, create a 20-minute "Free intro call" event, and put the link in `booking_link`. Until then, every Book button scrolls down to the inquiry form.
- [ ] **Inquiry form:** make a free account at formspree.io, create a form, and put its address (`https://formspree.io/f/...`) in `form_endpoint`. Messages then arrive in your email. Until then, the form says it isn't connected.
- [ ] **Photo:** add a photo to `images/` and set `photo`, e.g. `photo: "images/chelsea.jpg"`. A portrait-shaped photo works best.
- [ ] **Business name:** when you decide, change `brand_name` (and `page_title`).
- [ ] **Email:** add a business email in `email` if you want it in the footer.
- [ ] **Prices:** the current prices are a first draft based on what similar services charge. Adjust them in `content.yaml`.

## Previewing on your own computer (optional)

If you have Python installed:

```bash
pip install pyyaml jinja2
```

```bash
python3 build.py
```

```bash
python3 -m http.server --directory _site
```

Then open http://localhost:8000.

## Custom domain (later)

Once you buy a domain (about $10–15 a year from Namecheap, Cloudflare, Porkbun or similar), ask Claude: "Help me connect my domain ___ to this GitHub Pages site." It'll add a `CNAME` file and tell you which DNS settings to enter at your registrar.
