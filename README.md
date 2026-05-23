# Data Foundations Problem Sets Website

A static site generator for Data Foundations problem sets, built with Python + Jinja2 and styled after CS50 Harvard problem set pages.

## Overview

This project generates a multi-page website featuring three data literacy problem sets:
- **PS1**: The Café That Lost Its Numbers (Data Lifecycle & Requirements Gathering)
- **PS2**: The Clinic That Couldn't Count Its Patients (Data Quality Validation)
- **PS3**: The Supply Chain That Broke at the Border (Full Data Lifecycle)

Each problem set includes detailed instructions, CSV datasets, collapsible task sections, and interactive features like copy-to-clipboard for code blocks.

## Features

- **Zero dependencies** outside of Jinja2 — pure HTML/CSS/vanilla JS
- **Responsive design** — desktop, tablet, mobile optimized
- **Accessibility-first** — semantic HTML, WCAG 2.1 AA compliant
- **CS50-inspired styling** — navy nav, red accents, PT Sans typography
- **Interactive elements**:
  - Copy-to-clipboard buttons on all code blocks
  - Collapsible accordion sections (all open by default)
  - Sticky table of contents with active section highlighting
  - Mobile hamburger menu
  - Smooth scroll anchor links
- **GitHub Pages ready** — CI/CD workflow included

## Quick Start

### Local Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd data-foundations
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Build the site:
   ```bash
   python build.py
   ```

   This generates all HTML files in the `docs/` folder.

4. Preview locally (optional):
   ```bash
   python -m http.server 8000 --directory docs
   ```
   Then open `http://localhost:8000` in your browser.

### Project Structure

```
data-foundations/
├── build.py                  # Build script
├── requirements.txt          # Dependencies (jinja2)
├── templates/
│   ├── base.html            # Base layout
│   └── problemset.html       # Problem set template
├── content/
│   ├── ps1.py               # PS1 data dict
│   ├── ps2.py               # PS2 data dict
│   └── ps3.py               # PS3 data dict
├── static/
│   ├── css/style.css         # All styles
│   └── js/main.js            # All interactions
└── docs/                     # GitHub Pages output (generated)
    ├── index.html
    ├── ps1.html
    ├── ps2.html
    ├── ps3.html
    └── static/
```

## Editing Content

Problem set content is stored as Python dictionaries in `content/ps*.py`. Each dict contains:
- `title`, `number`, `estimated_time`, `tags`
- `boss_quote` — motivational context
- `context` — background paragraph
- `datasets` — CSV data to display
- `parts` — sections A, B, C, D with tasks and deliverables
- `what_good_looks_like` — rubric guidance
- `stretch_challenge` (PS3 only)

To modify a problem set, edit the corresponding Python file, then run `python build.py` to regenerate.

### Adding New Problem Sets

1. Create a new file `content/ps4.py` with a dict named `ps4`
2. Add it to the imports in `build.py`:
   ```python
   from ps4 import ps4
   problem_sets = [ps1, ps2, ps3, ps4]
   ```
3. Rebuild with `python build.py`

## Styling

All styling is in `static/css/style.css`. Key design variables:

```css
--color-accent: #c0392b         /* CS50 red */
--color-nav: #1a1a2e           /* Dark navy */
--color-bg: #ffffff             /* White */
--color-text: #212529           /* Dark grey */
```

Responsive breakpoints:
- Desktop: 1200px+
- Tablet: 768px–1199px
- Mobile: < 768px

## Interactions (Vanilla JS)

All functionality is in `static/js/main.js` (~150 lines):
- Copy-to-clipboard with visual feedback
- Accordion toggle (all sections start expanded)
- Hamburger menu for mobile
- Smooth scroll for anchor links
- Table of contents scroll tracking

## GitHub Pages Deployment

### Setup (one-time)

1. Push this repo to GitHub
2. Go to repository Settings → Pages
3. Select:
   - **Source**: Deploy from a branch
   - **Branch**: `main`, folder `/docs`
4. Save

### Deployment Workflow

This project includes a GitHub Actions workflow (`.github/workflows/build.yml`) that:
- Triggers on every push to `main`
- Installs dependencies
- Runs the build script
- Commits generated files back to the repo
- Pages auto-deploys from `/docs`

To use:
1. Commit changes to `content/ps*.py`, `templates/`, or `static/`
2. Push to `main`
3. GitHub Actions runs `python build.py` automatically
4. Generated `/docs` folder is committed and deployed

No manual build step needed once pushed!

## Quality Assurance

All pages are optimized for:
- ✓ W3C HTML5 validation
- ✓ Lighthouse accessibility (90+)
- ✓ Lighthouse performance (85+)
- ✓ Mobile-first responsive design
- ✓ Print-friendly stylesheets

Run Lighthouse on any page via Chrome DevTools → Lighthouse.

## Customization

### Changing Colors

Edit the CSS variables in `static/css/style.css`:
```css
:root {
    --color-accent: #c0392b;      /* Change this */
    --color-nav: #1a1a2e;         /* Or this */
}
```

### Changing Fonts

Update the `@import` in `static/css/style.css`:
```css
@import url('https://fonts.googleapis.com/css2?family=PT+Sans:wght@400;700&display=swap');
```

### Adding a New Section Type

1. Add a new CSS class in `static/css/style.css`
2. Add template logic in `templates/problemset.html`
3. Rebuild with `python build.py`

## Troubleshooting

**Build fails with "ModuleNotFoundError":**
- Run `pip install -r requirements.txt`

**Pages look unstyled:**
- Check that `/docs/static/` directory exists
- Clear browser cache (Ctrl+Shift+Delete or Cmd+Shift+Delete)

**Git Actions doesn't deploy:**
- Check that GitHub Pages is enabled in Settings
- Verify `.github/workflows/build.yml` is on the `main` branch

## License

This project is for educational use. Content inspired by CS50, Harvard University.

## Contact

For questions about this build system, refer to the inline comments in `build.py` and `templates/`.

---

**Last updated**: May 2026
