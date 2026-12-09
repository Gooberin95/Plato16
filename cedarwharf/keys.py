"""Keyboard, swipe, menu, and quote-button behavior. Runs in the browser."""

import reflex as rx
from reflex_base.utils.imports import ImportVar
from reflex_base.vars import VarData
from reflex_base.vars.base import Var

_EFFECT = """
useEffect(() => {
  if (window.__cedarwharfGallery) return undefined;
  window.__cedarwharfGallery = true;
  const bindSwipe = (id, prevId, nextId) => {
    const el = document.getElementById(id);
    if (!el || el.dataset.swipeBound) return;
    el.dataset.swipeBound = "1";
    let startX = null;
    el.addEventListener("touchstart", (event) => {
      startX = event.changedTouches[0].clientX;
    }, {passive: true});
    el.addEventListener("touchend", (event) => {
      if (startX == null) return;
      const delta = event.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(delta) < 48) return;
      el.dataset.suppressClick = "1";
      const target = document.getElementById(delta > 0 ? prevId : nextId);
      if (target) target.click();
    }, {passive: true});
    el.addEventListener("click", (event) => {
      if (el.dataset.suppressClick !== "1") return;
      event.preventDefault();
      event.stopPropagation();
      el.dataset.suppressClick = "0";
    }, true);
  };
  let wasOpen = false;
  let wasLightbox = false;
  const syncDrawer = () => {
    const drawer = document.getElementById("site-drawer");
    if (!drawer) return;
    const open = drawer.classList.contains("is-open");
    if (open) drawer.removeAttribute("inert");
    else drawer.setAttribute("inert", "");
    if (open && !wasOpen) {
      const close = document.getElementById("menu-close");
      if (close) close.focus();
    }
    if (!open && wasOpen) {
      const toggle = document.getElementById("nav-toggle");
      if (toggle) toggle.focus();
    }
    wasOpen = open;
  };
  const syncLightbox = () => {
    const open = !!document.getElementById("lightbox-close");
    if (open && !wasLightbox) {
      const close = document.getElementById("lightbox-close");
      if (close) close.focus();
    }
    if (!open && wasLightbox) {
      const stage = document.getElementById("gallery-stage");
      if (stage) stage.focus();
    }
    wasLightbox = open;
  };
  const arm = () => {
    bindSwipe("gallery-stage", "gallery-prev", "gallery-next");
    bindSwipe("lightbox-stage", "lightbox-prev", "lightbox-next");
    syncDrawer();
    syncLightbox();
  };
  const fab = document.getElementById("quote-fab");
  const quote = document.getElementById("quote");
  const gallery = document.getElementById("gallery");
  let io;
  let syncFab = () => {};
  if (fab && quote) {
    const hideFor = new Set();
    syncFab = () => {
      const galleryCovers = hideFor.has("gallery") && window.matchMedia("(max-width: 760px)").matches;
      fab.classList.toggle("is-hidden", hideFor.has("quote") || galleryCovers);
    };
    io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) hideFor.add(entry.target.id);
        else hideFor.delete(entry.target.id);
      });
      syncFab();
    }, {threshold: 0.12});
    io.observe(quote);
    if (gallery) io.observe(gallery);
    window.addEventListener("resize", syncFab);
  }
  const header = document.querySelector(".site-header");
  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("is-solid", window.scrollY > 12);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, {passive: true});
  arm();
  const onKey = (event) => {
    const lightboxClose = document.getElementById("lightbox-close");
    if (lightboxClose) {
      if (event.key === "Escape") {
        event.preventDefault();
        lightboxClose.click();
      }
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        const prev = document.getElementById("lightbox-prev");
        if (prev) prev.click();
      }
      if (event.key === "ArrowRight") {
        event.preventDefault();
        const next = document.getElementById("lightbox-next");
        if (next) next.click();
      }
      return;
    }
    if (event.key === "Escape") {
      const drawer = document.getElementById("site-drawer");
      if (drawer && drawer.classList.contains("is-open")) {
        event.preventDefault();
        const close = document.getElementById("menu-close");
        if (close) close.click();
      }
    }
  };
  document.addEventListener("keydown", onKey);
  const observer = new MutationObserver(arm);
  observer.observe(document.body, {childList: true, subtree: true, attributes: true, attributeFilter: ["class"]});
  return () => {
    document.removeEventListener("keydown", onKey);
    window.removeEventListener("scroll", onScroll);
    window.removeEventListener("resize", syncFab);
    observer.disconnect();
    if (io) io.disconnect();
    window.__cedarwharfGallery = false;
  };
}, [])
"""


def bind_keys() -> rx.Component:
    marker = Var(
        _js_expr="null",
        _var_data=VarData(
            hooks={_EFFECT: None},
            imports={"react": [ImportVar(tag="useEffect")]},
        ),
    )
    return rx.el.div(marker, hidden=True)
