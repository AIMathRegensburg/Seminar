# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import sphinx_design

project = "AIM Regensburg"
html_title = "AIM Regensburg"
author = "Regensburg's Mathematitians"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration
html_show_sourcelink = False   
html_copy_source = False      

html_theme_options = {
    "top_of_page_buttons": [],   
}
extensions = ["sphinx_design"]
templates_path = ['_templates']
exclude_patterns = []
html_theme = "furo"
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#1d4ed8",
        "color-brand-content": "#1d4ed8",
        "color-foreground-primary": "#111827",
        "color-sidebar-background": "#0b1f44",
        "color-sidebar-background-border": "#14305f",
        "color-sidebar-brand-text": "#ffffff",
        "color-sidebar-link-text": "#c7d4ee",
        "color-sidebar-link-text--top-level": "#ffffff",
        "color-sidebar-item-background--hover": "#14305f",
        "color-sidebar-item-background--current": "#14305f",
        "color-sidebar-search-background": "#10295a",
        "color-sidebar-search-border": "#1c3a73",
        "color-sidebar-search-text": "#ffffff",
        "color-sidebar-search-icon": "#c7d4ee",
    },
    "dark_css_variables": {
        "color-brand-primary": "#ff3b4e",
        "color-brand-content": "#ff3b4e",
        "color-background-primary": "#0a0a0b",
        "color-background-secondary": "#101012",
        "color-background-border": "#232326",
        "color-foreground-primary": "#ececee",
        "color-foreground-secondary": "#9b9ba3",
        "color-sidebar-background": "#101012",
        "color-sidebar-background-border": "#232326",
        "color-sidebar-brand-text": "#ff3b4e",
        "color-sidebar-link-text": "#c9c9cf",
        "color-sidebar-link-text--top-level": "#ff3b4e",
        "color-sidebar-item-background--hover": "#1a1a1d",
    },
}
html_static_path = ["_static"]
html_css_files = ["custom.css"]