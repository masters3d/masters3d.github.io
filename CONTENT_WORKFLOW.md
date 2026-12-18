# Content Management Workflow

This portfolio uses **markdown as the source of truth** for all content. Pages are generated from markdown files using Zola static site generator with automatic deployment via GitHub Actions.

## 🎯 Quick Start

**To edit content:**
1. Edit markdown files in `zola-site/content/`
2. Commit and push changes
3. GitHub Actions automatically builds and deploys the site

**To preview during editing:**
```bash
cd zola-site
zola serve
# Visit http://127.0.0.1:1111/
```

## 📁 File Structure

### ✏️ Edit These (Source Files)

**Content Sources:**
- `zola-site/content/_index.md` - Main portfolio page content
- `zola-site/content/tech/_index.md` - Technical projects portfolio
- `zola-site/content/media/_index.md` - Media portfolio
- `zola-site/content/blog/` - Blog posts (markdown files)

**Template Sources:**
- `zola-site/templates/index.html` - Main page layout
- `zola-site/templates/tech.html` - Tech page layout
- `zola-site/templates/media.html` - Media page layout
- `zola-site/templates/blog.html` - Blog listing layout
- `zola-site/templates/blog-post.html` - Individual blog post layout

**Configuration:**
- `zola-site/config.toml` - Site configuration (URL, title, analytics)

### 🚫 Don't Edit These (Generated Files)

**Generated Output:**
- `zola-site/public/` - Complete built website (auto-generated)
- All files in `public/` are rebuilt on every Zola build

## 📏 Markdown Formatting (Required)

Blog Markdown is formatted with **[Prettier](https://prettier.io/)** (the
formatter) and checked with **[markdownlint](https://github.com/DavidAnson/markdownlint)**
(the linter). Prettier wraps prose to 80 columns so edits show up as small,
line-level diffs instead of whole-paragraph diffs.

**This does not change the rendered page.** Prettier is configured with
`proseWrap: always` (a single newline inside a paragraph is a Markdown "soft
break" that renders as a space) and `embeddedLanguageFormatting: off` (sample
code shown inside fenced blocks is left untouched). The generated HTML is
byte-identical before and after formatting; only the `.md` source line breaks
change.

**Before committing any blog Markdown change**, install the tooling once, then
run the formatter:

```bash
npm install                                # one-time: install Prettier + markdownlint
python3 scripts/format_markdown.py         # format + lint-fix all blog posts
python3 scripts/format_markdown.py --check  # verify only (used by CI)
```

`scripts/format_markdown.py` is a thin, portable (Linux/macOS/Windows) wrapper
that just calls Prettier and markdownlint; the tools are pinned in
`package.json`. Configuration lives in `.prettierrc.json` and
`.markdownlint-cli2.jsonc`. The PR Validation workflow runs the `--check` mode,
so a PR whose blog Markdown is not correctly formatted (or fails lint) will fail
the `validate` check.

## Nightly external link check

The Scheduled Link Check runs daily at 06:00 UTC and can also be started
manually on the default branch. External link availability does not block PR
validation or deployment. When the check fails, it creates one issue with the
check output and assigns Copilot to investigate and propose a PR. Later
failures are added as comments to that open issue; closing it allows a new
issue to be created if failures recur.

To enable assignment, add a repository Actions secret named
`COPILOT_AGENT_TOKEN` containing a personal access token belonging to a user
who can use Copilot cloud agent in this repository. A fine-grained token needs
metadata read access and actions, contents, issues, and pull requests read and
write access. A classic token needs the `repo` scope. See
[GitHub's Copilot API documentation](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-via-the-api).
Without a working token, the issue is still created or updated, but the
reporting step fails visibly and retries assignment on the next failed check.

## 🔎 Covert character check (required)

Some model outputs hide a mark in characters a reader never sees: a zero-width
space, a Unicode tag character, a bidirectional override, a byte-order mark, or
a space that is not U+0020. Others swap in a lookalike letter (Cyrillic U+0430
standing in for Latin a). `scripts/check_content_marks.py` scans the text files
in this repository and fails if it finds one. The failure names the file, line,
character column, code point, and the edit: delete that character, or replace
it with the named ASCII character. It does not rewrite the file.

```bash
python3 scripts/check_content_marks.py --self-test   # detector fixtures
python3 scripts/check_content_marks.py               # scan the repository
```

PR Validation and the deploy workflow both run those two commands. Ordinary
punctuation (em dash, accented Latin, emoji, and a variation selector that
follows an emoji) is left alone. Two trailing ASCII spaces at the end of a
Markdown line are a hard line break, not a mark.

Word-choice watermarks are a different channel, and this check cannot fail
them. SynthID-Text and the Kirchenbauer green-list scheme bias which token is
picked. They do not insert a character, so there is no line to edit. Detecting
them requires the secret key used when the text was generated. The public
implementation is [google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text);
the detector does nothing useful without that key. Public descriptions of
Claude's text watermark say it is this kind of keyed statistical mark, not
hidden Unicode, and no detector key is published. The check says that in its
output. It does not paraphrase text to chase a signal it cannot locate.

## 🔁 Repeated phrase check

Phrases that read fine once turn into filler when every post leans on them ("I
keep coming back to", "the tradeoff is real", "is genuinely useful", "this is
where").
`scripts/check_repeated_phrases.py` counts each phrase family listed in
`scripts/repeated_phrases.toml` across every post, drafts included, and prints
the count, the number of posts, and a status for each.

```bash
python3 scripts/check_repeated_phrases.py --self-test        # detector fixtures
python3 scripts/check_repeated_phrases.py                    # report and enforce
python3 scripts/check_repeated_phrases.py --show x-is-real   # every use, file:line
python3 scripts/check_repeated_phrases.py --discover         # frequent phrases not watched yet
```

- **over limit**: used more than `limit` (3) times. Reported as a warning, never
  a failure. These wait for the author's decision. The report is a diagnosis.
  Existing uses stay as they are until the author enforces the family, and new
  prose should not add more.
- **enforced**: the phrase is listed under `[enforce]` with a maximum count. A
  count above that maximum fails PR Validation, with an annotation on each use.
  "X is real" (except about real numbers), "I keep coming back to",
  "load-bearing", and the "I want to be careful" hedges are enforced at 0.
- **allowed**: listed under `[allow]` with a reason; reported but never flagged.
- **Kept**: uses the author approved one at a time under `[[keep]]`. They never
  count toward a cap or the limit.

To eradicate a phrase, add its id to `[enforce]` (usually `= 0`) and rewrite the
uses `--show` lists. To accept a whole family, add it to `[allow]`. To keep one
warranted use, add a `[[keep]]` entry with the reason and a quote copied from
`--show`:

```toml
[[keep]]
id = "load-bearing"
post = "elons-algorithm-manual-process.md"
quote = "that the order is load bearing rather than decorative"
reason = "States the post's claim that the order of the steps holds the process up."
```

The quote holds the phrase plus at least 3 more words of its sentence and must
match exactly one use, so rewriting that sentence fails the check until the
entry is updated or removed. Only the author edits `[enforce]`, `[allow]`, and
`[[keep]]`. PR Validation writes the table to the job summary; the deploy
workflow does not run this check, so a phrase never blocks a release.

## 🔄 Deployment Process

**Automatic via GitHub Actions:**
1. Push changes to `master` branch
2. GitHub Actions triggers workflow
3. Zola builds the site from markdown
4. Site deploys automatically to https://masters3d.com

**No manual build steps required!**

## 💻 Development Commands

**Local Development:**
```bash
# Start Zola development server with live reload
cd zola-site
zola serve

# Visit http://127.0.0.1:1111/
# All pages accessible: /, /tech/, /media/, /blog/
```

**Manual Build (for testing):**
```bash
cd zola-site
zola build
# Output in public/ directory
```

## ✍️ Creating Content

### 📝 Adding a Blog Post

0. Check that no existing post already covers the topic, **including drafts**
   (`draft = true` posts are not on the site, so search the files): grep
   `zola-site/content/blog/` for the idea's key terms and read every hit. If one
   already makes the argument, extend it instead; if it is adjacent, make the
   new post's different claim explicit and link the two. See "Adding New Posts"
   in `plans/agents.md`
1. Create new file: `zola-site/content/blog/your-post-name.md`
2. Add frontmatter:
```toml
+++
title = "Your Post Title"
date = 2024-09-14
description = "SEO description"
template = "blog-post.html"
categories = ["Engineering Systems"]
tags = ["tag1", "tag2"]
[extra]
editorial_track = "engineering-systems"
+++
```
3. Choose exactly one editorial track: `Quest Engine`, `Field Notes`,
   `Software Engineering`, `Engineering Systems`, or `Human Systems`. Mentioning
   the Quest Engine does not make a post a Quest Engine post. Check the tracks
   in priority order and stop at the first fit: Software Engineering (computer
   languages or creating software, even when dated or personal), Engineering
   Systems (general engineering practices not only about software), Human
   Systems (about humans rather than engineering), Quest Engine (only posts
   that change the model), then Field Notes as the fallback. Apply the order
   to the post's main subject: if a post mixes subjects and its claim still
   holds with the software examples swapped for another field, it does not go
   in Software Engineering. See "Placing a Post in a Track" in
   `plans/agents.md`
4. Use tags for series and ideas that cross editorial tracks
5. Write content in markdown below the frontmatter. Read `plans/voice.md` first.
   It shows how the older posts sound and applies to new prose only (existing
   posts are not restyled to match it)
6. Format the Markdown: run `python3 scripts/format_markdown.py`
7. Commit and push

### 📄 Editing Existing Pages

1. Edit the appropriate markdown file:
   - Homepage: `zola-site/content/_index.md`
   - Tech page: `zola-site/content/tech/_index.md`
   - Media page: `zola-site/content/media/_index.md`
2. Commit and push changes

## 🌐 URL Structure

**All environments use clean URLs:**
- Homepage: `/`
- Tech portfolio: `/tech/`
- Media portfolio: `/media/`
- Blog listing: `/blog/`
- Blog posts: `/blog/post-name/`
- RSS feed: `/atom.xml`

## 🔍 Troubleshooting

**Local server not starting?**
```bash
# Make sure you're in the right directory
cd zola-site
zola serve
```

**Changes not showing?**
- Check file is saved
- Zola auto-reloads on file changes
- Check browser console for errors

**Deployment failed?**
- Check GitHub Actions tab for error messages
- Verify markdown syntax is correct
- Ensure all required frontmatter is present

## 📚 Markdown Reference

**Basic formatting:**
```markdown
# Heading 1
## Heading 2
**bold text**
*italic text*
[link text](URL)
![image alt](image-path)
```

**Blog post frontmatter:**
```toml
+++
title = "Required: Post title"
date = 2024-09-14
description = "Required: SEO description"
template = "blog-post.html"
categories = ["Required: one editorial track"]
tags = ["optional", "cross-track", "topics"]
[extra]
editorial_track = "required-track-slug"
+++
```