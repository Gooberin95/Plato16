"""Single scrolling page for the Cedarwharf preview."""

import reflex as rx

from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FACTS,
    FORM_NOTE,
    FOOTER_NOTE,
    GALLERY,
    HERO,
    NEIGHBORHOODS,
    PROJECT_TYPES,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
    TIMELINES,
)
from cedarwharf.keys import bind_keys
from cedarwharf.mode import STATIC

if STATIC:
    from cedarwharf.browser import (
        CLIENT_VARS,
        caption,
        close_lightbox,
        close_menu,
        count_label,
        gallery_index,
        gallery_next,
        gallery_prev,
        lightbox_open,
        menu_open,
        open_lightbox,
        quote_error,
        quote_submitted,
        quote_thanks,
        reset_quote,
        show_photo,
        submit_quote,
        toggle_menu,
    )
else:
    from cedarwharf.state import SiteState

    CLIENT_VARS = ()
    menu_open = SiteState.menu_open
    toggle_menu = SiteState.toggle_menu
    close_menu = SiteState.close_menu
    gallery_index = SiteState.gallery_index
    gallery_prev = SiteState.gallery_prev
    gallery_next = SiteState.gallery_next
    lightbox_open = SiteState.lightbox_open
    open_lightbox = SiteState.open_lightbox
    close_lightbox = SiteState.close_lightbox
    quote_submitted = SiteState.submitted
    quote_error = SiteState.error
    quote_thanks = SiteState.thanks
    reset_quote = SiteState.reset_quote
    submit_quote = SiteState.submit_quote
    show_photo = SiteState.show_photo
    caption = SiteState.gallery_caption
    count_label = SiteState.gallery_count


def _flag(state_value, client_var):
    return state_value if not STATIC else client_var.value


def _action(state_fn, client_fn):
    return state_fn if not STATIC else client_fn()


def _photo(photo: dict) -> str:
    return rx.asset(photo["file"])


def _jump(href: str):
    """Scroll to an on-page target, then close the slide-out menu.

    Updating the menu re-renders the link, which can cancel the browser's
    own hash navigation. Scrolling in the click handler runs first.
    """
    target = href[1:] if href.startswith("#") else ""
    events = []
    if target:
        events.append(
            rx.call_script(
                "(() => {"
                f"const id = {target!r};"
                "if (id === 'top') { window.scrollTo({top: 0, behavior: 'smooth'}); return; }"
                "const el = document.getElementById(id);"
                "if (el) el.scrollIntoView({behavior: 'smooth', block: 'start'});"
                "})()"
            )
        )
    events.append(_action(close_menu, close_menu))
    return events


def _chevron(points_left: bool) -> rx.Component:
    path = "M14.5 5.5 L8.5 12 L14.5 18.5" if points_left else "M9.5 5.5 L15.5 12 L9.5 18.5"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="1.7",
            stroke_linecap="round",
            stroke_linejoin="round",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _close_icon() -> rx.Component:
    return rx.el.svg(
        rx.el.path(
            d="M6 6 L18 18 M18 6 L6 18",
            fill="none",
            stroke="currentColor",
            stroke_width="1.7",
            stroke_linecap="round",
        ),
        view_box="0 0 24 24",
        width="18",
        height="18",
        aria_hidden="true",
    )


def _menu_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="drawer-link",
        on_click=_jump(href),
    )


def _footer_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="footer-link",
        on_click=_jump(href),
    )


def _intro(kicker: str, title: str, lede: str | None = None) -> rx.Component:
    children: list[rx.Component] = [
        rx.el.p(
            rx.el.span(class_name="kicker-mark", aria_hidden="true"),
            kicker,
            class_name="kicker",
        ),
        rx.el.h2(title, class_name="section-title"),
    ]
    if lede:
        children.append(rx.el.p(lede, class_name="lede"))
    return rx.el.div(*children, class_name="intro")


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req", aria_hidden="true"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req", aria_hidden="true"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value=""),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def header() -> rx.Component:
    opened = _flag(menu_open, menu_open)
    return rx.el.header(
        rx.el.a(
            rx.el.span(BUSINESS["short"], class_name="logo-name"),
            rx.el.span(BUSINESS["trade"], class_name="logo-trade"),
            href="#top",
            class_name="logo",
            on_click=_jump("#top"),
        ),
        rx.el.button(
            rx.el.span(class_name="burger-line"),
            rx.el.span(class_name="burger-line"),
            rx.el.span(class_name="burger-line"),
            type="button",
            id="nav-toggle",
            class_name="nav-toggle",
            aria_label=rx.cond(opened, "Close menu", "Open menu"),
            aria_expanded=opened,
            aria_controls="site-menu",
            on_click=_action(toggle_menu, toggle_menu),
        ),
        class_name="site-header",
        id="top",
    )


def drawer() -> rx.Component:
    opened = _flag(menu_open, menu_open)
    return rx.el.div(
        rx.el.button(
            type="button",
            class_name="drawer-backdrop",
            aria_label="Close menu",
            tab_index=-1,
            on_click=_action(close_menu, close_menu),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(BUSINESS["short"], class_name="drawer-name"),
                    rx.el.p(
                        f"{BUSINESS['trade']} · {BUSINESS['region']}",
                        class_name="drawer-trade",
                    ),
                    class_name="drawer-brand",
                ),
                rx.el.button(
                    _close_icon(),
                    type="button",
                    id="menu-close",
                    class_name="icon-btn",
                    aria_label="Close menu",
                    on_click=_action(close_menu, close_menu),
                ),
                class_name="drawer-top",
            ),
            rx.el.nav(
                _menu_link("Previous work", "#gallery"),
                _menu_link("About", "#about"),
                _menu_link("Jobs", "#work"),
                _menu_link("Reviews", "#reviews"),
                _menu_link("Service area", "#area"),
                _menu_link("Services", "#services"),
                _menu_link("Request a quote", "#quote"),
                id="site-menu",
                class_name="drawer-nav",
                aria_label="Page sections",
            ),
            rx.el.div(
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="drawer-phone",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="drawer-email",
                ),
                rx.el.p(BUSINESS["hours"], class_name="drawer-hours"),
                class_name="drawer-contact",
            ),
            class_name="drawer-panel",
            role="dialog",
            aria_modal="true",
            aria_label="Site menu",
        ),
        id="site-drawer",
        class_name=rx.cond(opened, "drawer is-open", "drawer"),
        aria_hidden=rx.cond(opened, "false", "true"),
    )


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                rx.el.span(class_name="kicker-mark", aria_hidden="true"),
                HERO["eyebrow"],
                class_name="kicker",
            ),
            rx.el.h1(
                rx.el.span(HERO["title_lead"], class_name="h1-line"),
                rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
            ),
            rx.el.p(HERO["sub"], class_name="hero-sub"),
            rx.el.p(
                f"{BUSINESS['region']} · {BUSINESS['hours']}",
                class_name="hero-meta",
            ),
            rx.el.div(
                rx.el.a(
                    "Request a quote",
                    href="#quote",
                    class_name="btn",
                    on_click=_jump("#quote"),
                ),
                rx.el.a(
                    f"Call {BUSINESS['phone_display']}",
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="text-link",
                ),
                class_name="hero-actions",
            ),
            class_name="hero-card",
        ),
        class_name="hero wrap",
        aria_label="Introduction",
    )


def _slide_index():
    return gallery_index if not STATIC else gallery_index.value


def _track() -> rx.Component:
    current = _slide_index()
    return rx.el.div(
        *[
            rx.el.img(
                src=_photo(photo),
                alt=photo["alt"],
                class_name="gal-slide",
                aria_hidden=rx.cond(current == index, "false", "true"),
            )
            for index, photo in enumerate(GALLERY)
        ],
        class_name="gal-track",
        style={"--slide": current},
    )


def gallery() -> rx.Component:
    current = _slide_index()
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    _track(),
                    rx.el.div(
                        rx.el.p(
                            rx.el.span(class_name="kicker-mark", aria_hidden="true"),
                            "Gallery",
                            class_name="kicker",
                        ),
                        rx.el.h2("Previous work", class_name="section-title"),
                        class_name="gal-scrim",
                    ),
                    rx.el.button(
                        type="button",
                        class_name="gal-open",
                        id="gallery-stage",
                        aria_label="Open larger photo",
                        on_click=_action(open_lightbox, open_lightbox),
                    ),
                    class_name="gal-viewport",
                ),
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="gallery-prev",
                    class_name="gal-arrow gal-prev",
                    aria_label="Previous photo",
                    on_click=_action(gallery_prev, gallery_prev),
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="gallery-next",
                    class_name="gal-arrow gal-next",
                    aria_label="Next photo",
                    on_click=_action(gallery_next, gallery_next),
                ),
                class_name="gal-frame",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        caption if not STATIC else caption(),
                        class_name="gal-caption",
                    ),
                    rx.el.p(
                        count_label if not STATIC else count_label(),
                        class_name="gal-count",
                    ),
                    class_name="gal-meta",
                ),
                rx.el.p(
                    "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
                    class_name="lede",
                ),
                rx.el.div(
                    *[
                        rx.el.button(
                            rx.el.img(src=_photo(photo), alt="", class_name="gal-thumb-img"),
                            type="button",
                            class_name=rx.cond(
                                current == index,
                                "gal-thumb is-on",
                                "gal-thumb",
                            ),
                            aria_label=photo["caption"],
                            aria_pressed=rx.cond(current == index, "true", "false"),
                            on_click=show_photo(index),
                        )
                        for index, photo in enumerate(GALLERY)
                    ],
                    class_name="gal-thumbs",
                    role="list",
                    aria_label="Choose a photo",
                ),
                class_name="gal-body",
            ),
            class_name="gal-card",
        ),
        id="gallery",
        class_name="gallery wrap",
        aria_label="Previous work",
    )


def about() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _intro(
                "About",
                "Why crews hire a lead like this",
            ),
            rx.el.div(
                *[
                    rx.el.article(
                        rx.el.h3(item["title"]),
                        rx.el.p(item["body"]),
                        class_name="reason",
                    )
                    for item in REASONS
                ],
                class_name="reason-grid",
            ),
            rx.el.p(
                "Put your Washington contractor registration and insurance carrier here.",
                class_name="fine",
            ),
            rx.el.ul(
                *[
                    rx.el.li(
                        rx.el.span(number, class_name="fact-num"),
                        rx.el.h3(title, class_name="fact-title"),
                        rx.el.p(body, class_name="fact-body"),
                    )
                    for number, title, body in FACTS
                ],
                class_name="fact-grid",
            ),
            rx.el.div(
                _intro(
                    "Featured work",
                    "Jobs in this tone",
                    "Sample projects for this preview, so you can see how a finished job would read. Swap in your own.",
                ),
                rx.el.div(
                    *[
                        rx.el.article(
                            rx.el.p(item["where"], class_name="project-where"),
                            rx.el.h3(item["title"]),
                            rx.el.p(item["body"]),
                            class_name="project-row",
                        )
                        for item in PROJECTS
                    ],
                    class_name="project-list",
                ),
                id="work",
                class_name="block",
            ),
            rx.el.div(
                _intro(
                    "Reviews",
                    "How the work gets described",
                    "Sample comments for this preview. They are not quotes from real customers.",
                ),
                rx.el.div(
                    *[
                        rx.el.figure(
                            rx.el.blockquote(rx.el.p(item["quote"])),
                            rx.el.figcaption(
                                rx.el.span(item["name"], class_name="review-name"),
                                rx.el.span(item["where"], class_name="review-where"),
                            ),
                            class_name="review",
                        )
                        for item in REVIEWS
                    ],
                    class_name="review-list",
                ),
                id="reviews",
                class_name="block",
            ),
            rx.el.div(
                _intro(
                    "Service area",
                    "Seattle and close-in",
                    "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods a short drive away. Farther out, ask.",
                ),
                rx.el.ul(
                    *[rx.el.li(name) for name in NEIGHBORHOODS],
                    class_name="places",
                ),
                id="area",
                class_name="block",
            ),
            class_name="wrap",
        ),
        id="about",
        class_name="about",
    )


def services() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _intro(
                "Services",
                "What we build",
                "Most of the work is houses. Some of it is a tenant space or a shop office. If it needs a permit and a crew, ask.",
            ),
            rx.el.p("Use the arrows to move through the list.", class_name="scroll-hint"),
            class_name="wrap services-intro",
        ),
        rx.el.div(
            rx.el.button(
                _chevron(True),
                type="button",
                id="service-prev",
                class_name="service-arrow",
                aria_label="Previous service",
            ),
            rx.el.div(
                rx.el.div(
                    *[
                        rx.el.article(
                            rx.el.span(f"{index:02d}", class_name="service-num"),
                            rx.el.h3(item["title"]),
                            rx.el.p(item["body"]),
                            class_name="service-card",
                        )
                        for index, item in enumerate(SERVICES, start=1)
                    ],
                    id="service-track",
                    class_name="service-track",
                ),
                id="service-viewport",
                class_name="service-viewport",
            ),
            rx.el.button(
                _chevron(False),
                type="button",
                id="service-next",
                class_name="service-arrow",
                aria_label="Next service",
            ),
            id="service-stage",
            class_name="service-stage wrap",
            role="region",
            aria_roledescription="carousel",
            aria_label="Services",
        ),
        id="services",
        class_name="services",
    )


def _quote_form() -> rx.Component:
    return rx.el.form(
        rx.cond(
            _flag(quote_error, quote_error) != "",
            rx.el.p(
                _flag(quote_error, quote_error),
                class_name="form-error",
                role="alert",
            ),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field(
                "Email",
                "email",
                type="email",
                auto_complete="email",
                max_length=120,
            ),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req", aria_hidden="true"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="5",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note"),
        rx.el.button(
            "Request a quote",
            class_name="btn btn-block",
            **(
                {"type": "submit"}
                if not STATIC
                else {"type": "button", "on_click": submit_quote()}
            ),
        ),
        id="quote-form",
        class_name="quote-form",
        no_validate=True,
        **({} if STATIC else {"on_submit": submit_quote}),
    )


def _confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.p("Request received", class_name="kicker"),
        rx.el.p(
            _flag(quote_thanks, quote_thanks),
            class_name="confirm-copy",
            role="status",
        ),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="text-btn",
            on_click=_action(reset_quote, reset_quote),
        ),
        class_name="confirm",
    )


def quote() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _intro(
                "Request a quote",
                "Tell us the job",
                "Share the neighborhood, the rough budget, and what you want done. A real site would put this in front of the estimator. This one stops on the page.",
            ),
            rx.el.div(
                rx.el.p("Contact", class_name="kicker contact-kicker"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="contact-phone",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="contact-email",
                ),
                rx.el.p(
                    BUSINESS["street"],
                    rx.el.br(),
                    BUSINESS["city_line"],
                    class_name="contact-address",
                ),
                rx.el.p(BUSINESS["hours"], class_name="contact-hours"),
                rx.el.p(
                    "Call if the job is already moving. The form is for everything else.",
                    class_name="lede lede-tight",
                ),
                class_name="quote-contact",
                id="contact",
            ),
            rx.cond(
                _flag(quote_submitted, quote_submitted),
                _confirmation(),
                _quote_form(),
            ),
            class_name="quote-card",
        ),
        id="quote",
        class_name="quote-section",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.p(BUSINESS["name"], class_name="footer-name"),
                rx.el.p(
                    "General contracting for Seattle houses and small commercial jobs.",
                    class_name="footer-blurb",
                ),
            ),
            rx.el.div(
                rx.el.p("Contact", class_name="footer-label"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="footer-link",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="footer-link",
                ),
                rx.el.p(
                    f"{BUSINESS['street']}, {BUSINESS['city_line']}",
                    class_name="footer-fine",
                ),
                rx.el.p(BUSINESS["hours"], class_name="footer-fine"),
            ),
            rx.el.div(
                rx.el.p("On this page", class_name="footer-label"),
                _footer_link("Previous work", "#gallery"),
                _footer_link("About", "#about"),
                _footer_link("Services", "#services"),
                _footer_link("Request a quote", "#quote"),
            ),
            class_name="footer-grid wrap",
        ),
        rx.el.p(FOOTER_NOTE, class_name="footer-note wrap"),
        class_name="site-footer",
    )


def _lightbox() -> rx.Component:
    label = caption if not STATIC else caption()
    count = count_label if not STATIC else count_label()
    return rx.cond(
        _flag(lightbox_open, lightbox_open),
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                tab_index=-1,
                on_click=_action(close_lightbox, close_lightbox),
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=_action(gallery_prev, gallery_prev),
                ),
                rx.el.figure(
                    rx.el.div(
                        _track(),
                        class_name="lb-viewport",
                        id="lightbox-stage",
                    ),
                    rx.el.figcaption(
                        rx.el.span(label),
                        rx.el.span(count, class_name="gal-count"),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=_action(gallery_next, gallery_next),
                ),
                rx.el.button(
                    _close_icon(),
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=_action(close_lightbox, close_lightbox),
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )


def index() -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            *CLIENT_VARS,
            bind_keys(),
            header(),
            rx.el.main(
                hero(),
                gallery(),
                about(),
                services(),
                quote(),
                id="main",
            ),
            footer(),
            _lightbox(),
            rx.el.a(
                "Request a Quote",
                href="#quote",
                id="quote-fab",
                class_name="quote-fab",
                on_click=_jump("#quote"),
            ),
            drawer(),
            class_name="page",
        ),
        class_name="shell",
    )
