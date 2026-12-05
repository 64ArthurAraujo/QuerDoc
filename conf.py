# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Quernel'
copyright = '%Y, Arthur Araujo'
author = 'Arthur Araujo'
release = ''

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']
html_favicon = '_static/favico.svg'
html_theme_options = {
    "light_logo": "quernel-dark.png",
    "dark_logo": "quernel-light.png",
    "light_css_variables": {
        # Brand
        "color-brand-primary": "#9A6A00",
        "color-brand-content": "#8A5E00",
        "color-brand-visited": "#7A3E8E",

        # Text
        "color-foreground-primary": "#1C1A17",
        "color-foreground-secondary": "#57514A",
        "color-foreground-muted": "#6E675D",
        "color-foreground-border": "#8C8576",

        # Backgrounds
        "color-background-primary": "#FFFDF7",
        "color-background-secondary": "#FBF6E9",
        "color-background-hover": "#F5ECD2ff",
        "color-background-hover--transparent": "#F5ECD200",
        "color-background-border": "#EDE4CB",
        "color-background-item": "#D9CFB5",

        # Highlights
        "color-highlight-on-target": "#FFF1B8",
        "color-highlighted-background": "#FFE9A6",
        "color-inline-code-background": "#F7F1E1",
        "color-guilabel-background": "#FFE9A680",
        "color-guilabel-border": "#EDAF0080",

        # Announcement banner
        "color-announcement-background": "#EDAF00",
        "color-announcement-text": "#1C1A17",
    },
    "dark_css_variables": {
        # Brand
        "color-brand-primary": "#EDAF00",
        "color-brand-content": "#F2BE3A",
        "color-brand-visited": "#D2A6E8",

        # Text
        "color-foreground-primary": "#E8E2D6",
        "color-foreground-secondary": "#B0A898",
        "color-foreground-muted": "#8F887A",
        "color-foreground-border": "#6B6458",

        # Backgrounds
        "color-background-primary": "#14120F",
        "color-background-secondary": "#1B1814",
        "color-background-hover": "#26211Aff",
        "color-background-hover--transparent": "#26211A00",
        "color-background-border": "#332D24",
        "color-background-item": "#4A4236",

        # Highlights
        "color-highlight-on-target": "#3A3000",
        "color-highlighted-background": "#4A3A00",
        "color-inline-code-background": "#1F1B16",
        "color-guilabel-background": "#4A3A0080",
        "color-guilabel-border": "#6B520080",

        # Cards / admonitions
        "color-card-background": "#1B1814",
        "color-card-marginals-background": "#26211A",
        "color-admonition-background": "#1B1814",

        # Announcement banner
        "color-announcement-background": "#EDAF00",
        "color-announcement-text": "#14120F",
    },
}