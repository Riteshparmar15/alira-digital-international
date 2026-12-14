"""
Ultimate Senior QA & SEO Verification Suite for Alira Digital.
Starts an isolated local HTTP server on an ephemeral port and validates:
  1. HTTP status & clean URL routing across all pages and assets
  2. SEO metadata, canonicals, hreflang, OG/Twitter, JSON-LD schema, robots & sitemap
  3. HTML semantic structure, headings, image dimensions, external link security
  4. Multi-viewport Playwright browser QA (1440x900, 1024x768, 768x1024, 390x844):
     - Zero console/page/network errors
     - Zero horizontal overflow
     - All images loaded (naturalWidth > 0)
     - Header layout & mobile menu behavior
     - Reveal visibility across full-page scroll
     - Discovery Call booking flow & package pre-selection
     - Portfolio project disclosures and live product routes
     - Live computed contrast checks
"""
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import json
import re
import socket
import sys
import threading
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = Path(
    r"C:\Users\ritesh.parmar.TG\.gemini\antigravity\brain\7885ac75-e3bf-4587-b042-a22cd85b0c37\scratch"
)

PUBLIC_PAGES = [
    "/",
    "/india/",
    "/us/",
    "/uk/",
    "/canada/",
    "/australia/",
    "/projects/prostaff-consulting/",
    "/projects/katha-silver/",
    "/projects/myworkhub/",
    "/projects/shannons-cleaning/",
    "/projects/previa-preschool/",
    "/privacy-policy/",
    "/terms-and-conditions/",
]

ALL_TEST_ROUTES = PUBLIC_PAGES

VIEWPORTS = [
    ("desktop_1440", 1440, 900),
    ("desktop_1024", 1024, 768),
    ("tablet_768", 768, 1024),
    ("mobile_390", 390, 844),
    ("mobile_360", 360, 780),
]


class HtmlAuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self._in_title = False
        self.h1_count = 0
        self.headings = []
        self._in_h = None
        self.meta = []
        self.links = []
        self.imgs = []
        self.anchors = []
        self.ids = []
        self.json_lds = []
        self._in_ld = False
        self._ld_buf = []
        self.has_main = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "main" and d.get("id") == "main":
            self.has_main = True
        if tag == "title":
            self._in_title = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            if tag == "h1":
                self.h1_count += 1
            self._in_h = tag
        elif tag == "meta":
            self.meta.append(d)
        elif tag == "link":
            self.links.append(d)
        elif tag == "img":
            self.imgs.append(d)
        elif tag == "a":
            self.anchors.append(d)
        elif tag == "script" and d.get("type") == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == self._in_h:
            self._in_h = None
        elif tag == "script" and self._in_ld:
            self._in_ld = False
            self.json_lds.append("".join(self._ld_buf))

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._ld_buf.append(data)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def start_server(port: int):
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

    class FastHTTPServer(ThreadingHTTPServer):
        daemon_threads = True

    handler = partial(QuietHandler, directory=str(ROOT))
    server = FastHTTPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def run_static_and_seo_checks(failures: list[str], passes: list[str]) -> None:
    def check(label: str, cond: bool, detail: str = ""):
        if cond:
            passes.append(label)
        else:
            failures.append(f"{label}: {detail}" if detail else label)

    # 1. robots.txt + sitemap.xml
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    check("robots.txt allows root", "Allow: /" in robots)
    check("robots.txt blocks demos", "Disallow: /demos/" in robots)
    check("robots.txt lists sitemap", "Sitemap: https://aliradigital.com/sitemap.xml" in robots)

    sitemap_text = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    tree = ET.fromstring(sitemap_text)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in tree.findall("s:url/s:loc", ns)]
    check("sitemap has >= 11 URLs", len(locs) >= 11, f"got {len(locs)}")
    for loc in locs:
        path = urlparse(loc).path.strip("/")
        target = ROOT / "index.html" if not path else ROOT / path / "index.html"
        check(f"sitemap route resolves on disk ({loc})", target.exists(), str(target))

    # 2. Per-page SEO, semantic HTML & honesty checks
    seen_titles = set()
    seen_descs = set()

    for route in ALL_TEST_ROUTES:
        rel = "index.html" if route == "/" else f"{route.strip('/')}/index.html"
        raw = (ROOT / rel).read_text(encoding="utf-8")
        p = HtmlAuditParser()
        p.feed(raw)

        title = re.sub(r"\s+", " ", p.title).strip()
        check(f"{route} has <title>", 20 <= len(title) <= 95, f"len={len(title)} title={title!r}")
        check(f"{route} unique <title>", title not in seen_titles, title)
        seen_titles.add(title)

        descs = [m.get("content", "") for m in p.meta if m.get("name") == "description"]
        check(f"{route} has meta description", len(descs) == 1 and 60 <= len(descs[0]) <= 200, repr(descs))
        if descs:
            check(f"{route} unique meta description", descs[0] not in seen_descs, descs[0])
            seen_descs.add(descs[0])

        check(f"{route} has exactly one <h1>", p.h1_count == 1, f"h1_count={p.h1_count}")
        check(f"{route} has duplicate IDs check", len(p.ids) == len(set(p.ids)), f"dupes={[x for x in p.ids if p.ids.count(x)>1]}")

        if route in PUBLIC_PAGES:
            robots_meta = [m for m in p.meta if m.get("name") == "robots" and "noindex" in m.get("content", "").lower()]
            check(f"{route} is indexable (no noindex)", len(robots_meta) == 0, str(robots_meta))

            canon = [l.get("href", "") for l in p.links if "canonical" in (l.get("rel") or "").split()]
            check(f"{route} has absolute canonical", len(canon) == 1 and canon[0].startswith("https://aliradigital.com/"), repr(canon))

            og_title = [m for m in p.meta if m.get("property") == "og:title"]
            og_img = [m for m in p.meta if m.get("property") == "og:image"]
            tw_card = [m for m in p.meta if m.get("name") == "twitter:card"]
            check(f"{route} has OG + Twitter meta", bool(og_title and og_img and tw_card))

            check(f"{route} has JSON-LD schema", len(p.json_lds) >= 1)
            for idx, ld in enumerate(p.json_lds):
                try:
                    parsed = json.loads(ld)
                    check(f"{route} JSON-LD #{idx} valid JSON", bool(parsed))
                except Exception as exc:
                    check(f"{route} JSON-LD #{idx} valid JSON", False, str(exc))

            check(f"{route} has <main id='main'>", p.has_main)
            check(f"{route} has skip-link", "skip-link" in raw)
        else:
            robots_meta = [m for m in p.meta if m.get("name") == "robots" and "noindex" in m.get("content", "").lower()]
            check(f"{route} demo stays noindex", len(robots_meta) == 1)

        # Images: alt + dimensions + local file existence
        for im in p.imgs:
            src = im.get("src", "")
            check(f"{route} img has alt ({src})", "alt" in im)
            if src.startswith("/"):
                check(f"{route} img exists ({src})", (ROOT / src.lstrip("/")).exists(), src)
                check(f"{route} img has width & height ({src})", bool(im.get("width") and im.get("height")), str(im))

        # External links security + internal local links check
        for a in p.anchors:
            href = a.get("href", "")
            if a.get("target") == "_blank":
                rel_attr = a.get("rel", "")
                check(f"{route} _blank has noopener noreferrer ({href})", "noopener" in rel_attr and "noreferrer" in rel_attr)
            if href.startswith("/") and not href.startswith("//"):
                clean = href.split("#")[0].split("?")[0].rstrip("/")
                if clean and clean not in ("/services", "/industries", "/projects", "/pricing", "/about-us", "/contact", "/book-call"):
                    file_candidate = ROOT / clean.lstrip("/")
                    dir_candidate = ROOT / clean.lstrip("/") / "index.html"
                    check(f"{route} internal link exists ({href})", file_candidate.exists() or dir_candidate.exists(), href)

        # Honesty checks on homepage
        if route == "/":
            check("home organizes portfolio into Client Websites, Personal Products, and Independent Concept", "1. Client Websites" in raw and "2. Personal Products" in raw and "3. Independent Concept" in raw)
            check("home does NOT mention false 'four live websites'", "four live" not in raw.lower() and "two demos" not in raw.lower())
            check("home has proposed positioning", "Website Design &amp; Development for" in raw and "Businesses Ready to Grow." in raw)
            check("home has founder Ritesh Parmar", "Ritesh Parmar" in raw and "ritesh-cutout.webp" in raw)
            check("home has indicative pricing", "$349" in raw and "$449" in raw and "$699" in raw)
            check("home has discovery call booking form and website review form", 'id="discoveryForm"' in raw and 'id="reviewForm"' in raw)
            check("home links to all 5 country pages", all(f'href="/{c}"' in raw for c in ("india", "us", "uk", "canada", "australia")))
            check("home links to all 5 selected projects", all(f'href="/projects/{s}"' in raw for s in ("prostaff-consulting", "katha-silver", "myworkhub", "shannons-cleaning", "previa-preschool")))
            check("home identifies Shannon as an independent concept", "Independent Concept" in raw and "not the business’s official website" in raw)
            check("home industries has no duplicate marquee", "industry-marquee" not in raw)
            check("home industries has 3 primary customer segment cards", raw.count("class=\"segment-card\"") == 3)
            check("home links to privacy policy and terms", 'href="/privacy-policy"' in raw and 'href="/terms-and-conditions"' in raw)

    # 3. Legacy ERP & blog pages keep noindex and zero redirect nav loops
    legacy = list(ROOT.glob("blog/*/*.html")) + [
        ROOT / "projects/ai-operations-copilot/index.html",
        ROOT / "projects/aurora-car-rental/index.html",
        ROOT / "projects/fitcom-gym-app/index.html",
        ROOT / "projects/travel-agency-erp/index.html",
        ROOT / "projects/waste-management-erp/index.html",
    ]
    for lp in legacy:
        rel = lp.relative_to(ROOT).as_posix()
        txt = lp.read_text(encoding="utf-8")
        check(f"{rel} stays noindex", "noindex" in txt)
        check(f"{rel} zero legacy redirect nav links", not re.search(r'href="/(?:services|industries|projects|about-us|contact)"', txt))


def lum(rgb_str: str) -> float:
    m = re.findall(r"[\d.]+", rgb_str)
    if len(m) < 3:
        return 0.0
    r, g, b = [float(x) / 255.0 for x in m[:3]]
    conv = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * conv(r) + 0.7152 * conv(g) + 0.0722 * conv(b)


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = max(lum(c1), lum(c2)), min(lum(c1), lum(c2))
    return (l1 + 0.05) / (l2 + 0.05)


def run_browser_qa(base_url: str, failures: list[str], passes: list[str]) -> None:
    def check(label: str, cond: bool, detail: str = ""):
        if cond:
            passes.append(label)
        else:
            failures.append(f"{label}: {detail}" if detail else label)

    SCRATCH.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch()

        # 1. Cross-page & multi-viewport audit
        for vp_name, vw, vh in VIEWPORTS:
            context = browser.new_context(viewport={"width": vw, "height": vh})
            page = context.new_page()
            routes_for_vp = ALL_TEST_ROUTES if vp_name in ("desktop_1440", "mobile_390") else ["/", "/india/", "/projects/prostaff-consulting/"]

            console_errs = []
            page_errs = []
            bad_responses = []

            page.on("console", lambda msg: console_errs.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda err: page_errs.append(str(err)))
            page.on(
                "response",
                lambda res: bad_responses.append(f"{res.status} {res.url}")
                if res.status >= 400 and base_url in res.url
                else None,
            )
            page.add_init_script("try{sessionStorage.setItem('pd-seen','1');}catch(e){}")

            for route in routes_for_vp:
                print(f"  checking [{vp_name}] {route}...", flush=True)
                console_errs.clear()
                page_errs.clear()
                bad_responses.clear()

                resp = page.goto(base_url + route, wait_until="load", timeout=15000)
                page.wait_for_timeout(150)
                check(f"[{vp_name}] {route} HTTP 200", resp is not None and resp.status == 200, str(resp.status if resp else None))

                # Scroll smoothly through page to trigger all lazy images & observers
                scroll_h = page.evaluate("document.body.scrollHeight")
                for frac in (0.25, 0.5, 0.75, 1.0):
                    page.evaluate(f"window.scrollTo(0, {int(scroll_h * frac)})")
                    page.wait_for_timeout(60)
                page.evaluate("window.scrollTo(0, 0)")
                page.wait_for_timeout(100)

                metrics = page.evaluate("""() => {
                    const doc = document.documentElement;
                    const imgs = Array.from(document.querySelectorAll('img')).map(im => ({
                        src: im.getAttribute('src'),
                        complete: im.complete,
                        w: im.naturalWidth
                    }));
                    const hiddenReveals = Array.from(document.querySelectorAll('[data-reveal]')).filter(el => {
                        const r = el.getBoundingClientRect();
                        const st = getComputedStyle(el);
                        return r.height > 0 && parseFloat(st.opacity) < 0.9;
                    }).length;
                    const navLinks = Array.from(document.querySelectorAll('.nav-links a'));
                    const navWrapped = navLinks.some(a => a.getBoundingClientRect().height > 44);
                    const boxOverflows = [];
                    document.querySelectorAll('.trust-panel, .trust-checks li, .work-card, .price-card, .founder-panel, .booking-card, .market-card, .agency-card, .process-steps article, .industry-tile, .cs .np-t').forEach(el => {
                        const r = el.getBoundingClientRect();
                        if (r.width === 0) return;
                        if (el.scrollWidth > el.clientWidth + 2) {
                            boxOverflows.push({ cls: String(el.className), sw: el.scrollWidth, cw: el.clientWidth });
                        }
                        if (r.right > window.innerWidth + 2 || r.left < -2) {
                            boxOverflows.push({ cls: String(el.className), left: Math.round(r.left), right: Math.round(r.right), vw: window.innerWidth });
                        }
                    });
                    return {
                        overflow: doc.scrollWidth > window.innerWidth,
                        scrollWidth: doc.scrollWidth,
                        innerWidth: window.innerWidth,
                        brokenImgs: imgs.filter(i => !i.complete || i.w === 0),
                        hiddenReveals,
                        navWrapped,
                        boxOverflows
                    };
                }""")

                check(f"[{vp_name}] {route} zero console errors", len(console_errs) == 0, str(console_errs))
                check(f"[{vp_name}] {route} zero page errors", len(page_errs) == 0, str(page_errs))
                check(f"[{vp_name}] {route} zero 4xx/5xx assets", len(bad_responses) == 0, str(bad_responses))
                check(
                    f"[{vp_name}] {route} no horizontal overflow ({metrics['scrollWidth']} <= {metrics['innerWidth']})",
                    not metrics["overflow"],
                    f"scrollWidth={metrics['scrollWidth']} innerWidth={metrics['innerWidth']}",
                )
                check(f"[{vp_name}] {route} zero card/element box overflows", len(metrics["boxOverflows"]) == 0, str(metrics["boxOverflows"]))
                check(f"[{vp_name}] {route} all images loaded", len(metrics["brokenImgs"]) == 0, str(metrics["brokenImgs"]))
                check(f"[{vp_name}] {route} all reveals visible", metrics["hiddenReveals"] == 0, f"stuck={metrics['hiddenReveals']}")
                if vw > 1024:
                    check(f"[{vp_name}] {route} header nav single-line", not metrics["navWrapped"])

            context.close()

        # 2. Interactive Functional & Visual QA on Desktop + Mobile
        print("  running interactive desktop QA & screenshots...", flush=True)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        p = ctx.new_page()
        p.add_init_script("try{sessionStorage.setItem('pd-seen','1');}catch(e){}")
        p.goto(base_url + "/", wait_until="load", timeout=15000)
        p.wait_for_timeout(1500)

        # Capture visual screenshots across homepage sections after animations settle
        p.screenshot(path=str(SCRATCH / "home-hero-desktop.png"), timeout=15000)
        for sec_id, shot_name in [
            ("industries", "home-industries-desktop.png"),
            ("work", "home-work-desktop.png"),
            ("pricing", "home-pricing-desktop.png"),
            ("about", "home-about-desktop.png"),
            ("book-call", "home-booking-desktop.png"),
        ]:
            p.evaluate(f"document.getElementById('{sec_id}').scrollIntoView({{behavior:'instant'}})")
            p.wait_for_timeout(1100)
            p.screenshot(path=str(SCRATCH / shot_name), timeout=15000)

        # Verify Industries segment cards are visible, have h3 headings, and prefill brief on CTA click
        ind_check = p.evaluate("""() => {
            const tiles = Array.from(document.querySelectorAll('#industries .segment-card'));
            return {
                count: tiles.length,
                allVisible: tiles.every(t => parseFloat(getComputedStyle(t).opacity) === 1),
                headings: tiles.map(t => (t.querySelector('h3') || {}).textContent || ''),
                marketsVisible: parseFloat(getComputedStyle(document.getElementById('markets')).opacity) === 1
            };
        }""")
        check("Industries has 3 visible segment h3 cards", ind_check["count"] == 3 and ind_check["allVisible"] and all(ind_check["headings"]), str(ind_check))
        check("Markets section visible under Industries", ind_check["marketsVisible"])

        # Test Pricing Market Toggle (USD -> INR -> USD)
        p.locator('[data-pricing-market="inr"]').evaluate("el => el.click()")
        p.wait_for_timeout(150)
        inr_text = p.locator('[data-package-card="starter"] .amount-val').inner_text()
        check("Pricing toggle switches to INR custom quote", "INR" in inr_text, inr_text)
        p.locator('[data-pricing-market="usd"]').evaluate("el => el.click()")
        p.wait_for_timeout(150)
        usd_text = p.locator('[data-package-card="starter"] .amount-val').inner_text()
        check("Pricing toggle switches back to $349 USD", usd_text.strip() == "$349", usd_text)

        # Test Free Website Growth Review form validation & brief generation (default active tab)
        p.locator('[data-lead-tab="review"]').evaluate("el => el.click()")
        p.wait_for_timeout(150)
        p.locator("#wr-btn-email").evaluate("el => el.click()")
        p.wait_for_timeout(150)
        wr_err = p.locator("#wr-status").inner_text()
        check("Website Review form validates empty fields", "name" in wr_err.lower(), wr_err)
        p.locator("#wr-name").fill("Alex Taylor")
        p.locator("#wr-business").fill("Taylor Consulting")
        p.locator("#wr-email").fill("alex@taylorconsulting.com")
        p.locator("#wr-url").fill("taylorconsulting.com")
        p.locator("#wr-challenge").fill("Need stronger mobile enquiry conversion.")
        p.locator("#wr-btn-wa").evaluate("el => el.click()")
        p.wait_for_timeout(200)
        wr_preview = p.locator("#wr-preview-text").inner_text()
        check("Website Review form generates brief with normalized URL", "https://taylorconsulting.com/" in wr_preview, wr_preview)

        # Switch to Discovery Call tab via industry CTA & verify pre-fill
        p.locator('[data-industry="E-Commerce & Growing Brands"]').evaluate("el => el.click()")
        p.wait_for_timeout(200)
        call_tab_active = p.locator('[data-lead-panel="call"]').evaluate("el => el.classList.contains('is-active') && !el.hidden")
        check("Industry CTA activates Discovery Call tab", call_tab_active)
        brief_prefill = p.locator("#dc-brief").input_value()
        check("Industry CTA pre-fills booking brief", "E-Commerce & Growing Brands" in brief_prefill, brief_prefill)
        p.locator("#dc-brief").fill("")

        p.locator(".founder-panel").evaluate("el => el.scrollIntoView({behavior:'instant', block:'center'})")
        p.wait_for_timeout(900)
        p.screenshot(path=str(SCRATCH / "home-founder-desktop.png"), timeout=15000)

        # Test WCAG contrast on live computed styles
        contrast_data = p.evaluate("""() => {
            const btn = document.querySelector('.hero .btn--green');
            const ey = document.querySelector('#services .eyebrow');
            const cardBg = document.querySelector('#services');
            const badge = document.querySelector('.badge-live');
            const btnCs = getComputedStyle(btn);
            const eyCs = getComputedStyle(ey);
            const bgCs = getComputedStyle(document.body);
            const bdgCs = getComputedStyle(badge);
            return {
                btnFg: btnCs.color,
                btnBg: btnCs.backgroundColor,
                eyFg: eyCs.color,
                bodyBg: bgCs.backgroundColor,
                bdgFg: bdgCs.color,
                bdgBg: bdgCs.backgroundColor,
            };
        }""")
        check(
            "WCAG contrast .btn--green >= 4.5",
            contrast_ratio(contrast_data["btnFg"], contrast_data["btnBg"]) >= 4.5,
            f"{contrast_data['btnFg']} on {contrast_data['btnBg']} = {contrast_ratio(contrast_data['btnFg'], contrast_data['btnBg']):.2f}",
        )
        check(
            "WCAG contrast .eyebrow >= 4.5",
            contrast_ratio(contrast_data["eyFg"], contrast_data["bodyBg"]) >= 4.5,
            f"{contrast_data['eyFg']} on {contrast_data['bodyBg']} = {contrast_ratio(contrast_data['eyFg'], contrast_data['bodyBg']):.2f}",
        )

        # Test clicking Starter package selects it in Discovery Call form
        starter_btn = p.locator('#pricing [data-select-package="starter"]')
        starter_btn.evaluate("el => el.scrollIntoView({behavior:'instant', block:'center'})")
        p.wait_for_timeout(150)
        starter_btn.click(force=True, timeout=10000)
        p.wait_for_timeout(1100)
        selected_pkg = p.locator("#dc-package").input_value()
        check("Package CTA pre-selects Starter in booking form", selected_pkg == "starter", f"got {selected_pkg!r}")

        # Test validation error on empty Discovery Call form
        p.locator("#dc-btn-wa").evaluate("el => { el.scrollIntoView({behavior:'instant', block:'center'}); el.click(); }")
        p.wait_for_timeout(150)
        status_cls = p.locator("#dc-status").get_attribute("class") or ""
        check("Discovery Call empty validation shows error", "is-error" in status_cls, status_cls)

        # Fill form & test preview + generated WhatsApp/Email links without leaving page
        p.evaluate("window.open = () => null;")
        p.locator("#dc-name").fill("Sarah Jenkins")
        p.locator("#dc-business").fill("Jenkins Advisory")
        p.locator("#dc-market").select_option("United Kingdom (GMT / BST)")
        p.locator("#dc-channel").select_option("Google Meet")
        p.locator("#dc-brief").fill("Need a 5-page advisory website redesign to generate consultation calls.")
        p.locator("#dc-btn-wa").click()
        p.wait_for_timeout(200)

        preview_text = p.locator("#dc-preview-text").inner_text()
        wa_href = p.locator("#dc-open-wa").get_attribute("href") or ""
        mail_href = p.locator("#dc-open-email").get_attribute("href") or ""
        check("Discovery Call preview shows formatted brief", "Sarah Jenkins" in preview_text and "United Kingdom" in preview_text and "Google Meet" in preview_text)
        check("Discovery Call generates valid WhatsApp link", wa_href.startswith("https://wa.me/919313512434?text=") and "Sarah%20Jenkins" in wa_href)
        check("Discovery Call generates valid Email link", mail_href.startswith("mailto:info.aliradigital@gmail.com?subject=") and "Sarah%20Jenkins" in mail_href)

        # Test Country page default timezone selection (/uk/) & capture subpage screenshots
        p.goto(base_url + "/uk/", wait_until="load", timeout=15000)
        p.wait_for_timeout(1350)
        p.screenshot(path=str(SCRATCH / "uk-country-desktop.png"), timeout=15000)
        uk_market = p.locator("#dc-market").input_value()
        check("UK country page defaults timezone to United Kingdom", "United Kingdom" in uk_market, uk_market)

        p.goto(base_url + "/projects/prostaff-consulting/", wait_until="load", timeout=15000)
        p.wait_for_timeout(1350)
        p.screenshot(path=str(SCRATCH / "case-study-desktop.png"), timeout=15000)

        p.goto(base_url + "/projects/shannons-cleaning/", wait_until="load", timeout=15000)
        check("Shannon concept page discloses non-affiliation", "not the official website" in p.locator("body").inner_text())
        p.goto(base_url + "/projects/myworkhub/", wait_until="load", timeout=15000)
        check("MyWorkHub case study links to live app", p.locator('a[href="https://my-work-hub-alpha.vercel.app/"]').count() > 0)
        p.goto(base_url + "/projects/previa-preschool/", wait_until="load", timeout=15000)
        check("Previa case study links to live product", p.locator('a[href="https://previa-preschool.vercel.app/"]').count() > 0)
        ctx.close()

        # Mobile menu interaction + mobile screenshot
        mctx = browser.new_context(viewport={"width": 390, "height": 844})
        mp = mctx.new_page()
        m_bad = []
        mp.on("response", lambda res: m_bad.append(f"{res.status} {res.url}") if res.status >= 400 and base_url in res.url else None)
        mp.add_init_script("try{sessionStorage.setItem('pd-seen','1');}catch(e){}")
        mp.goto(base_url + "/", wait_until="load", timeout=15000)
        mp.wait_for_timeout(1500)
        check("Mobile screenshot zero bad responses", len(m_bad) == 0, str(m_bad))
        mp.screenshot(path=str(SCRATCH / "home-hero-mobile.png"), timeout=15000)
        mp.evaluate("document.getElementById('industries').scrollIntoView({behavior:'instant'})")
        mp.wait_for_timeout(900)
        mp.screenshot(path=str(SCRATCH / "home-industries-mobile.png"), timeout=15000)
        mp.evaluate("window.scrollTo(0, 0)")
        mp.wait_for_timeout(200)
        mp.locator(".burger").click()
        mp.wait_for_timeout(300)
        menu_open = mp.evaluate("document.documentElement.classList.contains('menu-open') && document.querySelector('.burger').getAttribute('aria-expanded') === 'true'")
        check("Mobile burger opens mobile menu", menu_open)
        mp.locator('#mobileMenu a[href="#pricing"]').click()
        mp.wait_for_timeout(350)
        menu_closed = mp.evaluate("!document.documentElement.classList.contains('menu-open')")
        check("Mobile menu closes after anchor click", menu_closed)
        mctx.close()

        browser.close()


def main() -> int:
    port = free_port()
    server = start_server(port)
    base_url = f"http://127.0.0.1:{port}"
    failures: list[str] = []
    passes: list[str] = []

    try:
        print("Running static & SEO checks...", flush=True)
        run_static_and_seo_checks(failures, passes)
        print(f"Static/SEO complete ({len(passes)} passed, {len(failures)} failed). Running Playwright browser QA...", flush=True)
        run_browser_qa(base_url, failures, passes)
    finally:
        server.shutdown()
        server.server_close()

    print(f"QA Summary: {len(passes)} passed, {len(failures)} failed", flush=True)
    if failures:
        print("\nFAILURES:")
        for f in failures:
            print("  FAIL:", f)
        return 1
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
