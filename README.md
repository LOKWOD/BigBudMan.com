# BigBudMan.com

**Legal weed. Clear-headed guidance.**

Big Bud Man is a fast, zero-dependency editorial publication for adults 21+. It covers cannabis basics, labels, edibles, flower, vapes, terpenes, strain field notes, practical accessories, responsible use, and reviewed legal starting points for all 50 states. It does **not** sell cannabis.

## Included

- 461 indexable pages, including 149 strain field notes, 50 state-law guides, 167 practical guide-library entries, 73 gear guides, a chronological updates page, a dated searchable site index, and machine-readable coverage, source-review, link, and discovery-status inventories, plus custom thank-you and 404 pages
- 21+ age gate stored only in browser local storage
- Responsive editorial design with original studio imagery, custom graphics, and operating-system forced-color support
- Client-side site search with an on-device saved-reading manager and copyable reading list, searchable topic-filtered guide and gear libraries, strain filters, a searchable status-filtered 50-state law library, semantic current-page navigation, and a keyboard- and screen-reader-aware three-step guide finder
- Explicit representative-photo disclosures plus category-matched hemp, CBD-rich, CBG-dominant, and THC:CBD imagery
- Interactive Clear-Lane Finder
- Desktop and native mobile article tables of contents, reading progress, copy-link, citation, checklist-copy, and save-for-later controls, and clean print/PDF output
- Canonical URLs, search metadata, Open Graph, JSON-LD, XML sitemap, Atom update feed, robots, and web manifest
- Dependency-free Python generator and static-site audit, with checked-in entry-point compilation before checksum-verified source restoration and byte-for-byte checked-in publication parity
- GitHub Pages deployment, pull-request audit, and post-deploy live discovery-response workflows
- Newsletter and contact forms routed through FormSubmit

## Local build

```bash
cat source/bbm-tools.xz.part-* > /tmp/bbm-tools.tar.xz
sha256sum --check source/bbm-tools.sha256
tar -tJf /tmp/bbm-tools.tar.xz >/dev/null
tar -xJf /tmp/bbm-tools.tar.xz
python tools/build_site.py
python tools/audit_site.py _site
python -m http.server 8000 -d _site
```

Then open `http://localhost:8000`.

## Publishing

A push to `main` verifies the deployable source archive against its committed SHA-256 checksum, tests the archive, restores the generator, builds the full publication, checks every deployable file against its checked-in root copy, audits all pages, and deploys `_site` through GitHub Pages. After deployment, a retrying live gate compares the public manifest, sitemaps, robots declarations, and exact HTML of new, materially updated and declared supporting pages with the audited release. It verifies each page’s canonical and sitemap freshness date, but does not attest to search-engine indexing. A checksum, archive, parity, audit, or live-response failure stops or flags the release workflow.

## One-time launch items

1. In **Settings → Pages**, select **GitHub Actions** if it is not selected automatically.
2. Configure `bigbudman.com` as the custom domain and enable **Enforce HTTPS** after GitHub issues the certificate.
3. Submit either form once and approve FormSubmit’s activation email for `contact@bigbudman.com`. Until that activation is completed, messages will not deliver.
4. Add analytics only when a real site-specific token is available; no placeholder or fake analytics token is included.

## Editorial maintenance

Legal pages show a review date and link to the responsible state regulator, health department, commission, or legislature, plus the NCSL 50-state baseline and current DEA rulemaking record. Recheck every legal and health claim before materially changing those pages. See `/editorial-policy/` and `/affiliate-disclosure/` for publishing standards.


