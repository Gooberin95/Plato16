"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.page import index


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    dm400 = rx.asset("fonts/dm-sans-400.woff2")
    dm500 = rx.asset("fonts/dm-sans-500.woff2")
    dm600 = rx.asset("fonts/dm-sans-600.woff2")
    fr500 = rx.asset("fonts/fraunces-500.woff2")
    fr600 = rx.asset("fonts/fraunces-600.woff2")
    fr500i = rx.asset("fonts/fraunces-500-italic.woff2")
    return f"""
:root {{
  --site-photo: url("{photo}");
}}
@font-face {{
  font-family: "DM Sans";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("{dm400}") format("woff2");
}}
@font-face {{
  font-family: "DM Sans";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("{dm500}") format("woff2");
}}
@font-face {{
  font-family: "DM Sans";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{dm600}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("{fr500}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{fr600}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: italic;
  font-weight: 500;
  font-display: swap;
  src: url("{fr500i}") format("woff2");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#FBF6EE"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

app.add_page(
    index,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=(
        "Preview site for Cedarwharf Construction, a fictional Seattle general "
        "contractor. Remodels, additions, decks, and small commercial work."
    ),
)
