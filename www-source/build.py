import json, os, re, sys, shutil
sys.path.insert(0, os.path.dirname(__file__) + "/src")
from partials import COMPANY as C, header, footer, cta, clocks, INTEL_LOGO

ROOT = os.path.dirname(os.path.abspath(__file__))
css = open(f"{ROOT}/src/styles.css").read()
js = open(f"{ROOT}/src/site.js").read()
os.makedirs(f"{ROOT}/dist", exist_ok=True)

PAGES = {
    "index": ("Custom Software, Automation and AI | Rhema Solutions", "home", "Rhema Solutions builds custom web software, business automation and AI solutions for businesses in India and worldwide. Explore gym, church and VBS management software."),
    "services": ("Custom Software Development and Business Automation | Rhema Solutions", "services", "Rhema Solutions provides custom web application development, business process automation, SaaS product engineering and AI integration for organisations in India and worldwide."),
    "products": ("Business Management Software for Gyms, Churches and VBS | Rhema Solutions", "products", "Explore Rhema Gym ERP for fitness centres, Rhema BMS church management, RHEMA VBS administration software and Rhema Intelligence, currently in development."),
    "about": ("About | Rhema Solutions", "about", "Rhema Solutions builds practical software products and digital solutions for businesses and organisations around the world."),
    "contact": ("Contact Rhema Solutions | Software & Automation Projects", "contact", "Contact Rhema Solutions to request a product demo or discuss custom software, business automation and AI projects in India or worldwide."),
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700;800&display=swap">')
LUCIDE = '<script src="https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js"></script>'

LD = json.dumps({
    "@context": "https://schema.org", "@type": "Organization", "name": "Rhema Solutions",
    "url": "https://www.rhema.co.in", "logo": "https://www.rhema.co.in/favicon.svg",
    "description": PAGES["index"][2], "telephone": C["phone_tel"], "email": C["email_general"],
    "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": C["phone_tel"], "email": C["email_sales"], "availableLanguage": "English"},
                     {"@type": "ContactPoint", "contactType": "customer support", "email": C["email_support"], "availableLanguage": "English"}],
})

for name, (title, key, desc) in PAGES.items():
    body = open(f"{ROOT}/src/pages/{name}.html").read()
    rep = {"{{HEADER}}": header(key), "{{FOOTER}}": footer(), "{{CTA}}": cta(), "{{CLOCKS}}": clocks(), "{{INTEL_LOGO}}": INTEL_LOGO,
           "{{PHONE}}": C["phone_display"], "{{PHONE_TEL}}": C["phone_tel"], "{{EMAIL_GENERAL}}": C["email_general"],
           "{{EMAIL_SALES}}": C["email_sales"], "{{EMAIL_SUPPORT}}": C["email_support"]}
    for k, v in rep.items():
        body = body.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", body)
    assert not left, (name, left)
    ld = f'<script type="application/ld+json">{LD}</script>' if name == "index" else ""
    product_ld = json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "name": "Rhema Solutions software products",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "item": {"@type": "SoftwareApplication", "name": "Rhema VBS", "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "url": "https://vbs.rhema.co.in/", "publisher": {"@type": "Organization", "name": "Rhema Solutions", "url": "https://www.rhema.co.in/"}}},
            {"@type": "ListItem", "position": 2, "item": {"@type": "SoftwareApplication", "name": "Rhema BMS", "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "url": "https://cbms.rhema.co.in/", "publisher": {"@type": "Organization", "name": "Rhema Solutions", "url": "https://www.rhema.co.in/"}}},
            {"@type": "ListItem", "position": 3, "item": {"@type": "SoftwareApplication", "name": "Rhema Gym ERP", "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "url": "https://gym.rhema.co.in/", "publisher": {"@type": "Organization", "name": "Rhema Solutions", "url": "https://www.rhema.co.in/"}}}
        ]
    }) if name == "products" else ""
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in [
                ("Is Rhema Intelligence available now?", "Rhema Intelligence is currently in development. Contact Rhema Solutions to request early access information."),
                ("Who is Rhema VBS designed for?", "Rhema VBS is designed for teams running Vacation Bible School programmes that need student and family records, class placement, daily attendance and reports."),
                ("Can Rhema VBS manage classes and attendance?", "Yes. The published product scope includes grade-based classes, capacity tracking, daily attendance windows and QR check-in for teachers."),
                ("What does Rhema BMS help a church manage?", "Rhema BMS helps church offices manage family records, believer profiles, birthday and anniversary reminders, reports and analytics."),
                ("Can Rhema BMS export reports?", "The published product scope includes filtered reports in Excel and PDF."),
                ("What operations can Rhema Gym ERP manage?", "Rhema Gym ERP covers member records, membership plans, payments, invoices, refunds, equipment, staff, reminders and operational reporting."),
                ("Can gym memberships be frozen or transferred?", "The published product scope includes membership plan changes, freezes and transfers. Contact Rhema Solutions for a demo of the workflow."),
                ("How can I request a product demo?", "Use the Request a demo link on the relevant product section or contact Rhema Solutions through the Contact page.")
            ]
        ]
    }) if name == "products" else ""
    canonical = "https://www.rhema.co.in/" if name == "index" else f"https://www.rhema.co.in/{name}.html"
    page_css = css
    page_js = js
    social_title = title
    if name == "index":
        social_title = C["name"]
        page_css = open(f"{ROOT}/src/home.css").read()
        page_js += "\n" + open(f"{ROOT}/src/home.js").read()
        shutil.copyfile(f"{ROOT}/src/rhema-wave.webp", f"{ROOT}/dist/rhema-wave.webp")
    head = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="description" content="{desc}">\n'
            f'<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">\n<link rel="canonical" href="{canonical}">\n'
            f'<meta property="og:url" content="{canonical}">\n<meta property="og:site_name" content="Rhema Solutions">\n<meta property="og:type" content="website">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{social_title}">\n<meta name="twitter:description" content="{desc}">\n'
            f'<meta name="theme-color" content="#0f172a">\n<meta property="og:title" content="{social_title}">\n<meta property="og:description" content="{desc}">\n'
            f'<link rel="icon" type="image/svg+xml" href="favicon.svg">\n{FONTS}\n<style>\n{page_css}\n</style>\n')
    icons = LUCIDE if name != "index" else ""
    tail = f"\n{icons}\n<script>\n{page_js}\n</script>\n{ld}\n" + (f"<script type=\"application/ld+json\">{product_ld}</script>\n" if product_ld else "") + (f"<script type=\"application/ld+json\">{faq_ld}</script>\n" if faq_ld else "")
    out = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
               + head + "</head><body>\n" + body + tail + "</body></html>\n")
    open(f"{ROOT}/dist/{name}.html", "w").write(out)
    print(name, len(out))
open(f"{ROOT}/dist/favicon.svg", "w").write(open(f"{ROOT}/src/favicon.svg").read())

# Search discovery resources (generated alongside the public site).
open(f"{ROOT}/dist/robots.txt", "w").write("User-agent: *\nAllow: /\nDisallow: /dist/\n\nSitemap: https://www.rhema.co.in/sitemap.xml\n")
open(f"{ROOT}/dist/sitemap.xml", "w").write("""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.rhema.co.in/</loc></url>
  <url><loc>https://www.rhema.co.in/products.html</loc></url>
  <url><loc>https://www.rhema.co.in/services.html</loc></url>
  <url><loc>https://www.rhema.co.in/about.html</loc></url>
  <url><loc>https://www.rhema.co.in/contact.html</loc></url>
</urlset>
""")
open(f"{ROOT}/dist/llms.txt", "w").write("""# Rhema Solutions

Rhema Solutions builds custom software, business process automation, SaaS products and AI-enabled solutions for businesses worldwide.

## Public pages
- https://www.rhema.co.in/ — Company overview
- https://www.rhema.co.in/products.html — Software products
- https://www.rhema.co.in/services.html — Services
- https://www.rhema.co.in/about.html — About the company
- https://www.rhema.co.in/contact.html — Contact

## Products
- Rhema VBS: https://vbs.rhema.co.in/
- Rhema BMS: https://cbms.rhema.co.in/
- Rhema Gym ERP: https://gym.rhema.co.in/
- Rhema Intelligence: https://app.rhema.co.in/ (in development)

Use the linked public pages as the source of truth for current capabilities and availability.
""")
