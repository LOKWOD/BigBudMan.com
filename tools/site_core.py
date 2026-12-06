from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
import json
import re

SITE_NAME = "Big Bud Man"
DOMAIN = "https://bigbudman.com"
CONTACT_EMAIL = "contact@bigbudman.com"
OCM = "https://cannabis.ny.gov"
OCM_VERIFY = "https://cannabis.ny.gov/dispensary-location-verification"
FDA_PREGNANCY = "https://www.fda.gov/consumers/consumer-updates/what-you-should-know-about-using-cannabis-including-cbd-when-pregnant-or-breastfeeding"


@dataclass(frozen=True)
class Page:
    path: str
    title: str
    description: str
    category: str
    h1: str
    dek: str
    body: str
    updated: str = "August 17, 2026"
    read_time: str = "8 min read"
    kind: str = "article"
    published: str = "August 17, 2026"
    citations: tuple[str, ...] = ()


def icon(name: str) -> str:
    icons = {
        "search": '<circle cx="11" cy="11" r="7"></circle><path d="m20 20-4-4"></path>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"></path>',
        "arrow": '<path d="M5 12h14M14 7l5 5-5 5"></path>',
        "shield": '<path d="M12 3 5 6v5c0 4.6 2.8 7.8 7 10 4.2-2.2 7-5.4 7-10V6l-7-3Z"></path><path d="m9 12 2 2 4-5"></path>',
        "book": '<path d="M4 5.5A3.5 3.5 0 0 1 7.5 2H11v17H7.5A3.5 3.5 0 0 0 4 22V5.5ZM20 5.5A3.5 3.5 0 0 0 16.5 2H13v17h3.5A3.5 3.5 0 0 1 20 22V5.5Z"></path>',
        "leaf": '<path d="M20 4C11 4 5 8 5 15c0 3 2 5 5 5 7 0 10-7 10-16Z"></path><path d="M4 21c3-6 7-9 13-12"></path>',
        "scale": '<path d="M12 3v18M5 6h14M7 6l-4 7h8L7 6ZM17 6l-4 7h8l-4-7ZM8 21h8"></path>',
        "lock": '<rect x="5" y="10" width="14" height="11" rx="2"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3"></path>',
        "clock": '<circle cx="12" cy="12" r="9"></circle><path d="M12 7v6l4 2"></path>',
        "tag": '<path d="M20 13 13 20l-9-9V4h7l9 9Z"></path><circle cx="8" cy="8" r="1"></circle>',
        "map": '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3V6Z"></path><path d="M9 3v15M15 6v15"></path>',
        "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8Z"></path>',
        "copy": '<rect x="8" y="8" width="12" height="12" rx="2"></rect><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"></path>',
        "check": '<circle cx="12" cy="12" r="9"></circle><path d="m8 12 3 3 5-6"></path>',
        "alert": '<path d="m12 3 10 18H2L12 3Z"></path><path d="M12 9v5M12 18h.01"></path>',
        "spark": '<path d="m12 2 1.6 5.3L19 9l-5.4 1.7L12 16l-1.6-5.3L5 9l5.4-1.7L12 2Z"></path><path d="m19 15 .8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8L19 15Z"></path>',
        "gear": '<circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.9l.1.1-2.8 2.8-.1-.1a1.7 1.7 0 0 0-1.9-.3 1.7 1.7 0 0 0-1 1.6v.2h-4V21a1.7 1.7 0 0 0-1-1.6 1.7 1.7 0 0 0-1.9.3l-.1.1L4.2 17l.1-.1a1.7 1.7 0 0 0 .3-1.9A1.7 1.7 0 0 0 3 14H2.8v-4H3a1.7 1.7 0 0 0 1.6-1 1.7 1.7 0 0 0-.3-1.9L4.2 7 7 4.2l.1.1A1.7 1.7 0 0 0 9 4.6a1.7 1.7 0 0 0 1-1.6v-.2h4V3a1.7 1.7 0 0 0 1 1.6 1.7 1.7 0 0 0 1.9-.3l.1-.1L19.8 7l-.1.1a1.7 1.7 0 0 0-.3 1.9 1.7 1.7 0 0 0 1.6 1h.2v4H21a1.7 1.7 0 0 0-1.6 1Z"></path>',
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{icons.get(name, icons["leaf"])}</svg>'


def prefix_for(path: str) -> str:
    if path == "404.html":
        return "/"
    return "../" * (len(Path(path).parts) - 1)


def canonical_for(path: str) -> str:
    if path == "index.html":
        return f"{DOMAIN}/"
    if path.endswith("/index.html"):
        return f"{DOMAIN}/{path[:-10]}"
    return f"{DOMAIN}/{path}"


def local(prefix: str, route: str) -> str:
    return f"{prefix}{route.lstrip('/')}" if route != "/" else (prefix or "./")


def head(page: Page) -> str:
    canonical = canonical_for(page.path)
    modified = datetime.strptime(page.updated, "%B %d, %Y").strftime("%Y-%m-%d")
    published = datetime.strptime(page.published, "%B %d, %Y").strftime("%Y-%m-%d")
    headline = clean_text(page.h1)
    share_image = f"{DOMAIN}/assets/images/og-card.png"
    robots = "noindex,follow" if page.path in {"404.html", "thank-you/index.html"} else "index,follow,max-image-preview:large"
    organization_id = f"{DOMAIN}/#organization"
    website_id = f"{DOMAIN}/#website"
    webpage_id = f"{canonical}#webpage"
    article_id = f"{canonical}#article"
    breadcrumb_id = f"{canonical}#breadcrumb"
    organization = {
        "@type": "Organization",
        "@id": organization_id,
        "name": SITE_NAME,
        "url": f"{DOMAIN}/",
        "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/images/logo-full.webp", "width": 920, "height": 499},
    }
    if page.path in {"about/index.html", "editorial-policy/index.html"}:
        organization.update({
            "@type": ["Organization", "NewsMediaOrganization"],
            "publishingPrinciples": f"{DOMAIN}/editorial-policy/",
            "ethicsPolicy": f"{DOMAIN}/editorial-policy/",
            "correctionsPolicy": f"{DOMAIN}/editorial-policy/",
            "masthead": f"{DOMAIN}/about/",
            "ownershipFundingInfo": f"{DOMAIN}/about/#ownership",
        })
    website = {
        "@type": "WebSite",
        "@id": website_id,
        "name": SITE_NAME,
        "url": f"{DOMAIN}/",
        "publisher": {"@id": organization_id},
        "inLanguage": "en-US",
    }
    webpage = {
        "@type": "WebPage",
        "@id": webpage_id,
        "name": headline,
        "description": page.description,
        "url": canonical,
        "inLanguage": "en-US",
        "isPartOf": {"@id": website_id},
        "dateModified": modified,
        "breadcrumb": {"@id": breadcrumb_id},
    }
    section_labels = {
        "guides": ("Guides", f"{DOMAIN}/guides/"),
        "strains": ("Strains", f"{DOMAIN}/strains/"),
        "gear": ("Gear", f"{DOMAIN}/gear/"),
        "legal": ("50-state laws", f"{DOMAIN}/legal/"),
    }
    parts = Path(page.path).parts
    breadcrumb_items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"}
    ]
    if page.path != "index.html":
        section = section_labels.get(parts[0])
        is_section_hub = len(parts) == 2 and parts[1] == "index.html"
        if section and not is_section_hub:
            breadcrumb_items.append({
                "@type": "ListItem", "position": 2, "name": section[0], "item": section[1]
            })
        breadcrumb_items.append({
            "@type": "ListItem",
            "position": len(breadcrumb_items) + 1,
            "name": headline,
            "item": canonical,
        })
    breadcrumb = {
        "@type": "BreadcrumbList",
        "@id": breadcrumb_id,
        "itemListElement": breadcrumb_items,
    }
    graph = [organization, website, webpage, breadcrumb]
    article_meta = ""
    if page.kind == "article":
        webpage.update({"datePublished": published, "mainEntity": {"@id": article_id}})
        article = {
            "@type": "Article",
            "@id": article_id,
            "headline": headline,
            "name": headline,
            "description": page.description,
            "url": canonical,
            "inLanguage": "en-US",
            "isPartOf": {"@id": website_id},
            "datePublished": published,
            "dateModified": modified,
            "author": {"@id": organization_id, "name": f"{SITE_NAME} Editorial Team"},
            "publisher": {"@id": organization_id},
            "image": {"@type": "ImageObject", "url": share_image, "width": 1200, "height": 630},
            "mainEntityOfPage": {"@id": webpage_id},
        }
        if page.citations:
            article["citation"] = list(page.citations)
        graph.append(article)
        article_meta = f'''\n  <meta property="article:published_time" content="{published}">\n  <meta property="article:modified_time" content="{modified}">'''
    data = {
        "@context": "https://schema.org",
        "@graph": graph,
    }
    return f'''<!doctype html>
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script data-https-upgrade>if(location.protocol==="http:"){{location.replace("https://"+location.host+location.pathname+location.search+location.hash)}}</script>
  <title>{escape(page.title)}</title>
  <meta name="description" content="{escape(page.description, quote=True)}">
  <meta name="theme-color" content="#101712">
  <meta name="robots" content="{robots}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="{prefix_for(page.path)}assets/images/favicon.svg" type="image/svg+xml">
  <link rel="manifest" href="{prefix_for(page.path)}site.webmanifest">
  <link rel="alternate" type="application/atom+xml" title="Big Bud Man updates" href="{DOMAIN}/feed.xml">
  <link rel="stylesheet" href="{prefix_for(page.path)}assets/css/styles.css">
  <meta property="og:type" content="{'article' if page.kind == 'article' else 'website'}">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{escape(page.title, quote=True)}">
  <meta property="og:description" content="{escape(page.description, quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{share_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Big Bud Man — legal cannabis, without the haze">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(page.title, quote=True)}">
  <meta name="twitter:description" content="{escape(page.description, quote=True)}">
  <meta name="twitter:image" content="{share_image}">
  <meta name="twitter:image:alt" content="Big Bud Man — legal cannabis, without the haze">{article_meta}
  <script type="application/ld+json">{json.dumps(data, separators=(',', ':'))}</script>
</head>'''


def header(prefix: str, path: str) -> str:
    nav = [
        ("Start here", "start-here/"), ("Guides", "guides/"), ("Strains", "strains/"),
        ("Gear", "gear/"), ("Glossary", "guides/cannabis-terms-label-lab-glossary/"), ("50-state laws", "legal/"),
    ]
    if path == "guides/cannabis-terms-label-lab-glossary/index.html":
        current = "guides/cannabis-terms-label-lab-glossary/"
    elif path.startswith("guides/") or path == "responsible-use/index.html":
        current = "guides/"
    elif path.startswith("strains/"):
        current = "strains/"
    elif path.startswith("gear/"):
        current = "gear/"
    elif path.startswith("legal/"):
        current = "legal/"
    elif path == "start-here/index.html":
        current = "start-here/"
    else:
        current = ""
    links = "".join(
        f'<a href="{local(prefix, href)}"{' aria-current="page"' if href == current and path == f"{href}index.html" else ' aria-current="location"' if href == current else ''}>{label}</a>'
        for label, href in nav
    )
    brand_current = ' aria-current="page"' if path == "index.html" else ""
    about_current = ' aria-current="page"' if path == "about/index.html" else ""
    return f'''<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand brand--lockup" href="{local(prefix, '/')}"{brand_current}><img src="{prefix}assets/images/logo-full.webp" alt="Big Bud Man" width="920" height="499" loading="eager" fetchpriority="high" decoding="async"></a>
    <nav class="desktop-nav" aria-label="Primary">{links}</nav>
    <div class="header-actions">
      <button class="icon-button" type="button" data-search-open aria-label="Search the site">{icon('search')}</button>
      <button class="menu-button" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobile-nav" data-mobile-nav aria-label="Mobile navigation" hidden>{links}<a href="{prefix}about/"{about_current}>About</a></nav>
</header>'''


def footer(prefix: str, path: str) -> str:
    def footer_link(label: str, href: str) -> str:
        current = ' aria-current="page"' if path == f"{href}index.html" else ""
        return f'<a href="{prefix}{href}"{current}>{label}</a>'
    brand_current = ' aria-current="page"' if path == "index.html" else ""
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a class="brand brand--footer" href="{local(prefix, '/')}"{brand_current}><img src="{prefix}assets/images/logo-full.webp" alt="Big Bud Man" width="920" height="499" loading="lazy" decoding="async"></a>
      <p>Independent cannabis education for adults who prefer useful context over loud claims.</p>
      <p class="footer-note">Adults 21+ · No cannabis sold here · Educational, not medical or legal advice</p>
    </div>
    <div><h2>Learn</h2>{footer_link("Start here", "start-here/")}{footer_link("All guides", "guides/")}{footer_link("Cannabis glossary", "guides/cannabis-terms-label-lab-glossary/")}{footer_link("Responsible use", "responsible-use/")}{footer_link("Strain field notes", "strains/")}{footer_link("Publication updates", "updates/")}</div>
    <div><h2>Practical</h2>{footer_link("Gear", "gear/")}{footer_link("50-state law library", "legal/")}{footer_link("Verify a NY dispensary", "legal/shop-legal/")}{footer_link("Contact", "contact/")}</div>
    <div><h2>Fine print</h2>{footer_link("About", "about/")}{footer_link("Editorial policy", "editorial-policy/")}{footer_link("Affiliate disclosure", "affiliate-disclosure/")}{footer_link("Complete site index", "site-index/")}<a href="{prefix}feed.xml">Atom feed</a>{footer_link("Privacy", "privacy/")}{footer_link("Terms", "terms/")}</div>
  </div>
  <div class="container footer-bottom"><p>© <span data-year>2026</span> BigBudMan.com</p><p>Legal weed. Clear-headed guidance.</p></div>
</footer>'''


def age_gate(prefix: str) -> str:
    return f'''<section class="age-gate" data-age-gate hidden aria-label="Age confirmation">
  <div class="age-card" role="dialog" aria-modal="true" aria-labelledby="age-title">
    <img src="{prefix}assets/images/logo-full.webp" alt="Big Bud Man" width="920" height="499" loading="eager" fetchpriority="high" decoding="async">
    <p class="eyebrow">ADULTS ONLY</p><h2 id="age-title">Are you 21 or older?</h2>
    <p>Big Bud Man discusses legal adult-use cannabis. We do not sell cannabis.</p>
    <div class="age-actions"><button class="button button--primary" type="button" data-age-yes>Yes, enter</button><button class="button button--ghost" type="button" data-age-no>No, leave</button></div>
    <p class="micro">Your confirmation is stored only in this browser. It is not sent to us.</p>
  </div>
</section>'''


def search_dialog() -> str:
    return f'''<dialog class="search-dialog" data-search-dialog aria-labelledby="site-search-title" aria-describedby="site-search-help">
  <div class="search-head"><div><p class="eyebrow">LIBRARY SEARCH</p><h2 id="site-search-title">Find the useful page.</h2><p class="sr-only" id="site-search-help">Search the complete Big Bud Man library. Results update as you type.</p></div><button class="icon-button" type="button" data-search-close aria-label="Close search">×</button></div>
  <label class="search-field">{icon('search')}<span class="sr-only">Search</span><input type="search" data-search-input placeholder="Try: pre-roll, THCA, lung health…" autocomplete="off"></label>
  <div class="search-results" data-search-results aria-live="polite"><p class="search-empty">Start typing to search the complete Big Bud Man library.</p></div>
  <p class="search-tip">Press <kbd>/</kbd> anywhere to search.</p>
</dialog><div class="toast" data-toast role="status" aria-live="polite"></div>'''


def breadcrumbs(prefix: str, items: list[tuple[str, str | None]]) -> str:
    bits = [f'<a href="{local(prefix, '/')}">Home</a>', '<span aria-hidden="true">/</span>']
    for idx, (label, href) in enumerate(items):
        bits.append(f'<a href="{local(prefix, href)}">{escape(label)}</a>' if href else f'<span aria-current="page">{escape(label)}</span>')
        if idx < len(items) - 1:
            bits.append('<span aria-hidden="true">/</span>')
    return f'<nav class="container breadcrumbs" aria-label="Breadcrumb">{"".join(bits)}</nav>'


def breadcrumb_schema(page: Page, items: list[tuple[str, str | None]]) -> str:
    elements = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"}]
    for position, (label, href) in enumerate(items, start=2):
        item = {"@type": "ListItem", "position": position, "name": clean_text(label)}
        item["item"] = f"{DOMAIN}/{href.lstrip('/')}" if href else canonical_for(page.path)
        elements.append(item)
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": elements}
    return f'<script type="application/ld+json">{json.dumps(data, separators=(",", ":"))}</script>'


def _semantic_table_headers(document: str) -> str:
    """Add explicit row/column relationships to generated table headers."""
    def add_scope(section: str, scope: str) -> str:
        return re.sub(
            r'<th\b(?![^>]*\bscope\s*=)([^>]*)>',
            rf'<th scope="{scope}"\1>',
            section,
            flags=re.I,
        )

    def fix_table(match: re.Match[str]) -> str:
        table_html = match.group(0)
        table_html = re.sub(
            r'<thead\b[^>]*>.*?</thead>',
            lambda part: add_scope(part.group(0), "col"),
            table_html,
            flags=re.I | re.S,
        )
        table_html = re.sub(
            r'<tbody\b[^>]*>.*?</tbody>',
            lambda part: add_scope(part.group(0), "row"),
            table_html,
            flags=re.I | re.S,
        )
        return table_html

    return re.sub(r'<table\b[^>]*>.*?</table>', fix_table, document, flags=re.I | re.S)


def layout(page: Page, main: str, crumbs: list[tuple[str, str | None]] | None = None) -> str:
    prefix = prefix_for(page.path)
    crumb_html = breadcrumbs(prefix, crumbs) if crumbs else ""
    document = f'''{head(page)}
<body data-prefix="{prefix}">
{header(prefix, page.path)}
{crumb_html}
{main}
{footer(prefix, page.path)}
{age_gate(prefix)}
{search_dialog()}
<script src="{prefix}assets/js/app-20261129.js" defer></script>
</body>
</html>
'''
    return _semantic_table_headers(document)


def article_main(page: Page, takeaways: list[str], sections: list[tuple[str, str, str]], related: list[tuple[str, str, str]], notice: str = "") -> str:
    prefix = prefix_for(page.path)
    reviewed_iso = datetime.strptime(page.updated, "%B %d, %Y").strftime("%Y-%m-%d")
    published_iso = datetime.strptime(page.published, "%B %d, %Y").strftime("%Y-%m-%d")
    canonical = canonical_for(page.path)
    take = "".join(f"<li>{item}</li>" for item in takeaways)
    def accessible_section(sid: str, heading: str, content: str) -> str:
        # Mobile tables scroll horizontally. Making each one keyboard-focusable and
        # naming it from the section heading exposes that interaction without a
        # redundant generic caption. Some interactive comparison tables already
        # have a focusable scrolling wrapper; keep that as the single focus stop.
        def label_region(match: re.Match[str]) -> str:
            tag = match.group(0)
            additions = []
            if 'tabindex=' not in tag:
                additions.append('tabindex="0"')
            if 'role=' not in tag:
                additions.append('role="region"')
            if 'aria-labelledby=' not in tag:
                additions.append(f'aria-labelledby="{sid}"')
            return tag[:-1] + (" " + " ".join(additions) if additions else "") + ">"
        content = re.sub(r'<div\b(?=[^>]*\bclass=["\'][^"\']*\bcomparison-table\b)[^>]*>', label_region, content, flags=re.I)

        def label_table(match: re.Match[str]) -> str:
            tag = match.group(0)
            additions = []
            before = content[:match.start()]
            inside_focusable_region = before.rfind('<div class="comparison-table"') > before.rfind('</div>')
            if 'tabindex=' not in tag and not inside_focusable_region:
                additions.append('tabindex="0"')
            if 'aria-labelledby=' not in tag:
                additions.append(f'aria-labelledby="{sid}"')
            return tag[:-1] + (" " + " ".join(additions) if additions else "") + ">"
        content = re.sub(r"<table\b[^>]*>", label_table, content, flags=re.I)
        return f'<section><h2 id="{sid}">{heading}</h2>{content}</section>'
    section_html = "".join(accessible_section(sid, heading, content) for sid, heading, content in sections)
    mobile_toc = "".join(
        f'<a href="#{escape(sid, quote=True)}">{escape(clean_text(heading))}</a>'
        for sid, heading, _ in sections
    )
    related_html = "".join(
        f'<a class="related-card" href="{local(prefix, route)}"><p class="kicker">{escape(kicker)}</p><h3>{escape(title)}</h3>{icon("arrow")}</a>'
        for route, kicker, title in related
    )
    notice_html = f'<p class="source-note">{notice}</p>' if notice else ""
    return f'''<div class="reading-progress" data-reading-progress></div>
<main id="main-content">
  <header class="article-hero"><div class="container article-hero__inner">
    <p class="eyebrow">{escape(page.category)}</p><h1>{page.h1}</h1><p class="dek">{page.dek}</p>
    <div class="article-meta"><span>{icon('clock')} {escape(page.read_time)}</span><span>{icon('book')} First published <time datetime="{published_iso}">{escape(page.published)}</time></span><span>{icon('check')} Reviewed <time datetime="{reviewed_iso}">{escape(page.updated)}</time></span><span class="pill">Adults 21+</span></div>
  </div></header>
  <div class="container article-shell">
    <aside class="article-rail"><div class="rail-card"><p class="eyebrow">ON THIS PAGE</p><nav data-toc></nav></div><div class="article-actions"><button class="share-button" type="button" data-copy-link>{icon('copy')} Copy article link</button><button class="share-button" type="button" data-copy-citation data-citation-title="{escape(page.title.rsplit(' | Big Bud Man', 1)[0], quote=True)}" data-citation-reviewed="{escape(page.updated, quote=True)}">{icon('book')} Copy citation</button><button class="share-button" type="button" data-print-article>{icon('book')} Print or save PDF</button></div></aside>
    <article class="prose" data-article>
      <p class="print-provenance">Big Bud Man · First published <time datetime="{published_iso}">{escape(page.published)}</time> · Reviewed <time datetime="{reviewed_iso}">{escape(page.updated)}</time> · <a href="{canonical}">{canonical}</a></p>
      <details class="mobile-toc"><summary>Jump to a section</summary><nav aria-label="On this page" data-mobile-toc>{mobile_toc}</nav></details>
      {notice_html}
      <div class="takeaways"><p class="eyebrow">THE USEFUL PART</p><h2>Keep these in your head.</h2><ul>{take}</ul></div>
      {section_html}
      <div class="article-end"><span>{icon('shield')}</span><p><b>Big Bud Man standard:</b> know the source, read the batch, protect kids and pets, and never drive impaired.</p></div>
      <section class="related-section"><div class="section-head"><p class="eyebrow">KEEP READING</p><h2>Related clear-headed guides</h2></div><div class="related-grid">{related_html}</div></section>
    </article>
  </div>
</main>'''


def render_article(page: Page, takeaways: list[str], sections: list[tuple[str, str, str]], related: list[tuple[str, str, str]], crumbs: list[tuple[str, str | None]], notice: str = "") -> str:
    # Machine-readable citations must be an exact reflection of the official
    # sources a reader can inspect. Never introduce invisible schema-only
    # sources or treat incidental external links as evidence.
    citations: list[str] = []
    for _section_id, _section_title, section_html in sections:
        for block in re.findall(r'<div class="official-links"[^>]*>(.*?)</div>', section_html, re.I | re.S):
            for url in re.findall(r'<a[^>]+href="(https?://[^"]+)"', block, re.I):
                if url not in citations:
                    citations.append(url)
    page = replace(page, citations=tuple(citations))
    return layout(page, article_main(page, takeaways, sections, related, notice), crumbs)


def render_standard(page: Page, body: str, crumbs: list[tuple[str, str | None]]) -> str:
    main = f'''<main id="main-content"><header class="standard-hero"><div class="container"><p class="eyebrow">{escape(page.category)}</p><h1>{page.h1}</h1><p>{page.dek}</p></div></header><div class="container standard-shell"><article class="prose prose--standard">{body}</article></div></main>'''
    return layout(page, main, crumbs)


def write_text(root: Path, path: str, content: str) -> None:
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def _image_dimensions(path: Path) -> tuple[int, int] | None:
    raw = path.read_bytes()
    if raw.startswith(b"\x89PNG\r\n\x1a\n") and len(raw) >= 24:
        return int.from_bytes(raw[16:20], "big"), int.from_bytes(raw[20:24], "big")
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        offset = 12
        while offset + 8 <= len(raw):
            kind = raw[offset:offset + 4]
            size = int.from_bytes(raw[offset + 4:offset + 8], "little")
            data = raw[offset + 8:offset + 8 + size]
            if kind == b"VP8X" and len(data) >= 10:
                return int.from_bytes(data[4:7], "little") + 1, int.from_bytes(data[7:10], "little") + 1
            if kind == b"VP8 " and len(data) >= 10 and data[3:6] == b"\x9d\x01\x2a":
                return int.from_bytes(data[6:8], "little") & 0x3fff, int.from_bytes(data[8:10], "little") & 0x3fff
            if kind == b"VP8L" and len(data) >= 5 and data[0] == 0x2f:
                bits = int.from_bytes(data[1:5], "little")
                return (bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1
            offset += 8 + size + (size % 2)
    if path.suffix.lower() == ".svg":
        text = raw.decode("utf-8", errors="ignore")[:2048]
        viewbox = re.search(r'viewBox=["\']\s*[-.\d]+\s+[-.\d]+\s+([.\d]+)\s+([.\d]+)', text)
        if viewbox:
            return round(float(viewbox.group(1))), round(float(viewbox.group(2)))
        width = re.search(r'\bwidth=["\']([.\d]+)', text)
        height = re.search(r'\bheight=["\']([.\d]+)', text)
        if width and height:
            return round(float(width.group(1))), round(float(height.group(1)))
    return None


def optimize_images(root: Path, page_path: str, html: str) -> str:
    """Add dependency-free image sizing and safe loading hints to generated pages."""
    root = root.resolve()

    def enhance(match: re.Match[str]) -> str:
        tag = match.group(0)
        src_match = re.search(r'\bsrc=["\']([^"\']+)', tag)
        if not src_match:
            return tag
        src = urlsplit(src_match.group(1)).path
        if not src or src.startswith("/"):
            image_path = root / src.lstrip("/")
        else:
            image_path = (root / Path(page_path).parent / src).resolve()
        try:
            image_path.relative_to(root)
        except ValueError:
            return tag
        additions = []
        if not re.search(r'\bwidth=["\']', tag) or not re.search(r'\bheight=["\']', tag):
            if image_path.exists() and (dims := _image_dimensions(image_path)):
                if not re.search(r'\bwidth=["\']', tag): additions.append(f'width="{dims[0]}"')
                if not re.search(r'\bheight=["\']', tag): additions.append(f'height="{dims[1]}"')
        if not re.search(r'\bdecoding=["\']', tag):
            additions.append('decoding="async"')
        filename = image_path.name
        if filename == "hero-bud-v2.webp":
            if not re.search(r'\bloading=["\']', tag): additions.append('loading="eager"')
            if not re.search(r'\bfetchpriority=["\']', tag): additions.append('fetchpriority="high"')
        elif filename != "logo-full.webp" and not re.search(r'\bloading=["\']', tag):
            additions.append('loading="lazy"')
        return tag[:-1].rstrip() + (" " + " ".join(additions) if additions else "") + ">"

    return re.sub(r"<img\b[^>]*>", enhance, html, flags=re.I)


def clean_text(value: str) -> str:
    text = re.sub(r"<[^>]+>", " ", value).replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", text).strip()


SVG_ASSETS = {
"logo-mark.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Big Bud Man"><defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#b9ff4b"/><stop offset="1" stop-color="#78c934"/></linearGradient></defs><rect x="1" y="1" width="62" height="62" rx="17" fill="#101712" stroke="url(#edge)" stroke-width="2"/><path fill="#fffdf7" d="M16 12h15c10 0 16 4 16 11 0 4-2 7-6 9 5 1 8 5 8 9 0 8-6 12-17 12H16V12Zm10 8v9h5c4 0 6-2 6-5s-2-4-6-4h-5Zm0 16v9h6c5 0 7-1 7-5 0-3-2-4-7-4h-6Z"/><path d="M11 13v38" stroke="#b9ff4b" stroke-width="4" stroke-linecap="round"/><path d="M39 52h12" stroke="#ffbd59" stroke-width="4" stroke-linecap="round"/></svg>''',
"favicon.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="1" y="1" width="62" height="62" rx="17" fill="#101712" stroke="#b9ff4b" stroke-width="2"/><path fill="#b9ff4b" d="M17 12h15c10 0 16 4 16 11 0 4-2 7-6 9 5 1 8 5 8 9 0 8-6 12-17 12H17V12Zm10 8v9h5c4 0 6-2 6-5s-2-4-6-4h-5Zm0 16v9h6c5 0 7-1 7-5 0-3-2-4-7-4h-6Z"/><path d="M40 52h11" stroke="#ffbd59" stroke-width="4" stroke-linecap="round"/></svg>''',
"hero-bud.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 620"><defs><radialGradient id="g"><stop stop-color="#d8ff8f"/><stop offset="1" stop-color="#579522"/></radialGradient></defs><circle cx="310" cy="310" r="250" fill="none" stroke="#b9ff4b" stroke-opacity=".25"/><circle cx="310" cy="310" r="184" fill="none" stroke="#fff" stroke-opacity=".12"/><g fill="url(#g)" stroke="#101712" stroke-width="8"><ellipse cx="310" cy="155" rx="82" ry="110"/><ellipse cx="215" cy="245" rx="88" ry="115" transform="rotate(-35 215 245)"/><ellipse cx="405" cy="245" rx="88" ry="115" transform="rotate(35 405 245)"/><ellipse cx="235" cy="375" rx="100" ry="125" transform="rotate(25 235 375)"/><ellipse cx="385" cy="375" rx="100" ry="125" transform="rotate(-25 385 375)"/><ellipse cx="310" cy="455" rx="92" ry="118"/></g><g fill="#ffbd59"><circle cx="280" cy="160" r="9"/><circle cx="360" cy="238" r="8"/><circle cx="220" cy="330" r="8"/><circle cx="340" cy="410" r="9"/></g></svg>''',
"guide-chemistry.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 420"><rect width="500" height="420" rx="28" fill="#b9ff4b"/><g fill="none" stroke="#101712" stroke-width="8"><path d="M170 75v104l-75 128c-17 30 4 68 39 68h232c35 0 56-38 39-68l-75-128V75"/><path d="M135 75h230M130 280h240"/><circle cx="210" cy="260" r="12"/><circle cx="282" cy="322" r="16"/><circle cx="325" cy="250" r="9"/></g></svg>''',
"edible-clock.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 420"><rect width="500" height="420" rx="28" fill="#ffbd59"/><circle cx="250" cy="210" r="142" fill="#fffdf7" stroke="#101712" stroke-width="9"/><path d="M250 114v106l78 45" fill="none" stroke="#101712" stroke-width="13" stroke-linecap="round"/><g fill="#101712"><circle cx="250" cy="82" r="8"/><circle cx="378" cy="210" r="8"/><circle cx="250" cy="338" r="8"/><circle cx="122" cy="210" r="8"/></g></svg>''',
"new-york.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 430"><path fill="#fffdf7" stroke="#101712" stroke-width="8" d="M43 224 99 91l142 28 73-49 70 32 43-22 51 82 99 57-20 73-67 21-21 67-115-15-48 25-81-47-85 6-31-58-66-67Z"/><circle cx="312" cy="230" r="16" fill="#b9ff4b" stroke="#101712" stroke-width="7"/><path d="m312 246 2 62" stroke="#101712" stroke-width="7"/></svg>''',
"grinder.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 420"><rect width="500" height="420" rx="28" fill="#b9ff4b"/><g fill="#fffdf7" stroke="#101712" stroke-width="9"><ellipse cx="250" cy="135" rx="145" ry="65"/><path d="M105 135v72c0 36 65 65 145 65s145-29 145-65v-72"/><path d="M120 242v55c0 39 58 70 130 70s130-31 130-70v-55"/></g><path d="m195 125 30 25 25-35 25 35 30-25" fill="none" stroke="#101712" stroke-width="10"/></svg>''',
"lockbox.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 420"><rect width="500" height="420" rx="28" fill="#73baff"/><rect x="93" y="142" width="314" height="213" rx="25" fill="#fffdf7" stroke="#101712" stroke-width="10"/><path d="M164 142V99c0-47 38-85 86-85s86 38 86 85v43" fill="none" stroke="#101712" stroke-width="14"/><circle cx="250" cy="237" r="35" fill="#b9ff4b" stroke="#101712" stroke-width="9"/><path d="M250 272v37" stroke="#101712" stroke-width="12"/></svg>''',
"strain-blue.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420"><circle cx="210" cy="210" r="180" fill="#73baff"/><path fill="#f3efe4" stroke="#101712" stroke-width="7" d="M210 55c-3 52-33 80-77 104 31 2 55 13 72 35-48 8-83 34-105 79 42-14 78-10 106 14l4 81 8-81c29-24 64-28 106-14-22-45-57-71-105-79 17-22 41-33 72-35-44-24-74-52-81-104Z"/></svg>''',
"strain-green.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420"><circle cx="210" cy="210" r="180" fill="#b9ff4b"/><path fill="#fffdf7" stroke="#101712" stroke-width="7" d="M210 55c-3 52-33 80-77 104 31 2 55 13 72 35-48 8-83 34-105 79 42-14 78-10 106 14l4 81 8-81c29-24 64-28 106-14-22-45-57-71-105-79 17-22 41-33 72-35-44-24-74-52-81-104Z"/></svg>''',
"strain-violet.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420"><circle cx="210" cy="210" r="180" fill="#ac8cff"/><path fill="#fffdf7" stroke="#101712" stroke-width="7" d="M210 55c-3 52-33 80-77 104 31 2 55 13 72 35-48 8-83 34-105 79 42-14 78-10 106 14l4 81 8-81c29-24 64-28 106-14-22-45-57-71-105-79 17-22 41-33 72-35-44-24-74-52-81-104Z"/></svg>''',
"strain-yellow.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420"><circle cx="210" cy="210" r="180" fill="#ffbd59"/><path fill="#fffdf7" stroke="#101712" stroke-width="7" d="M210 55c-3 52-33 80-77 104 31 2 55 13 72 35-48 8-83 34-105 79 42-14 78-10 106 14l4 81 8-81c29-24 64-28 106-14-22-45-57-71-105-79 17-22 41-33 72-35-44-24-74-52-81-104Z"/></svg>''',
}


def write_svg_assets(root: Path) -> None:
    folder = root / "assets" / "images"
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in SVG_ASSETS.items():
        (folder / name).write_text(data, encoding="utf-8")
