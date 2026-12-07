"""
Generates SEO-ready, WCAG-compliant case study and country-specific landing pages
sharing the unified Alira Digital design system and navigation.
"""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://aliradigital.com"


def org_graph(extra_nodes: list[dict]) -> str:
    org = {
        "@type": ["Organization", "ProfessionalService"],
        "@id": f"{ORIGIN}/#org",
        "name": "Alira Digital",
        "alternateName": "Alira Digital Solutions",
        "legalName": "Alira Digital",
        "foundingDate": "2024",
        "url": f"{ORIGIN}/",
        "logo": f"{ORIGIN}/assets/img/alira-pro-1-dark.svg",
        "sameAs": [
            "https://www.facebook.com/AliraDigital",
            "https://www.linkedin.com/in/ritesh-parmar-13ab7a23a/",
        ],
        "description": "Alira Digital designs and develops conversion-focused websites for service businesses, professional firms, and growing brands across India and international markets.",
        "slogan": "Websites Built to Generate Business.",
        "telephone": "+91 9313512434",
        "email": "info.aliradigital@gmail.com",
        "priceRange": "Starting from $249 USD",
        "founder": {
            "@type": "Person",
            "@id": f"{ORIGIN}/#ritesh",
            "name": "Ritesh Parmar",
            "jobTitle": "Founder & Technical Director",
            "sameAs": "https://www.linkedin.com/in/ritesh-parmar-13ab7a23a/",
        },
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Vadodara",
            "addressLocality": "Vadodara",
            "addressRegion": "Gujarat",
            "postalCode": "390007",
            "addressCountry": "IN",
        },
        "areaServed": [
            {"@type": "Country", "name": "India"},
            {"@type": "Country", "name": "United States"},
            {"@type": "Country", "name": "United Kingdom"},
            {"@type": "Country", "name": "Canada"},
            {"@type": "Country", "name": "Australia"},
        ],
    }
    website = {
        "@type": "WebSite",
        "@id": f"{ORIGIN}/#website",
        "url": f"{ORIGIN}/",
        "name": "Alira Digital",
        "inLanguage": "en",
        "publisher": {"@id": f"{ORIGIN}/#org"},
    }
    payload = {"@context": "https://schema.org", "@graph": [org, website, *extra_nodes]}
    return json.dumps(payload, ensure_ascii=False)


def render_shell(
    *,
    rel_path: str,
    title: str,
    description: str,
    og_type: str = "website",
    og_image: str = f"{ORIGIN}/assets/img/alira-mockup.jpg",
    og_image_alt: str = "Alira Digital — Websites Built to Generate Business",
    hreflang_links: list[tuple[str, str]] | None = None,
    schema_nodes: list[dict],
    body_html: str,
    include_booking_js: bool = False,
) -> str:
    canonical = f"{ORIGIN}/{rel_path.strip('/')}" if rel_path != "/" else f"{ORIGIN}/"
    alternates = hreflang_links or [("en", canonical), ("x-default", canonical)]
    alt_tags = "\n  ".join(
        f'<link rel="alternate" hreflang="{html.escape(code)}" href="{html.escape(href)}">'
        for code, href in alternates
    )
    booking_script = (
        '\n  <script src="/assets/js/booking-flow.js?v=2" defer></script>'
        if include_booking_js
        else ""
    )
    img_type = "image/jpeg" if og_image.endswith(".jpg") else "image/webp"

    return f"""<!doctype html>
<html lang="en">

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <script>(function () {{ var r = document.documentElement; r.classList.add('js'); try {{ if (sessionStorage.getItem('pd-seen')) r.classList.add('no-loader'); var t = sessionStorage.getItem('pd-trans'); if (t) {{ r.classList.add('is-entering'); window.__pdTrans = t; sessionStorage.removeItem('pd-trans'); }} }} catch (e) {{}} }})()</script>
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  {alt_tags}
  <meta name="author" content="Alira Digital">
  <meta property="og:type" content="{html.escape(og_type)}">
  <meta property="og:site_name" content="Alira Digital">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{html.escape(og_image)}">
  <meta property="og:image:type" content="{img_type}">
  <meta property="og:image:alt" content="{html.escape(og_image_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{html.escape(og_image)}">
  <meta name="twitter:image:alt" content="{html.escape(og_image_alt)}">
  <script type="application/ld+json">{org_graph(schema_nodes)}</script>
  <meta name="theme-color" content="#F2F3F7">
  <link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg?v=2">
  <link rel="icon" href="/favicon.ico?v=2" sizes="48x48">
  <link rel="icon" href="/assets/img/favicon-32x32.png?v=2" type="image/png" sizes="32x32">
  <link rel="icon" href="/assets/img/favicon-192.png?v=2" type="image/png" sizes="192x192">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
  <link rel="preload" as="style" href="/build/assets/app-BTeufEwW.css">
  <link rel="modulepreload" as="script" href="/build/assets/app-BNHGzqmf.js?v=reveal-fix-1">
  <link rel="stylesheet" href="/build/assets/app-BTeufEwW.css">
  <script type="module" src="/build/assets/app-BNHGzqmf.js?v=reveal-fix-1"></script>
  <link rel="preload" as="style" href="/assets/fonts/fonts.css">
  <link rel="stylesheet" href="/assets/fonts/fonts.css">
  <link rel="stylesheet" href="/assets/css/design-tokens.css">
  <link rel="stylesheet" href="/assets/css/brand-system.css?v=8">
  <link rel="stylesheet" href="/assets/css/home-agency.css?v=25">
  <link rel="stylesheet" href="/assets/css/pages-extension.css?v=3">
  <script src="/local-demo.js?v=9" defer></script>{booking_script}
</head>

<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <div class="loader" aria-hidden="true">
    <canvas class="ld-cv"></canvas>
    <div class="ld-ui">
      <div class="ld-top"><span>Alira Digital</span><span>Website Design &amp; Development</span><span class="ld-hide-s">India · International</span></div>
      <div class="ld-bottom">
        <div class="ld-count"><span class="ld-num">000</span><small>%</small></div>
        <div class="ld-status"><i></i><span class="ld-msg">Preparing your experience</span></div>
      </div>
      <div class="ld-line"><i></i></div>
    </div>
  </div>
  <div class="transition" aria-hidden="true"></div>

  <header class="site-header">
    <nav class="nav" aria-label="Main">
      <a class="logo" href="/" aria-label="Alira Digital home"><img class="logo-brand" src="/assets/img/alira-pro-1-dark.svg" alt="Alira Digital" width="200" height="48" style="height:34px;width:auto;display:block;margin:0"></a>
      <ul class="nav-links">
        <li><a href="/#services">Services</a></li>
        <li><a href="/#industries">Industries</a></li>
        <li><a href="/#work">Work</a></li>
        <li><a href="/#pricing">Pricing</a></li>
        <li><a href="/#about">About</a></li>
      </ul>
      <a class="btn btn--green" href="/#book-call" data-magnetic>Book a Call <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
      <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span></button>
    </nav>
  </header>

  <div class="mobile-menu" id="mobileMenu" data-lenis-prevent>
    <ul>
      <li><a class="mm-link" href="/"><small>01</small>Home</a></li>
      <li><a class="mm-link" href="/#services"><small>02</small>Services</a></li>
      <li><a class="mm-link" href="/#industries"><small>03</small>Industries</a></li>
      <li><a class="mm-link" href="/#work"><small>04</small>Work</a></li>
      <li><a class="mm-link" href="/#pricing"><small>05</small>Pricing</a></li>
      <li><a class="mm-link" href="/#about"><small>06</small>About</a></li>
      <li><a class="mm-link" href="/#book-call"><small>07</small>Book a Call</a></li>
    </ul>
    <div class="mm-foot">
      <span>Alira Digital · India + International</span>
      <a href="tel:+919313512434">+91 9313512434</a>
      <a href="mailto:info.aliradigital@gmail.com">info.aliradigital@gmail.com</a>
      <div class="foot-social"><a class="fs-wa" href="https://wa.me/919313512434" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.3 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg></a></div>
    </div>
  </div>

  <main id="main">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="dark-dots"></div>
    <svg class="foot-mark" viewBox="22 14 222 284" aria-hidden="true">
      <path d="M219.94 125.04A107 107 0 1 1 153.38 81.16A41 41 0 0 0 219.94 125.04Z" />
      <circle cx="132" cy="186" r="46" />
      <circle cx="192" cy="95" r="31" />
      <circle class="d1" cx="174" cy="36" r="18" />
      <circle class="d2" cx="215" cy="44" r="8" />
    </svg>
    <div class="wrap" style="position:relative">
      <div class="foot-grid">
        <div class="foot-brand">
          <a class="logo" href="/" aria-label="Alira Digital home"><img class="logo-brand" src="/assets/img/alira-pro-1-light.svg" alt="Alira Digital" width="200" height="48" style="height:42px;width:auto;display:block;margin:0"></a>
          <p>Alira Digital — Websites Built to Generate Business. Conversion-focused websites for service businesses, professional firms, and growing brands across India and international markets.</p>
        </div>
        <div>
          <h4>Explore</h4>
          <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/#services">Services</a></li>
            <li><a href="/#work">Case Studies</a></li>
            <li><a href="/#pricing">Pricing Packages</a></li>
            <li><a href="/#about">Team &amp; Founder</a></li>
            <li><a href="/#book-call">Book a Discovery Call</a></li>
          </ul>
        </div>
        <div>
          <h4>Projects</h4>
          <ul>
            <li><a href="/projects/prostaff-consulting">Prostaff Consulting</a></li>
            <li><a href="/projects/katha-silver">Katha Silver</a></li>
            <li><a href="/projects/myworkhub">MyWorkHub</a></li>
            <li><a href="/projects/shannons-cleaning">Shannon’s Cleaning</a></li>
            <li><a href="/projects/previa-preschool">Previa Preschool</a></li>
          </ul>
        </div>
        <div>
          <h4>Markets</h4>
          <ul>
            <li><a href="/india">India (Vadodara HQ)</a></li>
            <li><a href="/us">United States</a></li>
            <li><a href="/uk">United Kingdom</a></li>
            <li><a href="/canada">Canada</a></li>
            <li><a href="/australia">Australia</a></li>
          </ul>
        </div>
        <div>
          <h4>Contact</h4>
          <ul>
            <li><a href="tel:+919313512434">+91 9313512434</a></li>
            <li><a href="mailto:info.aliradigital@gmail.com">info.aliradigital@gmail.com</a></li>
            <li><a class="foot-addr" href="https://maps.google.com/?q=Vadodara,+Gujarat,+India" target="_blank" rel="noopener noreferrer">Vadodara, Gujarat, 390007, India</a></li>
            <li class="foot-social">
              <a class="fs-wa" href="https://wa.me/919313512434" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.3 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z" /></svg></a>
              <a class="fs-fb" href="https://www.facebook.com/AliraDigital" target="_blank" rel="noopener noreferrer" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.2C16.7 2.1 15.6 2 14.4 2 11.9 2 10.2 3.5 10.2 6.3v2.2H7.5v3.7h2.7V22H14v-9.8h2.8l.4-3.7z" /></svg></a>
            </li>
          </ul>
        </div>
      </div>
      <p class="foot-areas"><b>Serving businesses across India &amp; globally:</b> Vadodara, Mumbai, Bengaluru, Delhi NCR, Ahmedabad, Pune, plus clients in the United States, United Kingdom, Canada, and Australia.</p>
      <div class="foot-sign">
        <span class="eyebrow">Alira Digital · Website Design &amp; Development</span>
        <p class="foot-sign-line">Websites built to <span class="accent">generate business.</span></p>
      </div>
      <div class="foot-bottom">
        <div class="foot-legal">
          <span>© <span data-year>2026</span> Alira Digital. All rights reserved.</span>
          <small>Alira Digital · Website Design &amp; Development Agency</small>
        </div>
        <div class="foot-links">
          <a href="/privacy-policy">Privacy policy</a>
          <span>Based in Vadodara, India · Serving India, US, UK, Canada &amp; Australia</span>
        </div>
      </div>
    </div>
  </footer>

  <script>
  (function () {{
    var nodes = document.querySelectorAll('[data-reveal]');
    if ('IntersectionObserver' in window && nodes.length) {{
      var io = new IntersectionObserver(function (entries) {{
        entries.forEach(function (entry) {{
          if (!entry.isIntersecting) return;
          var n = entry.target;
          if (window.gsap) {{
            window.gsap.to(n, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: 'power2.out', overwrite: 'auto' }});
          }} else {{
            n.style.opacity = '1';
            n.style.transform = 'none';
          }}
          io.unobserve(n);
        }});
      }}, {{ rootMargin: '120px 0px 120px 0px', threshold: 0.01 }});
      nodes.forEach(function (n) {{ io.observe(n); }});
    }} else {{
      nodes.forEach(function (n) {{ n.style.opacity = '1'; n.style.transform = 'none'; }});
    }}
  }})();
  </script>
</body>

</html>
"""


CASE_STUDIES = [
    {
        "slug": "projects/prostaff-consulting",
        "title": "Prostaff Consulting Case Study | Luxury Staffing Website | Alira Digital",
        "description": "Case study: how Alira Digital designed and built Prostaff Consulting's responsive staffing and recruitment website for global luxury brands.",
        "badge_class": "badge-live",
        "badge_label": "Client Website",
        "h1": "Prostaff Consulting: Luxury Staffing &amp; Recruitment Website.",
        "lead": "A brand-aligned staffing and recruitment website built to present authority to global luxury houses while giving hiring managers and candidates a clear enquiry path.",
        "img": "/assets/img/work-prostaff.webp",
        "img_alt": "Prostaff Consulting live website preview",
        "img_w": 977,
        "img_h": 450,
        "live_url": "https://prostaffconsulting.com/",
        "live_label": "Visit live website",
        "meta": [
            ("Classification", "Live Client Website"),
            ("Industry", "Staffing &amp; Luxury Retail Recruitment"),
            ("Live Domain", "prostaffconsulting.com"),
            ("Scope Delivered", "Positioning · Responsive UI · Enquiry Flow"),
        ],
        "goal": "Luxury brands evaluating an executive or retail staffing partner expect the agency's own web presence to reflect discretion, clarity, and polish. Prostaff Consulting needed a modern website that communicates specialist luxury sector expertise immediately and separates hiring-partner enquiries from candidate outreach.",
        "built": [
            "Editorial visual hierarchy and luxury-sector positioning above the fold.",
            "Dedicated pathways for brand recruitment partners and prospective talent.",
            "Mobile-responsive layouts tested across phones, tablets, and desktop screens.",
            "Clean semantic markup, metadata structure, and fast-loading image assets.",
        ],
        "outcome": "Prostaff Consulting has a verified, live digital presence that aligns visually with the luxury brands it serves and channels visitor intent straight into recruitment conversations—without clutter or generic agency templates.",
        "next_links": [
            ("Katha Silver", "Client Website · 925 Jewellery Storefront", "/projects/katha-silver"),
            ("MyWorkHub", "Personal Project · Encrypted Work Hub", "/projects/myworkhub"),
            ("Shannon’s Cleaning", "Personal Project · Calgary Cleaning Site", "/projects/shannons-cleaning"),
        ],
    },
    {
        "slug": "projects/katha-silver",
        "title": "Katha Silver Case Study | 925 Jewellery E-Commerce Website | Alira Digital",
        "description": "Case study: how Alira Digital built Katha Silver's 925 sterling silver jewellery storefront with clear collections and mobile-friendly shopping flows.",
        "badge_class": "badge-live",
        "badge_label": "Client Website",
        "h1": "Katha Silver: 925 Sterling Silver E-Commerce Storefront.",
        "lead": "A product-led e-commerce storefront designed to showcase 925 sterling silver craftsmanship and guide mobile shoppers smoothly from discovery to checkout.",
        "img": "/assets/img/work-katha.webp",
        "img_alt": "Katha Silver live e-commerce website preview",
        "img_w": 977,
        "img_h": 450,
        "live_url": "https://kathasilver.com/",
        "live_label": "Visit live storefront",
        "meta": [
            ("Classification", "Live Client Website"),
            ("Industry", "925 Sterling Silver Jewellery · D2C"),
            ("Live Domain", "kathasilver.com"),
            ("Scope Delivered", "Storefront UX · Collections · Checkout Flow"),
        ],
        "goal": "Jewellery shoppers predominantly browse on mobile devices and decide within moments whether a storefront feels trustworthy enough to order from. Katha Silver needed a clean online store where collections are effortless to browse and product pages reinforce silver purity and finish.",
        "built": [
            "Collection-first homepage and navigation tailored for jewellery browsing.",
            "Clean product framing with clear pricing, variants, and add-to-cart visibility.",
            "Mobile-first responsive layout engineered for thumb-friendly product discovery.",
            "Trust cues and straightforward checkout flow across devices.",
        ],
        "outcome": "Katha Silver operates a live, mobile-ready e-commerce storefront that puts product craftsmanship first and eliminates friction between browsing collections and placing orders.",
        "next_links": [
            ("Prostaff Consulting", "Client Website · Luxury Staffing Agency", "/projects/prostaff-consulting"),
            ("Previa Preschool AI", "Personal Project · Preschool Admin SaaS", "/projects/previa-preschool"),
            ("MyWorkHub", "Personal Project · Encrypted Work Hub", "/projects/myworkhub"),
        ],
    },
    {
        "slug": "projects/myworkhub",
        "title": "MyWorkHub Case Study | Personal Work Management System | Alira Digital",
        "description": "Case study of MyWorkHub, a personal web application engineered with AES-256-GCM local encryption, priority tasks, schedule blocks, and a 25-minute deep work timer.",
        "badge_class": "badge-personal",
        "badge_label": "Personal Project",
        "h1": "MyWorkHub: Encrypted Personal Work Management System.",
        "lead": "A modular personal productivity workspace unifying priority tasks, daily schedule blocks, a 25-minute deep work timer, and milestone tracking—protected by an AES-256-GCM local vault.",
        "img": "/assets/img/work-myworkhub.webp",
        "img_alt": "MyWorkHub personal work management system interface",
        "img_w": 977,
        "img_h": 450,
        "live_url": "https://my-work-hub-alpha.vercel.app/",
        "live_label": "Open live web app",
        "meta": [
            ("Classification", "Personal Project · Live Web App"),
            ("Category", "Productivity &amp; Privacy-First SaaS"),
            ("Live URL", "my-work-hub-alpha.vercel.app"),
            ("Core Architecture", "AES-256-GCM Vault · Google Sync · Guest Mode"),
        ],
        "goal": "Most productivity tools force users to choose between scattered spreadsheets and heavyweight cloud workspaces that track user behavior. MyWorkHub was built to bring priority tasks, timed focus sessions, daily schedules, and project milestones into one calm interface while keeping encryption keys on-device.",
        "built": [
            "AES-256-GCM local-first encrypted vault with on-device keys and zero tracking.",
            "Interactive dashboard combining priority tasks, today's schedule blocks, and a 25:00 Deep Work timer.",
            "Milestone progress tracking alongside friction-free onboarding via Google Sign-In sync or instant Guest Mode.",
            "Clean two-pane split workspace UI designed for instant clarity on desktop and mobile.",
        ],
        "outcome": "Demonstrates Alira Digital's ability to engineer custom, privacy-respecting web applications and modular interactive dashboards—not just static marketing pages.",
        "next_links": [
            ("Prostaff Consulting", "Client Website · Luxury Staffing Agency", "/projects/prostaff-consulting"),
            ("Shannon’s Cleaning", "Personal Project · Calgary Cleaning Site", "/projects/shannons-cleaning"),
            ("Previa Preschool AI", "Personal Project · Preschool Admin SaaS", "/projects/previa-preschool"),
        ],
    },
    {
        "slug": "projects/shannons-cleaning",
        "title": "Shannon’s Cleaning Service Case Study | Calgary Service Website | Alira Digital",
        "description": "Case study of Shannon’s Cleaning Service in Calgary, Alberta—residential and commercial cleaning website featuring 6 service categories, eco-friendly positioning, and direct estimate requests.",
        "badge_class": "badge-personal",
        "badge_label": "Personal Project",
        "h1": "Shannon’s Cleaning Service: Calgary Local Service Website.",
        "lead": "A conversion-focused residential and commercial cleaning website for Calgary, Alberta highlighting eco-conscious, pet- and kid-friendly methods, six detailed service tracks, and direct estimate requests.",
        "img": "/assets/img/work-shannons.webp",
        "img_alt": "Shannon's Cleaning Service Calgary live website",
        "img_w": 977,
        "img_h": 450,
        "live_url": "https://shannons-cleaning-service-calgary.vercel.app/",
        "live_label": "Visit live website",
        "meta": [
            ("Classification", "Personal Project · Live Website"),
            ("Market &amp; Industry", "Calgary, Alberta · Residential &amp; Commercial Cleaning"),
            ("Live URL", "shannons-cleaning-service-calgary.vercel.app"),
            ("Scope Built", "Local SEO · Service Structure · Estimate Flow"),
        ],
        "goal": "Homeowners and commercial managers in Calgary evaluating a cleaning service want immediate clarity on service scope, safety for kids and pets, and an effortless way to call or request an estimate without hunting through cluttered menus.",
        "built": [
            "Above-the-fold Calgary positioning pairing free estimate requests with direct click-to-call (403-619-0729).",
            "Six dedicated service cards covering House Cleaning, Apartment Cleaning, Commercial Cleaning, Dusting & Surface Care, Hand-Wash Floor Cleaning, and Baseboard & Wall Cleaning.",
            "Trust-building 'Why Choose Us' pillars emphasizing eco-conscious and pet-/kid-friendly home care.",
            "Clear 3-step onboarding path: Tell Us What You Need → Discuss Your Estimate → Plan Your Cleaning.",
        ],
        "outcome": "Showcases how Alira Digital structures North American local service-business websites for local search relevance, instant trust, and direct phone or quote enquiries.",
        "next_links": [
            ("Prostaff Consulting", "Client Website · Luxury Staffing Agency", "/projects/prostaff-consulting"),
            ("Katha Silver", "Client Website · 925 Jewellery Storefront", "/projects/katha-silver"),
            ("Previa Preschool AI", "Personal Project · Preschool Admin SaaS", "/projects/previa-preschool"),
        ],
    },
    {
        "slug": "projects/previa-preschool",
        "title": "Previa Preschool AI Case Study | Preschool Admin SaaS | Alira Digital",
        "description": "Case study of Previa Preschool AI—an AI administrative assistant for Indian preschools & daycares supporting trilingual Gujarati, Hindi & English WhatsApp notices, lesson plans, attendance, and INR fee reminders.",
        "badge_class": "badge-personal",
        "badge_label": "Personal Project",
        "h1": "Previa Preschool AI: Trilingual Preschool Admin SaaS.",
        "lead": "An AI-powered administrative assistant designed for independent Indian preschools and daycares (Vadodara & Gujarat-ready), automating Gujarati, Hindi, and English WhatsApp notices, activity plans, attendance rosters, and fee reminders.",
        "img": "/assets/img/work-previa.webp",
        "img_alt": "Previa Preschool AI live SaaS landing page",
        "img_w": 977,
        "img_h": 450,
        "live_url": "https://previa-preschool.vercel.app/",
        "live_label": "Visit live SaaS product",
        "meta": [
            ("Classification", "Personal Project · Live SaaS Product"),
            ("Market &amp; Audience", "India (Vadodara &amp; Gujarat) · Preschools &amp; Daycares"),
            ("Live URL", "previa-preschool.vercel.app"),
            ("Capabilities", "Trilingual AI · Attendance CSV · INR Pricing"),
        ],
        "goal": "Independent preschool owners and teachers spend hours every week drafting parent WhatsApp messages in multiple languages, planning age-appropriate lessons, logging attendance, and sending polite fee reminders. Previa was engineered to relieve that administrative workload cleanly.",
        "built": [
            "Trilingual notice generation (Gujarati, Hindi & English) formatted for both official circulars and ready-to-copy WhatsApp messages.",
            "Interactive Example Outputs switcher showcasing real Gujarati PTM circulars, English rain-holiday notices, and toddler activity plans.",
            "Daily attendance roster workflow with duplicate prevention and CSV export plus gentle INR fee reminder drafting.",
            "Clear INR subscription tiers (Starter ₹499/mo, Standard ₹999/mo, plus Premium), 14-day free trial flow, and dedicated Child Privacy commitment.",
        ],
        "outcome": "Demonstrates full product thinking—from regional Vadodara/Gujarat market positioning and interactive live output previews to transparent INR SaaS pricing and child-privacy compliance.",
        "next_links": [
            ("MyWorkHub", "Personal Project · Encrypted Work Hub", "/projects/myworkhub"),
            ("Shannon’s Cleaning", "Personal Project · Calgary Cleaning Site", "/projects/shannons-cleaning"),
            ("Katha Silver", "Client Website · 925 Jewellery Storefront", "/projects/katha-silver"),
        ],
    },
]


def build_case_studies() -> None:
    for cs in CASE_STUDIES:
        canonical = f"{ORIGIN}/{cs['slug']}"
        schema_nodes = [
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": cs["title"],
                "description": cs["description"],
                "inLanguage": "en",
                "isPartOf": {"@id": f"{ORIGIN}/#website"},
                "about": {"@id": f"{ORIGIN}/#org"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Work", "item": f"{ORIGIN}/#work"},
                    {"@type": "ListItem", "position": 3, "name": cs["h1"].split(":")[0], "item": canonical},
                ],
            },
            {
                "@type": "CreativeWork",
                "@id": f"{canonical}#case",
                "name": cs["h1"],
                "description": cs["description"],
                "url": canonical,
                "image": f"{ORIGIN}{cs['img']}",
                "creator": {"@id": f"{ORIGIN}/#org"},
                "genre": cs["badge_label"],
            },
        ]

        meta_html = "\n          ".join(
            f'<div class="sub-meta-item"><span>{k}</span><strong>{v}</strong></div>'
            for k, v in cs["meta"]
        )
        built_html = "\n              ".join(f"<li>{html.escape(item)}</li>" for item in cs["built"])
        next_html = "\n          ".join(
            f'<a class="market-card" href="{href}">'
            f'<span class="mk-code">Explore</span>'
            f"<strong>{html.escape(name)}</strong>"
            f"<span>{html.escape(sub)}</span>"
            f"<em>View breakdown →</em>"
            f"</a>"
            for name, sub, href in cs["next_links"]
        )
        target_attrs = ' target="_blank" rel="noopener noreferrer"' if cs["live_url"].startswith("http") else ' target="_blank" rel="noopener noreferrer"'

        body = f"""    <section class="sub-hero">
      <div class="wrap">
        <div class="sub-crumbs"><a href="/">Home</a> · <a href="/#work">Work</a> · {html.escape(cs['h1'].split(':')[0])}</div>
        <span class="{cs['badge_class']}">{cs['badge_label']}</span>
        <h1 class="display">{cs['h1']}</h1>
        <p class="lead">{html.escape(cs['lead'])}</p>
        <div class="btn-row" style="margin-top:22px">
          <a class="btn btn--green" href="{cs['live_url']}"{target_attrs}>{html.escape(cs['live_label'])} <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
          <a class="btn btn--soft" href="/#book-call">Book a Discovery Call <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
        </div>
        <div class="sub-meta-grid">
          {meta_html}
        </div>
        <div class="sub-shot">
          <img src="{cs['img']}" alt="{html.escape(cs['img_alt'])}" width="{cs['img_w']}" height="{cs['img_h']}">
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="cs-two-col">
          <article class="cs-card" data-reveal>
            <span class="eyebrow">01 · Business Challenge</span>
            <h2>Why this build mattered</h2>
            <p>{html.escape(cs['goal'])}</p>
          </article>
          <article class="cs-card" data-reveal>
            <span class="eyebrow">02 · What We Built</span>
            <h2>Structure &amp; execution</h2>
            <ul>
              {built_html}
            </ul>
          </article>
        </div>

        <article class="cs-card" style="margin-top:24px" data-reveal>
          <span class="eyebrow">03 · Commercial Focus &amp; Transparency</span>
          <h2>Built for real visitor clarity</h2>
          <p>{html.escape(cs['outcome'])}</p>
          <p style="font-size:0.9rem;color:var(--color-text-muted)"><strong>Integrity commitment:</strong> Alira Digital never publishes fabricated analytics, invented client quotes, or unverified metrics. Inspect the live work directly and judge the execution firsthand.</p>
        </article>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="sec-head" style="margin-bottom:24px">
          <span class="eyebrow">More Selected Work</span>
          <h2 class="h2">Explore the rest of our portfolio.</h2>
          <p class="muted">Consistent classifications across all 5 live projects: 2 live client websites and 3 live personal projects.</p>
        </div>
        <div class="markets-grid markets-grid--3">
          {next_html}
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="cta" data-scale-in>
          <div class="cta-orb" data-float="40"></div>
          <div class="dark-dots"></div>
          <div class="cta-row">
            <div style="display:grid;gap:22px">
              <span class="eyebrow">Next step</span>
              <h2>Want a website structured to convert for your business?</h2>
              <div class="btn-row">
                <a class="btn btn--green" href="/#book-call" data-magnetic>Book a 15-Min Discovery Call <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
                <a class="btn btn--light" href="/#pricing" data-magnetic>View Indicative Packages <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
              </div>
            </div>
            <div class="contact-lines">
              <span>+91 9313512434</span>
              <span>info.aliradigital@gmail.com</span>
            </div>
          </div>
        </div>
      </div>
    </section>"""

        out_path = ROOT / cs["slug"] / "index.html"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            render_shell(
                rel_path=cs["slug"],
                title=cs["title"],
                description=cs["description"],
                og_type="article",
                og_image=f"{ORIGIN}{cs['img']}" if not cs["img"].endswith(".svg") else f"{ORIGIN}/assets/img/alira-mockup.jpg",
                og_image_alt=cs["img_alt"],
                schema_nodes=schema_nodes,
                body_html=body,
            ),
            encoding="utf-8",
            newline="\n",
        )
        print("wrote:", out_path.relative_to(ROOT))


COUNTRY_PAGES = [
    {
        "slug": "india",
        "code": "en-IN",
        "country": "India",
        "cities": "Vadodara HQ · Mumbai · Bengaluru · Delhi NCR · Ahmedabad · Pune",
        "title": "Website Design & Development Agency in India | Alira Digital",
        "description": "Alira Digital builds conversion-focused business websites, redesigns, landing pages, and e-commerce stores for companies across Vadodara, Mumbai, Bengaluru, Delhi NCR, and pan-India.",
        "h1": "Website Design Built to Generate Business in <span class=\"accent\">India.</span>",
        "lead": "From our studio in Vadodara, Gujarat, we build fast, mobile-first websites for Indian service businesses, professional firms, and D2C brands across Mumbai, Bengaluru, Delhi NCR, Ahmedabad, and Pune.",
        "timezone_title": "Same-Time-Zone IST Collaboration",
        "timezone_desc": "Direct WhatsApp, phone, Google Meet, and in-person/local alignment in IST—with zero outsourced middlemen between you and the team building your site.",
        "currency_note": "Starting benchmarks are listed in USD ($249 / $449 / $699), with clear INR quotations provided on your discovery call.",
        "industries": [
            ("Professional & Consulting Firms", "Credible firm websites for advisory, staffing, legal, and CA practices that generate qualified calls."),
            ("D2C & Jewellery Storefronts", "Mobile-first e-commerce storefronts like Katha Silver built around collection discovery and checkout clarity."),
            ("Local Services & Clinics", "High-converting service pages with WhatsApp, call, and booking paths tailored for mobile Indian traffic."),
        ],
        "faqs": [
            ("Can we get quotes in INR for Indian projects?", "Yes. Public package starting guides are shown in USD for international parity, and Indian clients receive clear INR quotations matched to exact project scope."),
            ("Where is Alira Digital based in India?", "Our team operates from Vadodara, Gujarat (390007), working with businesses across Gujarat, Mumbai, Bengaluru, Delhi NCR, Pune, and pan-India."),
            ("Do you build websites with WhatsApp enquiry integration?", "Yes. Every service and business website can include structured WhatsApp enquiry handoffs, click-to-call buttons, and discovery call scheduling."),
        ],
    },
    {
        "slug": "us",
        "code": "en-US",
        "country": "United States",
        "cities": "New York · Austin · Chicago · Los Angeles · Nationwide US",
        "title": "Website Design & Development for US Businesses | Alira Digital",
        "description": "Conversion-focused website design and development for US service businesses, contractors, consultants, and e-commerce brands—transparent USD starting packages from $249.",
        "h1": "Websites Built to Generate Business in the <span class=\"accent\">United States.</span>",
        "lead": "We design and build fast, mobile-first websites for US service companies, contractors, consultants, and retail brands—with transparent USD starting packages and clear delivery milestones.",
        "timezone_title": "US Morning & Evening Call Windows",
        "timezone_desc": "Structured discovery calls scheduled in US Eastern or Pacific windows, paired with async screen recordings and clear milestone previews.",
        "currency_note": "All indicative starting packages are priced directly in USD: Starter ($249+), Business ($449+), and Premium ($699+).",
        "industries": [
            ("Home Services & Contractors", "Service-area and quote-ready websites for cleaning companies, trades, HVAC, plumbing, and landscaping teams."),
            ("Consultants & Staffing Agencies", "Authority-led sites structured to win discovery calls, following the approach used for Prostaff Consulting."),
            ("Landing Pages & Redesigns", "High-clarity campaign landing pages and outdated-site redesigns built around one clear conversion path."),
        ],
        "faqs": [
            ("How do calls work across US and India time zones?", "We schedule 15-minute discovery calls during your US morning (EST/CST) or late-afternoon/evening (PST) overlap windows via Google Meet or Zoom."),
            ("Are US website packages quoted in USD?", "Yes. Indicative starting packages begin at $249 USD (Starter), $449 USD (Business), and $699 USD (Premium), with final quotes confirmed in writing before work starts."),
            ("Do I own my domain, hosting, and website code?", "Yes. Hosting and domains stay under your account and ownership (billed separately), and you retain full control of your site."),
        ],
    },
    {
        "slug": "uk",
        "code": "en-GB",
        "country": "United Kingdom",
        "cities": "London · Manchester · Birmingham · Leeds · UK-Wide",
        "title": "Website Design & Development for UK Businesses | Alira Digital",
        "description": "Conversion-focused websites for UK service businesses, professional firms, trades, and growing brands. Transparent starting prices, clean SEO structure, and same-day UK–IST overlap.",
        "h1": "Websites Built to Generate Business in the <span class=\"accent\">United Kingdom.</span>",
        "lead": "We build fast, trustworthy websites for UK service firms, local trades, clinics, and brands—engineered for mobile speed, clear enquiry flows, and clean on-page SEO.",
        "timezone_title": "Strong Daily UK–India Overlap",
        "timezone_desc": "Enjoy 4+ hours of overlapping working hours every weekday in GMT/BST—ideal for live discovery calls, staging reviews, and quick launch support.",
        "currency_note": "Indicative packages start at $249 USD (Starter), $449 USD (Business), and $699 USD (Premium), with GBP invoice equivalents available upon request.",
        "industries": [
            ("UK Trades & Local Services", "Clear service pages, coverage postcodes, and fast quote forms that turn local search clicks into phone and WhatsApp enquiries."),
            ("Professional & Advisory Firms", "Structured firm sites for legal, accounting, consulting, and recruitment practices across the UK."),
            ("E-Commerce & Boutique Brands", "Clean product showcases and mobile checkout experiences tailored for independent retail brands."),
        ],
        "faqs": [
            ("Can we schedule calls during UK office hours?", "Yes. UK morning and early afternoon slots (GMT/BST) align directly with our afternoon/evening working hours in India."),
            ("Do your UK builds avoid unnecessary tracking cookies?", "Yes. We build lightweight sites without bloated third-party tracker scripts, helping keep pages fast and privacy-conscious."),
            ("Are starting prices available in GBP?", "Public starting benchmarks are listed in USD ($249 / $449 / $699), and we can issue clear written proposals with GBP totals on request."),
        ],
    },
    {
        "slug": "canada",
        "code": "en-CA",
        "country": "Canada",
        "cities": "Toronto · Vancouver · Calgary · Ottawa · Montreal",
        "title": "Website Design & Development for Canadian Businesses | Alira Digital",
        "description": "Custom, conversion-focused websites for Canadian service businesses, contractors, consultants, and e-commerce brands—transparent USD pricing and mobile-first builds.",
        "h1": "Websites Built to Generate Business in <span class=\"accent\">Canada.</span>",
        "lead": "Alira Digital creates modern, mobile-first websites for Canadian home-service businesses, contractors, professional firms, and growing brands—focused on credibility and real enquiries.",
        "timezone_title": "Canadian EST & PST Scheduling",
        "timezone_desc": "Book a 15-minute discovery call in Eastern or Pacific morning/evening windows and review live progress staging links throughout your build.",
        "currency_note": "Indicative starting estimates begin at $249 USD (Starter), $449 USD (Business), and $699 USD (Premium), with CAD equivalents available on proposal.",
        "industries": [
            ("Cleaning, Trades & Home Services", "Clear service options, eco-conscious positioning, and direct estimate/call flows like our Shannon’s Cleaning Service Calgary build."),
            ("Consultants & B2B Services", "Credibility-first service structures built to convert referrals and search traffic into booked discovery calls."),
            ("Retail & Online Storefronts", "Product-led websites with intuitive collections and clean mobile checkout experiences."),
        ],
        "faqs": [
            ("How do projects work for clients in Toronto or Vancouver?", "We run a 4-stage flow—Discover, Design, Build, Launch—with calls in your preferred EST/PST slot and shared staging previews before go-live."),
            ("What does a Canadian small business website typically cost?", "Starter sites start from $249 USD, multi-page Business websites from $449 USD, and extended Premium builds from $699 USD (CAD totals quoted on request)."),
            ("Can you redesign an existing slow or outdated website?", "Yes. Website Redesign is one of our core services—modernising structure, mobile usability, speed, and enquiry flows without starting your brand from scratch."),
        ],
    },
    {
        "slug": "australia",
        "code": "en-AU",
        "country": "Australia",
        "cities": "Sydney · Melbourne · Brisbane · Perth · Adelaide",
        "title": "Website Design & Development for Australian Businesses | Alira Digital",
        "description": "Conversion-focused websites for Australian service businesses, trades, fitness studios, and retail brands—with convenient AEST/AWST time-zone overlap and clear starting prices.",
        "h1": "Websites Built to Generate Business in <span class=\"accent\">Australia.</span>",
        "lead": "We design and develop fast, reliable websites for Australian trades, service businesses, studios, and growing brands—structured to turn local visitors into booked enquiries.",
        "timezone_title": "Natural Same-Day AEST / AWST Overlap",
        "timezone_desc": "With only 2.5 to 5.5 hours of difference between India and Australian cities, we collaborate across the same business day with rapid feedback loops.",
        "currency_note": "Indicative packages start at $249 USD (Starter), $449 USD (Business), and $699 USD (Premium), with AUD equivalents provided on written proposals.",
        "industries": [
            ("Australian Trades & Cleaning", "Clear service scopes, suburb coverage, and instant quote/WhatsApp/call pathways built for mobile customers."),
            ("Fitness, Wellness & Studios", "Class overviews, membership enquiries, and trial booking flows tailored for gyms and boutique studios."),
            ("Professional & E-Commerce Brands", "Clean brand storytelling and product-first e-commerce storefronts built for Australian shoppers."),
        ],
        "faqs": [
            ("Do Australian hours work well with your team?", "Yes. IST overlaps closely with Perth (AWST) and Sydney/Melbourne/Brisbane (AEST/AEDT) afternoons, making live discovery calls and same-day updates effortless."),
            ("Can you quote in AUD as well as USD?", "Public benchmarks are published in USD ($249 / $449 / $699) for consistency, and written Australian quotations can reflect AUD equivalents."),
            ("Do you offer ongoing website support after launch?", "Yes. Website Maintenance & Support covers ongoing updates, fixes, and content additions after launch without locking you into inflated retainers."),
        ],
    },
]


def build_country_pages() -> None:
    alternates = [
        ("en", f"{ORIGIN}/"),
        ("x-default", f"{ORIGIN}/"),
        *[(c["code"], f"{ORIGIN}/{c['slug']}") for c in COUNTRY_PAGES],
    ]

    for c in COUNTRY_PAGES:
        canonical = f"{ORIGIN}/{c['slug']}"
        schema_nodes = [
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": c["title"],
                "description": c["description"],
                "inLanguage": c["code"],
                "isPartOf": {"@id": f"{ORIGIN}/#website"},
                "about": {"@id": f"{ORIGIN}/#org"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": c["country"], "item": canonical},
                ],
            },
            {
                "@type": "Service",
                "name": f"Website Design & Development for {c['country']}",
                "serviceType": "Website Design and Development",
                "provider": {"@id": f"{ORIGIN}/#org"},
                "areaServed": {"@type": "Country", "name": c["country"]},
                "description": c["description"],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in c["faqs"]
                ],
            },
        ]

        ind_html = "\n          ".join(
            f'<article class="agency-card" data-reveal>'
            f'<span class="n">0{idx}</span>'
            f"<h3>{html.escape(t)}</h3>"
            f"<p>{html.escape(d)}</p>"
            f'<a href="#book-call">Discuss your site →</a>'
            f"</article>"
            for idx, (t, d) in enumerate(c["industries"], start=1)
        )

        faq_html = "\n          ".join(
            f'<details{" open" if i == 0 else ""}>'
            f"<summary>{html.escape(q)}</summary>"
            f'<div class="faq-ans">{html.escape(a)}</div>'
            f"</details>"
            for i, (q, a) in enumerate(c["faqs"])
        )

        other_markets = "\n          ".join(
            f'<a class="market-card" href="/{m["slug"]}">'
            f'<span class="mk-code">{html.escape(m["code"])}</span>'
            f"<strong>{html.escape(m['country'])}</strong>"
            f"<span>{html.escape(m['cities'])}</span>"
            f"<em>Explore {html.escape(m['country'])} page →</em>"
            f"</a>"
            for m in COUNTRY_PAGES
            if m["slug"] != c["slug"]
        )

        selected_opt = lambda label: " selected" if c["country"] in label else ""

        body = f"""    <section class="sub-hero">
      <div class="wrap">
        <div class="sub-crumbs"><a href="/">Home</a> · Markets · {html.escape(c['country'])}</div>
        <span class="eyebrow">Alira Digital · {html.escape(c['country'])}</span>
        <h1 class="display">{c['h1']}</h1>
        <p class="lead">{html.escape(c['lead'])}</p>
        <div class="btn-row" style="margin-top:22px">
          <a class="btn btn--green" href="#book-call">Book a 15-Min Discovery Call <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
          <a class="btn btn--soft" href="/#work">View Live Work &amp; Case Studies <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
        </div>
        <div class="sub-meta-grid">
          <div class="sub-meta-item"><span>Market Focus</span><strong>{html.escape(c['country'])}</strong></div>
          <div class="sub-meta-item"><span>Key Regions</span><strong>{html.escape(c['cities'])}</strong></div>
          <div class="sub-meta-item"><span>Starting Packages</span><strong>$249 · $449 · $699 USD</strong></div>
          <div class="sub-meta-item"><span>Delivery Process</span><strong>Discover → Design → Build → Launch</strong></div>
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">Built for {html.escape(c['country'])}</span>
          <h2 class="h2">How we help businesses in {html.escape(c['country'])} win enquiries.</h2>
          <p class="muted">{html.escape(c['currency_note'])}</p>
        </div>
        <div class="agency-grid">
          {ind_html}
        </div>

        <div class="cs-two-col" style="margin-top:28px">
          <article class="cs-card" data-reveal>
            <span class="eyebrow">Collaboration</span>
            <h3>{html.escape(c['timezone_title'])}</h3>
            <p>{html.escape(c['timezone_desc'])}</p>
          </article>
          <article class="cs-card" data-reveal>
            <span class="eyebrow">Indicative Starting Packages</span>
            <h3>Clear tiers before we start</h3>
            <ul>
              <li><strong>Starter — $249 USD+:</strong> Up to 3 pages, responsive layout, contact form &amp; basic on-page SEO.</li>
              <li><strong>Business — $449 USD+:</strong> Up to 7 pages, custom design, conversion forms, structured SEO &amp; performance polish.</li>
              <li><strong>Premium — $699 USD+:</strong> Up to 12 pages, advanced custom UX/functionality, enhanced SEO &amp; priority support.</li>
            </ul>
          </article>
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">Verify Our Work</span>
          <h2 class="h2">Live websites and case studies you can inspect.</h2>
          <p class="muted">We publish verifiable client websites and personal live builds—never invented testimonials or metrics.</p>
        </div>
        <div class="markets-grid markets-grid--3">
          <a class="market-card" href="/projects/prostaff-consulting">
            <span class="mk-code">Client Website</span>
            <strong>Prostaff Consulting</strong>
            <span>Luxury staffing &amp; recruitment site built for authority and client enquiries.</span>
            <em>Read case study →</em>
          </a>
          <a class="market-card" href="/projects/katha-silver">
            <span class="mk-code">Client Website</span>
            <strong>Katha Silver</strong>
            <span>925 sterling silver e-commerce storefront with mobile collection flows.</span>
            <em>Read case study →</em>
          </a>
          <a class="market-card" href="{'/projects/previa-preschool' if c['slug'] == 'india' else ('/projects/shannons-cleaning' if c['slug'] == 'canada' else '/projects/myworkhub')}">
            <span class="mk-code">Personal Project</span>
            <strong>{'Previa Preschool AI' if c['slug'] == 'india' else ('Shannon’s Cleaning Service' if c['slug'] == 'canada' else 'MyWorkHub')}</strong>
            <span>{'Trilingual Gujarati/Hindi/English SaaS built for Vadodara & Indian preschools.' if c['slug'] == 'india' else ('Calgary residential & commercial cleaning website with instant estimate paths.' if c['slug'] == 'canada' else 'AES-256-GCM local-first work management hub with focus timer & tasks.')}</span>
            <em>Read case study →</em>
          </a>
        </div>
      </div>
    </section>

    <section class="pad-sm" id="book-call" aria-labelledby="country-book-title">
      <div class="wrap">
        <div class="sec-head">
          <span class="eyebrow">Book a Discovery Call</span>
          <h2 class="h2" id="country-book-title">Schedule a 15-minute call for your {html.escape(c['country'])} business.</h2>
          <p class="muted">Pick your preferred day, slot, and call platform. Prepares a structured WhatsApp or email invite directly—zero fake form submissions.</p>
        </div>
        <div class="booking-layout">
          <form class="booking-card" id="discoveryForm" novalidate>
            <h3>Request a 15-Minute Discovery Call</h3>
            <p>Tell us what your business does and which time window suits your schedule.</p>
            <div class="booking-grid">
              <div class="booking-field">
                <label for="dc-name">Your Name *</label>
                <input id="dc-name" name="name" type="text" required autocomplete="name" placeholder="e.g. Alex Morgan">
              </div>
              <div class="booking-field">
                <label for="dc-business">Business Name / Current URL</label>
                <input id="dc-business" name="business" type="text" placeholder="e.g. Northstar Plumbing">
              </div>
              <div class="booking-field">
                <label for="dc-market">Market / Timezone</label>
                <select id="dc-market" name="market">
                  <option value="India (IST)"{selected_opt("India")}>India (IST)</option>
                  <option value="United States (EST / PST)"{selected_opt("United States")}>United States (EST / PST)</option>
                  <option value="United Kingdom (GMT / BST)"{selected_opt("United Kingdom")}>United Kingdom (GMT / BST)</option>
                  <option value="Canada (EST / PST)"{selected_opt("Canada")}>Canada (EST / PST)</option>
                  <option value="Australia (AEST / AWST)"{selected_opt("Australia")}>Australia (AEST / AWST)</option>
                </select>
              </div>
              <div class="booking-field">
                <label for="dc-date">Preferred Date</label>
                <input id="dc-date" name="date" type="date">
              </div>
              <div class="booking-field">
                <label for="dc-slot">Preferred Time Window</label>
                <select id="dc-slot" name="slot">
                  <option value="Morning (9:00 AM – 12:00 PM local)">Morning (9am – 12pm local)</option>
                  <option value="Afternoon (12:00 PM – 4:00 PM local)">Afternoon (12pm – 4pm local)</option>
                  <option value="Evening (4:00 PM – 8:00 PM local)">Evening (4pm – 8pm local)</option>
                </select>
              </div>
              <div class="booking-field">
                <label for="dc-channel">Call Platform</label>
                <select id="dc-channel" name="channel">
                  <option value="Google Meet">Google Meet</option>
                  <option value="Zoom">Zoom</option>
                  <option value="WhatsApp Call">WhatsApp Call</option>
                </select>
              </div>
              <div class="booking-field booking-field--full">
                <label for="dc-package">Indicative Package</label>
                <select id="dc-package" name="package">
                  <option value="business">Business Package — Starting $449 USD (Up to 7 pages)</option>
                  <option value="starter">Starter Package — Starting $249 USD (Up to 3 pages)</option>
                  <option value="premium">Premium Package — Starting $699 USD (Up to 12 pages)</option>
                  <option value="custom">Custom E-Commerce / Redesign Quotation</option>
                </select>
              </div>
              <div class="booking-field booking-field--full">
                <label for="dc-brief">What should your new website help generate? *</label>
                <textarea id="dc-brief" name="brief" required placeholder="Briefly share your services, target customers, and timeline."></textarea>
              </div>
            </div>
            <div class="booking-actions">
              <button class="btn btn--green" type="button" id="dc-btn-wa">Book via WhatsApp <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></button>
              <button class="btn btn--soft" type="button" id="dc-btn-email">Book via Email <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></button>
            </div>
            <p class="booking-status" id="dc-status" role="status" aria-live="polite"></p>
            <div class="booking-preview" id="dc-preview">
              <pre id="dc-preview-text"></pre>
              <div class="booking-actions">
                <a class="btn btn--green" id="dc-open-wa" href="https://wa.me/919313512434" target="_blank" rel="noopener noreferrer">Open WhatsApp</a>
                <a class="btn btn--soft" id="dc-open-email" href="mailto:info.aliradigital@gmail.com">Open Email</a>
                <button class="btn btn--soft" type="button" id="dc-copy">Copy Brief</button>
              </div>
            </div>
          </form>

          <div class="contact-stack">
            <div class="landing-contact-card">
              <h3>WhatsApp Direct</h3>
              <p>Fastest response for quick scope questions or sending a link to your current website.</p>
              <a class="btn btn--green" href="https://wa.me/919313512434?text=Hi%20Alira%20Digital%2C%20I%27d%20like%20to%20discuss%20a%20website%20project." target="_blank" rel="noopener noreferrer">Chat on WhatsApp <span class="btn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>
            </div>
            <div class="landing-contact-card">
              <h3>Email &amp; Phone</h3>
              <p>Direct founder communication with Ritesh Parmar from Vadodara, Gujarat, India.</p>
              <div style="display:grid;gap:8px;font-size:0.95rem">
                <a href="tel:+919313512434" style="color:var(--color-primary-ink);font-weight:700">+91 9313512434</a>
                <a href="mailto:info.aliradigital@gmail.com" style="color:var(--color-primary-ink);font-weight:700">info.aliradigital@gmail.com</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="sec-head" style="margin-bottom:24px">
          <span class="eyebrow">Frequently Asked Questions</span>
          <h2 class="h2">{html.escape(c['country'])} project questions.</h2>
        </div>
        <div class="faq-accordion" data-reveal>
          {faq_html}
        </div>
      </div>
    </section>

    <section class="pad-sm">
      <div class="wrap">
        <div class="markets-head">
          <div>
            <span class="eyebrow">Other Markets We Serve</span>
            <h3>Dedicated pages by region</h3>
          </div>
        </div>
        <div class="markets-grid markets-grid--4">
          {other_markets}
        </div>
      </div>
    </section>"""

        out_path = ROOT / c["slug"] / "index.html"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            render_shell(
                rel_path=c["slug"],
                title=c["title"],
                description=c["description"],
                hreflang_links=alternates,
                schema_nodes=schema_nodes,
                body_html=body,
                include_booking_js=True,
            ),
            encoding="utf-8",
            newline="\n",
        )
        print("wrote:", out_path.relative_to(ROOT))


if __name__ == "__main__":
    build_case_studies()
    build_country_pages()
