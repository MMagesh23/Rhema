# Website Marketing Foundation Audit

Repository: MMagesh23/Rhema
Base branch: main
Implementation branch: marketing/website-foundation

## Baseline audit

The site is a static multi-page website generated from `www-source` by `www-source/build.py`, with published HTML tracked under `www/`.

Existing strengths:
- Responsive, accessible page structure with a mobile navigation menu.
- Dedicated Home, Products, Services, About and Contact pages.
- Four product entries: Rhema Gym ERP, Rhema BMS/CBMS, Rhema VBS and Rhema Intelligence.
- Contact form creates a prefilled email draft; it does not submit to a server.
- Page-specific canonical URLs, meta descriptions, robots.txt, sitemap.xml and Organization/Product JSON-LD.
- Existing `llms.txt` discovery file.

Conversion and marketing gaps addressed:
- Product listings sent visitors to product sites but did not offer a direct demo/enquiry action.
- The contact form did not identify the product of interest.
- Product-specific CTA links did not preselect the enquiry form.
- Contact form did not capture an optional callback number.
- Search titles and descriptions were broad rather than aligned with product and service search intent.

## Implemented on this branch

1. Added product-specific demo/early-access CTAs on the homepage.
2. Added a primary demo/early-access CTA alongside the live product links on the Products page.
3. Expanded the enquiry selector to include Gym ERP, CBMS, RHEMA VBS and Rhema Intelligence.
4. Added optional Phone / WhatsApp field; it is included in the generated email draft only when supplied.
5. Added query-string preselection for `contact.html?interest=...`.
6. Updated page-specific SEO titles and descriptions in the Python build source and published HTML.
7. Kept existing navigation, design tokens, responsive layout, product destinations, contact email workflow, robots rules, canonical host and sitemap URLs intact.

## Important implementation notes

- The contact form remains a client-side email-draft workflow. It does not store leads in a database or send messages automatically.
- No WhatsApp number/link, analytics ID, testimonials, customer counts, pricing or performance claims were invented.
- Existing canonical URLs use `https://www.rhema.co.in`. Confirm the preferred www/non-www redirect at the DNS/hosting layer before changing canonical URLs.
- The public website could not be independently fetched during this implementation session; verify the deployed pages after the PR is reviewed and merged.

## QA checklist before merge

- Run `python www-source/build.py` and confirm all five HTML pages build successfully.
- Confirm the generated `dist/` output matches the tracked `www/` pages.
- Test each product CTA and confirm the correct enquiry option is preselected.
- Submit the contact form and verify the generated email includes the optional phone field when supplied.
- Test mobile navigation, light/dark appearance, keyboard focus and reduced-motion behavior.
- Validate metadata, canonical URLs, sitemap and structured data.
- Confirm contact email addresses and phone details remain correct.
- Deploy only after review and merge approval.

## Next marketing phase

- Connect GA4 and Microsoft Clarity after the owner supplies/creates the required account IDs.
- Verify Google Search Console and Bing Webmaster Tools properties.
- Build product-specific keyword maps and helpful landing-page content.
- Establish a lead tracker and follow-up workflow; optionally connect n8n after the lead destination is selected.
