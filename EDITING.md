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

## Your accounts and links

| What | Where it's set | Status |
|---|---|---|
| Business name: **Candor Admissions** | `brand_name` and `page_title` in `content.yaml` | Done |
| Calendly (free 20-minute intro call) | `booking_link` in `content.yaml` | Done. See "How booking works" below. |
| Inquiry form (Formspree) | `form_endpoint` in `content.yaml` | Done. Messages go to the email on your Formspree account. |
| Prices and packages | `services` in `content.yaml` | Confirmed. Each service can have an optional `label` (small red text, e.g. "Recommended") and an `includes` list of bullet points. |
| Photo | `photo` in `content.yaml` (file: `images/chelsea.jpg`) | Done. `photo_position` controls which part stays in view on smaller screens. |
| Domain | a `CNAME` file (see the end of this guide) | **Still to do** |
| Business email in the footer | `email` in `content.yaml` | Optional, currently hidden |

### How booking works on the homepage

- **Book buttons at the top** (header and the first section) open your Calendly page in a new tab.
- **The calendar section** ("Book your free intro call") has your Calendly scheduler built into the page, so parents can pick a time without leaving the site. Its heading and text are under `schedule` in `content.yaml`. It has a small "open it in a new tab" link in case the calendar is slow or blocked.
- **The button in the red section** scrolls down to that calendar.
- **The inquiry form** sits below the calendar as a smaller option for people who want to ask a question first.

The calendar's colours and the questions it asks (name, email, and anything you add like "Where are you applying?") are set in your Calendly account, not here. Changing colours inside the calendar needs a paid Calendly plan.

**To change your Calendly or Formspree link later,** replace the address between the quotes in `content.yaml`, or ask Claude: "Update my Calendly link to …"

**To replace your photo,** upload a new one to the `images` folder and set `photo`, e.g. `photo: "images/chelsea.jpg"`, or send it to Claude and ask it to add it. A portrait-shaped photo works best.

**Testing the inquiry form:** send yourself a test message from the live site. If it doesn't arrive, check your Formspree dashboard and your spam folder.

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
