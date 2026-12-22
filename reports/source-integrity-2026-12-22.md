# External source integrity review — December 22, 2026

The full generated publication was parsed for unique external HTTP(S) destinations and checked with redirects enabled. Confirmed `404 Not Found` destinations were traced back to their source modules before replacement. Access blocks, `202/203` responses, redirects, timeouts, and transient `5xx` responses were not relabeled as broken links.

Final sweep: **825 unique external destinations, zero confirmed 404 responses, one transport timeout** (`nps.gov`), plus separately retained transient or server-side `5xx` responses. The timeout and `5xx` group remain review candidates rather than fabricated repair claims.

## Repair scope

- Replaced moved New York OCM laboratory, home-cultivation, storage, and responsible-use destinations with current OCM consumer or adult-use information pages.
- Repaired current patient or program routes for Nevada, Kentucky, Washington, West Virginia, Delaware, California, North Dakota, Pennsylvania, and Ohio.
- Replaced moved CDC, FDA, NIST, USDA, DOE, ENERGY STAR, OSHA, Penn State Extension, University of Minnesota Extension, HUD, USFA, and University of Vermont sources with current official destinations.
- Retained source labels and scope boundaries; broad replacement pages are not presented as proof of a narrower legal or scientific conclusion.

## Verification boundary

HTTP status is a transport check, not a factual endorsement. Official pages can change after review; blocked or transient destinations require later rechecking. The site audit continues to validate local links, metadata, canonicals, structured data, sitemap parity, release-source records, and checked-in build parity on every deployment.
