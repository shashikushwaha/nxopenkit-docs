# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'NXOpenKit'
copyright = '2026, Shashi Kant Singh'
author = 'Shashi Kant Singh'
release = '1.2.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

import os
import sys
import shutil
import subprocess
from pathlib import Path

#sys.path.insert(0, os.path.abspath('../src'))

extensions = [
    "myst_parser",
    "sphinxcontrib.mermaid",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.inheritance_diagram",
    "sphinx.ext.graphviz",
    "sphinx_copybutton",
]

source_suffix = {
    ".md": "markdown",
}


templates_path = ['_templates']
exclude_patterns = ["doxygen/**", "_build/**"]
myst_heading_anchors = 4

# graphviz_dot = r"C:\Program Files\Graphviz\bin\dot.exe"
# graphviz_output_format = "svg"


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_logo = '_static/nxopenkit-logo.svg'
html_favicon = '_static/nxopenkit-logo.svg'
html_theme_options = {
    "navigation_with_keys": True,
    "top_of_page_button": "edit",
    "light_css_variables": {
        "color-brand-primary": "#2563eb",
        "color-brand-content": "#2563eb",
    },
}

html_baseurl = "https://shashikushwaha.github.io/nxopenkit-docs-site/"
add_module_names = False
autodoc_class_signature = "separated"
autodoc_typehints = "signature"
autodoc_typehints_format = "short"
python_use_unqualified_type_names = True
toc_object_entries = True
toc_object_entries_show_parents = "hide"

DOCS_DIR = Path(__file__).resolve().parent
DOXYGEN_DIR = DOCS_DIR / "doxygen"
DOXYGEN_HTML = DOCS_DIR / "_build" / "api" / "html"


def build_doxygen(app):
    """Generate the Doxygen API documentation before the Sphinx HTML build."""
    if app.builder.name != "html" or os.environ.get("NXOPENKIT_SKIP_DOXYGEN") == "1":
        return
    subprocess.run(["doxygen", "Doxyfile"], cwd=DOXYGEN_DIR, check=True)


def copy_doxygen_to_sphinx(app, exception):
    """Copy generated Doxygen HTML into the completed Sphinx output directory."""
    if app.builder.name != "html" or exception or not DOXYGEN_HTML.is_dir():
        return

    destination = Path(app.outdir) / "doxygen"
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(DOXYGEN_HTML, destination)


def track_sidebar_changes(app, env, added, changed, removed):
    """Detect changes to the root navigation during incremental builds."""
    navigation_pages = {"index"} | set(env.toctree_includes.get("index", []))
    app._nxopenkit_sidebar_changed = bool(navigation_pages & (added | changed | removed))
    return []


def rewrite_sidebar_pages(app, env):
    """Refresh every page when the shared navigation changes."""
    if getattr(app, "_nxopenkit_sidebar_changed", False):
        return sorted(env.found_docs)
    return []


def setup(app):
    app.connect("builder-inited", build_doxygen)
    app.connect("env-get-outdated", track_sidebar_changes)
    app.connect("env-updated", rewrite_sidebar_pages)
    app.connect("build-finished", copy_doxygen_to_sphinx)

copybutton_prompt_text = r">>> |\\$ "
copybutton_prompt_is_regexp = True
copybutton_only_copy_prompt_lines = False
