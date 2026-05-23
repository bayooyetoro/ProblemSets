#!/usr/bin/env python3
"""
Build script for Data Foundations Problem Set Website
Renders Jinja2 templates with content from Python dictionaries
"""

import os
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# ============================================
# SETUP
# ============================================

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.resolve()
TEMPLATES_DIR = SCRIPT_DIR / "templates"
CONTENT_DIR = SCRIPT_DIR / "content"
STATIC_DIR = SCRIPT_DIR / "static"
DOCS_DIR = SCRIPT_DIR / "docs"

# Create docs directory if it doesn't exist
DOCS_DIR.mkdir(exist_ok=True)

# Setup Jinja2
env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

# ============================================
# LOAD CONTENT
# ============================================

# Load problem set content from Python modules
import sys
sys.path.insert(0, str(CONTENT_DIR))

from ps1 import ps1
from ps2 import ps2
from ps3 import ps3

problem_sets = [ps1, ps2, ps3]

print("✓ Loaded problem set content")

# ============================================
# RENDER INDEX PAGE
# ============================================

# Create a minimal index content dict
index_content = {
    "title": "Data Foundations",
    "subtitle": "Three problem sets in data analysis, data quality, and data lifecycle",
    "problem_sets": problem_sets
}

# We'll create a custom template for index inline
index_template_str = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Data Foundations - Problem Sets</title>
    <link href="https://fonts.googleapis.com/css2?family=PT+Sans:wght@400;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <nav class="navbar">
        <div class="navbar-container">
            <div class="navbar-brand">
                <a href="/index.html">Data Foundations</a>
            </div>
            <button class="hamburger" id="hamburger">
                <span></span>
                <span></span>
                <span></span>
            </button>
            <ul class="nav-links" id="nav-links">
                <li><a href="/ps1.html">PS1</a></li>
                <li><a href="/ps2.html">PS2</a></li>
                <li><a href="/ps3.html">PS3</a></li>
            </ul>
        </div>
    </nav>

    <main>
        <div class="hero">
            <h1>{{ title }}</h1>
            <p class="subtitle">{{ subtitle }}</p>
        </div>

        <div class="ps-grid">
            {% for ps in problem_sets %}
            <div class="ps-card">
                <div class="badge">{{ ps.number }}</div>
                <h3>{{ ps.title }}</h3>
                <p class="description">
                    {% for tag in ps.tags %}
                        {% if loop.first %}{{ tag }}{% endif %}
                    {% endfor %}
                </p>
                <p class="time">Estimated time: {{ ps.estimated_time }}</p>
                <a href="/ps{{ ps.number }}.html" class="cta">View Problem Set →</a>
            </div>
            {% endfor %}
        </div>
    </main>

    <footer>
        <div class="footer-content">
            <p>Data Foundations Problem Sets · Built for educational use</p>
            <p><small>Inspired by CS50, Harvard University</small></p>
        </div>
    </footer>

    <script src="/static/js/main.js"></script>
</body>
</html>"""

index_template = env.from_string(index_template_str)
index_html = index_template.render(index_content)

with open(DOCS_DIR / "index.html", "w") as f:
    f.write(index_html)

print("✓ Rendered index.html")

# ============================================
# RENDER PROBLEM SET PAGES
# ============================================

problemset_template = env.get_template("problemset.html")

for ps in problem_sets:
    ps_number = ps["number"]
    html_output = problemset_template.render(ps=ps)
    
    output_file = DOCS_DIR / f"ps{ps_number}.html"
    with open(output_file, "w") as f:
        f.write(html_output)
    
    print(f"✓ Rendered ps{ps_number}.html")

# ============================================
# COPY STATIC FILES
# ============================================

static_output = DOCS_DIR / "static"

# Remove existing static folder if present
if static_output.exists():
    shutil.rmtree(static_output)

# Copy static folder
shutil.copytree(STATIC_DIR, static_output)

print("✓ Copied static files")

# ============================================
# SUMMARY
# ============================================

# Count files written
html_files = list(DOCS_DIR.glob("*.html"))
files_written = len(html_files)
css_files = list((DOCS_DIR / "static" / "css").glob("*.css"))
js_files = list((DOCS_DIR / "static" / "js").glob("*.js"))
files_written += len(css_files) + len(js_files)

print(f"\n{'='*50}")
print(f"✓ Build complete — {files_written} files written")
print(f"{'='*50}")
print(f"\nGenerated files in {DOCS_DIR}:")
print(f"  HTML pages: {len(html_files)}")
print(f"  CSS files: {len(css_files)}")
print(f"  JS files: {len(js_files)}")
print(f"\nReady for GitHub Pages deployment!")
