#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from shutil import copy2, copytree, rmtree
from html import escape
from datetime import datetime, timedelta
import json
import hashlib
import re
from urllib.parse import urljoin, urlsplit

from site_core import (
    Page, DOMAIN, CONTACT_EMAIL, OCM, OCM_VERIFY, article_main, breadcrumbs,
    clean_text, footer, header, head, icon, layout, local, prefix_for, render_article,
    render_standard, search_dialog, age_gate, optimize_images, write_svg_assets, write_text,
)
from content_guides import GUIDE_PAGES
from content_strains import CANNABINOID_LABELS, STRAINS, STRAIN_PAGES, strain_page
from content_other import OTHER_ARTICLES, STANDARD_PAGES
from content_daily import DAILY_GEAR, DAILY_GUIDES
from content_sep26 import DAILY_GEAR as SEP26_GEAR, DAILY_GUIDES as SEP26_GUIDES
from content_sep27 import DAILY_GEAR as SEP27_GEAR, DAILY_GUIDES as SEP27_GUIDES
from content_sep28 import DAILY_GEAR as SEP28_GEAR, DAILY_GUIDES as SEP28_GUIDES
from content_sep29 import DAILY_GEAR as SEP29_GEAR, DAILY_GUIDES as SEP29_GUIDES
from content_sep30 import DAILY_GEAR as SEP30_GEAR, DAILY_GUIDES as SEP30_GUIDES
from content_oct1 import DAILY_GEAR as OCT1_GEAR, DAILY_GUIDES as OCT1_GUIDES
from content_oct2 import DAILY_GEAR as OCT2_GEAR, DAILY_GUIDES as OCT2_GUIDES
from content_oct3 import DAILY_GUIDES as OCT3_GUIDES, GEAR_OVERRIDES as OCT3_GEAR_OVERRIDES
from content_oct4 import DAILY_GUIDES as OCT4_GUIDES, GEAR_OVERRIDES as OCT4_GEAR_OVERRIDES
from content_oct5 import DAILY_GUIDES as OCT5_GUIDES, GEAR_OVERRIDES as OCT5_GEAR_OVERRIDES
from content_oct6 import DAILY_GUIDES as OCT6_GUIDES, GEAR_OVERRIDES as OCT6_GEAR_OVERRIDES
from content_oct7 import DAILY_GUIDES as OCT7_GUIDES, GEAR_OVERRIDES as OCT7_GEAR_OVERRIDES
from content_oct8 import DAILY_GUIDES as OCT8_GUIDES, GEAR_OVERRIDES as OCT8_GEAR_OVERRIDES, STRAIN_OVERRIDES as OCT8_STRAIN_OVERRIDES
from content_oct9 import DAILY_GUIDES as OCT9_GUIDES, GEAR_OVERRIDES as OCT9_GEAR_OVERRIDES
from content_oct10 import DAILY_GUIDES as OCT10_GUIDES, GEAR_OVERRIDES as OCT10_GEAR_OVERRIDES
from content_oct11 import DAILY_GUIDES as OCT11_GUIDES, GUIDE_OVERRIDES as OCT11_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT11_GEAR_OVERRIDES
from content_oct12 import GUIDE_OVERRIDES as OCT12_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT12_GEAR_OVERRIDES
from content_oct13 import GUIDE_OVERRIDES as OCT13_GUIDE_OVERRIDES, NEW_GEAR as OCT13_GEAR
from content_oct14 import GUIDE_OVERRIDES as OCT14_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT14_GEAR_OVERRIDES
from content_oct15 import GUIDE_OVERRIDES as OCT15_GUIDE_OVERRIDES, STRAIN_OVERRIDES as OCT15_STRAIN_OVERRIDES
from content_oct15_new import NEW_GUIDES as OCT15_NEW_GUIDES, NEW_GEAR as OCT15_NEW_GEAR
from content_oct16 import GUIDE_OVERRIDES as OCT16_GUIDE_OVERRIDES, NEW_GUIDES as OCT16_NEW_GUIDES
from content_oct17 import GUIDE_OVERRIDES as OCT17_GUIDE_OVERRIDES, NEW_GEAR as OCT17_GEAR
from content_oct18 import GUIDE_OVERRIDES as OCT18_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT18_GEAR_OVERRIDES
from content_oct19 import GUIDE_OVERRIDES as OCT19_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT19_GEAR_OVERRIDES
from content_oct20 import GUIDE_OVERRIDES as OCT20_GUIDE_OVERRIDES
from content_oct21 import GUIDE_OVERRIDES as OCT21_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT21_GEAR_OVERRIDES
from content_oct22 import GUIDE_OVERRIDES as OCT22_GUIDE_OVERRIDES, NEW_GUIDES as OCT22_NEW_GUIDES
from content_oct23 import GUIDE_OVERRIDES as OCT23_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT23_GEAR_OVERRIDES, NEW_GEAR as OCT23_GEAR, NEW_GUIDES as OCT23_GUIDES
from content_oct23_followup import NEW_GUIDES as OCT23_FOLLOWUP_GUIDES
from content_oct24 import GUIDE_OVERRIDES as OCT24_GUIDE_OVERRIDES, GEAR_OVERRIDES as OCT24_GEAR_OVERRIDES, NEW_GEAR as OCT24_GEAR
from content_oct24_followup import NEW_GUIDES as OCT24_FOLLOWUP_GUIDES, NEW_STRAINS as OCT24_FOLLOWUP_STRAINS, NEW_STRAIN_PAGES as OCT24_FOLLOWUP_STRAIN_PAGES
from content_oct25 import GUIDE_OVERRIDES as OCT25_GUIDE_OVERRIDES
from content_oct26 import GUIDE_OVERRIDES as OCT26_GUIDE_OVERRIDES, NEW_GUIDES as OCT26_NEW_GUIDES, OTHER_OVERRIDES as OCT26_OTHER_OVERRIDES
from content_oct27 import NEW_GEAR as OCT27_GEAR, NEW_GUIDES as OCT27_GUIDES
from content_oct28 import GEAR_OVERRIDES as OCT28_GEAR_OVERRIDES, NEW_GUIDES as OCT28_GUIDES
from content_oct29 import GEAR_OVERRIDES as OCT29_GEAR_OVERRIDES, NEW_GUIDES as OCT29_GUIDES
from content_oct30 import NEW_GEAR as OCT30_GEAR, NEW_GUIDES as OCT30_GUIDES
from content_oct31 import GEAR_OVERRIDES as OCT31_GEAR_OVERRIDES, NEW_GUIDES as OCT31_GUIDES
from content_nov1 import NEW_GEAR as NOV1_GEAR, NEW_GUIDES as NOV1_GUIDES
from content_nov2 import GUIDE_OVERRIDES as NOV2_GUIDE_OVERRIDES, NEW_GUIDES as NOV2_GUIDES
from content_nov3 import NEW_GEAR as NOV3_GEAR, NEW_GUIDES as NOV3_GUIDES
from content_nov4 import NEW_GEAR as NOV4_GEAR, NEW_GUIDES as NOV4_GUIDES
from content_nov5 import NEW_GEAR as NOV5_GEAR, NEW_GUIDES as NOV5_GUIDES
from content_nov6 import NEW_GEAR as NOV6_GEAR, NEW_GUIDES as NOV6_GUIDES
from content_nov7 import NEW_GEAR as NOV7_GEAR, NEW_GUIDES as NOV7_GUIDES
from content_nov8 import NEW_GEAR as NOV8_GEAR, NEW_GUIDES as NOV8_GUIDES
from content_nov9 import NEW_GEAR as NOV9_GEAR, NEW_GUIDES as NOV9_GUIDES, NEW_STRAINS as NOV9_STRAINS
from content_nov10 import NEW_GEAR as NOV10_GEAR, NEW_GUIDES as NOV10_GUIDES
from content_nov11 import NEW_GEAR as NOV11_GEAR, NEW_GUIDES as NOV11_GUIDES
from content_nov12 import NEW_GEAR as NOV12_GEAR, NEW_GUIDES as NOV12_GUIDES, NEW_STRAINS as NOV12_STRAINS, STATE_OVERRIDES as NOV12_STATE_OVERRIDES
from content_nov13 import EDITORIAL_POLICY_APPEND as NOV13_POLICY_APPEND, NEW_GEAR as NOV13_GEAR, NEW_GUIDES as NOV13_GUIDES, NEW_STRAINS as NOV13_STRAINS, PUBLICATION_MANIFEST as NOV13_PUBLICATION_MANIFEST
from content_nov14 import EDITORIAL_POLICY_APPEND as NOV14_POLICY_APPEND, NEW_GUIDES as NOV14_GUIDES, PUBLICATION_MANIFEST as NOV14_PUBLICATION_MANIFEST
from content_nov14_batch import NEW_GEAR as NOV14_BATCH_GEAR, NEW_GUIDES as NOV14_BATCH_GUIDES, NEW_STRAINS as NOV14_BATCH_STRAINS, PUBLICATION_MANIFEST as NOV14_BATCH_PUBLICATION_MANIFEST
from content_nov15 import EDITORIAL_POLICY_APPEND as NOV15_POLICY_APPEND, GEAR_OVERRIDES as NOV15_GEAR_OVERRIDES, NEW_GUIDES as NOV15_GUIDES, NEW_STRAIN_PAGES as NOV15_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV15_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV15_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV15_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV15_REVIEWED_RELATED_PATHS
from content_nov16 import EDITORIAL_POLICY_APPEND as NOV16_POLICY_APPEND, NEW_GEAR as NOV16_GEAR, NEW_GUIDES as NOV16_GUIDES, NEW_STRAIN_PAGES as NOV16_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV16_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV16_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV16_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV16_REVIEWED_RELATED_PATHS
from content_nov17 import EDITORIAL_POLICY_APPEND as NOV17_POLICY_APPEND, NEW_GEAR as NOV17_GEAR, NEW_GUIDES as NOV17_GUIDES, NEW_STRAIN_PAGES as NOV17_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV17_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV17_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV17_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV17_REVIEWED_RELATED_PATHS, STRAIN_OVERRIDES as NOV17_STRAIN_OVERRIDES
from content_nov18 import EDITORIAL_POLICY_APPEND as NOV18_POLICY_APPEND, NEW_GEAR as NOV18_GEAR, NEW_GUIDES as NOV18_GUIDES, NEW_STRAIN_PAGES as NOV18_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV18_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV18_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV18_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV18_REVIEWED_RELATED_PATHS
from content_nov19 import EDITORIAL_POLICY_APPEND as NOV19_POLICY_APPEND, NEW_GEAR as NOV19_GEAR, NEW_GUIDES as NOV19_GUIDES, NEW_STRAIN_PAGES as NOV19_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV19_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV19_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV19_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV19_REVIEWED_RELATED_PATHS
from content_nov20 import EDITORIAL_POLICY_APPEND as NOV20_POLICY_APPEND, NEW_GUIDES as NOV20_GUIDES, NEW_STRAIN_PAGES as NOV20_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV20_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV20_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV20_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV20_REVIEWED_RELATED_PATHS
from content_nov21 import EDITORIAL_POLICY_APPEND as NOV21_POLICY_APPEND, NEW_GEAR as NOV21_GEAR, NEW_GUIDES as NOV21_GUIDES, PUBLICATION_MANIFEST as NOV21_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV21_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV21_REVIEWED_RELATED_PATHS
from content_nov22 import AFFILIATE_DISCLOSURE_APPEND as NOV22_AFFILIATE_APPEND, EDITORIAL_POLICY_APPEND as NOV22_POLICY_APPEND, NEW_GEAR as NOV22_GEAR, NEW_GUIDES as NOV22_GUIDES, NEW_STRAIN_PAGES as NOV22_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV22_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV22_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV22_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV22_REVIEWED_RELATED_PATHS
from content_nov23 import EDITORIAL_POLICY_APPEND as NOV23_POLICY_APPEND, NEW_GEAR as NOV23_GEAR, NEW_GUIDES as NOV23_GUIDES, NEW_STRAIN_PAGES as NOV23_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV23_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV23_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV23_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV23_REVIEWED_RELATED_PATHS
from content_nov24 import EDITORIAL_POLICY_APPEND as NOV24_POLICY_APPEND, NEW_GEAR as NOV24_GEAR, NEW_GUIDES as NOV24_GUIDES, PUBLICATION_MANIFEST as NOV24_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV24_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV24_REVIEWED_RELATED_PATHS
from content_nov25 import EDITORIAL_POLICY_APPEND as NOV25_POLICY_APPEND, NEW_GEAR as NOV25_GEAR, NEW_GUIDES as NOV25_GUIDES, PUBLICATION_MANIFEST as NOV25_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV25_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV25_REVIEWED_RELATED_PATHS
from content_nov26 import EDITORIAL_POLICY_APPEND as NOV26_POLICY_APPEND, GEAR_OVERRIDES as NOV26_GEAR_OVERRIDES, NEW_GUIDES as NOV26_GUIDES, PUBLICATION_MANIFEST as NOV26_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV26_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV26_REVIEWED_RELATED_PATHS
from content_nov27 import EDITORIAL_POLICY_APPEND as NOV27_POLICY_APPEND, NEW_GEAR as NOV27_GEAR, NEW_GUIDES as NOV27_GUIDES, NEW_STRAIN_PAGES as NOV27_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV27_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV27_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV27_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV27_REVIEWED_RELATED_PATHS
from content_nov28 import EDITORIAL_POLICY_APPEND as NOV28_POLICY_APPEND, NEW_GEAR as NOV28_GEAR, NEW_GUIDES as NOV28_GUIDES, NEW_STRAIN_PAGES as NOV28_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV28_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV28_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV28_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV28_REVIEWED_RELATED_PATHS
from content_nov29 import EDITORIAL_POLICY_APPEND as NOV29_POLICY_APPEND, GEAR_OVERRIDES as NOV29_GEAR_OVERRIDES, NEW_GUIDES as NOV29_GUIDES, NEW_STRAIN_PAGES as NOV29_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV29_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV29_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV29_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV29_REVIEWED_RELATED_PATHS
from content_nov30 import EDITORIAL_POLICY_APPEND as NOV30_POLICY_APPEND, NEW_GEAR as NOV30_GEAR, NEW_GUIDES as NOV30_GUIDES, NEW_STRAIN_PAGES as NOV30_STRAIN_PAGES, NEW_STRAIN_RECORDS as NOV30_STRAIN_RECORDS, PUBLICATION_MANIFEST as NOV30_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as NOV30_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as NOV30_REVIEWED_RELATED_PATHS
from content_dec1 import EDITORIAL_POLICY_APPEND as DEC1_POLICY_APPEND, NEW_GEAR as DEC1_GEAR, NEW_GUIDES as DEC1_GUIDES, PUBLICATION_MANIFEST as DEC1_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC1_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as DEC1_REVIEWED_RELATED_PATHS
from content_dec2 import EDITORIAL_POLICY_APPEND as DEC2_POLICY_APPEND, NEW_GEAR as DEC2_GEAR, NEW_GUIDES as DEC2_GUIDES, NEW_STRAIN_PAGES as DEC2_STRAIN_PAGES, NEW_STRAIN_RECORDS as DEC2_STRAIN_RECORDS, PUBLICATION_MANIFEST as DEC2_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC2_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as DEC2_REVIEWED_RELATED_PATHS
from content_dec3 import EDITORIAL_POLICY_APPEND as DEC3_POLICY_APPEND, NEW_GEAR as DEC3_GEAR, NEW_GUIDES as DEC3_GUIDES, NEW_STRAIN_PAGES as DEC3_STRAIN_PAGES, NEW_STRAIN_RECORDS as DEC3_STRAIN_RECORDS, PUBLICATION_MANIFEST as DEC3_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC3_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as DEC3_REVIEWED_RELATED_PATHS
from content_dec4 import EDITORIAL_POLICY_APPEND as DEC4_POLICY_APPEND, NEW_GEAR as DEC4_GEAR, NEW_GUIDES as DEC4_GUIDES, PUBLICATION_MANIFEST as DEC4_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC4_RECIPROCAL_LINKS, REVIEWED_RELATED_PATHS as DEC4_REVIEWED_RELATED_PATHS
from content_dec5 import EDITORIAL_POLICY_APPEND as DEC5_POLICY_APPEND, GEAR_OVERRIDES as DEC5_GEAR_OVERRIDES, NEW_GUIDES as DEC5_GUIDES, PUBLICATION_MANIFEST as DEC5_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC5_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC5_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC5_REVIEWED_RELATED_PATHS
from content_dec6 import EDITORIAL_POLICY_APPEND as DEC6_POLICY_APPEND, NEW_GEAR as DEC6_GEAR, NEW_GUIDES as DEC6_GUIDES, NEW_STRAIN_PAGES as DEC6_STRAIN_PAGES, NEW_STRAIN_RECORDS as DEC6_STRAIN_RECORDS, PUBLICATION_MANIFEST as DEC6_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC6_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC6_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC6_REVIEWED_RELATED_PATHS
from content_dec7 import EDITORIAL_POLICY_APPEND as DEC7_POLICY_APPEND, NEW_GEAR as DEC7_GEAR, NEW_GUIDES as DEC7_GUIDES, NEW_STRAIN_PAGES as DEC7_STRAIN_PAGES, NEW_STRAIN_RECORDS as DEC7_STRAIN_RECORDS, PUBLICATION_MANIFEST as DEC7_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC7_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC7_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC7_REVIEWED_RELATED_PATHS
from content_dec8 import EDITORIAL_POLICY_APPEND as DEC8_POLICY_APPEND, NEW_GEAR as DEC8_GEAR, NEW_GUIDES as DEC8_GUIDES, PUBLICATION_MANIFEST as DEC8_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC8_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC8_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC8_REVIEWED_RELATED_PATHS
from content_dec9 import EDITORIAL_POLICY_APPEND as DEC9_POLICY_APPEND, NEW_GEAR as DEC9_GEAR, NEW_GUIDES as DEC9_GUIDES, PUBLICATION_MANIFEST as DEC9_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC9_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC9_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC9_REVIEWED_RELATED_PATHS
from content_dec10 import EDITORIAL_POLICY_APPEND as DEC10_POLICY_APPEND, GEAR_OVERRIDES as DEC10_GEAR_OVERRIDES, GUIDE_OVERRIDES as DEC10_GUIDE_OVERRIDES, NEW_GEAR as DEC10_GEAR, NEW_GUIDES as DEC10_GUIDES, PUBLICATION_MANIFEST as DEC10_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC10_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC10_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC10_REVIEWED_RELATED_PATHS
from content_dec11 import EDITORIAL_POLICY_APPEND as DEC11_POLICY_APPEND, NEW_GEAR as DEC11_GEAR, NEW_GUIDES as DEC11_GUIDES, PUBLICATION_MANIFEST as DEC11_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC11_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC11_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC11_REVIEWED_RELATED_PATHS
from content_dec12 import EDITORIAL_POLICY_APPEND as DEC12_POLICY_APPEND, NEW_GEAR as DEC12_GEAR, NEW_GUIDES as DEC12_GUIDES, PUBLICATION_MANIFEST as DEC12_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC12_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC12_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC12_REVIEWED_RELATED_PATHS
from content_dec13 import EDITORIAL_POLICY_APPEND as DEC13_POLICY_APPEND, NEW_GEAR as DEC13_GEAR, NEW_GUIDES as DEC13_GUIDES, NEW_STRAIN_PAGES as DEC13_STRAIN_PAGES, NEW_STRAIN_RECORDS as DEC13_STRAIN_RECORDS, PUBLICATION_MANIFEST as DEC13_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC13_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC13_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC13_REVIEWED_RELATED_PATHS
from content_dec14 import EDITORIAL_POLICY_APPEND as DEC14_POLICY_APPEND, NEW_GEAR as DEC14_GEAR, NEW_GUIDES as DEC14_GUIDES, PUBLICATION_MANIFEST as DEC14_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC14_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC14_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC14_REVIEWED_RELATED_PATHS
from content_dec15 import EDITORIAL_POLICY_APPEND as DEC15_POLICY_APPEND, NEW_GEAR as DEC15_GEAR, NEW_GUIDES as DEC15_GUIDES, PUBLICATION_MANIFEST as DEC15_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC15_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC15_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC15_REVIEWED_RELATED_PATHS
from content_dec16 import EDITORIAL_POLICY_APPEND as DEC16_POLICY_APPEND, NEW_GEAR as DEC16_GEAR, NEW_GUIDES as DEC16_GUIDES, PUBLICATION_MANIFEST as DEC16_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC16_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC16_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC16_REVIEWED_RELATED_PATHS
from content_dec17 import EDITORIAL_POLICY_APPEND as DEC17_POLICY_APPEND, GEAR_OVERRIDES as DEC17_GEAR_OVERRIDES, NEW_GEAR as DEC17_GEAR, NEW_GUIDES as DEC17_GUIDES, PUBLICATION_MANIFEST as DEC17_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC17_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC17_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC17_REVIEWED_RELATED_PATHS
from content_dec18 import EDITORIAL_POLICY_APPEND as DEC18_POLICY_APPEND, NEW_GEAR as DEC18_GEAR, NEW_GUIDES as DEC18_GUIDES, PUBLICATION_MANIFEST as DEC18_PUBLICATION_MANIFEST, RECIPROCAL_LINKS as DEC18_RECIPROCAL_LINKS, RELEASE_SOURCE_LEDGER as DEC18_RELEASE_SOURCE_LEDGER, REVIEWED_RELATED_PATHS as DEC18_REVIEWED_RELATED_PATHS
from content_state_laws import DEA_SOURCE, NCSL_SOURCE, REVIEW_DATE, STATE_LAWS, STATUS_DESCRIPTIONS, STATUS_LABELS

SOURCE = Path(__file__).resolve().parents[1]
OUT = SOURCE / "_site"

# Daily additions live in a small source module so the evergreen catalog files
# remain readable. They join the same build, search, sitemap, feed, and audit
# paths as every established article.
GUIDE_PAGES = GUIDE_PAGES + DAILY_GUIDES + SEP26_GUIDES + SEP27_GUIDES + SEP28_GUIDES + SEP29_GUIDES + SEP30_GUIDES + OCT1_GUIDES + OCT2_GUIDES + OCT3_GUIDES + OCT4_GUIDES + OCT5_GUIDES + OCT6_GUIDES + OCT7_GUIDES + OCT8_GUIDES + OCT9_GUIDES + OCT10_GUIDES + OCT11_GUIDES
_oct11_guides = {item["path"]: item for item in OCT11_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct11_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct12_guides = {item["path"]: item for item in OCT12_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct12_guides.get(item["path"], item) for item in GUIDE_PAGES]
OTHER_ARTICLES = OTHER_ARTICLES + DAILY_GEAR + SEP26_GEAR + SEP27_GEAR + SEP28_GEAR + SEP29_GEAR + SEP30_GEAR + OCT1_GEAR + OCT2_GEAR
_oct3_gear = {item["path"]: item for item in OCT3_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct3_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct4_gear = {item["path"]: item for item in OCT4_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct4_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct5_gear = {item["path"]: item for item in OCT5_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct5_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct6_gear = {item["path"]: item for item in OCT6_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct6_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct7_gear = {item["path"]: item for item in OCT7_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct7_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct8_gear = {item["path"]: item for item in OCT8_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct8_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct9_gear = {item["path"]: item for item in OCT9_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct9_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct10_gear = {item["path"]: item for item in OCT10_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct10_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct11_gear = {item["path"]: item for item in OCT11_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct11_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct12_gear = {item["path"]: item for item in OCT12_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct12_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct13_guides = {item["path"]: item for item in OCT13_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct13_guides.get(item["path"], item) for item in GUIDE_PAGES]
OTHER_ARTICLES = OTHER_ARTICLES + OCT13_GEAR
_oct14_guides = {item["path"]: item for item in OCT14_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct14_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct14_gear = {item["path"]: item for item in OCT14_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct14_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct8_strains = {item["path"]: item for item in OCT8_STRAIN_OVERRIDES}
STRAIN_PAGES = [_oct8_strains.get(item["path"], item) for item in STRAIN_PAGES]
_oct15_guides = {item["path"]: item for item in OCT15_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct15_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct15_strains = {item["path"]: item for item in OCT15_STRAIN_OVERRIDES}
STRAIN_PAGES = [_oct15_strains.get(item["path"], item) for item in STRAIN_PAGES]
GUIDE_PAGES = GUIDE_PAGES + OCT15_NEW_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + OCT15_NEW_GEAR
_oct16_guides = {item["path"]: item for item in OCT16_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct16_guides.get(item["path"], item) for item in GUIDE_PAGES]
GUIDE_PAGES = GUIDE_PAGES + OCT16_NEW_GUIDES
_oct17_guides = {item["path"]: item for item in OCT17_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct17_guides.get(item["path"], item) for item in GUIDE_PAGES]
OTHER_ARTICLES = OTHER_ARTICLES + OCT17_GEAR
_oct18_guides = {item["path"]: item for item in OCT18_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct18_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct18_gear = {item["path"]: item for item in OCT18_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct18_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct19_guides = {item["path"]: item for item in OCT19_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct19_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct19_gear = {item["path"]: item for item in OCT19_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct19_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct20_guides = {item["path"]: item for item in OCT20_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct20_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct21_guides = {item["path"]: item for item in OCT21_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct21_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct21_gear = {item["path"]: item for item in OCT21_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct21_gear.get(item["path"], item) for item in OTHER_ARTICLES]
_oct22_guides = {item["path"]: item for item in OCT22_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct22_guides.get(item["path"], item) for item in GUIDE_PAGES] + OCT22_NEW_GUIDES
_oct23_guides = {item["path"]: item for item in OCT23_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct23_guides.get(item["path"], item) for item in GUIDE_PAGES] + OCT23_GUIDES + OCT23_FOLLOWUP_GUIDES
_oct23_gear = {item["path"]: item for item in OCT23_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct23_gear.get(item["path"], item) for item in OTHER_ARTICLES] + OCT23_GEAR
_oct24_guides = {item["path"]: item for item in OCT24_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct24_guides.get(item["path"], item) for item in GUIDE_PAGES] + OCT24_FOLLOWUP_GUIDES
_oct24_gear = {item["path"]: item for item in OCT24_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct24_gear.get(item["path"], item) for item in OTHER_ARTICLES] + OCT24_GEAR
CANNABINOID_LABELS["cbdv"] = "CBDV-focused hemp"
STRAINS = STRAINS + OCT24_FOLLOWUP_STRAINS + NOV9_STRAINS + NOV12_STRAINS + NOV13_STRAINS
STRAIN_PAGES = STRAIN_PAGES + [strain_page(item) for item in NOV9_STRAINS + NOV12_STRAINS + NOV13_STRAINS]
STRAIN_PAGES = STRAIN_PAGES + OCT24_FOLLOWUP_STRAIN_PAGES
_oct25_guides = {item["path"]: item for item in OCT25_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct25_guides.get(item["path"], item) for item in GUIDE_PAGES]
_oct26_guides = {item["path"]: item for item in OCT26_GUIDE_OVERRIDES}
GUIDE_PAGES = [_oct26_guides.get(item["path"], item) for item in GUIDE_PAGES] + OCT26_NEW_GUIDES
_oct26_other = {item["path"]: item for item in OCT26_OTHER_OVERRIDES}
OTHER_ARTICLES = [_oct26_other.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + OCT27_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + OCT27_GEAR
GUIDE_PAGES = GUIDE_PAGES + OCT28_GUIDES
_oct28_gear = {item["path"]: item for item in OCT28_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct28_gear.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + OCT29_GUIDES
_oct29_gear = {item["path"]: item for item in OCT29_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct29_gear.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + OCT30_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + OCT30_GEAR
GUIDE_PAGES = GUIDE_PAGES + OCT31_GUIDES
_oct31_gear = {item["path"]: item for item in OCT31_GEAR_OVERRIDES}
OTHER_ARTICLES = [_oct31_gear.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + NOV1_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV1_GEAR
_nov2_guides = {item["path"]: item for item in NOV2_GUIDE_OVERRIDES}
GUIDE_PAGES = [_nov2_guides.get(item["path"], item) for item in GUIDE_PAGES] + NOV2_GUIDES
GUIDE_PAGES = GUIDE_PAGES + NOV3_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV3_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV4_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV4_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV5_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV5_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV6_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV6_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV7_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV7_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV8_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV8_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV9_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV9_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV10_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV10_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV11_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV11_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV12_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV12_GEAR
STATE_LAWS = [({**item, **NOV12_STATE_OVERRIDES[item["code"]]} if item["code"] in NOV12_STATE_OVERRIDES else item) for item in STATE_LAWS]
GUIDE_PAGES = GUIDE_PAGES + NOV13_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV13_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV14_GUIDES
GUIDE_PAGES = GUIDE_PAGES + NOV14_BATCH_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV14_BATCH_GEAR
STRAINS = STRAINS + NOV14_BATCH_STRAINS
STRAIN_PAGES = STRAIN_PAGES + [strain_page(item) for item in NOV14_BATCH_STRAINS]
GUIDE_PAGES = GUIDE_PAGES + NOV15_GUIDES
_nov15_gear = {item["path"]: item for item in NOV15_GEAR_OVERRIDES}
OTHER_ARTICLES = [_nov15_gear.get(item["path"], item) for item in OTHER_ARTICLES]
CANNABINOID_LABELS["industrial"] = "grain / fiber hemp"
STRAINS = STRAINS + NOV15_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV15_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV16_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV16_GEAR
STRAINS = STRAINS + NOV16_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV16_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV17_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV17_GEAR
STRAINS = STRAINS + NOV17_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV17_STRAIN_PAGES
_nov17_strains = {item["path"]: item for item in NOV17_STRAIN_OVERRIDES}
STRAIN_PAGES = [_nov17_strains.get(item["path"], item) for item in STRAIN_PAGES]
GUIDE_PAGES = GUIDE_PAGES + NOV18_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV18_GEAR
STRAINS = STRAINS + NOV18_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV18_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV19_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV19_GEAR
STRAINS = STRAINS + NOV19_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV19_STRAIN_PAGES
CANNABINOID_LABELS["hemp"] = "documented hemp cultivar"
STRAINS = STRAINS + NOV20_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV20_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV20_GUIDES
GUIDE_PAGES = GUIDE_PAGES + NOV21_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV21_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV22_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV22_GEAR
STRAINS = STRAINS + NOV22_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV22_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV23_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV23_GEAR
STRAINS = STRAINS + NOV23_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV23_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV24_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV24_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV25_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV25_GEAR
GUIDE_PAGES = GUIDE_PAGES + NOV26_GUIDES
_nov26_gear = {item["path"]: item for item in NOV26_GEAR_OVERRIDES}
OTHER_ARTICLES = [_nov26_gear.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + NOV27_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV27_GEAR
STRAINS = STRAINS + NOV27_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV27_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV28_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV28_GEAR
STRAINS = STRAINS + NOV28_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV28_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV29_GUIDES
_nov29_gear = {item["path"]: item for item in NOV29_GEAR_OVERRIDES}
OTHER_ARTICLES = [_nov29_gear.get(item["path"], item) for item in OTHER_ARTICLES]
STRAINS = STRAINS + NOV29_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV29_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + NOV30_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + NOV30_GEAR
STRAINS = STRAINS + NOV30_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + NOV30_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC1_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC1_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC2_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC2_GEAR
STRAINS = STRAINS + DEC2_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + DEC2_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC3_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC3_GEAR
STRAINS = STRAINS + DEC3_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + DEC3_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC4_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC4_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC5_GUIDES
_dec5_gear = {item["path"]: item for item in DEC5_GEAR_OVERRIDES}
OTHER_ARTICLES = [_dec5_gear.get(item["path"], item) for item in OTHER_ARTICLES]
GUIDE_PAGES = GUIDE_PAGES + DEC6_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC6_GEAR
STRAINS = STRAINS + DEC6_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + DEC6_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC7_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC7_GEAR
STRAINS = STRAINS + DEC7_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + DEC7_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC8_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC8_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC9_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC9_GEAR
_dec10_guides = {item["path"]: item for item in DEC10_GUIDE_OVERRIDES}
GUIDE_PAGES = [_dec10_guides.get(item["path"], item) for item in GUIDE_PAGES] + DEC10_GUIDES
_dec10_gear = {item["path"]: item for item in DEC10_GEAR_OVERRIDES}
OTHER_ARTICLES = [_dec10_gear.get(item["path"], item) for item in OTHER_ARTICLES] + DEC10_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC11_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC11_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC12_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC12_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC13_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC13_GEAR
STRAINS = STRAINS + DEC13_STRAIN_RECORDS
STRAIN_PAGES = STRAIN_PAGES + DEC13_STRAIN_PAGES
GUIDE_PAGES = GUIDE_PAGES + DEC14_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC14_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC15_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC15_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC16_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC16_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC17_GUIDES
_dec17_gear = {item["path"]: item for item in DEC17_GEAR_OVERRIDES}
OTHER_ARTICLES = [_dec17_gear.get(item["path"], item) for item in OTHER_ARTICLES] + DEC17_GEAR
GUIDE_PAGES = GUIDE_PAGES + DEC18_GUIDES
OTHER_ARTICLES = OTHER_ARTICLES + DEC18_GEAR

# November 6 connects both new resources from established, intent-matched
# pages. These are editorial paths, not generic recent-post links, and the
# reviewed date records the material navigation improvement.
_nov6_guide_links = {
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": (
        "guides/cannabis-blood-donation-eligibility-guide/",
        "DONOR SCREENING",
        "Prepare a precise cannabis and blood-donation eligibility question",
    ),
    "guides/cannabis-heart-rate-blood-pressure-safety/index.html": (
        "guides/cannabis-blood-donation-eligibility-guide/",
        "BLOOD DONATION",
        "Keep cannabis use, current function, medication, and center rules separate",
    ),
    "guides/secondhand-cannabis-smoke-indoor-air/index.html": (
        "gear/cannabis-smoke-air-quality-monitor-buying-guide/",
        "AIR MONITORING",
        "Choose sensors by pollutant, data need, placement, and safety boundary",
    ),
    "guides/cannabis-home-fire-safety-plan/index.html": (
        "gear/cannabis-smoke-air-quality-monitor-buying-guide/",
        "MONITOR BOUNDARY",
        "Keep air monitors separate from required smoke and carbon-monoxide alarms",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 6, 2026", "related": [*item["related"], _nov6_guide_links[item["path"]]]}
     if item["path"] in _nov6_guide_links else item)
    for item in GUIDE_PAGES
]

_nov6_gear_links = {
    "gear/air-purifier-cannabis-smoke-odor-guide/index.html": (
        "gear/cannabis-smoke-air-quality-monitor-buying-guide/",
        "MEASURE FIRST",
        "Compare monitor channels, data access, placement, and first-year cost",
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/cannabis-smoke-air-quality-monitor-buying-guide/",
        "SENSOR WORKFLOW",
        "Turn an indoor-air question into a three-monitor comparison",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 6, 2026", "related": [*item["related"], _nov6_gear_links[item["path"]]]}
     if item["path"] in _nov6_gear_links else item)
    for item in OTHER_ARTICLES
]

# The complete November 14 batch adds distinct cultivar, equipment, and
# laboratory-literacy routes. These links come from established pages that
# already own the adjacent decision; they are not generic recent-post links.
_nov14_batch_guide_links = {
    "guides/read-a-label/index.html": (
        "strains/hash-plant/", "CULTIVAR NAME BOUNDARY", "Keep the attributed breeder story separate from product form, finished producer, lot, and report"
    ),
    "guides/cannabis-flower-freshness-package-date-buying-guide/index.html": (
        "strains/hash-plant/", "NAMED FLOWER EXAMPLE", "Apply source, identity, date, condition, lot-report, and recall checks to Hash Plant"
    ),
    "guides/new-york-home-cannabis-harvest-drying-curing-log/index.html": (
        "gear/cannabis-drying-rack-buying-guide/", "DRYING SUPPORT", "Compare usable area, spacing, room fit, air-path boundaries, cleaning, access, returns, and cost"
    ),
    "guides/cannabis-certificate-of-analysis-coa-guide/index.html": (
        "guides/cannabis-lab-report-detection-quantitation-limits-guide/", "ND · LOD · LOQ", "Translate detection, quantitation, reporting, uncertainty, and decision boundaries without inventing zero"
    ),
    "guides/cannabis-contaminant-test-results-guide/index.html": (
        "guides/cannabis-lab-report-detection-quantitation-limits-guide/", "REPORTING LIMITS", "Keep analyte, matrix, method, result, qualifier, unit, limits, and decision rule together"
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_batch_guide_links[item["path"]]]}
     if item["path"] in _nov14_batch_guide_links else item)
    for item in GUIDE_PAGES
]

_nov14_batch_gear_links = {
    "gear/home-grow-temperature-humidity-monitor-buying-guide/index.html": (
        "gear/cannabis-drying-rack-buying-guide/", "RACK + ROOM", "Keep support area, sensor placement, circulation, moisture removal, inspection access, and failure response together"
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_batch_gear_links[item["path"]]]}
     if item["path"] in _nov14_batch_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 10 connects the diabetes safety record and concentrate-container
# decision system from established pages that already own adjacent clinical,
# product-format, storage, and equipment decisions.
_nov10_guide_links = {
    "guides/cannabis-cbd-medication-interactions/index.html": (
        "guides/cannabis-diabetes-blood-sugar-dka-safety/",
        "DIABETES + MEDICINES",
        "Keep glucose, ketone, insulin, medicine, cannabis, symptom, and emergency records together",
    ),
    "guides/cannabinoid-hyperemesis-syndrome-warning-signs/index.html": (
        "guides/cannabis-diabetes-blood-sugar-dka-safety/",
        "DIABETES + VOMITING",
        "Do not let a CHS label hide DKA, dehydration, or another urgent cause",
    ),
    "guides/cannabis-concentrates-dabs-label-safety-guide/index.html": (
        "gear/cannabis-concentrate-container-buying-guide/",
        "CONTAINER SYSTEM",
        "Preserve the retail package and compare contact, fit, closure, identity, care, and locked storage",
    ),
    "guides/storage/index.html": (
        "gear/cannabis-concentrate-container-buying-guide/",
        "CONCENTRATE CONTAINERS",
        "Keep the original package, exact lot, secondary organizer, and household lock as separate layers",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 10, 2026", "related": [*item["related"], _nov10_guide_links[item["path"]]]}
     if item["path"] in _nov10_guide_links else item)
    for item in GUIDE_PAGES
]

_nov10_gear_links = {
    "gear/cannabis-stash-jar-buying-guide/index.html": (
        "gear/cannabis-concentrate-container-buying-guide/",
        "CONCENTRATE-SPECIFIC FIT",
        "Add contact-path, lid-intrusion, liner, identity, and original-package boundaries",
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/cannabis-concentrate-container-buying-guide/",
        "CONTAINER WORKFLOW",
        "Run exact containers through contact, usable fit, claims, care, returns, and first-year cost",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 10, 2026", "related": [*item["related"], _nov10_gear_links[item["path"]]]}
     if item["path"] in _nov10_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 7 connects both new resources from established, intent-matched
# pages. The review date records a material navigation improvement.
_nov7_guide_links = {
    "guides/cannabis-cbd-chronic-pain-evidence-guide/index.html": (
        "guides/cannabis-migraine-headache-evidence-guide/",
        "MIGRAINE EVIDENCE",
        "Keep one route-specific acute trial inside its real evidence boundaries",
    ),
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": (
        "guides/cannabis-migraine-headache-evidence-guide/",
        "HEADACHE HANDOFF",
        "Bring a bounded evidence question and a dated symptom record",
    ),
    "guides/cannabis-home-fire-safety-plan/index.html": (
        "gear/home-grow-ventilation-fan-buying-guide/",
        "FAN SAFETY",
        "Check airflow purpose, controls, mounting, power, recalls, and failure states",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 7, 2026", "related": [*item["related"], _nov7_guide_links[item["path"]]]}
     if item["path"] in _nov7_guide_links else item)
    for item in GUIDE_PAGES
]

_nov7_gear_links = {
    "gear/home-grow-temperature-humidity-monitor-buying-guide/index.html": (
        "gear/home-grow-ventilation-fan-buying-guide/",
        "AIRFLOW SYSTEM",
        "Match the monitoring question to the fan, air path, controls, and acceptance test",
    ),
    "gear/home-grow-timer-controller-buying-guide/index.html": (
        "gear/home-grow-ventilation-fan-buying-guide/",
        "FAN CONTROL",
        "Require exact motor compatibility, safe minimum speed, restart behavior, and override",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 7, 2026", "related": [*item["related"], _nov7_gear_links[item["path"]]]}
     if item["path"] in _nov7_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 8 links the caregiver plan and access-control buyer's guide from
# established pages that already own the adjacent intent.
_nov8_guide_links = {
    "guides/cannabis-driving-impairment-sober-timer/index.html": (
        "guides/cannabis-caregiving-sober-adult-handoff-plan/",
        "CAREGIVING HANDOFF",
        "Name the sober adult, care job, transport plan, storage, and response route",
    ),
    "guides/cannabis-child-resistant-packaging-home-storage-guide/index.html": (
        "gear/cannabis-lockbox-buying-guide/",
        "LOCKBOX CHECKLIST",
        "Compare access, interior fit, relock behavior, recovery, claims, and cost",
    ),
    "guides/cannabis-older-adults-medication-fall-safety/index.html": (
        "guides/cannabis-caregiving-sober-adult-handoff-plan/",
        "CARE TRANSFER",
        "Keep medicines, mobility, transport, access, and backup responsibility together",
    ),
    "guides/storage/index.html": (
        "gear/cannabis-lockbox-buying-guide/",
        "ACCESS CONTROL",
        "Keep original packaging inside a measured, locked, failure-tested system",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 8, 2026", "related": [*item["related"], _nov8_guide_links[item["path"]]]}
     if item["path"] in _nov8_guide_links else item)
    for item in GUIDE_PAGES
]

_nov8_gear_links = {
    "gear/smell-proof-storage/index.html": (
        "gear/cannabis-lockbox-buying-guide/",
        "ACCESS-CONTROL SYSTEM",
        "Compare users, original-package capacity, lock failure, evidence, and ownership cost",
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/cannabis-lockbox-buying-guide/",
        "LOCKBOX WORKFLOW",
        "Put three exact enclosures through the same access, fit, claim, recall, and cost screen",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 8, 2026", "related": [*item["related"], _nov8_gear_links[item["path"]]]}
     if item["path"] in _nov8_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 9 connects the relocation checklist and watering-equipment screen
# from established pages that already own adjacent law, disposal, grow, and
# buying decisions.
_nov9_guide_links = {
    "guides/cannabis-official-source-directory/index.html": (
        "guides/cannabis-moving-day-relocation-checklist/",
        "MOVING-DAY ROUTE",
        "Verify the origin, route, destination, property, carrier, product, and date before packing",
    ),
    "guides/cannabis-product-disposal-decision-guide/index.html": (
        "guides/cannabis-moving-day-relocation-checklist/",
        "RELOCATION EXIT",
        "Choose a verified no-transport outcome before a state-line or international move",
    ),
    "guides/new-york-home-cannabis-grow-planner/index.html": (
        "gear/home-grow-watering-tools-buying-guide/",
        "WATER PATH",
        "Map source, lift, delivery, runoff, wet safety, care, and cost before buying equipment",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 9, 2026", "related": [*item["related"], _nov9_guide_links[item["path"]]]}
     if item["path"] in _nov9_guide_links else item)
    for item in GUIDE_PAGES
]

_nov9_gear_links = {
    "gear/home-grow-ph-ec-meter-buying-guide/index.html": (
        "gear/home-grow-watering-tools-buying-guide/",
        "DELIVERY SYSTEM",
        "Keep the measurement question separate from vessels, pumps, tubing, spills, power, and cleaning",
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/home-grow-watering-tools-buying-guide/",
        "WATERING TOOL WORKFLOW",
        "Compare exact models by task, wet path, measured delivery, safety, care, recalls, and first-year cost",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 9, 2026", "related": [*item["related"], _nov9_gear_links[item["path"]]]}
     if item["path"] in _nov9_gear_links else item)
    for item in OTHER_ARTICLES
]

# Preserve the newer review date where November 10 pages add contextual links
# to articles that also participated in the November 9 cluster.
_nov10_reviewed_paths = set(_nov10_guide_links) | set(_nov10_gear_links)
GUIDE_PAGES = [
    ({**item, "updated": "November 10, 2026"} if item["path"] in _nov10_reviewed_paths else item)
    for item in GUIDE_PAGES
]
OTHER_ARTICLES = [
    ({**item, "updated": "November 10, 2026"} if item["path"] in _nov10_reviewed_paths else item)
    for item in OTHER_ARTICLES
]

# November 11 connects the PTSD evidence boundary and exact-device charging
# system from established pages that already own adjacent clinical and hardware
# decisions. The routes are deliberately narrow so they add context rather
# than manufacturing generic cross-links.
_nov11_guide_links = {
    "guides/cannabis-anxiety-paranoia-psychosis-warning-signs/index.html": (
        "guides/cannabis-ptsd-evidence-safety-guide/",
        "PTSD EVIDENCE",
        "Separate short-term relief reports from treatment evidence, function, and urgent warning signs",
    ),
    "guides/cannabis-tolerance-dependence-withdrawal/index.html": (
        "guides/cannabis-ptsd-evidence-safety-guide/",
        "PTSD + USE PATTERN",
        "Track PTSD care, tolerance, withdrawal, function, and treatment participation in separate lanes",
    ),
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": (
        "guides/cannabis-ptsd-evidence-safety-guide/",
        "PTSD CLINICIAN HANDOFF",
        "Bring the exact product, pattern, treatment, function, and evidence questions to the visit",
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 11, 2026", "related": [*item["related"], _nov11_guide_links[item["path"]]]}
     if item["path"] in _nov11_guide_links else item)
    for item in GUIDE_PAGES
]

_nov11_gear_links = {
    "gear/510-thread-vape-battery-safety/index.html": (
        "gear/cannabis-device-charger-cable-buying-guide/",
        "CHARGING SYSTEM",
        "Match the exact device, battery, port, cable, power source, instructions, condition, and recall status",
    ),
    "gear/dry-herb-vaporizer-buying-safety-guide/index.html": (
        "gear/cannabis-device-charger-cable-buying-guide/",
        "CHARGER + CABLE",
        "Verify maker-supported charging parts and a visible, attended charging setup",
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/cannabis-device-charger-cable-buying-guide/",
        "CHARGING WORKFLOW",
        "Compare replacement parts by documented compatibility, condition, recalls, returns, and total cost",
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 11, 2026", "related": [*item["related"], _nov11_gear_links[item["path"]]]}
     if item["path"] in _nov11_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 12 connects the sleep-apnea evidence boundary and the grow-room
# moisture system from established pages that own adjacent decisions.
_nov12_guide_links = {
    "guides/cbd-hemp-flower-label-legal-guide/index.html": (
        "strains/cherry-blonde-cbd/", "CBD CULTIVAR RECORD", "Separate breeder identity, university-trial context, the finished lot, and the current product rule"
    ),
    "guides/cannabis-certificate-of-analysis-coa-guide/index.html": (
        "strains/cherry-blonde-cbd/", "LOT-MATCH EXAMPLE", "Apply the package, lot, dates, units, panels, and report-status chain to a named CBD cultivar"
    ),
    "guides/cannabis-cbd-and-sleep/index.html": (
        "guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "SLEEP APNEA", "Separate sedation and perceived sleep from measured airway, oxygen, treatment, and next-day outcomes"
    ),
    "guides/cannabis-next-day-impairment-evidence-guide/index.html": (
        "guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "OSA + NEXT DAY", "Keep sleepiness, residual impairment, treatment status, and task demands in separate lanes"
    ),
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": (
        "guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "SLEEP-CLINIC HANDOFF", "Bring OSA treatment, exact product, co-use, night observations, and next-day function to the visit"
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 12, 2026", "related": [*item["related"], _nov12_guide_links[item["path"]]]}
     if item["path"] in _nov12_guide_links else item)
    for item in GUIDE_PAGES
]

_nov12_gear_links = {
    "gear/home-grow-ventilation-fan-buying-guide/index.html": (
        "gear/home-grow-dehumidifier-buying-guide/", "MOISTURE LOAD", "Size moisture removal, drainage, heat, electrical fit, recalls, and cost beside the room air path"
    ),
    "gear/home-grow-temperature-humidity-monitor-buying-guide/index.html": (
        "gear/home-grow-dehumidifier-buying-guide/", "CONTROL + VERIFICATION", "Use independent measurements to verify the room response and acceptance test"
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/home-grow-dehumidifier-buying-guide/", "DEHUMIDIFIER WORKFLOW", "Compare capacity conditions, drainage, efficiency, operating range, recalls, service, and first-year cost"
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 12, 2026", "related": [*item["related"], _nov12_gear_links[item["path"]]]}
     if item["path"] in _nov12_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 13 connects the symbol reference and infusion-appliance workflow
# from established pages that already own the complete-label, kitchen-safety,
# cleaning, and comparison decisions.
_nov13_guide_links = {
    "guides/read-a-label/index.html": (
        "guides/cannabis-warning-symbol-package-icon-guide/", "WARNING SYMBOLS", "Interpret the jurisdiction-specific mark without substituting it for identity, quantity, lot, testing, or legal permission"
    ),
    "guides/cannabis-terms-label-lab-glossary/index.html": (
        "guides/cannabis-warning-symbol-package-icon-guide/", "PACKAGE ICONS", "Keep a regulated symbol inside its jurisdiction, product category, rule version, and evidence boundary"
    ),
    "guides/cannabis-package-seal-tamper-evidence-checklist/index.html": (
        "guides/cannabis-warning-symbol-package-icon-guide/", "SYMBOL + PACKAGE", "Separate a required mark from closure, seal, damage, lot, seller, and complaint evidence"
    ),
    "guides/cannabis-shared-kitchen-edible-safety-plan/index.html": (
        "gear/cannabis-infusion-appliance-buying-guide/", "INFUSION APPLIANCE", "Compare the exact kitchen job, food-contact path, cross-contact, cleaning, household access, recalls, returns, and cost"
    ),
    "guides/edibles/index.html": (
        "gear/cannabis-infusion-appliance-buying-guide/", "KITCHEN EQUIPMENT", "Keep appliance claims separate from potency, serving, delayed effects, storage, and impairment"
    ),
    "guides/cannabis-certificate-of-analysis-coa-guide/index.html": (
        "strains/abacus-cbd-hemp/", "TRIAL VS LOT", "Keep university cultivar research separate from the finished package, lot, dates, units, panels, and report status"
    ),
    "guides/cbd-hemp-flower-label-legal-guide/index.html": (
        "strains/abacus-cbd-hemp/", "ABACUS FIELD NOTE", "Separate agricultural trial identity, neighboring names, finished-lot evidence, and the current product rule"
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 13, 2026", "related": [*item["related"], _nov13_guide_links[item["path"]]]}
     if item["path"] in _nov13_guide_links else item)
    for item in GUIDE_PAGES
]

_nov13_gear_links = {
    "gear/cannabis-tool-cleaning-kit/index.html": (
        "gear/cannabis-infusion-appliance-buying-guide/", "INFUSION CLEANING", "Map every food-contact surface, allowed care method, inspection point, wear part, drying step, and retirement line"
    ),
    "gear/cannabis-gear-comparison-worksheet/index.html": (
        "gear/cannabis-infusion-appliance-buying-guide/", "APPLIANCE WORKFLOW", "Compare three exact machines by intended use, capacity, food-contact path, cleaning, recalls, returns, service, and first-year cost"
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 13, 2026", "related": [*item["related"], _nov13_gear_links[item["path"]]]}
     if item["path"] in _nov13_gear_links else item)
    for item in OTHER_ARTICLES
]

# November 14 connects the seed-storage record from the established lawful
# starter-material, home-grow planning, inventory, and access-control paths.
_nov14_guide_links = {
    "guides/new-york-cannabis-seed-clone-buying-guide/index.html": (
        "guides/cannabis-seed-storage-record-guide/", "SEED STORAGE HANDOFF", "Carry source, identity, date, count, condition, temperature, moisture, access, and opening history forward"
    ),
    "guides/new-york-home-cannabis-grow-planner/index.html": (
        "guides/cannabis-seed-storage-record-guide/", "BEFORE PLANTING", "Recheck law and property rules, then preserve the seed identity, condition, count, storage, and opening record"
    ),
}
GUIDE_PAGES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_guide_links[item["path"]]]}
     if item["path"] in _nov14_guide_links else item)
    for item in GUIDE_PAGES
]

_nov14_gear_links = {
    "gear/cannabis-inventory-label-record-kit/index.html": (
        "guides/cannabis-seed-storage-record-guide/", "SEED INVENTORY", "Preserve the original packet, source, private code, dates, count, storage envelope, openings, condition, and planting decision"
    ),
    "gear/cannabis-lockbox-buying-guide/index.html": (
        "guides/cannabis-seed-storage-record-guide/", "SEED ACCESS CONTROL", "Fit the packet and outer container inside a measured enclosure with tested relock, recovery, placement, and household boundaries"
    ),
}
OTHER_ARTICLES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_gear_links[item["path"]]]}
     if item["path"] in _nov14_gear_links else item)
    for item in OTHER_ARTICLES
]

# Later daily link passes may touch some established pages that also support
# the complete November 14 batch. Preserve the newest material review date.
_nov14_batch_reviewed_guides = set(_nov14_batch_guide_links)
_nov14_batch_reviewed_gear = set(_nov14_batch_gear_links)
GUIDE_PAGES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_batch_guide_links[item["path"]]]}
     if item["path"] in _nov14_batch_reviewed_guides else item)
    for item in GUIDE_PAGES
]
OTHER_ARTICLES = [
    ({**item, "updated": "November 14, 2026", "related": [*item["related"], _nov14_batch_gear_links[item["path"]]]}
     if item["path"] in _nov14_batch_reviewed_gear else item)
    for item in OTHER_ARTICLES
]

# Publishing integrity is part of the public editorial standard: the source
# archive is checksum-verified and tested before publication.
for _policy in STANDARD_PAGES:
    if _policy["path"] == "editorial-policy/index.html":
        _policy["updated"] = "October 16, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed August 26, 2026</p>',
            '<p class="update-line">Policy reviewed October 16, 2026</p>',
        ) + '''<h2>Publishing integrity</h2><p>The page generator and source modules are stored in a versioned deployable archive. Automated publication checks verify that archive against its committed SHA-256 checksum, test that it can be read, and stop deployment before extraction when either check fails. The same build then checks unique titles and descriptions, canonical and social metadata, structured data, internal references, sitemap and search coverage, accessible table behavior, responsive safeguards, and the dated publication manifest. Passing automation does not prove a health, legal, laboratory, or product claim; it makes the published source and discovery surfaces reproducible and easier to audit.</p>'''
        _policy["body"] += '''<h2>Link and section integrity</h2><p>Publication checks now validate the destination document and the named section for every local link that contains a URL fragment. This includes same-page jump navigation and links from one article to a specific section of another. A link can no longer pass merely because the file exists while its <code>#section</code> target is missing. The check decodes the fragment, reads the generated destination's IDs, and stops publication on a mismatch.</p>'''
        _policy["body"] += '''<h2>Structured-data identity</h2><p>Every generated page publishes separate, stable identifiers for the organization, website, webpage, and—when present—the article. The webpage identifies the article as its main entity, while the article points back to the webpage that contains it. Automated checks reject duplicate identifiers, missing identity nodes, an article that reuses the webpage identifier, or a broken main-entity relationship. Structured data describes the published page for machines; it does not add evidence, expertise, endorsement, ratings, or claims that readers cannot see.</p>'''
        _policy["body"] += '''<h2>CSS delivery integrity</h2><p>The production build bundles the site's maintained style modules into one deployable stylesheet and removes the development chunks. This prevents the browser from discovering a chain of additional render-blocking <code>@import</code> requests after the first stylesheet arrives. The publication audit rejects a deployed stylesheet that still contains CSS imports or split <code>styles-*.css</code> files. Bundling changes delivery, not the visual rules or editorial content.</p>'''
        _policy["body"] += '''<h2>Breadcrumb identity</h2><p>Every indexable page now includes a machine-readable breadcrumb trail that mirrors its visible collection path: home, the relevant guide, gear, strain, or legal library, and the current page. The trail uses canonical HTTPS URLs and names already visible on the site. Automated checks reject missing, malformed, or noncanonical breadcrumb nodes. Breadcrumb markup describes site organization; it does not add claims, ratings, authorship, or endorsements.</p>'''
        _policy["body"] += '''<h2>Accessible form defenses</h2><p>Spam-trap fields remain outside the keyboard focus order and are also hidden from assistive technology. This prevents a field that is intentionally meaningless to people from being announced as an unexplained form control. Publication checks inspect every deployed honeypot field and stop the build unless both safeguards are present. This changes accessibility semantics without weakening form delivery or collecting additional information.</p>'''
        _policy["updated"] = "October 17, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 16, 2026</p>',
            '<p class="update-line">Policy reviewed October 17, 2026</p>',
        )
        _policy["body"] += '''<h2>Single-stop responsive tables</h2><p>Wide tables are placed inside keyboard-focusable, labeled regions so keyboard users can reach and horizontally scroll them on narrow screens. When an author has already provided that region, the generator does not add a second focus stop to the nested table. Publication checks reject redundant nested focus targets and require the wrapper to expose a named region. This keeps the full table and its semantic rows and columns intact while making the interaction less repetitive.</p>'''
        _policy["updated"] = "October 18, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 17, 2026</p>',
            '<p class="update-line">Policy reviewed October 18, 2026</p>',
        )
        _policy["body"] += '''<h2>Current-page and current-location navigation</h2><p>The breadcrumb identifies the exact page with <code>aria-current="page"</code>. On detail pages, the primary navigation identifies the containing library with <code>aria-current="location"</code> instead of incorrectly claiming that the library hub is the current page. The exact hub continues to use <code>aria-current="page"</code>. Publication checks reject a missing current breadcrumb or a detail page whose collection context is not exposed. This gives assistive technology two accurate levels of orientation without changing URLs or visible labels.</p>'''
        _policy["updated"] = "October 19, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 18, 2026</p>',
            '<p class="update-line">Policy reviewed October 19, 2026</p>',
        )
        _policy["body"] += '''<h2>Atom feed authorship</h2><p>The publication feed carries one explicit editorial author at feed level so every entry inherits a named, linked source identity under the Atom format. The feed remains a machine-readable discovery surface, not proof that an article is correct. Publication checks parse the XML, require the canonical feed and site links, require the editorial author name and About-page URI, and reject entries without the required title, identifier, link, update time, and summary fields.</p>'''
        _policy["updated"] = "October 20, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 19, 2026</p>',
            '<p class="update-line">Policy reviewed October 20, 2026</p>',
        )
        _policy["body"] += '''<h2>Accessible collection filters</h2><p>The guide, gear, strain, and 50-state libraries expose each filter group by name, identify every filter as a button, publish its initial pressed state, and point search, sort, and filter controls to the result collection they change. The live script keeps <code>aria-pressed</code> synchronized with the visible selection and the polite result count announces changes without moving focus. Publication checks reject missing result IDs, unlinked controls, absent initial state, or filter buttons that could submit a surrounding form. These semantics describe the existing interaction; they do not hide results from search engines or create a separate assistive-technology experience.</p>'''
        _policy["updated"] = "October 21, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 20, 2026</p>',
            '<p class="update-line">Policy reviewed October 21, 2026</p>',
        )
        _policy["body"] += '''<h2>Age-gate focus isolation</h2><p>When the adult confirmation is visible, the page outside its modal dialog is removed from the keyboard and assistive-technology interaction path with the browser's inert behavior. Tab and Shift+Tab remain inside the dialog, the question is programmatically described, the declined state receives focus, and admitting an adult restores the page and the prior focus target. Publication checks reject a deployment that loses the isolation, focus loop, described dialog, decline focus, or release path. The confirmation remains a browser-local access prompt; it does not establish identity, location, legal eligibility, or a purchase right.</p>'''
        _policy["updated"] = "October 22, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 21, 2026</p>',
            '<p class="update-line">Policy reviewed October 22, 2026</p>',
        )
        _policy["body"] += '''<h2>Contextual inbound-link floor</h2><p>Every guide and gear detail page must receive links from at least two distinct HTML pages: its complete collection hub and one or more contextual pages. The publication audit builds the generated link graph, ignores the mechanical site index and update log for this check, counts unique source documents rather than repeated links, and stops deployment when a detail page is reachable only through its hub. This protects crawl discovery and reader orientation without manufacturing unrelated links or treating link count as authority.</p>'''
        _policy["updated"] = "October 23, 2026"
        _policy["body"] = _policy["body"].replace(
            '<p class="update-line">Policy reviewed October 22, 2026</p>',
            '<p class="update-line">Policy reviewed October 23, 2026</p>',
        )
        _policy["body"] += '''<h2>Sitemap date integrity</h2><p>The canonical XML sitemap and the legacy Search Console compatibility endpoint must contain the same complete URL and last-modified records. Each date must be valid, must match the page's visible and structured review date, and cannot be later than the current publication batch. The robots directive must name the canonical HTTPS sitemap. Publication checks reject duplicate locations, missing or malformed dates, a legacy payload that drifts from the canonical file, or a page-to-sitemap date mismatch. A last-modified date records a material editorial or publication change; it is not an instruction to rank a page or proof that a search engine has recrawled it.</p>'''

# October 24 trust work is maintained in source, not only in the rendered
# snapshot. It documents who is accountable, the research workflow, testing
# limits, commercial separation, corrections, and automation boundaries.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "about/index.html":
        _standard["description"] = "How Big Bud Man researches, sources, reviews, corrects, tests, updates, and separates independent cannabis education from commercial influence."
        _standard["dek"] = "Who publishes this site, what the editorial team actually does, where the evidence comes from, and how readers can challenge a claim."
        _standard["updated"] = "October 24, 2026"
        _standard["body"] += '''<h2 id="ownership">Ownership and responsibility</h2><p>Big Bud Man is an independently operated cannabis-education publication based in Central New York. The Big Bud Man Editorial Team is the named publisher and is responsible for source selection, page scope, writing, review, corrections, and the final publication decision. The site is not a dispensary, laboratory, medical practice, law firm, testing authority, regulator, or product-certification service.</p><h2 id="method">How a page is made</h2><ol class="numbered-list"><li><b>Define one reader decision.</b><p>Each page begins with the question it can answer and the claims it must not make.</p></li><li><b>Inventory the site.</b><p>Titles, slugs, core intent, recent additions, and related pages are checked before a new URL is approved.</p></li><li><b>Use a source hierarchy.</b><p>Law begins with statutes, regulators, courts, and official guidance. Health and science begin with government health agencies, systematic reviews, clinical guidance, standards bodies, and original research. Brand and retailer material can document a product claim but cannot validate it.</p></li><li><b>Write the limits beside the fact.</b><p>Sample, method, population, jurisdiction, date, product, route, uncertainty, and evidence gaps stay attached to the conclusion.</p></li><li><b>Connect the page.</b><p>New work must have a useful collection path and contextual links in both directions; isolated pages and cosmetic keyword variants are rejected.</p></li><li><b>Run publication checks.</b><p>The build checks metadata, structured data, internal links and fragments, accessibility rules, sitemap and search coverage, page identity, source-archive integrity, and the dated publication manifest before deployment.</p></li></ol><h2 id="testing">Testing and firsthand-experience boundary</h2><p>Unless a page explicitly names a documented test, Big Bud Man has not purchased, handled, used, measured, laboratory-tested, clinically evaluated, or personally experienced the product or method discussed. We do not turn manufacturer specifications, consumer anecdotes, generated examples, or another publication's test into our own firsthand claim. Buying guides are evidence and decision frameworks—not disguised reviews.</p><h2 id="commercial">Commercial separation</h2><p>The repository currently contains no approved affiliate tracking ID or active affiliate program. When commercial links are introduced, the relationship must be disclosed near the link, qualifying links must use sponsored and nofollow markup, and payment cannot determine coverage, ranking, conclusion, or correction. No cannabis sale, unverified discount, scarcity claim, or generic product insertion is allowed.</p><h2 id="updates">Updates, corrections, and dates</h2><p>A visible reviewed date means the page received a material source, accuracy, usability, or publication review on that date; it does not guarantee that every external rule or product remains unchanged. Significant factual corrections are made in the page and, when useful to readers, explained in the publication update surfaces. To challenge a statement, send the page URL, exact passage, reason, and strongest primary source through the <a href="../contact/">contact form</a>. A correction does not require agreement with the page's tone, but it does require evidence.</p><h2 id="automation">Automation and human accountability</h2><p>Automation assists with research organization, drafts, consistency, link checks, structured data, builds, and deployment monitoring. It does not supply missing firsthand experience, professional licensure, laboratory competence, personal interviews, or legal authority. Published claims remain the responsibility of the editorial team named on the page. The complete <a href="../editorial-policy/">editorial policy</a> documents the current rules and automated gates.</p>'''
    elif _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 24, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 23, 2026</p>',
            '<p class="update-line">Policy reviewed October 24, 2026</p>',
        )
        _standard["body"] += '''<h2>Collection identity</h2><p>The guide, gear, strain, and 50-state law hubs publish an <code>ItemList</code> whose names, canonical URLs, positions, and total count match the cards visible in that collection. The list describes editorial organization; it is not a ranking, recommendation order, rating, inventory claim, or statement that every item is equally current. Publication checks compare the machine-readable list with the rendered cards and reject missing, duplicated, noncanonical, out-of-order, or hidden members.</p>'''

# October 25 makes release-date claims testable. The manifest names every
# discovery surface materially changed by the batch, and the audit rejects a
# visible/schema/sitemap date that drifts from that release.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 25, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 24, 2026</p>',
            '<p class="update-line">Policy reviewed October 25, 2026</p>',
        )
        _standard["body"] += '''<h2>Release freshness contract</h2><p>Each publication manifest names the homepage, collection hubs, trust pages, or articles materially changed by that release. The audit converts those canonical URLs to local files, requires each one to exist, and compares the manifest date with its primary structured-data <code>dateModified</code> value and canonical-sitemap <code>lastmod</code>. This prevents a changed discovery surface from quietly retaining an older machine-readable date. The manifest cannot make an unchanged page look fresh: a page is listed only when its content, organization, trust record, or publication behavior changed materially.</p>'''

# October 26 makes the review date shown on every guide and gear collection
# card part of the publication contract instead of unaudited interface copy.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 26, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 25, 2026</p>',
            '<p class="update-line">Policy reviewed October 26, 2026</p>',
        )
        _standard["body"] += '''<h2>Collection-card review-date parity</h2><p>Every guide and gear collection card exposes the destination article's review date in machine-readable form. The publication audit resolves each card URL, reads the destination article's primary structured-data <code>dateModified</code>, and rejects a missing destination, malformed card date, duplicate route, or mismatch. This prevents a library card from advertising a fresher or older review than the page itself. A matching date records editorial review parity; it does not prove every external rule or product remains current.</p>'''

# October 27 makes every machine-readable Article citation an exact reflection
# of the official-source links readers can inspect on that page.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 27, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 26, 2026</p>',
            '<p class="update-line">Policy reviewed October 27, 2026</p>',
        )
        _standard["body"] += '''<h2>Visible citation parity</h2><p>When an article has an official-sources panel, its Article structured data publishes those same URLs as citations in the same order. The generator derives the machine-readable list from the visible source links; editors cannot add a hidden citation only for crawlers. Publication checks reject a missing, extra, reordered, non-HTTPS, or invisible citation. Citation markup identifies the evidence trail—it does not prove that a source supports every sentence, convert inference into fact, or replace careful reading of scope, date, population, jurisdiction, and uncertainty.</p>'''

# October 28 makes heading hierarchy a deployment gate instead of a manual
# spot check. The rule follows the rendered document, including navigation,
# article content, related reading, footer, dialogs, and search interface.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 28, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 27, 2026</p>',
            '<p class="update-line">Policy reviewed October 28, 2026</p>',
        )
        _standard["body"] += '''<h2>Heading hierarchy integrity</h2><p>Every generated HTML document must begin its heading outline with the single page-level <code>h1</code> and may not jump over a level when a new subsection begins. The publication audit reads headings in rendered order and rejects an outline such as <code>h2</code> directly followed by <code>h4</code>. Lower levels may return to a higher level when a section closes. This safeguard protects keyboard and assistive-technology navigation without forcing visual size to determine document structure; typography remains a separate CSS decision.</p>'''

# October 29 makes printable evidence self-identifying outside the browser.
# Every article PDF carries its canonical URL and review date, and official
# source destinations remain visible after link interactivity is lost.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 29, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 28, 2026</p>',
            '<p class="update-line">Policy reviewed October 29, 2026</p>',
        )
        _standard["body"] += '''<h2>Print and PDF citation integrity</h2><p>Every article's print output includes the canonical HTTPS URL and visible editorial review date so a worksheet or PDF remains identifiable after it leaves the browser. The printed official-source panel exposes each destination URL in text because an underlined label alone is not inspectable on paper. Publication checks require the provenance block, exact page URL, matching review date, and print-only source-URL rules on every article. Printing preserves the evidence trail; it does not freeze a source, establish that a claim remains current, or replace checking the live page for corrections.</p>'''

# October 30 preserves usable controls and state indicators when a visitor's
# operating system replaces the publication palette with a forced-color theme.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 30, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 29, 2026</p>',
            '<p class="update-line">Policy reviewed October 30, 2026</p>',
        )
        _standard["body"] += '''<h2>Forced-color interface integrity</h2><p>The production stylesheet honors operating-system forced-color and high-contrast themes with system colors for page surfaces, controls, links, selected filters, status badges, focus indicators, and progress elements. Decorative images and shadows may disappear, but a button, link, input, table boundary, active state, warning, and keyboard focus must remain distinguishable without relying on the publication's green, amber, red, or pink palette. Publication checks reject a stylesheet that loses the forced-color media query, system-color tokens, selected-state rule, or focus fallback. This support follows the visitor's chosen palette; it does not claim conformance for every browser, extension, or assistive configuration.</p>'''

# October 31 makes the checked-in Python entry points independently readable
# before the canonical source archive is allowed to restore or replace them.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "October 31, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 30, 2026</p>',
            '<p class="update-line">Policy reviewed October 31, 2026</p>',
        )
        _standard["body"] += '''<h2>Checked-in source entry-point integrity</h2><p>The repository's checked-in build and audit entry points must decode as UTF-8 Python and compile before the deployment workflow extracts the canonical source archive. This preflight prevents a valid archive from silently masking a binary-corrupted or syntactically invalid <code>tools/build_site.py</code> or <code>tools/audit_site.py</code> in the public source tree. The workflow still verifies the archive checksum, tests the archive, restores the complete generator, builds the publication, and runs the full site audit. Source readability does not prove editorial correctness; it makes the build path inspectable and stops a class of repository-integrity failure earlier.</p>'''

# November 1 makes the public files in the repository a byte-for-byte witness
# of the same generated tree that passed the deployment audit.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 1, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed October 31, 2026</p>',
            '<p class="update-line">Policy reviewed November 1, 2026</p>',
        )
        _standard["body"] += '''<h2>Checked-in publication parity</h2><p>After the generator builds <code>_site</code>, the publication audit compares every deployable file byte for byte with the corresponding checked-in public file at repository root. A missing or different HTML page, stylesheet, script, image, feed, manifest, robots file, sitemap, custom-domain file, or other deployed asset stops publication. This prevents the repository's browseable pages from drifting away from the exact artifact GitHub Pages receives. The parity check proves file identity, not factual correctness; health, legal, product, image, link, metadata, and accessibility checks remain separate gates.</p>'''

# November 2 makes public inventory claims testable. The README summary must
# match the generated indexable, guide, gear, strain, and state-guide counts.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 2, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 1, 2026</p>',
            '<p class="update-line">Policy reviewed November 2, 2026</p>',
        )
        _standard["body"] += '''<h2>Documented publication-inventory parity</h2><p>The repository README states the current indexable-page, strain-field-note, state-law-guide, practical-guide, and gear-guide counts. The publication audit derives those same numbers from the generated sitemap, page titles, and visible collection cards, then rejects a release when any documented count drifts. This turns a public size claim into a release gate and prevents yesterday's inventory from surviving after today's pages are published. Matching counts prove catalog parity—not the accuracy, usefulness, or freshness of every page.</p>'''

# November 3 extends the release gate through the deployed transport layer.
# A successful upload is not enough when a cache, MIME type, or stale response
# can still break the exact discovery surface a crawler receives.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 3, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 2, 2026</p>',
            '<p class="update-line">Policy reviewed November 3, 2026</p>',
        )
        _standard["body"] += '''<h2>Deployed discovery-response integrity</h2><p>After GitHub Pages reports a successful deployment, a separate live-response gate retries through expected cache convergence and compares the public publication manifest with the checked-in release, the canonical XML sitemap with the generated URL and last-modified set, and the robots sitemap declaration with the canonical HTTPS address. It also requests every dated freshness surface and checks its canonical URL. The canonical sitemap must return HTTP 200 with an XML content type. This gate can detect a stale artifact, transport error, wrong MIME type, missing route, or mismatched discovery payload; it does not prove that a search engine crawled, accepted, indexed, or ranked a URL. Search Console property submissions—including removal of a retired WordPress endpoint—remain a separate property-owner task.</p>'''

# November 4 makes review context visible inside the site's global search and
# proves that each result date matches the destination page and sitemap.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 4, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 3, 2026</p>',
            '<p class="update-line">Policy reviewed November 4, 2026</p>',
        )
        _standard["body"] += '''<h2>Search-result review-date parity</h2><p>Every result in the site's global search and saved-reading view now exposes the destination page's editorial review date. The generated search record carries both an ISO date and a readable label derived from the same page object used for structured data and the sitemap. Publication checks require every indexable URL exactly once, reject missing or malformed dates, and compare each search date with the destination's primary <code>dateModified</code> and canonical-sitemap <code>lastmod</code>. A matching date supplies useful review context; it does not promise that an external law, product, source, or search ranking has not changed.</p>'''

# November 5 exposes the original publication date beside the review date on
# every article and makes both visible dates auditable against metadata and
# structured data. Readers can now distinguish new work from later review.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 5, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 4, 2026</p>',
            '<p class="update-line">Policy reviewed November 5, 2026</p>',
        )
        _standard["body"] += '''<h2>Visible publication-history parity</h2><p>Every article now displays both its first-published date and latest editorial review date in the reading header and print/PDF provenance block. Publication checks compare those visible dates with the page's <code>article:published_time</code>, <code>article:modified_time</code>, and primary Article structured data, reject a publication date after the review date, and require the same history to survive printing. This makes a new article distinguishable from an older article that was materially reviewed. Matching dates document publication history; they do not prove that every external source, rule, product, or claim remains unchanged.</p>'''

# November 6 makes every table header's row or column relationship explicit.
# The renderer supplies the semantics and the audit prevents regression.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 6, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 5, 2026</p>',
            '<p class="update-line">Policy reviewed November 6, 2026</p>',
        )
        _standard["body"] += '''<h2>Semantic table-header integrity</h2><p>Every generated data table now gives column headers <code>scope="col"</code> and row headers <code>scope="row"</code>. These explicit relationships help assistive technology announce the right label as a reader moves through a dense comparison, checklist, or evidence matrix. The publication audit inspects every table, rejects an unscoped header, and rejects a column or row header with the wrong scope. Header scope improves navigation; it does not make the table's evidence, measurements, or conclusions more certain.</p>'''

# November 7 gives each repeated brand image an explicit fetch role. The
# visible header and age gate can request the shared asset promptly, while the
# below-the-fold footer does not compete for decode work.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 7, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 6, 2026</p>',
            '<p class="update-line">Policy reviewed November 7, 2026</p>',
        )
        _standard["body"] += '''<h2>Brand-image loading integrity</h2><p>The header and age-confirmation brand image are marked for eager, high-priority loading because either can be the first visible branded asset. The repeated footer image is explicitly lazy-loaded so it does not compete for decode work before a reader reaches the page end. All three keep intrinsic dimensions and asynchronous decoding to reduce layout movement and main-thread blocking. Publication checks inspect those three roles on every generated page and stop the build if priority, loading, dimensions, or decoding semantics regress. Loading hints improve delivery behavior; they do not change editorial claims or guarantee a specific performance score on every device or network.</p>'''

# November 8 keeps the collapsed mobile navigation out of the accessibility
# tree and keyboard order, and makes the toggle state and Escape behavior
# match the visual state.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 8, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 7, 2026</p>',
            '<p class="update-line">Policy reviewed November 8, 2026</p>',
        )
        _standard["body"] += '''<h2>Mobile-navigation state integrity</h2><p>The collapsed mobile navigation uses the native <code>hidden</code> state, so its links are not presented to assistive technology or keyboard users before the menu opens. The toggle's <code>aria-expanded</code> value and accessible name change with the visible state. Escape closes an open menu and restores focus to the toggle; crossing the desktop breakpoint also closes it. Publication checks require the initial hidden state and each script behavior. These controls keep interface state consistent; they do not change page hierarchy, URLs, or editorial content.</p>'''

# November 9 gives the native site-search dialog an explicit accessible name
# and description instead of relying on visual heading proximity.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 9, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 8, 2026</p>',
            '<p class="update-line">Policy reviewed November 9, 2026</p>',
        )
        _standard["body"] += '''<h2>Site-search dialog naming integrity</h2><p>The native site-search dialog uses an explicit <code>aria-labelledby</code> relationship to its visible heading and an <code>aria-describedby</code> relationship to concise search instructions. This gives the modal a stable programmatic name and purpose when it opens, while the search field keeps its own label and dynamic results remain in a polite live region. Publication checks require unique dialog labels and their matching targets on every generated page. Accessible naming improves orientation; it does not change search ranking, index membership, or editorial conclusions.</p>'''

# November 10 makes the homepage guide finder expose its question, progress,
# and result changes to keyboard and assistive-technology users.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 10, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 9, 2026</p>',
            '<p class="update-line">Policy reviewed November 10, 2026</p>',
        )
        _standard["body"] += '''<h2>Guide-finder progression integrity</h2><p>The homepage's three-question guide finder exposes each question as a named group, identifies the current step through a polite progress status, removes inactive questions from the accessibility tree, and moves keyboard focus to the next question or resulting recommendation after an answer. Every answer is an explicit non-submit button; restarting restores the first question and its focus target. Publication checks reject missing group names, hidden-state controls, progress semantics, result focus, or reset behavior. The finder routes readers to existing editorial pages; it does not diagnose, personalize medical advice, save a profile, or rank a commercial product.</p>'''

# Keep new reference pages inside established topic clusters. These reciprocal
# links are editorial navigation, not an attempt to manufacture link signals.
for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 11, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 10, 2026</p>',
            '<p class="update-line">Policy reviewed November 11, 2026</p>',
        )
        _standard["body"] += '''<h2>Fresh static discovery path</h2><p>The complete site index publishes a dated, server-rendered list of every indexable page plus a separate fourteen-day recently updated section. Its optional browser filter changes only what a reader sees after the full HTML arrives; every crawl path remains present without JavaScript. Each entry includes a visible review date, and publication checks compare the index with the same source catalog that produces search, the Atom feed, and both canonical and legacy sitemap surfaces. This improves discovery and auditability; it does not control when an external search engine processes a submitted sitemap or indexes a URL.</p>'''

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 13, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 11, 2026</p>',
            '<p class="update-line">Policy reviewed November 13, 2026</p>',
        )
        _standard["body"] += NOV13_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 14, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 13, 2026</p>',
            '<p class="update-line">Policy reviewed November 14, 2026</p>',
        )
        _standard["body"] += NOV14_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 15, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 14, 2026</p>',
            '<p class="update-line">Policy reviewed November 15, 2026</p>',
        )
        _standard["body"] += NOV15_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 16, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 15, 2026</p>',
            '<p class="update-line">Policy reviewed November 16, 2026</p>',
        )
        _standard["body"] += NOV16_POLICY_APPEND
        _standard["updated"] = "November 17, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 16, 2026</p>',
            '<p class="update-line">Policy reviewed November 17, 2026</p>',
        )
        _standard["body"] += NOV17_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 18, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 17, 2026</p>',
            '<p class="update-line">Policy reviewed November 18, 2026</p>',
        )
        _standard["body"] += NOV18_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 19, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 18, 2026</p>',
            '<p class="update-line">Policy reviewed November 19, 2026</p>',
        )
        _standard["body"] += NOV19_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 20, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 19, 2026</p>',
            '<p class="update-line">Policy reviewed November 20, 2026</p>',
        )
        _standard["body"] += NOV20_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 21, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 20, 2026</p>',
            '<p class="update-line">Policy reviewed November 21, 2026</p>',
        )
        _standard["body"] += NOV21_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 22, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 21, 2026</p>',
            '<p class="update-line">Policy reviewed November 22, 2026</p>',
        )
        _standard["body"] += NOV22_POLICY_APPEND
    elif _standard["path"] == "affiliate-disclosure/index.html":
        _standard["updated"] = "November 22, 2026"
        _standard["dek"] = "Current status first: no live editorial link earns Big Bud Man a purchase commission. If that changes, the relationship will be disclosed before the link."
        _standard["body"] = NOV22_AFFILIATE_APPEND + _standard["body"]

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 23, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 22, 2026</p>',
            '<p class="update-line">Policy reviewed November 23, 2026</p>',
        )
        _standard["body"] += NOV23_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 24, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 23, 2026</p>',
            '<p class="update-line">Policy reviewed November 24, 2026</p>',
        )
        _standard["body"] += NOV24_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 25, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 24, 2026</p>',
            '<p class="update-line">Policy reviewed November 25, 2026</p>',
        )
        _standard["body"] += NOV25_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 26, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 25, 2026</p>',
            '<p class="update-line">Policy reviewed November 26, 2026</p>',
        )
        _standard["body"] += NOV26_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 27, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 26, 2026</p>',
            '<p class="update-line">Policy reviewed November 27, 2026</p>',
        )
        _standard["body"] += NOV27_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 28, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 27, 2026</p>',
            '<p class="update-line">Policy reviewed November 28, 2026</p>',
        )
        _standard["body"] += NOV28_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 29, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 28, 2026</p>',
            '<p class="update-line">Policy reviewed November 29, 2026</p>',
        )
        _standard["body"] += NOV29_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "November 30, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 29, 2026</p>',
            '<p class="update-line">Policy reviewed November 30, 2026</p>',
        )
        _standard["body"] += NOV30_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 1, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed November 30, 2026</p>',
            '<p class="update-line">Policy reviewed December 1, 2026</p>',
        )
        _standard["body"] += DEC1_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 2, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 1, 2026</p>',
            '<p class="update-line">Policy reviewed December 2, 2026</p>',
        )
        _standard["body"] += DEC2_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 3, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 2, 2026</p>',
            '<p class="update-line">Policy reviewed December 3, 2026</p>',
        )
        _standard["body"] += DEC3_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 4, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 3, 2026</p>',
            '<p class="update-line">Policy reviewed December 4, 2026</p>',
        )
        _standard["body"] += DEC4_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 5, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 4, 2026</p>',
            '<p class="update-line">Policy reviewed December 5, 2026</p>',
        )
        _standard["body"] += DEC5_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 6, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 5, 2026</p>',
            '<p class="update-line">Policy reviewed December 6, 2026</p>',
        )
        _standard["body"] += DEC6_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 7, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 6, 2026</p>',
            '<p class="update-line">Policy reviewed December 7, 2026</p>',
        )
        _standard["body"] += DEC7_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 8, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 7, 2026</p>',
            '<p class="update-line">Policy reviewed December 8, 2026</p>',
        )
        _standard["body"] += DEC8_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 9, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 8, 2026</p>',
            '<p class="update-line">Policy reviewed December 9, 2026</p>',
        )
        _standard["body"] += DEC9_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 10, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 9, 2026</p>',
            '<p class="update-line">Policy reviewed December 10, 2026</p>',
        )
        _standard["body"] += DEC10_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 11, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 10, 2026</p>',
            '<p class="update-line">Policy reviewed December 11, 2026</p>',
        )
        _standard["body"] += DEC11_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 12, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 11, 2026</p>',
            '<p class="update-line">Policy reviewed December 12, 2026</p>',
        )
        _standard["body"] += DEC12_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 13, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 12, 2026</p>',
            '<p class="update-line">Policy reviewed December 13, 2026</p>',
        )
        _standard["body"] += DEC13_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 14, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 13, 2026</p>',
            '<p class="update-line">Policy reviewed December 14, 2026</p>',
        )
        _standard["body"] += DEC14_POLICY_APPEND
        _standard["body"] += DEC15_POLICY_APPEND

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 15, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 14, 2026</p>',
            '<p class="update-line">Policy reviewed December 15, 2026</p>',
        )

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 16, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 15, 2026</p>',
            '<p class="update-line">Policy reviewed December 16, 2026</p>',
        )
        _standard["body"] += DEC16_POLICY_APPEND
    elif _standard["path"] == "affiliate-disclosure/index.html":
        _standard["updated"] = "December 16, 2026"
        _standard["body"] = _standard["body"].replace(
            "Commercial status reviewed November 22, 2026",
            "Commercial status reviewed December 16, 2026",
        ).replace(
            "As of November 22, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
            "As of December 16, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
        )

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 17, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 16, 2026</p>',
            '<p class="update-line">Policy reviewed December 17, 2026</p>',
        )
        _standard["body"] += DEC17_POLICY_APPEND
    elif _standard["path"] == "affiliate-disclosure/index.html":
        _standard["updated"] = "December 17, 2026"
        _standard["body"] = _standard["body"].replace(
            "Commercial status reviewed December 16, 2026",
            "Commercial status reviewed December 17, 2026",
        ).replace(
            "As of December 16, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
            "As of December 17, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
        )

for _standard in STANDARD_PAGES:
    if _standard["path"] == "editorial-policy/index.html":
        _standard["updated"] = "December 18, 2026"
        _standard["body"] = _standard["body"].replace(
            '<p class="update-line">Policy reviewed December 17, 2026</p>',
            '<p class="update-line">Policy reviewed December 18, 2026</p>',
        )
        _standard["body"] += DEC18_POLICY_APPEND
    elif _standard["path"] == "affiliate-disclosure/index.html":
        _standard["updated"] = "December 18, 2026"
        _standard["body"] = _standard["body"].replace(
            "Commercial status reviewed December 17, 2026",
            "Commercial status reviewed December 18, 2026",
        ).replace(
            "As of December 17, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
            "As of December 18, 2026, Big Bud Man has no approved active affiliate program or tracking ID configured",
        )

RECIPROCAL_RELATED = {
    "guides/full-spectrum-broad-spectrum-cbd-isolate/index.html": [
        ("guides/cbd-drinks-powders-label-buying-guide/", "CBD DRINKS", "Apply spectrum language to a beverage lot"),
        ("guides/cbd-hemp-flower-label-legal-guide/", "HEMP FLOWER", "Verify the package, lot, total THC, and rule"),
        ("guides/cannabis-drug-testing-thc-results-guide/", "TESTING", "Understand CBD and THC test risk"),
    ],
    "guides/cannabis-101/index.html": [
        ("guides/delta-8-thc-label-safety-guide/", "DELTA-8 THC", "Separate intoxicating THC from hemp and CBD framing"),
        ("guides/cannabis-terms-label-lab-glossary/", "GLOSSARY", "Decode 48 cannabis terms"),
    ],
    "guides/read-a-label/index.html": [
        ("guides/cannabis-edible-label-math-checker/", "EDIBLE MATH", "Cross-check serving, unit, and package totals"),
        ("guides/cannabis-edible-allergen-ingredient-label-guide/", "INGREDIENTS + ALLERGENS", "Run the food-safety check before the cannabinoid math"),
        ("guides/cannabis-product-price-label-comparison-calculator/", "PRICE MATH", "Normalize three like-for-like packages"),
        ("guides/cannabis-package-seal-tamper-evidence-checklist/", "PACKAGE CONDITION", "Check the seal, closure, label, lot, and complaint route before opening"),
    ],
    "guides/cbd-gummies-label-buying-guide/index.html": [("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Compare gummies with drinks, oils, capsules, lozenges, sprays, and powders"),("guides/cannabis-edible-allergen-ingredient-label-guide/", "ALLERGEN CHECK", "Read ingredients and cross-contact language")],
    "guides/cannabis-product-complaint-adverse-event-reporting/index.html": [
        ("guides/cannabis-official-source-directory/", "SOURCE DIRECTORY", "Choose the agency or service that owns each part of the problem"),
        ("guides/delta-8-thc-label-safety-guide/", "DELTA-8 THC", "Preserve the exact cannabinoid, product, lot, and route"),
        ("guides/cannabis-edible-allergen-ingredient-label-guide/", "ALLERGEN RECORD", "Keep the reaction, label, lot, and product problem separate"),
    ],
    "guides/cannabis-beverages-label-timing-buying-guide/index.html": [("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Keep route, timing, label units, ingredients, and value together"),("guides/cbd-drinks-powders-label-buying-guide/", "CBD FORMAT", "Audit CBD drinks and powders separately from THC beverages")],
    "guides/cbd-oil-tincture-label-buying-guide/index.html": [("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Compare oil with solid units, drinks, lozenges, sprays, and powders"),("guides/cbd-drinks-powders-label-buying-guide/", "DRINK FORMAT", "Rebuild the serving math for a beverage or powder")],
    "guides/cbd-capsules-softgels-label-buying-guide/index.html": [("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Compare fixed units with drinks, oils, lozenges, sprays, and powders")],
    "guides/edibles/index.html": [("guides/cannabis-edible-label-math-checker/", "CHECK THE MATH", "Reconcile serving, piece, and package totals"),("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Compare gummies and other edibles with drinks, oils, capsules, lozenges, sprays, and powders")],
    "guides/vapes/index.html": [
        ("guides/disposable-vape-vs-510-cartridge-comparison/", "DEVICE CHOICE", "Compare an integrated pen with a 510 system"),
        ("guides/cannabis-smoke-vape-lung-health-guide/", "LUNG HEALTH", "Compare smoke, aerosol, and warning signs"),
        ("gear/510-thread-vape-battery-safety/", "BATTERY SAFETY", "Match the cartridge, battery, charger, controls, and recall record"),
    ],
    "guides/flower/index.html": [
        ("guides/cannabis-flower-freshness-package-date-buying-guide/", "FRESHNESS", "Audit dates, seal, lot evidence, condition, and recall status"),
        ("guides/cannabis-pre-roll-infused-label-buying-guide/", "PRE-ROLLS", "Compare plain and infused products"),
    ],
    "guides/cannabis-certificate-of-analysis-coa-guide/index.html": [
        ("guides/cannabis-contaminant-test-results-guide/", "CONTAMINANTS", "Decode pesticide, microbial, metal, solvent, and physical-chemistry panels"),
        ("guides/cannabis-edible-label-math-checker/", "PACKAGE MATH", "Keep label arithmetic separate from lot-level test results"),
        ("guides/cbg-products-label-evidence-guide/", "CBG PRODUCTS", "Keep CBG and CBGA attached to the exact lot and basis"),
    ],
    "guides/cannabis-overconsumption-poisoning-response/index.html": [("guides/cannabis-child-resistant-packaging-home-storage-guide/", "PREVENTION", "Audit the original package, lock, placement, and handoff routine"), ("guides/cannabis-anxiety-paranoia-psychosis-warning-signs/", "MENTAL HEALTH", "Separate fear, paranoia, and psychosis warning signs")],
    "guides/cannabis-smoke-vape-lung-health-guide/index.html": [("gear/air-purifier-cannabis-smoke-odor-guide/", "AIR CLEANER MATH", "Size particle filtration without treating it as source control"), ("guides/cannabis-dry-mouth-dental-oral-health-guide/", "ORAL HEALTH", "Connect route and exposure history to the dental record")],
    "guides/cannabis-older-adults-medication-fall-safety/index.html": [("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "VISION + GLAUCOMA", "Keep eye treatment, measurements, products, and falls in one record"), ("guides/cannabis-dry-mouth-dental-oral-health-guide/", "ORAL HEALTH", "Add medicines, dryness, and dental symptoms to the review")],
    "guides/cannabis-before-surgery-anesthesia/index.html": [("guides/cannabis-dry-mouth-dental-oral-health-guide/", "DENTAL VISITS", "Prepare the exact product, route, and last-use record")],
    "guides/storage/index.html": [("guides/cannabis-child-resistant-packaging-home-storage-guide/", "CHILD RESISTANCE", "Audit the package, lock, placement, and household routine"), ("gear/cannabis-stash-jar-buying-guide/", "SECONDARY JAR", "Measure capacity, headspace, costs, claims, identity, and locked fit"), ("guides/cannabis-and-pets-accidental-exposure/", "PET EXPOSURE", "Prepare the call record and close the access route")],
    "guides/cannabis-edible-allergen-ingredient-label-guide/index.html": [("guides/cannabis-shared-kitchen-edible-safety-plan/", "KITCHEN HANDOFF", "Carry ingredient and allergen evidence through preparation, storage, service, cleanup, and leftovers")],
    "guides/cannabis-home-fire-safety-plan/index.html": [("gear/home-grow-timer-controller-buying-guide/", "AUTOMATION FAILURE", "Map load, outage, restart, sensor, network, stuck-output, and manual recovery states")],
    "guides/cannabis-and-pets-accidental-exposure/index.html": [("guides/cannabis-child-resistant-packaging-home-storage-guide/", "HOUSEHOLD ACCESS", "Add package and lock layers for children, visitors, and pets")],
    "guides/cbd-products-for-pets-veterinarian-label-guide/index.html": [("guides/cannabis-and-pets-accidental-exposure/", "ACCIDENTAL EXPOSURE", "Call promptly and preserve the exact product, ingredient, and timing record")],
    "gear/smell-proof-storage/index.html": [("gear/cannabis-stash-jar-buying-guide/", "JAR PLANNER", "Measure capacity, headspace, claims, and ownership cost"), ("guides/cannabis-child-resistant-packaging-home-storage-guide/", "PACKAGE + LOCK", "Keep child resistance and household access as separate layers"), ("guides/storage/", "STORAGE SYSTEM", "Match each format to temperature, light, air, moisture, and access controls")],
    "guides/cannabis-tolerance-dependence-withdrawal/index.html": [("guides/cannabis-anxiety-paranoia-psychosis-warning-signs/", "MENTAL HEALTH", "Record recurrent symptoms and functional change")],
    "guides/cannabis-product-recall-batch-checker/index.html": [
        ("guides/cannabis-contaminant-test-results-guide/", "TEST RESULTS", "Read the panel, limit, unit, qualifier, and lot status"),
        ("guides/cannabis-official-source-directory/", "SOURCE DIRECTORY", "Separate recall, regulator, health, accessory, and fraud routes"),
        ("guides/cannabis-product-complaint-adverse-event-reporting/", "REPORT A PROBLEM", "Preserve the evidence and use the right route"),
    ],
    "legal/shop-legal/index.html": [
        ("guides/new-york-cannabis-delivery-online-order-verification-guide/", "DELIVERY", "Verify the license, domain, order, handoff, and receipt"),
        ("guides/cannabis-product-complaint-adverse-event-reporting/", "AFTER PURCHASE", "Report a product, seller, or adverse-event concern"),
    ],
    "gear/510-thread-vape-battery-safety/index.html": [("guides/disposable-vape-vs-510-cartridge-comparison/", "COMPARE SYSTEMS", "Choose between an integrated pen and a reusable battery")],
    "guides/cannabis-cbd-medication-interactions/index.html": [("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "EYE MEDICINES", "Bring drops, products, routes, and last use into the same review")],
    "guides/cannabis-heart-rate-blood-pressure-safety/index.html": [("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "EYE PRESSURE", "Separate blood pressure from intraocular pressure and optic-nerve care")],
    "guides/cbd-topicals-label-buying-guide/index.html": [("guides/cbd-patches-transdermal-label-evidence-guide/", "PATCHES", "Separate the patch format, skin-contact system, lot evidence, and delivery claim")],
    "guides/cannabis-child-resistant-packaging-home-storage-guide/index.html": [("guides/cannabis-package-seal-tamper-evidence-checklist/", "SEAL + TAMPER EVIDENCE", "Inspect the unopened package before the storage routine begins")],
    "guides/secondhand-cannabis-smoke-indoor-air/index.html": [("gear/air-purifier-cannabis-smoke-odor-guide/", "SIZE FILTRATION", "Estimate room CADR, air changes, filters, and ownership cost"), ("guides/cannabis-smoke-vape-lung-health-guide/", "PERSONAL EXPOSURE", "Build a route and symptom record")],
    "gear/cannabis-vape-battery-cartridge-disposal-guide/index.html": [("guides/disposable-vape-vs-510-cartridge-comparison/", "BEFORE PURCHASE", "Include the end-of-life route in the device decision")],
    "strains/auto-cbg/index.html": [("guides/cbg-products-label-evidence-guide/", "CBG PRODUCTS", "Separate the label, lot, evidence, and claims from a cultivar name")],
}

# October 5 strengthens a distinct seizure-care cluster and the product-neutral
# maintenance path without displacing established related reading.
RECIPROCAL_RELATED["guides/cannabis-cbd-medication-interactions/index.html"] = [
    ("guides/cannabis-cbd-epilepsy-seizure-care-guide/", "SEIZURE CARE", "Keep prescription cannabidiol, retail CBD, medicines, monitoring, and first aid separate"),
    ("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "EYE MEDICINES", "Bring drops, products, routes, and last use into the same review"),
]
RECIPROCAL_RELATED["guides/cbd-oil-tincture-label-buying-guide/index.html"] = [
    ("guides/cannabis-cbd-epilepsy-seizure-care-guide/", "PRESCRIPTION BOUNDARY", "Do not treat a retail CBD oil as prescription cannabidiol"),
    ("guides/cannabis-gummies-drinks-oils-capsules-comparison/", "COMPARE FORMATS", "Compare oil with solid units, drinks, lozenges, sprays, and powders"),
]
RECIPROCAL_RELATED["guides/cannabis-official-source-directory/index.html"] = [
    ("guides/cannabis-cbd-epilepsy-seizure-care-guide/", "EPILEPSY + CBD", "Route seizure first aid, medicine labeling, evidence, and product questions correctly"),
]
RECIPROCAL_RELATED["gear/grinders/index.html"] = [
    ("gear/cannabis-tool-cleaning-kit/", "CLEANING COST", "Price compatible brushes, cleaner, parts, and maintenance time"),
]
RECIPROCAL_RELATED["gear/cannabis-glass-pipe-water-pipe-buying-guide/index.html"] = [
    ("gear/cannabis-tool-cleaning-kit/", "CARE ROUTINE", "Build a compatible cleaning kit before buying glassware"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/cannabis-tool-cleaning-kit/", "MAINTENANCE COST", "Turn cleaning supplies, replacement parts, and time into ownership cost"),
]
# October 15 corrective publication: three genuinely new, non-overlapping
# pages after the earlier maintenance-only batch. Reciprocal links attach each
# page to an established cluster rather than leaving isolated URLs.
RECIPROCAL_RELATED["strains/stem-cell-cbg/index.html"] = [
    ("guides/cbg-dominant-cannabis-chemotype-guide/", "CBG CHEMOTYPE", "Separate plant chemistry, cultivar provenance, package identity, and lot evidence"),
    ("strains/white-cbg/", "WHITE CBG", "Compare names without transferring identity or chemistry"),
    ("guides/cbg-products-label-evidence-guide/", "CBG PRODUCTS", "Audit the exact label, lot, ingredients, evidence, and claims"),
]
RECIPROCAL_RELATED["guides/cbg-products-label-evidence-guide/index.html"] = [
    ("guides/cbg-dominant-cannabis-chemotype-guide/", "PLANT CHEMISTRY", "Keep chemotype and cultivar evidence separate from the retail product"),
    ("strains/stem-cell-cbg/", "NAMED CULTIVAR", "Apply the evidence chain to Stem Cell CBG"),
    ("guides/cannabis-certificate-of-analysis-coa-guide/", "LOT REPORT", "Match the final product, lot, units, basis, and panel scope"),
]
RECIPROCAL_RELATED["gear/dry-herb-vaporizer-buying-safety-guide/index.html"] = [
    ("gear/dry-herb-vaporizer-dosing-capsule-guide/", "DOSING CAPSULES", "Verify exact-model fit, adapter, care rule, storage, and ownership cost"),
    ("gear/cannabis-tool-cleaning-kit/", "CLEANING", "Match cleaner, contact time, tools, and drying to every material"),
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "AFTER SALE", "Preserve return, warranty, support, and recall routes"),
]
RECIPROCAL_RELATED["guides/cannabis-driving-impairment-sober-timer/index.html"] = [
    ("guides/cannabis-intoxication-impairment-detection/", "TERMS + EVIDENCE", "Keep intoxication, impairment, detection, poisoning, and legal conclusions separate"),
    ("guides/cannabis-and-alcohol-mixing-risks/", "ALCOHOL + CANNABIS", "Keep both exposure clocks visible and remove driving"),
    ("guides/cannabis-overconsumption-poisoning-response/", "URGENT RESPONSE", "Separate supportive care, Poison Control, and 911"),
]
RECIPROCAL_RELATED["guides/cannabis-drug-testing-thc-results-guide/index.html"] = [
    ("guides/cannabis-intoxication-impairment-detection/", "DETECTION BOUNDARY", "Separate a measured analyte from function and the governing rule"),
    ("guides/dot-cannabis-cbd-drug-testing-safety-sensitive-workers/", "DOT RULES", "Use the exact federal safety-sensitive program"),
    ("guides/full-spectrum-broad-spectrum-cbd-isolate/", "CBD LABELS", "Do not turn spectrum language into a testing guarantee"),
]
RECIPROCAL_RELATED["guides/cannabis-cbd-and-sleep/index.html"] = [
    ("guides/cbn-products-label-evidence-guide/", "CBN PRODUCTS", "Audit the label, lot, ingredients and actual human sleep evidence"),
    ("guides/cannabis-cbd-medication-interactions/", "MEDICINES", "Build the complete pharmacist and clinician record"),
    ("guides/cannabis-cbd-liver-health-safety-guide/", "LIVER SAFETY", "Keep products, medicines, alcohol, symptoms and labs together"),
]
RECIPROCAL_RELATED["guides/cannabis-driving-impairment-sober-timer/index.html"] = [
    ("guides/cannabis-social-hosting-guest-safety-plan/", "SOCIAL HOSTING", "Build the sober ride, product control and emergency plan before guests arrive"),
    ("guides/cannabis-overconsumption-poisoning-response/", "URGENT RESPONSE", "Separate supportive care, Poison Control and 911"),
    ("guides/cannabis-exercise-workout-heat-safety/", "EXERCISE + HEAT", "Plan around function, environment and sober transport"),
]
RECIPROCAL_RELATED["legal/flying-with-cannabis-cbd-tsa-rules/index.html"] = [
    ("legal/cannabis-federal-property-rules-guide/", "FEDERAL PROPERTY", "Identify the managing agency, boundary and current rule"),
    ("legal/mailing-cannabis-cbd-usps-rules/", "MAILING", "Check product, documentation, carrier and destination"),
    ("legal/", "STATE LIBRARY", "Check origin and destination rules separately"),
]
# October 6 connects the identification-first home-grow workflow to the
# established planning cluster and the scale worksheet to inventory records.
RECIPROCAL_RELATED["guides/new-york-home-cannabis-grow-planner/index.html"] = [
    ("guides/new-york-home-cannabis-pest-mold-ipm-guide/", "PESTS + MOISTURE", "Build an identification-first scouting and IPM record"),
    ("gear/indoor-cannabis-grow-light-buying-cost-planner/", "LIGHT + LOAD", "Document light coverage, electrical load, and operating cost"),
]
RECIPROCAL_RELATED["gear/indoor-cannabis-grow-light-buying-cost-planner/index.html"] = [
    ("guides/new-york-home-cannabis-pest-mold-ipm-guide/", "GROW-SPACE IPM", "Connect observations to moisture, airflow, and lawful controls"),
]
RECIPROCAL_RELATED["guides/cannabis-contaminant-test-results-guide/index.html"] = [
    ("guides/new-york-home-cannabis-pest-mold-ipm-guide/", "HOME-GROW RECORD", "Keep field observations separate from finished-product laboratory evidence"),
]
RECIPROCAL_RELATED["gear/cannabis-inventory-label-record-kit/index.html"] = [
    ("gear/digital-scale-buying-calibration-guide/", "MEASUREMENT RECORD", "Screen repeatability and keep the scale, tare, unit, and date attached"),
]
# October 15 turns the thin flower overview into a complete purchase-decision
# hub and reinforces the one supported Search Console strain signal.
RECIPROCAL_RELATED["guides/cannabis-flower-freshness-package-date-buying-guide/index.html"] = [
    ("guides/flower/", "FLOWER CHECKOUT", "Run the complete seller, package, lot, condition, storage, and exit screen"),
    ("guides/cannabis-product-recall-batch-checker/", "RECALL CHECK", "Match the exact producer, product, and lot before acting"),
    ("guides/cannabis-certificate-of-analysis-coa-guide/", "LOT REPORT", "Confirm identity, status, units, basis, qualifiers, and panel scope"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("guides/flower/", "FLOWER SYSTEM", "Define the storage, preparation, care, and exit job before comparing exact models"),
    ("gear/cannabis-tool-cleaning-kit/", "MAINTENANCE COST", "Turn cleaning supplies, replacement parts, and time into ownership cost"),
]
RECIPROCAL_RELATED["strains/white-cbg/index.html"] = [
    ("strains/stem-cell-cbg/", "STEM CELL CBG", "Compare the evidence chain without transferring identity or chemistry between names"),
    ("guides/cbg-products-label-evidence-guide/", "CBG PRODUCTS", "Separate a cultivar name from the exact retail product and its evidence"),
]
RECIPROCAL_RELATED["strains/auto-cbg/index.html"] = [
    ("strains/stem-cell-cbg/", "STEM CELL CBG", "Keep breeder, producer, package, lot report, and current rule as separate layers"),
    ("guides/cbg-products-label-evidence-guide/", "CBG PRODUCTS", "Separate the label, lot, evidence, and claims from a cultivar name"),
]
# October 7 gives exercise decisions a responsible-use, cardiovascular, and
# transport route, while the paper comparison stays inside the preparation
# cluster instead of creating an isolated commercial page.
RECIPROCAL_RELATED["responsible-use/index.html"] = [
    ("guides/cannabis-exercise-workout-heat-safety/", "EXERCISE + HEAT", "Plan coordination, symptoms, weather, supervision, and a sober trip home"),
]
RECIPROCAL_RELATED["guides/cannabis-heart-rate-blood-pressure-safety/index.html"] = [
    ("guides/cannabis-exercise-workout-heat-safety/", "EXERCISE", "Keep activity, heart symptoms, heat, products, and medicines in one record"),
    ("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "EYE PRESSURE", "Separate blood pressure from intraocular pressure and optic-nerve care"),
]
RECIPROCAL_RELATED["guides/cannabis-driving-impairment-sober-timer/index.html"] = [
    ("guides/cannabis-exercise-workout-heat-safety/", "ACTIVITY + TRANSPORT", "Do not turn a workout, bike, or familiar route into a sobriety test"),
]
RECIPROCAL_RELATED["gear/cannabis-rolling-machine-buying-guide/index.html"] = [
    ("gear/cannabis-rolling-paper-cone-guide/", "PAPER COST + FIT", "Compare dimensions, disclosure, delivered price, and usable count"),
]
RECIPROCAL_RELATED["gear/cannabis-pre-roll-tube-case-buying-guide/index.html"] = [
    ("gear/cannabis-rolling-paper-cone-guide/", "PAPER + CONE", "Carry exact dimensions, condition, and product identity into storage"),
]
# October 8 connects the cancer-claim evidence boundary to medication and
# procedure records, and turns the established storage page into a measurable
# package-fit path without treating geometry as security certification.
RECIPROCAL_RELATED["guides/cannabis-cbd-medication-interactions/index.html"] = [
    ("guides/cannabis-cbd-cancer-claims-evidence-guide/", "CANCER CLAIMS", "Separate treatment, symptom support, interactions, and product evidence"),
    ("guides/cannabis-cbd-epilepsy-seizure-care-guide/", "SEIZURE CARE", "Keep prescription cannabidiol, retail CBD, medicines, monitoring, and first aid separate"),
]
RECIPROCAL_RELATED["guides/cannabis-before-surgery-anesthesia/index.html"] = [
    ("guides/cannabis-cbd-cancer-claims-evidence-guide/", "ONCOLOGY + PROCEDURES", "Bring the exact product, current regimen, last use, and care-team plan together"),
    ("guides/cannabis-dry-mouth-dental-oral-health-guide/", "DENTAL VISITS", "Prepare the exact product, route, and last-use record"),
]
RECIPROCAL_RELATED["guides/cbg-products-label-evidence-guide/index.html"] = [
    ("strains/stem-cell-cbg/", "STEM CELL CBG", "Apply the breeder-to-producer-to-package-to-lot evidence chain"),
]
RECIPROCAL_RELATED["guides/storage/index.html"] = [
    ("gear/smell-proof-storage/", "LOCKBOX FIT", "Compare usable interior dimensions before judging locks and odor claims"),
    ("guides/cannabis-child-resistant-packaging-home-storage-guide/", "CHILD RESISTANCE", "Audit the package, lock, placement, and household routine"),
]
RECIPROCAL_RELATED["legal/shop-legal/index.html"] = [
    ("guides/cannabis-menu-package-receipt-match-checklist/", "MENU → PACKAGE → RECEIPT", "Preserve the complete transaction record before opening the package"),
    ("guides/new-york-cannabis-delivery-online-order-verification-guide/", "DELIVERY + VERIFICATION", "Match the license, website, order, handoff, and receipt"),
]
RECIPROCAL_RELATED["guides/cannabis-product-price-label-comparison-calculator/index.html"] = [
    ("guides/cannabis-menu-package-receipt-match-checklist/", "CHECKOUT RECORD", "Carry the menu claim and final price into the package-and-receipt check"),
]
RECIPROCAL_RELATED["guides/cannabis-product-complaint-adverse-event-reporting/index.html"] = [
    ("guides/cannabis-menu-package-receipt-match-checklist/", "PRESERVE THE TRANSACTION", "Keep menu, cart, package, lot, price, and receipt evidence together"),
    ("guides/delta-8-thc-label-safety-guide/", "DELTA-8 THC", "Separate psychoactive identity, lot evidence, legal context, and help routes"),
    ("guides/cannabis-edible-allergen-ingredient-label-guide/", "ALLERGENS + INGREDIENTS", "Preserve the ingredient panel, cross-contact language, and lot"),
]
# October 9 keeps the chronic-pain evidence record connected to medicine,
# function, topical-claim, and procedure decisions. The tray calculator stays
# inside the existing preparation-and-storage cluster rather than becoming an
# isolated commercial page.
RECIPROCAL_RELATED["guides/cannabis-cbd-medication-interactions/index.html"] = [
    ("guides/cannabis-cbd-chronic-pain-evidence-guide/", "CHRONIC PAIN", "Match the condition, exact product, function, harms, and review plan"),
    ("guides/cannabis-cbd-cancer-claims-evidence-guide/", "CANCER CLAIMS", "Separate treatment, symptom support, interactions, and product evidence"),
]
RECIPROCAL_RELATED["guides/cannabis-older-adults-medication-fall-safety/index.html"] = [
    ("guides/cannabis-cbd-chronic-pain-evidence-guide/", "PAIN + FUNCTION", "Track mobility, alertness, falls, medicines, benefit, and stop rules"),
    ("guides/cannabis-glaucoma-eye-pressure-vision-guide/", "VISION + GLAUCOMA", "Keep eye treatment, measurements, products, and falls in one record"),
]
RECIPROCAL_RELATED["guides/cbd-topicals-label-buying-guide/index.html"] = [
    ("guides/cannabis-cbd-chronic-pain-evidence-guide/", "PAIN CLAIMS", "Do not transfer oral or sublingual evidence to a topical product"),
    ("guides/cbd-patches-transdermal-label-evidence-guide/", "PATCHES", "Separate the patch format, skin-contact system, lot evidence, and delivery claim"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/cannabis-rolling-tray-buying-guide/", "TRAY FIT", "Compare task space, hand clearance, storage fit, area, and delivered cost"),
    ("gear/cannabis-tool-cleaning-kit/", "MAINTENANCE COST", "Turn cleaning supplies, replacement parts, and time into ownership cost"),
]
RECIPROCAL_RELATED["gear/smell-proof-storage/index.html"] = [
    ("gear/cannabis-rolling-tray-buying-guide/", "TRAY STORAGE", "Check the complete tray body against the locked interior"),
]
# October 10 makes the liver-health record part of the established medicine,
# prescription-CBD, capsule, and complaint paths. The humidity calculator stays
# inside the storage and model-comparison cluster.
RECIPROCAL_RELATED["guides/cannabis-cbd-medication-interactions/index.html"] = [
    ("guides/cannabis-cbd-liver-health-safety-guide/", "LIVER HEALTH", "Keep products, medicines, alcohol, symptoms, labs, and decisions together"),
    ("guides/cannabis-cbd-cancer-claims-evidence-guide/", "CANCER CLAIMS", "Separate treatment, symptom support, interactions, and product evidence"),
    ("guides/cannabis-cbd-chronic-pain-evidence-guide/", "CHRONIC PAIN", "Match the condition, exact product, function, harms, and review plan"),
]
RECIPROCAL_RELATED["guides/cannabis-cbd-epilepsy-seizure-care-guide/index.html"] = [
    ("guides/cannabis-cbd-liver-health-safety-guide/", "LIVER MONITORING", "Separate prescription cannabidiol monitoring from retail-product uncertainty"),
]
RECIPROCAL_RELATED["guides/cbd-capsules-softgels-label-buying-guide/index.html"] = [
    ("guides/cannabis-cbd-liver-health-safety-guide/", "CBD + LIVER", "Carry the exact product, medicines, symptoms, and laboratory context to the care team"),
]
RECIPROCAL_RELATED["guides/cannabis-product-complaint-adverse-event-reporting/index.html"] = [
    ("guides/cannabis-menu-package-receipt-match-checklist/", "PRESERVE THE TRANSACTION", "Keep menu, cart, package, lot, price, and receipt evidence together"),
    ("guides/delta-8-thc-label-safety-guide/", "DELTA-8 THC", "Separate psychoactive identity, lot evidence, legal context, and help routes"),
    ("guides/cannabis-edible-allergen-ingredient-label-guide/", "ALLERGENS + INGREDIENTS", "Preserve the ingredient panel, cross-contact language, and lot"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/cannabis-humidity-pack-hygrometer-guide/", "HUMIDITY SYSTEM", "Compare recurring packs, meters, service, and ownership cost"),
    ("gear/cannabis-rolling-tray-buying-guide/", "TRAY FIT", "Compare task space, hand clearance, storage fit, area, and delivered cost"),
]
# October 11 connects the terpene evidence guide to established label and
# certificate paths and the loupe planner to the neutral model worksheet.
RECIPROCAL_RELATED["guides/cannabis-certificate-of-analysis-coa-guide/index.html"] = [
    ("guides/terpenes/", "TERPENE PANELS", "Keep analyte scope, units, aroma, and effect claims separate"),
    ("guides/cannabis-contaminant-test-results-guide/", "CONTAMINANTS", "Decode pesticide, microbial, metal, solvent, and physical-chemistry panels"),
    ("guides/cannabis-edible-label-math-checker/", "PACKAGE MATH", "Keep label arithmetic separate from lot-level test results"),
]
RECIPROCAL_RELATED["guides/flower/index.html"] = [
    ("guides/terpenes/", "AROMA + EVIDENCE", "Read the exact-batch panel without turning scent into an effect"),
    ("guides/cannabis-flower-freshness-package-date-buying-guide/", "FRESHNESS", "Audit dates, seal, lot evidence, condition, and recall status"),
    ("guides/cannabis-pre-roll-infused-label-buying-guide/", "PRE-ROLLS", "Compare plain and infused products"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "EXIT PLAN", "Capture return, warranty, support and recall evidence before checkout"),
    ("gear/cannabis-loupe-pocket-microscope-guide/", "INSPECTION FIT", "Compare field of view, working distance, setup, and ownership cost"),
    ("gear/cannabis-humidity-pack-hygrometer-guide/", "HUMIDITY SYSTEM", "Compare recurring packs, meters, service, and ownership cost"),
]
RECIPROCAL_RELATED["guides/vapes/index.html"] = [
    ("guides/disposable-vape-vs-510-cartridge-comparison/", "COMPARE SYSTEMS", "Separate integrated disposables from reusable 510 hardware"),
    ("gear/510-thread-vape-battery-safety/", "POWER SYSTEM", "Match cartridge, battery, settings, charger and recall identity"),
    ("gear/cannabis-vape-battery-cartridge-disposal-guide/", "DISPOSAL", "Separate residue, electronics and battery waste"),
]
RECIPROCAL_RELATED["gear/510-thread-vape-battery-safety/index.html"] = [
    ("guides/vapes/", "OIL + HARDWARE", "Audit the product, source, ingredients, lot, symptoms and stop-use signs"),
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "AFTER-SALE PLAN", "Preserve the model, terms, receipt, support and recall route"),
    ("guides/disposable-vape-vs-510-cartridge-comparison/", "COMPARE SYSTEMS", "Choose between an integrated pen and reusable battery"),
]
RECIPROCAL_RELATED["gear/cannabis-vape-battery-cartridge-disposal-guide/index.html"] = [
    ("guides/vapes/", "BEFORE USE", "Identify the oil, lot, hardware, condition and symptom plan"),
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "RETURN OR RECALL", "Keep a safety remedy separate from the waste route"),
    ("guides/disposable-vape-vs-510-cartridge-comparison/", "BEFORE PURCHASE", "Include end-of-life in the device decision"),
]
RECIPROCAL_RELATED["guides/cannabis-product-complaint-adverse-event-reporting/index.html"] = [
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "ACCESSORY PROBLEM", "Separate seller return, warranty, recall and safety reporting"),
    ("guides/cannabis-menu-package-receipt-match-checklist/", "PRESERVE THE TRANSACTION", "Keep menu, cart, package, lot, price, and receipt evidence together"),
    ("guides/cannabis-edible-allergen-ingredient-label-guide/", "ALLERGENS + INGREDIENTS", "Preserve the ingredient panel, cross-contact language, and lot"),
]
# October 14 gives the rebuilt alcohol handoff record direct routes from the
# established transport and hosting pages, and connects the three-model light
# comparison to the lawful home-grow and neutral gear-comparison paths.
RECIPROCAL_RELATED["guides/cannabis-driving-impairment-sober-timer/index.html"] = [
    ("guides/cannabis-and-alcohol-mixing-risks/", "ALCOHOL + CANNABIS", "Keep both exposure clocks visible and remove driving before either substance"),
    ("guides/cannabis-social-hosting-guest-safety-plan/", "SOCIAL HOSTING", "Build the sober ride, product control, and emergency plan before guests arrive"),
    ("guides/cannabis-overconsumption-poisoning-response/", "URGENT RESPONSE", "Separate supportive care, Poison Control, and 911"),
]
RECIPROCAL_RELATED["guides/cannabis-social-hosting-guest-safety-plan/index.html"] = [
    ("guides/cannabis-and-alcohol-mixing-risks/", "TWO-SUBSTANCE RECORD", "Prepare the exposure and emergency handoff record"),
    ("guides/cannabis-driving-impairment-sober-timer/", "TRANSPORT", "Remove driving before the gathering begins"),
    ("guides/cannabis-overconsumption-poisoning-response/", "RESPONSE", "Choose supportive care, Poison Control, or 911"),
]
RECIPROCAL_RELATED["guides/new-york-home-cannabis-grow-planner/index.html"] = [
    ("gear/indoor-cannabis-grow-light-buying-cost-planner/", "LIGHT COMPARISON", "Compare three exact systems and their light-only ownership cost"),
    ("guides/new-york-home-cannabis-pest-mold-ipm-guide/", "PESTS + MOISTURE", "Build an identification-first scouting and IPM record"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/indoor-cannabis-grow-light-buying-cost-planner/", "GROW LIGHTS", "Compare load, energy, required setup, maintenance, and horizon cost"),
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "EXIT PLAN", "Capture return, warranty, support, and recall evidence before checkout"),
    ("gear/cannabis-loupe-pocket-microscope-guide/", "INSPECTION FIT", "Compare field of view, working distance, setup, and ownership cost"),
]
# October 16 adds a claim-auditing authority asset and rebuilds the edible
# purchase path. Reciprocal links connect them to established evidence,
# complaint, label-math, allergen, and storage pages without creating a
# separate duplicate topic cluster.
RECIPROCAL_RELATED["guides/cannabis-official-source-directory/index.html"] = [
    ("guides/cannabis-claim-fact-check-worksheet/", "FACT-CHECK A CLAIM", "Match the source, product, route, people, outcome, time, rule, and certainty"),
    ("guides/cannabis-product-complaint-adverse-event-reporting/", "REPORTING", "Preserve the person, package, lot, problem, and correct route"),
    ("guides/cannabis-product-recall-batch-checker/", "RECALLS", "Match the exact lot to the current official notice"),
]
RECIPROCAL_RELATED["guides/cannabis-cbd-cancer-claims-evidence-guide/index.html"] = [
    ("guides/cannabis-claim-fact-check-worksheet/", "CLAIM AUDIT", "Test product, route, population, outcome, duration, harms, and certainty"),
    ("guides/cannabis-cbd-medication-interactions/", "MEDICINES", "Bring the exact product and complete medicine list to the care team"),
    ("guides/cannabis-official-source-directory/", "SOURCE ROUTER", "Use the authority that owns each question"),
]
RECIPROCAL_RELATED["guides/edibles/index.html"] = [
    ("guides/cannabis-edible-label-math-checker/", "CHECK THE MATH", "Reconcile serving, piece, and package totals without dose advice"),
    ("guides/cannabis-edible-allergen-ingredient-label-guide/", "INGREDIENTS", "Keep allergen and cross-contact evidence separate from cannabinoid testing"),
    ("guides/cannabis-child-resistant-packaging-home-storage-guide/", "PACKAGE TO LOCK", "Audit the package, reclosure, enclosure, placement, and routine"),
]
# October 17 rebuilds the cross-format storage reference and adds an
# accessibility-first equipment decision path. Reciprocal links keep original
# packaging, locked access, label identity, and honest gear comparison joined.
RECIPROCAL_RELATED["guides/cannabis-child-resistant-packaging-home-storage-guide/index.html"] = [
    ("guides/storage/", "STORAGE BY FORMAT", "Carry identity, condition, environment, access, and routine across every product type"),
    ("gear/cannabis-accessibility-tools-buying-guide/", "ACCESSIBLE ROUTINE", "Reduce opening, reading, reach, grip, and lock barriers without defeating package safety"),
    ("guides/cannabis-package-seal-tamper-evidence-checklist/", "SEAL + CLOSURE", "Inspect the unopened package and preserve the evidence trail"),
]
RECIPROCAL_RELATED["gear/cannabis-gear-comparison-worksheet/index.html"] = [
    ("gear/cannabis-accessibility-tools-buying-guide/", "ACCESSIBILITY FIT", "Test the exact task, package, full use cycle, reclosure, lock, care, and exit terms"),
    ("gear/indoor-cannabis-grow-light-buying-cost-planner/", "GROW LIGHTS", "Compare load, energy, required setup, maintenance, and horizon cost"),
    ("gear/cannabis-accessory-return-warranty-recall-guide/", "EXIT PLAN", "Capture return, warranty, support, and recall evidence before checkout"),
]
# October 18 attaches the rebuilt tolerance record to established safety and
# medication pages, and returns the grinder checkout path from established
# comparison and maintenance pages.
RECIPROCAL_RELATED.setdefault("responsible-use/index.html", []).append(
    ("guides/cannabis-tolerance-dependence-withdrawal/", "PATTERN RECORD", "Map exposure, function, change attempts, and support routes without self-diagnosis")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-cbd-medication-interactions/index.html", []).append(
    ("guides/cannabis-tolerance-dependence-withdrawal/", "TOLERANCE + WITHDRAWAL", "Bring products, medicines, other substances, symptoms, and change attempts into one review")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/grinders/", "GRINDER FIT", "Run exact models through dry fit, materials, cleaning, service, recall, and return gates")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-tool-cleaning-kit/index.html", []).append(
    ("gear/grinders/", "GRINDER CARE", "Match brushes, cleaners, inspection, drying, and replacement rules to the exact model")
)
# October 19 connects the rebuilt label field guide back from the lot-report
# and official-source authorities, and routes exact lighter comparisons from
# the neutral gear worksheet and fire-safe disposal page.
RECIPROCAL_RELATED.setdefault("guides/cannabis-certificate-of-analysis-coa-guide/index.html", []).insert(
    0, ("guides/read-a-label/", "PACKAGE RECORD", "Reconcile identity, quantity basis, ingredients, warnings, lot, dates, and report route")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-official-source-directory/index.html", []).insert(
    0, ("guides/read-a-label/", "LABEL FIELD GUIDE", "Build the package-to-lot evidence card before interpreting claims")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-lighter-flame-safety-guide/", "IGNITION TOOL", "Compare exact models by job, controls, hand fit, recall route, storage, and cost")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-ashtray-ember-disposal-guide/index.html", []).insert(
    0, ("gear/cannabis-lighter-flame-safety-guide/", "IGNITION SOURCE", "Verify the exact model, intended job, controls, condition, and storage")
)
# October 21 makes the pet-exposure response and jar planner discoverable from
# established veterinary, storage, package-access, and odor-control references.
RECIPROCAL_RELATED["guides/storage/index.html"] = [
    ("guides/cannabis-and-pets-accidental-exposure/", "PET EXPOSURE", "Prepare the call record and close the exact access route"),
    ("gear/cannabis-stash-jar-buying-guide/", "SECONDARY JAR", "Measure capacity, headspace, costs, claims, identity, and locked fit"),
    ("gear/smell-proof-storage/", "LOCKBOX FIT", "Keep odor language, access control, and usable interior fit separate"),
]
RECIPROCAL_RELATED["guides/cbd-products-for-pets-veterinarian-label-guide/index.html"] = [
    ("guides/cannabis-and-pets-accidental-exposure/", "ACCIDENTAL EXPOSURE", "Call promptly and preserve the exact product, ingredient, and timing record"),
]
RECIPROCAL_RELATED["gear/smell-proof-storage/index.html"] = [
    ("gear/cannabis-stash-jar-buying-guide/", "JAR PLANNER", "Measure capacity, headspace, claims, and ownership cost"),
    ("guides/cannabis-child-resistant-packaging-home-storage-guide/", "PACKAGE + LOCK", "Keep child resistance and household access as separate layers"),
    ("guides/storage/", "STORAGE SYSTEM", "Match each format to identity, environment, and access controls"),
]
# October 22 strengthens discovery with contextual links for two new guides and
# repairs the four remaining guide routes that depended on their hub alone.
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-recall-batch-checker/index.html", []).insert(
    0, ("guides/cannabis-product-disposal-decision-guide/", "DISPOSAL", "Preserve the remedy first, then separate product, battery, glass, and package routes")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-complaint-adverse-event-reporting/index.html", []).insert(
    0, ("guides/cannabis-product-disposal-decision-guide/", "SAFE HANDOFF", "Keep evidence until the responsible service gives a safe disposal route")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-price-label-comparison-calculator/index.html", []).insert(
    0, ("guides/cannabis-dispensary-loyalty-rewards-value-privacy-guide/", "REWARDS", "Subtract expiry, fees, price differences, and data tradeoffs from headline points")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-menu-package-receipt-match-checklist/index.html", []).insert(
    0, ("guides/cannabis-dispensary-loyalty-rewards-value-privacy-guide/", "PROGRAM TERMS", "Keep the rewards account separate from the product and receipt record")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-overconsumption-poisoning-response/index.html", []).insert(
    0, ("guides/cannabinoid-hyperemesis-syndrome-warning-signs/", "REPEATED VOMITING", "Recognize the recurrent pattern that needs clinical assessment")
)
RECIPROCAL_RELATED.setdefault("guides/vapes/index.html", []).insert(
    0, ("guides/cannabis-concentrates-dabs-label-safety-guide/", "CONCENTRATES", "Separate extract identity, potency labels, heat, and equipment risk")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-before-surgery-anesthesia/index.html", []).insert(
    0, ("guides/cannabis-pregnancy-breastfeeding-guidance/", "PREGNANCY", "Use current CDC and FDA guidance and disclose every product")
)
RECIPROCAL_RELATED.setdefault("guides/cbg-products-label-evidence-guide/index.html", []).insert(
    0, ("guides/cbg-dominant-cannabis-chemotype-guide/", "CHEMOTYPE", "Separate a CBG-dominant batch record from a finished-product claim")
)
# October 23 connects the post-harvest batch log and secondhand equipment
# screen from established, genuinely adjacent decision pages.
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("guides/new-york-home-cannabis-harvest-drying-curing-log/", "POST-HARVEST", "Carry plant identity, room safety, moisture, condition, and possession into one batch log")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-pest-mold-ipm-guide/index.html", []).insert(
    0, ("guides/new-york-home-cannabis-harvest-drying-curing-log/", "HARVEST RECORD", "Keep moisture, contamination, condition, and disposition attached after cutting")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/used-cannabis-accessory-buying-safety-guide/", "SECONDHAND", "Keep recall, residue, battery, missing-part, warranty, and adjusted-cost unknowns visible")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-accessory-return-warranty-recall-guide/index.html", []).insert(
    0, ("gear/used-cannabis-accessory-buying-safety-guide/", "USED GEAR", "Screen exact identity, condition, transferability, and the return path before handoff")
)
# October 24 completes one CBG-variety, one consumer-testing, and one federal-
# housing cluster without sending unrelated links across the publication.
RECIPROCAL_RELATED.setdefault("guides/cbg-products-label-evidence-guide/index.html", []).insert(
    0, ("strains/panakeia-beta-hurv19pan/", "HURV19PAN", "Apply the variety-to-seed-to-crop-to-package evidence chain")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-home-testing-kit-buying-guide/", "HOME TESTING", "Compare the complete sample-to-result system and its limits")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-certificate-of-analysis-coa-guide/index.html", []).insert(
    0, ("gear/cannabis-home-testing-kit-buying-guide/", "HOME TESTING LIMIT", "Know when a household result cannot replace a regulated report")
)
RECIPROCAL_RELATED.setdefault("legal/cannabis-federal-property-rules-guide/index.html", []).insert(
    0, ("legal/cannabis-federally-assisted-housing-guide/", "FEDERAL HOUSING", "Identify the program, lease, conduct, notice, and deadline")
)
RECIPROCAL_RELATED.setdefault("legal/new-york/index.html", []).insert(
    0, ("legal/cannabis-federally-assisted-housing-guide/", "HOUSING LAYER", "Separate state cannabis law from federal assistance and lease rules")
)
# October 25 connects the first-purchase planner and source handoff from
# established checkout, label, comparison, and evidence pages.
RECIPROCAL_RELATED.setdefault("guides/read-a-label/index.html", []).insert(
    0, ("start-here/", "FIRST PURCHASE", "Write the brief, verify the seller, and run the ten checkout gates")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-price-label-comparison-calculator/index.html", []).insert(
    0, ("start-here/", "DECISION PLAN", "Compare cost only after source, route, formula, lot, and control pass")
)
RECIPROCAL_RELATED.setdefault("legal/shop-legal/index.html", []).insert(
    0, ("start-here/", "START HERE", "Carry seller verification into a complete first-purchase plan")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-claim-fact-check-worksheet/index.html", []).insert(
    0, ("guides/cannabis-official-source-directory/", "SOURCE HANDOFF", "Identify the owner, status, exact object, limits, and next route")
)
# October 26 connects the new temporary-event verification tool to permanent
# seller verification and private-gathering boundaries without implying that
# a showcase permit authorizes consumption.
RECIPROCAL_RELATED.setdefault("legal/shop-legal/index.html", []).insert(
    0, ("guides/new-york-cannabis-showcase-event-verification-guide/", "TEMPORARY EVENT", "Verify the event permit, seller, participant, package, price, receipt, and use boundary")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-social-hosting-guest-safety-plan/index.html", []).insert(
    0, ("guides/new-york-cannabis-showcase-event-verification-guide/", "PUBLIC EVENT", "Keep a regulated temporary sale separate from private hosting and consumption")
)
# October 27 joins the appointment-preparation asset to clinical decision pages
# and the monitor guide to the established lawful-home-grow cluster.
RECIPROCAL_RELATED.setdefault("guides/cannabis-cbd-medication-interactions/index.html", []).insert(
    0, ("guides/how-to-talk-to-doctor-about-cannabis/", "APPOINTMENT RECORD", "Bring the exact product, whole medicine list, timeline, questions, and follow-up owner")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-before-surgery-anesthesia/index.html", []).insert(
    0, ("guides/how-to-talk-to-doctor-about-cannabis/", "CARE HANDOFF", "Build a concise cannabis, medicine, symptom, and instruction record")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-older-adults-medication-fall-safety/index.html", []).insert(
    0, ("guides/how-to-talk-to-doctor-about-cannabis/", "CLINICIAN QUESTIONS", "Turn product identity, medicines, falls, function, and timing into one visit record")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("gear/home-grow-temperature-humidity-monitor-buying-guide/", "ENVIRONMENT RECORD", "Compare sensor claims, placement, logging, alarms, verification, and failure behavior")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-pest-mold-ipm-guide/index.html", []).insert(
    0, ("gear/home-grow-temperature-humidity-monitor-buying-guide/", "MEASURE THE ROOM", "Preserve temperature, humidity, placement, time, and uncertainty with the scouting record")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/home-grow-temperature-humidity-monitor-buying-guide/", "ENVIRONMENT MONITORS", "Compare three exact systems by evidence, failure path, total cost, and return test")
)
# October 28 connects the cannabis-allergy exposure record to established
# ingredient, lung-health, clinician-handoff, and reporting pages. These are
# contextual reader routes; they do not imply a diagnosis or product finding.
RECIPROCAL_RELATED.setdefault("guides/cannabis-edible-allergen-ingredient-label-guide/index.html", []).insert(
    0, ("guides/cannabis-allergy-symptom-exposure-guide/", "PLANT + PRODUCT EXPOSURE", "Separate plant, smoke, dust, ingredients, environment, symptoms, and emergency signs")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-smoke-vape-lung-health-guide/index.html", []).insert(
    0, ("guides/cannabis-allergy-symptom-exposure-guide/", "ALLERGY OR IRRITANT QUESTION", "Build a route, task, environment, symptom, and clinician handoff record")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-allergy-symptom-exposure-guide/", "ALLERGY HANDOFF", "Preserve the exact exposure, clock-based symptoms, urgent plan, and questions")
)
# October 29 connects the nicotine/tobacco co-use record to the established
# lung, clinician, and withdrawal paths without treating co-use as a route tip.
RECIPROCAL_RELATED.setdefault("guides/cannabis-smoke-vape-lung-health-guide/index.html", []).insert(
    0, ("guides/cannabis-nicotine-tobacco-co-use-guide/", "CANNABIS + NICOTINE", "Separate cannabis, tobacco, nicotine, route, timing, symptoms, and support")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-nicotine-tobacco-co-use-guide/", "TWO-PRODUCT HANDOFF", "Bring both product lines, both clocks, symptoms, medicines, and one decision goal")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-tolerance-dependence-withdrawal/index.html", []).insert(
    0, ("guides/cannabis-nicotine-tobacco-co-use-guide/", "NICOTINE + CANNABIS", "Keep co-use, cues, withdrawal concerns, and quit support on separate lines")
)
# October 30 connects the whole-home fire plan to the established ignition,
# battery, cultivation, and measurement paths. The links consolidate distinct
# hazards without turning the safety plan into a consumption or grow tutorial.
RECIPROCAL_RELATED.setdefault("gear/cannabis-lighter-flame-safety-guide/index.html", []).insert(
    0, ("guides/cannabis-home-fire-safety-plan/", "WHOLE-HOME PLAN", "Put alarms, escape, flame, embers, batteries, grow loads, and household roles on one page")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-ashtray-ember-disposal-guide/index.html", []).insert(
    0, ("guides/cannabis-home-fire-safety-plan/", "ALARMS + ESCAPE", "Keep ember disposal inside a complete alarm, exit, battery, and electrical plan")
)
RECIPROCAL_RELATED.setdefault("gear/510-thread-vape-battery-safety/index.html", []).insert(
    0, ("guides/cannabis-home-fire-safety-plan/", "BATTERY FIRE PLAN", "Connect exact-device charging controls to alarms, escape, and household response")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("gear/home-grow-ph-ec-meter-buying-guide/", "WATER MEASUREMENT", "Separate pH, EC, alkalinity, sampling, standards, records, and the laboratory exit")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-temperature-humidity-monitor-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-ph-ec-meter-buying-guide/", "PH + EC METERS", "Compare measurement jobs, standards, probe care, acceptance checks, and total system cost")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-home-testing-kit-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-ph-ec-meter-buying-guide/", "WATER MEASUREMENT", "Apply the sample, method, control, result, and qualified-lab framework to pH and EC")
)
# October 31 connects the starter-source guide to the lawful home-grow, IPM,
# seller-verification, and complaint paths. It also gives the expanded manual
# roller comparison a route from established paper and accessibility guides.
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("guides/new-york-cannabis-seed-clone-buying-guide/", "SEEDS + CLONES", "Verify the seller, starter type, source identity, label, plant-health record, count, and rejection path")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-pest-mold-ipm-guide/index.html", []).insert(
    0, ("guides/new-york-cannabis-seed-clone-buying-guide/", "NEW PLANT INTAKE", "Keep source, disclosures, delivered condition, separation, observation, and escalation together")
)
RECIPROCAL_RELATED.setdefault("legal/shop-legal/index.html", []).insert(
    0, ("guides/new-york-cannabis-seed-clone-buying-guide/", "SEEDS + PLANTS", "Carry seller verification into the exact home-cultivation starter record")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-rolling-paper-cone-guide/index.html", []).insert(
    0, ("gear/cannabis-rolling-machine-buying-guide/", "MANUAL ROLLER", "Match measured paper and tip dimensions to the usable bed and service system")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-accessibility-tools-buying-guide/index.html", []).insert(
    0, ("gear/cannabis-rolling-machine-buying-guide/", "PAPER HANDLING", "Test whether a measured manual roller actually resolves the blocked task")
)
# November 1 connects the shared-kitchen authority asset to established edible,
# allergen, hosting, and storage references, and the controller comparison to
# the existing grow-planning, lighting, and fire-safety system.
RECIPROCAL_RELATED.setdefault("guides/edibles/index.html", []).insert(
    0, ("guides/cannabis-shared-kitchen-edible-safety-plan/", "SHARED KITCHEN", "Keep identity, allergens, access, handoffs, leftovers, cleanup, and response in one chain")
)
RECIPROCAL_RELATED.setdefault("guides/storage/index.html", []).insert(
    0, ("guides/cannabis-shared-kitchen-edible-safety-plan/", "SHARED KITCHEN", "Keep infused food outside the ordinary meal, snack, refrigerator, and cleanup path")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-social-hosting-guest-safety-plan/index.html", []).insert(
    0, ("guides/cannabis-shared-kitchen-edible-safety-plan/", "FOOD CONTROL", "Assign the edible, ingredient, access, leftover, cleanup, and emergency handoff")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("gear/home-grow-timer-controller-buying-guide/", "CONTROL SYSTEM", "Match exact loads, ratings, environment, failure states, alarms, and support before automation")
)
RECIPROCAL_RELATED.setdefault("gear/indoor-cannabis-grow-light-buying-cost-planner/index.html", []).insert(
    0, ("gear/home-grow-timer-controller-buying-guide/", "TIMER + CONTROLLER", "Carry the exact input, permitted control method, restart behavior, and whole-system cost into automation")
)
# November 2 connects the cross-format date-and-condition asset to established
# storage, seal, recall, disposal, and price-comparison decisions.
RECIPROCAL_RELATED.setdefault("guides/storage/index.html", []).insert(
    0, ("guides/cannabis-product-dates-condition-decision-guide/", "DATES + CONDITION", "Keep expiration wording, opening state, storage history, condition, lot, and exit route together")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-package-seal-tamper-evidence-checklist/index.html", []).insert(
    0, ("guides/cannabis-product-dates-condition-decision-guide/", "DATE DECISION", "Do not let a future date override a damaged seal, recall, or storage failure")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-recall-batch-checker/index.html", []).insert(
    0, ("guides/cannabis-product-dates-condition-decision-guide/", "DATE + LOT", "Route expiration, use-by, opening, condition, and current notice as one record")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-disposal-decision-guide/index.html", []).insert(
    0, ("guides/cannabis-product-dates-condition-decision-guide/", "DATE EXIT", "Preserve the product record before choosing return, complaint, recall, or disposal")
)
# November 3 connects the fertility evidence map and trimming-tool decision
# guide from established clinical-preparation, harvest, care, and comparison
# pages. The links solve adjacent reader tasks rather than repeating intent.
RECIPROCAL_RELATED.setdefault("guides/cannabis-pregnancy-breastfeeding-guidance/index.html", []).insert(
    0, ("guides/cannabis-fertility-preconception-evidence-guide/", "PRECONCEPTION", "Separate fertility endpoints, evidence limits, partner exposures, and the clinical handoff")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-fertility-preconception-evidence-guide/", "FERTILITY VISIT", "Bring the exact exposure, medicines, reproductive timeline, endpoint, and questions")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-harvest-drying-curing-log/index.html", []).insert(
    0, ("gear/cannabis-harvest-trimming-scissors-buying-guide/", "CUTTING TOOL", "Match the batch task, hand fit, blade, care, inspection, and protected storage")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-tool-cleaning-kit/index.html", []).insert(
    0, ("gear/cannabis-harvest-trimming-scissors-buying-guide/", "SCISSOR CARE", "Carry exact tool and cleaner compatibility into the purchase decision")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-harvest-trimming-scissors-buying-guide/", "TRIMMING TOOLS", "Compare three exact tools by job, hand fit, care, return test, and ownership cost")
)
# November 4 connects the label-evidence guide to established terpene, flower,
# and product-identity paths while the reading-aid guide joins the accessibility,
# label, inspection, and report-matching cluster.
RECIPROCAL_RELATED.setdefault("guides/terpenes/index.html", []).insert(
    0, ("guides/indica-sativa-hybrid-label-evidence-guide/", "RETAIL SHORTHAND", "Keep indica, sativa, hybrid, measured chemistry, and effect claims in separate evidence lanes")
)
RECIPROCAL_RELATED.setdefault("guides/flower/index.html", []).insert(
    0, ("guides/indica-sativa-hybrid-label-evidence-guide/", "INDICA VS SATIVA", "Compare the exact package and lot instead of treating a category as a composition or effect guarantee")
)
RECIPROCAL_RELATED.setdefault("guides/read-a-label/index.html", []).insert(
    0, ("gear/cannabis-label-magnifier-task-light-buying-guide/", "READING ACCESS", "Choose magnification and light by field, working distance, glare, package fit, privacy, and return testing")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-accessibility-tools-buying-guide/index.html", []).insert(
    0, ("gear/cannabis-label-magnifier-task-light-buying-guide/", "LABEL VISIBILITY", "Match the reading task without hiding identity, defeating reclosure, or losing the locked-storage routine")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-loupe-pocket-microscope-guide/index.html", []).insert(
    0, ("gear/cannabis-label-magnifier-task-light-buying-guide/", "READING TOOL", "Separate full-label reading from close condition inspection before buying optics")
)
# November 5 connects cognition evidence from established residual-function,
# clinical-preparation, and research-literacy pages. The measuring guide is
# routed from the exact oil-label, label-math, and accessibility decisions.
RECIPROCAL_RELATED.setdefault("guides/cannabis-next-day-impairment-evidence-guide/index.html", []).insert(
    0, ("guides/cannabis-memory-attention-cognition-evidence-guide/", "MEMORY + ATTENTION", "Separate cognitive domains, acute and residual windows, confounders, and task records")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-older-adults-medication-fall-safety/index.html", []).insert(
    0, ("guides/cannabis-memory-attention-cognition-evidence-guide/", "COGNITION RECORD", "Bring product, timing, medicines, baseline, function, and safety into one review")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-claim-fact-check-worksheet/index.html", []).insert(
    0, ("guides/cannabis-memory-attention-cognition-evidence-guide/", "COGNITION EVIDENCE", "Read population, exposure window, cognitive domain, task, comparator, result, and limitations together")
)
RECIPROCAL_RELATED.setdefault("guides/cbd-oil-tincture-label-buying-guide/index.html", []).insert(
    0, ("gear/cannabis-liquid-measuring-tool-buying-guide/", "MEASURING TOOL", "Match the exact mL instruction, graduations, capacity, package fit, control, care, and exit")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-edible-label-math-checker/index.html", []).insert(
    0, ("gear/cannabis-liquid-measuring-tool-buying-guide/", "LIQUID VOLUME", "Keep milliliters, milligrams, concentration, serving, and device markings in separate fields")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-accessibility-tools-buying-guide/index.html", []).insert(
    0, ("gear/cannabis-liquid-measuring-tool-buying-guide/", "LIQUID MEASUREMENT", "Solve visibility and hand-control barriers without changing the instructed unit or package routine")
)
# November 6 routes the donor and indoor-air resources from established pages
# before the four-card related-reading cap is applied.
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-blood-donation-eligibility-guide/", "DONOR SCREENING", "Prepare a precise cannabis and blood-donation eligibility question")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-heart-rate-blood-pressure-safety/index.html", []).insert(
    0, ("guides/cannabis-blood-donation-eligibility-guide/", "BLOOD DONATION", "Keep cannabis use, current function, medicines, vital signs, and center rules separate")
)
RECIPROCAL_RELATED.setdefault("guides/secondhand-cannabis-smoke-indoor-air/index.html", []).insert(
    0, ("gear/cannabis-smoke-air-quality-monitor-buying-guide/", "AIR MONITORING", "Choose sensors by pollutant, data need, placement, and safety boundary")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-home-fire-safety-plan/index.html", []).insert(
    0, ("gear/cannabis-smoke-air-quality-monitor-buying-guide/", "MONITOR BOUNDARY", "Keep air monitors separate from required smoke and carbon-monoxide alarms")
)
RECIPROCAL_RELATED.setdefault("gear/air-purifier-cannabis-smoke-odor-guide/index.html", []).insert(
    0, ("gear/cannabis-smoke-air-quality-monitor-buying-guide/", "MEASURE FIRST", "Compare monitor channels, data access, placement, and first-year cost")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-smoke-air-quality-monitor-buying-guide/", "SENSOR WORKFLOW", "Turn an indoor-air question into a three-monitor comparison")
)
# November 7 routes the migraine and ventilation resources from established
# pages before the related-reading cap is applied.
RECIPROCAL_RELATED.setdefault("guides/cannabis-cbd-chronic-pain-evidence-guide/index.html", []).insert(
    0, ("guides/cannabis-migraine-headache-evidence-guide/", "MIGRAINE EVIDENCE", "Keep one route-specific acute trial inside its real evidence boundaries")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-migraine-headache-evidence-guide/", "HEADACHE HANDOFF", "Bring a bounded evidence question and a dated symptom record")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-home-fire-safety-plan/index.html", []).insert(
    0, ("gear/home-grow-ventilation-fan-buying-guide/", "FAN SAFETY", "Check airflow purpose, controls, mounting, power, recalls, and failure states")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-temperature-humidity-monitor-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-ventilation-fan-buying-guide/", "AIRFLOW SYSTEM", "Match the monitoring question to the fan, air path, controls, and acceptance test")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-timer-controller-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-ventilation-fan-buying-guide/", "FAN CONTROL", "Require exact motor compatibility, safe minimum speed, restart behavior, and override")
)
# November 8 connects the caregiving authority asset and the lockbox decision
# system from established, non-duplicative pages in their topic clusters.
RECIPROCAL_RELATED.setdefault("guides/cannabis-driving-impairment-sober-timer/index.html", []).insert(
    0, ("guides/cannabis-caregiving-sober-adult-handoff-plan/", "CAREGIVING HANDOFF", "Name the sober adult, care job, transport plan, storage, and response route")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-older-adults-medication-fall-safety/index.html", []).insert(
    0, ("guides/cannabis-caregiving-sober-adult-handoff-plan/", "CARE TRANSFER", "Keep medicines, mobility, transport, access, and backup responsibility together")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-child-resistant-packaging-home-storage-guide/index.html", []).insert(
    0, ("gear/cannabis-lockbox-buying-guide/", "LOCKBOX CHECKLIST", "Compare access, interior fit, relock behavior, recovery, claims, and cost")
)
RECIPROCAL_RELATED.setdefault("guides/storage/index.html", []).insert(
    0, ("gear/cannabis-lockbox-buying-guide/", "ACCESS CONTROL", "Keep original packaging inside a measured, locked, failure-tested system")
)
RECIPROCAL_RELATED.setdefault("gear/smell-proof-storage/index.html", []).insert(
    0, ("gear/cannabis-lockbox-buying-guide/", "ACCESS-CONTROL SYSTEM", "Compare users, original-package capacity, lock failure, evidence, and ownership cost")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-lockbox-buying-guide/", "LOCKBOX WORKFLOW", "Put three exact enclosures through the same access, fit, claim, recall, and cost screen")
)
# November 9 routes the relocation and watering-tool resources from established
# pages before the four-card related-reading cap is applied.
RECIPROCAL_RELATED.setdefault("guides/cannabis-official-source-directory/index.html", []).insert(
    0, ("guides/cannabis-moving-day-relocation-checklist/", "MOVING-DAY ROUTE", "Verify origin, route, destination, property, carrier, product, and date before packing")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-product-disposal-decision-guide/index.html", []).insert(
    0, ("guides/cannabis-moving-day-relocation-checklist/", "RELOCATION EXIT", "Choose a verified no-transport outcome before a state-line or international move")
)
RECIPROCAL_RELATED.setdefault("guides/new-york-home-cannabis-grow-planner/index.html", []).insert(
    0, ("gear/home-grow-watering-tools-buying-guide/", "WATER PATH", "Map source, lift, delivery, runoff, wet safety, care, and cost before buying equipment")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-ph-ec-meter-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-watering-tools-buying-guide/", "DELIVERY SYSTEM", "Keep measurement separate from vessels, pumps, tubing, spills, power, and cleaning")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/home-grow-watering-tools-buying-guide/", "WATERING TOOL WORKFLOW", "Compare exact models by task, wet path, delivery, safety, care, recalls, and cost")
)
# November 10 returns the diabetes and concentrate-container resources from
# established clinical, format, storage, and neutral comparison pages.
RECIPROCAL_RELATED.setdefault("guides/cannabis-cbd-medication-interactions/index.html", []).insert(
    0, ("guides/cannabis-diabetes-blood-sugar-dka-safety/", "DIABETES + MEDICINES", "Keep glucose, ketone, insulin, medicine, cannabis, symptom, and emergency records together")
)
RECIPROCAL_RELATED.setdefault("guides/cannabinoid-hyperemesis-syndrome-warning-signs/index.html", []).insert(
    0, ("guides/cannabis-diabetes-blood-sugar-dka-safety/", "DIABETES + VOMITING", "Do not let a CHS label hide DKA, dehydration, or another urgent cause")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-concentrates-dabs-label-safety-guide/index.html", []).insert(
    0, ("gear/cannabis-concentrate-container-buying-guide/", "CONTAINER SYSTEM", "Preserve the retail package and compare contact, fit, closure, identity, care, and locked storage")
)
RECIPROCAL_RELATED.setdefault("guides/storage/index.html", []).insert(
    0, ("gear/cannabis-concentrate-container-buying-guide/", "CONCENTRATE CONTAINERS", "Keep the original package, exact lot, secondary organizer, and household lock as separate layers")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-stash-jar-buying-guide/index.html", []).insert(
    0, ("gear/cannabis-concentrate-container-buying-guide/", "CONCENTRATE-SPECIFIC FIT", "Add contact-path, lid-intrusion, liner, identity, and original-package boundaries")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-concentrate-container-buying-guide/", "CONTAINER WORKFLOW", "Run exact containers through contact, usable fit, claims, care, returns, and first-year cost")
)
# November 11 returns both new resources from established, intent-matched
# clinical and hardware pages after the historical reciprocal-link merge.
RECIPROCAL_RELATED.setdefault("guides/cannabis-anxiety-paranoia-psychosis-warning-signs/index.html", []).insert(
    0, ("guides/cannabis-ptsd-evidence-safety-guide/", "PTSD EVIDENCE", "Separate short-term relief reports from treatment evidence, function, and urgent warning signs")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-tolerance-dependence-withdrawal/index.html", []).insert(
    0, ("guides/cannabis-ptsd-evidence-safety-guide/", "PTSD + USE PATTERN", "Track PTSD care, tolerance, withdrawal, function, and treatment participation in separate lanes")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-ptsd-evidence-safety-guide/", "PTSD CLINICIAN HANDOFF", "Bring the exact product, pattern, treatment, function, and evidence questions to the visit")
)
RECIPROCAL_RELATED.setdefault("gear/510-thread-vape-battery-safety/index.html", []).insert(
    0, ("gear/cannabis-device-charger-cable-buying-guide/", "CHARGING SYSTEM", "Match the exact device, battery, port, cable, power source, instructions, condition, and recall status")
)
RECIPROCAL_RELATED.setdefault("gear/dry-herb-vaporizer-buying-safety-guide/index.html", []).insert(
    0, ("gear/cannabis-device-charger-cable-buying-guide/", "CHARGER + CABLE", "Verify maker-supported charging parts and a visible, attended charging setup")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/cannabis-device-charger-cable-buying-guide/", "CHARGING WORKFLOW", "Compare replacement parts by documented compatibility, condition, recalls, returns, and total cost")
)
# November 12 preserves the new reciprocal cluster links after the historical
# merge and related-card limit are applied.
RECIPROCAL_RELATED.setdefault("guides/cannabis-cbd-and-sleep/index.html", []).insert(
    0, ("guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "SLEEP APNEA", "Separate sedation and perceived sleep from measured airway, oxygen, treatment, and next-day outcomes")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-next-day-impairment-evidence-guide/index.html", []).insert(
    0, ("guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "OSA + NEXT DAY", "Keep sleepiness, residual impairment, treatment status, and task demands in separate lanes")
)
RECIPROCAL_RELATED.setdefault("guides/how-to-talk-to-doctor-about-cannabis/index.html", []).insert(
    0, ("guides/cannabis-sleep-apnea-osa-evidence-safety-guide/", "SLEEP-CLINIC HANDOFF", "Bring OSA treatment, exact product, co-use, night observations, and next-day function to the visit")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-ventilation-fan-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-dehumidifier-buying-guide/", "MOISTURE LOAD", "Size moisture removal, drainage, heat, electrical fit, recalls, and cost beside the room air path")
)
RECIPROCAL_RELATED.setdefault("gear/home-grow-temperature-humidity-monitor-buying-guide/index.html", []).insert(
    0, ("gear/home-grow-dehumidifier-buying-guide/", "CONTROL + VERIFICATION", "Use independent measurements to verify the room response and acceptance test")
)
RECIPROCAL_RELATED.setdefault("gear/cannabis-gear-comparison-worksheet/index.html", []).insert(
    0, ("gear/home-grow-dehumidifier-buying-guide/", "DEHUMIDIFIER WORKFLOW", "Compare capacity conditions, drainage, efficiency, operating range, recalls, service, and first-year cost")
)
RECIPROCAL_RELATED.setdefault("guides/cbd-hemp-flower-label-legal-guide/index.html", []).insert(
    0, ("strains/cherry-blonde-cbd/", "CBD CULTIVAR RECORD", "Separate breeder identity, university-trial context, the finished lot, and the current product rule")
)
RECIPROCAL_RELATED.setdefault("guides/cannabis-certificate-of-analysis-coa-guide/index.html", []).insert(
    0, ("strains/cherry-blonde-cbd/", "LOT-MATCH EXAMPLE", "Apply the package, lot, dates, units, panels, and report-status chain to a named CBD cultivar")
)
# November 14 keeps the complete batch inside established decision paths after
# the historical reciprocal merge and per-page related-card cap are applied.
for _source, _link in _nov14_batch_guide_links.items():
    RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _link in _nov14_batch_gear_links.items():
    RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV15_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV16_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV17_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV18_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV19_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV20_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV21_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV22_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV23_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV24_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV25_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV26_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV27_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV28_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV29_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in NOV30_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC1_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC2_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC3_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC4_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC5_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC6_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC7_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC8_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC9_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC10_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC11_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC12_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC13_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC14_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC15_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC16_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC17_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source, _links in DEC18_RECIPROCAL_LINKS.items():
    for _link in reversed(_links):
        RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _link)
for _source in (
    "guides/read-a-label/index.html",
    "guides/cannabis-terms-label-lab-glossary/index.html",
    "guides/cannabis-package-seal-tamper-evidence-checklist/index.html",
):
    RECIPROCAL_RELATED.setdefault(_source, []).insert(0, _nov13_guide_links[_source])
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV15_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 15, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV16_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 16, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV17_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 17, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV18_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 18, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV19_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 19, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV20_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 20, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV21_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 21, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV22_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 22, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV23_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 23, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV24_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 24, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV25_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 25, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV26_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 26, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in NOV27_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 27, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in NOV28_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 28, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in NOV29_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 29, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in NOV30_REVIEWED_RELATED_PATHS:
        _item["updated"] = "November 30, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC1_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 1, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in DEC2_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 2, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in DEC3_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 3, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC4_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 4, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC5_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 5, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in DEC6_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 6, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES + STRAIN_PAGES:
    if _item["path"] in DEC7_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 7, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC8_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 8, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC9_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 9, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC10_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 10, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC11_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 11, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC12_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 12, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC13_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 13, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC14_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 14, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC15_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 15, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC16_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 16, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC17_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 17, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in DEC18_REVIEWED_RELATED_PATHS:
        _item["updated"] = "December 18, 2026"
for _item in GUIDE_PAGES + OTHER_ARTICLES:
    if _item["path"] in RECIPROCAL_RELATED:
        _candidates = RECIPROCAL_RELATED[_item["path"]] + list(_item["related"])
        _seen_related: set[str] = set()
        _item["related"] = []
        for _related in _candidates:
            if _related[0] in _seen_related:
                continue
            _seen_related.add(_related[0])
            _item["related"].append(_related)
            # The home-grow planner is the shared parent for law, environment,
            # water measurement, lighting, controls, post-harvest, and IPM;
            # preserve the whole established safety path.
            if _item["path"] == "guides/new-york-home-cannabis-grow-planner/index.html":
                _related_limit = 14
            elif _item["path"] == "guides/cannabis-cbd-medication-interactions/index.html":
                _related_limit = 10
            elif _item["path"] == "legal/shop-legal/index.html":
                # Keep the established delivery-verification route after the
                # payment/receipt authority link added in this release.
                _related_limit = 8
            elif _item["path"] == "guides/storage/index.html":
                # Preserve the established smell-proof-storage route after the
                # water-activity and infused-food evidence cards were added.
                _related_limit = 12
            elif _item["path"] == "gear/indoor-cannabis-grow-light-buying-cost-planner/index.html":
                # Keep the established New York IPM route after adding the
                # electrical-planning handoff to this equipment page.
                _related_limit = 5
            elif _item["path"] == "guides/cannabis-product-complaint-adverse-event-reporting/index.html":
                # Preserve the established ingredient/allergen path after the
                # response-log evidence route added in this release.
                _related_limit = 8
            else:
                _related_limit = 4
            if len(_item["related"]) == _related_limit:
                break

for _item in STRAIN_PAGES:
    if _item["path"] in DEC3_RECIPROCAL_LINKS:
        _candidates = DEC3_RECIPROCAL_LINKS[_item["path"]] + list(_item["related"])
        _seen_related: set[str] = set()
        _item["related"] = []
        for _related in _candidates:
            if _related[0] in _seen_related:
                continue
            _seen_related.add(_related[0])
            _item["related"].append(_related)
            if len(_item["related"]) == 4:
                break

for _item in STRAIN_PAGES:
    if _item["path"] in NOV30_RECIPROCAL_LINKS:
        _candidates = NOV30_RECIPROCAL_LINKS[_item["path"]] + list(_item["related"])
        _seen_related: set[str] = set()
        _item["related"] = []
        for _related in _candidates:
            if _related[0] in _seen_related:
                continue
            _seen_related.add(_related[0])
            _item["related"].append(_related)
            if len(_item["related"]) == 4:
                break

for _item in STRAIN_PAGES:
    if _item["path"] in DEC6_RECIPROCAL_LINKS:
        _candidates = DEC6_RECIPROCAL_LINKS[_item["path"]] + list(_item["related"])
        _seen_related: set[str] = set()
        _item["related"] = []
        for _related in _candidates:
            if _related[0] in _seen_related:
                continue
            _seen_related.add(_related[0])
            _item["related"].append(_related)
            if len(_item["related"]) == 4:
                break

for _item in STRAIN_PAGES:
    if _item["path"] in DEC7_RECIPROCAL_LINKS:
        _candidates = DEC7_RECIPROCAL_LINKS[_item["path"]] + list(_item["related"])
        _seen_related: set[str] = set()
        _item["related"] = []
        for _related in _candidates:
            if _related[0] in _seen_related:
                continue
            _seen_related.add(_related[0])
            _item["related"].append(_related)
            if len(_item["related"]) == 4:
                break

for _strain_page in STRAIN_PAGES:
    if _strain_page["path"] == "strains/panakeia-beta-hurv19pan/index.html":
        _strain_page["updated"] = "November 15, 2026"
        _strain_page["related"] = [
            ("strains/henola-hemp/", "GRAIN-HEMP COMPARISON", "Compare official variety identity, intended crop, trial evidence, and the finished-lot boundary"),
            *_strain_page["related"][:2],
        ]
    if _strain_page["path"] in {"strains/stem-cell-cbg/index.html", "strains/white-cbg/index.html"}:
        _strain_page["related"] = [
            ("strains/panakeia-beta-hurv19pan/", "DOCUMENTED VARIETY", "Compare HURV19PAN identity without transferring chemistry"),
            *_strain_page["related"][:2],
        ]
    if _strain_page["path"] in {
        "strains/pine-walker-seedless/index.html",
        "strains/royal-cbdv-automatic/index.html",
    }:
        _strain_page["updated"] = "November 9, 2026"
        _strain_page["related"] = [
            ("strains/vitality-seedless-cbdv/", "CBDV FIELD NOTE", "Compare breeder identity, trial evidence, triploid claims, and the finished lot"),
            *_strain_page["related"][:2],
        ]
    if _strain_page["path"] == "strains/vitality-seedless-cbdv/index.html":
        _strain_page["related"] = [
            ("strains/pine-walker-seedless/", "CBDV FIELD NOTE", "Keep two named CBDV lines, sources, and finished batches separate"),
            ("guides/cannabis-certificate-of-analysis-coa-guide/", "LOT EVIDENCE", "Match the package, lot, dates, units, panels, and report status"),
            ("guides/cbd-hemp-flower-label-legal-guide/", "CBD + HEMP", "Separate production hemp, the finished product, and the rule at each checkpoint"),
        ]
    if _strain_page["path"] == "strains/cherry-wine/index.html":
        _strain_page["updated"] = "November 12, 2026"
        _strain_page["related"] = [
            ("strains/cherry-blonde-cbd/", "DISTINCT CBD FIELD NOTE", "Compare the breeder record and finished-lot evidence without transferring Cherry Wine folklore"),
            *_strain_page["related"][:2],
        ]
    if _strain_page["path"] == "strains/cherry-blonde-cbd/index.html":
        _strain_page["updated"] = "November 13, 2026"
        _strain_page["related"] = [
            ("strains/abacus-cbd-hemp/", "UNIVERSITY TRIAL RECORD", "Compare named agricultural evidence without transferring results or identity"),
            ("strains/cherry-wine/", "SEPARATE NAME", "Keep the listed parent, shared words, retail identity, and finished batch in separate lanes"),
            ("guides/cannabis-certificate-of-analysis-coa-guide/", "LOT EVIDENCE", "Match the package, lot, dates, units, panels, and report status"),
            ("guides/cbd-hemp-flower-label-legal-guide/", "CBD + HEMP", "Separate production hemp, the finished product, and the current rule at every checkpoint"),
        ]
    if _strain_page["path"] == "strains/cakeberry-brulee/index.html":
        _strain_page["updated"] = "November 13, 2026"
        _strain_page["related"] = [
            ("strains/abacus-cbd-hemp/", "TRIAL EVIDENCE", "Compare two UVM trial entries without transferring chemistry, source, or finished-lot identity"),
            *_strain_page["related"][:2],
        ]
    if _strain_page["path"] == "strains/abacus-cbd-hemp/index.html":
        _strain_page["related"] = [
            ("strains/cherry-blonde-cbd/", "DISTINCT CBD FIELD NOTE", "Keep breeder attribution, university trial identity, and the finished lot in separate lanes"),
            ("strains/cakeberry-brulee/", "SEPARATE TRIAL ENTRY", "Compare a neighboring UVM entry without borrowing its source or results"),
            ("guides/cannabis-certificate-of-analysis-coa-guide/", "LOT EVIDENCE", "Match the package, lot, dates, units, panels, and report status"),
            ("guides/cbd-hemp-flower-label-legal-guide/", "CBD + HEMP", "Separate production hemp, the finished product, and the current rule at every checkpoint"),
        ]


# Supplemental dated federal-law review; preserve existing state-program evidence dates.
from content_hemp_bulletin import BULLETIN, amend as amend_hemp, section as hemp_section, release as hemp_release, DATE as HEMP_DATE, ROUTE as HEMP_ROUTE
GUIDE_PAGES = [amend_hemp(item) for item in GUIDE_PAGES]
OTHER_ARTICLES = [amend_hemp(item) for item in OTHER_ARTICLES] + [BULLETIN]
STRAIN_PAGES = [amend_hemp(item) for item in STRAIN_PAGES]
DEC10_PUBLICATION_MANIFEST, DEC10_RELEASE_SOURCE_LEDGER = hemp_release(DEC10_PUBLICATION_MANIFEST, DEC10_RELEASE_SOURCE_LEDGER)
DEC10_PUBLICATION_MANIFEST = DEC11_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC11_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC12_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC12_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC13_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC13_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC14_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC14_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC15_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC15_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC16_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC16_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC17_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC17_RELEASE_SOURCE_LEDGER
DEC10_PUBLICATION_MANIFEST = DEC18_PUBLICATION_MANIFEST
DEC10_RELEASE_SOURCE_LEDGER = DEC18_RELEASE_SOURCE_LEDGER

def make_page(data: dict, kind: str = "article") -> Page:
    keys = {"path","title","description","category","h1","dek","updated","read_time","published"}
    values = {key:value for key,value in data.items() if key in keys}
    values.setdefault("updated", "August 17, 2026")
    values.setdefault("read_time", "8 min read")
    values["body"] = ""
    values["kind"] = kind
    return Page(**values)


def crumb_for(path: str, title: str) -> list[tuple[str, str | None]]:
    if path.startswith("guides/"):
        return [("Guides", "guides/"), (title, None)]
    if path.startswith("strains/"):
        return [("Strains", "strains/"), (title, None)]
    if path.startswith("gear/"):
        return [("Gear", "gear/"), (title, None)]
    if path.startswith("legal/"):
        return [("Legal", "legal/"), (title, None)]
    return [(title, None)]


def render_policy_pulse(item: dict) -> str:
    story=item["policy_pulse"]
    tone=story["direction"].lower()
    return f'''<div class="policy-pulse policy-pulse--{tone}"><div class="policy-pulse__top"><span class="direction-badge">{escape(story['direction'])}</span><span>{escape(story['date'])} · {escape(story['status'])}</span></div><h3><a href="{story['url']}" rel="noopener">{escape(story['title'])} ↗</a></h3><p>{escape(story['summary'])}</p><small>Source: {escape(story['source'])}</small></div><p class="micro">Window reviewed: March 1–September 1, 2026. A proposal, ballot campaign, veto, or stalled bill is not current law; the operative rules remain in the sections above.</p>'''


def render_purchase_access(item: dict) -> str:
    adult=item["adult_access"]
    medical=item["patient_access"]
    note=f'<p class="access-note">{escape(medical["note"])}</p>' if medical["note"] else ""
    return f'''<div class="purchase-access"><article><span>ADULT-USE / RECREATIONAL</span><h3>{escape(adult['label'])}</h3><p>{escape(adult['detail'])}</p></article><article><span>MEDICAL PROGRAM</span><h3>{escape(medical['label'])}</h3><p><b>How to qualify:</b> {escape(medical['how'])}</p>{note}<p><b>At the dispensary:</b> {escape(medical['bring'])}</p><a href="{medical['url']}" rel="noopener">Open the official patient instructions ↗</a></article></div><div class="callout callout--warning"><div>{icon('alert')}</div><div><h3>Do not buy a generic “medical card” online</h3><p>Only the credential, certification, recommendation, or registry process recognized by this state can authorize medical purchasing. Private evaluation services do not replace state approval where approval is required.</p></div></div>'''


def render_home() -> tuple[Page, str]:
    page = Page(
        path="index.html", title="Big Bud Man | Legal Cannabis, Without the Haze",
        description="Independent cannabis guides for adults 21+: strains, edibles, labels, gear, responsible use, and reviewed legal starting points for all 50 states.",
        category="Home", h1="Legal weed. Clear-headed guidance.",
        dek="Independent cannabis education for adults 21+.", body="", updated=HEMP_DATE, kind="website",
    )
    main = f'''<main id="main-content">
<section class="hero"><div class="hero-noise"></div><div class="container hero-grid">
  <div class="hero-copy"><p class="eyebrow"><span class="live-dot"></span> INDEPENDENT · ADULTS 21+ · NO CANNABIS SOLD</p>
    <h1>LEGAL WEED.<br><em>CLEAR-HEADED GUIDANCE.</em></h1>
    <p class="hero-dek">The legal market got bigger. The useful information did not. We decode labels, formats, famous strain names, gear, safety, and the legal edges in all 50 states.</p>
    <div class="hero-actions"><a class="button button--primary" href="start-here/">Start here {icon('arrow')}</a><a class="button button--outline" href="guides/">Browse every guide</a></div>
    <div class="trust-row"><span>{icon('shield')} Legal-market focus</span><span>{icon('book')} Sources before stories</span><span>{icon('heart')} Responsible-use built in</span></div>
  </div>
  <div class="hero-art"><img src="assets/images/hero-bud-v2.webp" alt="Macro photograph of a cannabis flower under controlled studio lighting"><div class="hero-stamp"><em>FOR</em><b>21+</b><em>ADULTS</em></div><div class="hero-caption"><span>01</span><p><b>THE BIG BUD RULE</b><br>The batch in your hand matters more than the legend on the menu.</p></div></div>
</div></section>
<section class="container"><div class="federal-banner">{icon('alert')}<p><b>Federal hemp law changes December 11, 2026.</b> The new total-THC definition and 0.4 mg finished-container limit affect many THC and CBD products. <a href="{HEMP_ROUTE}">Read the sourced federal update.</a></p></div></section>
<div class="manifesto-strip"><div class="marquee">READ THE LABEL <i>✦</i> KNOW THE SOURCE <i>✦</i> WAIT FOR THE FORMAT <i>✦</i> LOCK IT UP <i>✦</i> NEVER DRIVE HIGH</div></div>
<section class="container lane-section"><div class="section-head section-head--split"><div><p class="eyebrow">PICK A LANE</p><h2>Three better ways in</h2></div><p>Skip the endless menu. Start with the decision you actually need to make.</p></div>
<div class="lane-grid">
<a class="lane-card lane-card--lime" href="start-here/"><span>01</span><div>{icon('book')}<h3>Planning a first purchase?</h3><p>Write the brief, verify the seller, compare the full cost, run ten checkout gates, and keep the option to buy nothing.</p><b>Open the purchase planner {icon('arrow')}</b></div></a>
<a class="lane-card lane-card--amber" href="guides/read-a-label/"><span>02</span><div>{icon('tag')}<h3>Holding a package?</h3><p>Separate the serving from the package total, then find the batch, date, ingredients, and test link.</p><b>Decode the label {icon('arrow')}</b></div></a>
<a class="lane-card lane-card--cream" href="legal/"><span>03</span><div>{icon('scale')}<h3>Checking your state?</h3><p>Search all 50 states for adult-use, medical, limited-CBD, possession, home-grow, and official-source basics.</p><b>Open the law library {icon('arrow')}</b></div></a>
</div></section>
<section class="quiz-section"><div class="container quiz-grid"><div class="quiz-intro"><p class="eyebrow">CLEAR-LANE FINDER</p><h2>Tell us the decision.<br>We’ll point to the guide.</h2><p>Three clicks. No account, no saved cannabis profile, no fake recommendation engine.</p><div class="quiz-counter" role="status" aria-live="polite" aria-atomic="true"><span class="sr-only">Question </span><b data-quiz-count>01</b><span> / 03</span></div></div>
<div class="quiz-card" data-quiz>
<div class="quiz-step is-active" data-step="1" role="group" aria-labelledby="quiz-question-1"><p class="quiz-label">QUESTION ONE</p><h3 id="quiz-question-1" tabindex="-1">How familiar are you?</h3><div class="choice-grid"><button type="button" data-answer="experience" data-value="new">Brand new</button><button type="button" data-answer="experience" data-value="returning">Returning after years</button><button type="button" data-answer="experience" data-value="current">Current consumer</button><button type="button" data-answer="experience" data-value="research">Just researching</button></div></div>
<div class="quiz-step" data-step="2" role="group" aria-labelledby="quiz-question-2" hidden><p class="quiz-label">QUESTION TWO</p><h3 id="quiz-question-2" tabindex="-1">Which format is in front of you?</h3><div class="choice-grid"><button type="button" data-answer="format" data-value="edible">Edible or gummy</button><button type="button" data-answer="format" data-value="beverage">Cannabis beverage</button><button type="button" data-answer="format" data-value="flower">Flower or pre-roll</button><button type="button" data-answer="format" data-value="vape">Vape</button><button type="button" data-answer="format" data-value="concentrate">Concentrate or dab</button><button type="button" data-answer="format" data-value="basics">Not sure yet</button></div></div>
<div class="quiz-step" data-step="3" role="group" aria-labelledby="quiz-question-3" hidden><p class="quiz-label">QUESTION THREE</p><h3 id="quiz-question-3" tabindex="-1">What matters right now?</h3><div class="choice-grid"><button type="button" data-answer="priority" data-value="urgent">Too much or accidental exposure</button><button type="button" data-answer="priority" data-value="mental">Anxiety, paranoia, or losing touch</button><button type="button" data-answer="priority" data-value="compare">Compare package price and labels</button><button type="button" data-answer="priority" data-value="recall">Check a recall</button><button type="button" data-answer="priority" data-value="lab">Read the lab report</button><button type="button" data-answer="priority" data-value="label">Read the label</button><button type="button" data-answer="priority" data-value="legal">Know the law</button><button type="button" data-answer="priority" data-value="gear">Compare gear</button><button type="button" data-answer="priority" data-value="basics">Build the basics</button></div></div>
<div class="quiz-result" data-quiz-result aria-live="polite" hidden><div data-quiz-result-content></div><button class="text-button" type="button" data-quiz-reset>Start over</button></div>
</div></div></section>
<section class="container featured-section"><div class="section-head section-head--split"><div><p class="eyebrow">FAMOUS NAMES, HONEST CAVEATS</p><h2>Strain field notes</h2></div><a class="text-link" href="strains/">Explore all {len(STRAINS)} {icon('arrow')}</a></div>
<div class="strain-feature-grid">
<a class="strain-feature strain-feature--blue" href="strains/blue-dream/"><div class="strain-orbit"><img src="assets/images/strain-blue-dream.webp" alt="Representative macro cannabis flower photograph for the Blue Dream field note"><span>BALANCED SHORTHAND</span></div><div><h3>Blue Dream</h3><p>Berry-haze folklore meets years of producer and batch variation.</p><div class="meter"><span>NAME RELIABILITY</span><i><b style="width:38%"></b></i></div></div></a>
<a class="strain-feature strain-feature--yellow" href="strains/sour-diesel/"><div class="strain-orbit"><img src="assets/images/strain-sour-diesel.webp" alt="Representative macro cannabis flower photograph for the Sour Diesel field note"><span>BRIGHT SHORTHAND</span></div><div><h3>Sour Diesel</h3><p>Fuel-forward reputation, high-potency caution, no guarantee of energy.</p><div class="meter"><span>AROMA FAME</span><i><b style="width:86%"></b></i></div></div></a>
<a class="strain-feature strain-feature--violet" href="strains/northern-lights/"><div class="strain-orbit"><img src="assets/images/strain-northern-lights.webp" alt="Representative macro cannabis flower photograph for the Northern Lights field note"><span>HEAVY SHORTHAND</span></div><div><h3>Northern Lights</h3><p>Old-school name, modern batch: nostalgia is not a potency reading.</p><div class="meter"><span>HISTORY DEPTH</span><i><b style="width:78%"></b></i></div></div></a>
</div></section>
<section class="ny-section"><div class="container ny-grid"><div class="ny-map"><img src="assets/images/new-york-v2.svg" alt="Editorial map graphic of New York State with Central New York highlighted"><span class="map-pin"><b>SYRACUSE</b><br>CENTRAL NY VIEW</span></div><div class="ny-copy"><p class="eyebrow">NEW YORK LEGAL BASICS</p><h2>Know the edges.</h2><p>Adults 21+ may possess up to three ounces of cannabis and 24 grams of concentrate under New York law. That does not legalize unlicensed sales, vehicle use, impaired driving, state-line travel, or federal-property possession.</p><div class="number-grid"><div><b>21+</b><span>adult use</span></div><div><b>3 oz</b><span>cannabis</span></div><div><b>24 g</b><span>concentrate</span></div></div><a class="button button--dark" href="legal/new-york/">Open the New York guide</a><p class="micro">Reviewed August 26, 2026. Always confirm current rules with OCM.</p></div></div></section>
<section class="container library-preview"><div class="section-head section-head--split"><div><p class="eyebrow">THE LIBRARY</p><h2>Useful before exhaustive</h2></div><a class="text-link" href="guides/">Browse all guides {icon('arrow')}</a></div><div class="library-preview-grid">
<a class="big-story" href="guides/edibles/"><div><p class="kicker">FORMAT GUIDE</p><h3>Edibles without the classic mistake</h3><p>The mistake is not mysterious: taking more because the first serving has not announced itself yet.</p><b>Read the timing guide {icon('arrow')}</b></div><img src="assets/images/edible-timing.webp" alt="Studio still life of a single gummy beside an analog timer"></a>
<div class="story-stack"><a href="guides/first-cannabis-dispensary-visit-checklist/"><p class="kicker">FIRST VISIT + CHECKOUT</p><h3>Verify the store, package, receipt, trip home, and locked storage</h3>{icon('arrow')}</a><a href="guides/cannabis-power-outage-evacuation-safety-plan/"><p class="kicker">OUTAGE + EVACUATION</p><h3>Keep life safety, storage, batteries, pets, and damaged products in one plan</h3>{icon('arrow')}</a><a href="guides/delta-8-thc-label-safety-guide/"><p class="kicker">DELTA-8 THC + SAFETY</p><h3>Separate intoxicating THC from hemp and CBD framing</h3>{icon('arrow')}</a><a href="guides/cannabis-edible-allergen-ingredient-label-guide/"><p class="kicker">EDIBLES + ALLERGENS</p><h3>Read ingredients and cross-contact language before checkout</h3>{icon('arrow')}</a><a href="strains/stem-cell-cbg/"><p class="kicker">CBG CULTIVAR + EVIDENCE</p><h3>Separate Stem Cell's breeder record from the current product and lot</h3>{icon('arrow')}</a><a href="guides/cbd-drinks-powders-label-buying-guide/"><p class="kicker">CBD DRINKS + POWDERS</p><h3>Reconcile format, serving math, ingredients, lot evidence, and claims</h3>{icon('arrow')}</a><a href="guides/cannabis-product-complaint-adverse-event-reporting/"><p class="kicker">PRODUCT PROBLEM + REPORTING</p><h3>Preserve the person, package, lot, evidence, and correct complaint route</h3>{icon('arrow')}</a><a href="guides/disposable-vape-vs-510-cartridge-comparison/"><p class="kicker">VAPE SYSTEM + BUYING</p><h3>Compare integrated pens and 510 systems beyond the oil</h3>{icon('arrow')}</a><a href="guides/cbd-hemp-flower-label-legal-guide/"><p class="kicker">CBD + HEMP FLOWER</p><h3>Verify identity, total THC, lot evidence, and the rule that applies</h3>{icon('arrow')}</a><a href="guides/cannabis-anxiety-paranoia-psychosis-warning-signs/"><p class="kicker">MENTAL HEALTH + RESPONSE</p><h3>Separate fear, paranoia, disorientation, and psychosis warning signs</h3>{icon('arrow')}</a><a href="guides/cannabis-product-price-label-comparison-calculator/"><p class="kicker">PRICE + LABEL WORKSHEET</p><h3>Normalize three packages without turning potency into quality</h3>{icon('arrow')}</a><a href="guides/cannabis-smoke-vape-lung-health-guide/"><p class="kicker">LUNG HEALTH + ROUTES</p><h3>Separate smoke, aerosol, symptoms, and evidence limits</h3>{icon('arrow')}</a><a href="guides/cannabis-pre-roll-infused-label-buying-guide/"><p class="kicker">PRE-ROLL + CHECKOUT</p><h3>Compare plain and infused packs on identity, lot, and honest math</h3>{icon('arrow')}</a><a href="guides/cannabis-terms-label-lab-glossary/"><p class="kicker">48-TERM GLOSSARY</p><h3>Decode labels, laboratory notation, formats, and plant language</h3>{icon('arrow')}</a><a href="guides/cannabis-certificate-of-analysis-coa-guide/"><p class="kicker">LAB REPORT + BUYING</p><h3>Match the lot before trusting the pass badge</h3>{icon('arrow')}</a><a href="legal/shop-legal/"><p class="kicker">CHECKOUT VERIFICATION</p><h3>Verify the seller, product, certificate, and receipt</h3>{icon('arrow')}</a></div>
</div></section>
<section class="rules-section"><div class="container"><div class="section-head"><p class="eyebrow">THE SIX NON-NEGOTIABLES</p><h2>A responsible-use baseline</h2></div><ol class="rules-grid"><li><span>01</span><p><b>Adults only.</b><br>No access, use, or youth-targeted packaging.</p></li><li><span>02</span><p><b>No impaired driving.</b><br>Cars, boats, machinery, and ladders can wait.</p></li><li><span>03</span><p><b>Wait for the format.</b><br>Delayed products do not care that you are impatient.</p></li><li><span>04</span><p><b>Keep the package.</b><br>Identity and emergency information matter.</p></li><li><span>05</span><p><b>Lock every product.</b><br>Out of sight is not secure.</p></li><li><span>06</span><p><b>Notice the pattern.</b><br>Use should not quietly shrink the rest of life.</p></li></ol></div></section>
{newsletter('')}
</main>'''
    main = main.replace(
        '<a href="guides/cannabis-power-outage-evacuation-safety-plan/"><p class="kicker">OUTAGE + EVACUATION</p><h3>Keep life safety, storage, batteries, pets, and damaged products in one plan</h3>'+icon('arrow')+'</a>',
        '<a href="guides/cannabis-power-outage-evacuation-safety-plan/"><p class="kicker">OUTAGE + EVACUATION</p><h3>Keep life safety, storage, batteries, pets, and damaged products in one plan</h3>'+icon('arrow')+'</a><a href="strains/bialobrzeskie-hemp/"><p class="kicker">INDUSTRIAL HEMP + FIELD RESEARCH</p><h3>Compare one named cultivar across three university trial questions</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<a href="strains/stem-cell-cbg/"><p class="kicker">CBG CULTIVAR + EVIDENCE</p><h3>Separate Stem Cell\'s breeder record from the current product and lot</h3>'+icon('arrow')+'</a>',
        '',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-dispensary-payment-receipt-guide/"><p class="kicker">PAYMENT + RECEIPT</p><h3>Name the tender, total fees, statement record, and error route</h3>'+icon('arrow')+'</a><a href="guides/cannabis-smoke-odor-neighbor-shared-air-plan/"><p class="kicker">SHARED AIR + SOURCE CONTROL</p><h3>Document the pathway and ask for the change that stops the source</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-101/"><p class="kicker">CANNABIS 101 + FIRST DECISIONS</p><h3>Build the product, label, safety, storage, and response record</h3>'+icon('arrow')+'</a><a href="gear/cannabis-gear-comparison-worksheet/"><p class="kicker">GEAR OWNERSHIP + COST</p><h3>Compare three exact models beyond the sticker price</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cbn-products-label-evidence-guide/"><p class="kicker">CBN PRODUCTS + EVIDENCE</p><h3>Audit the label, lot, ingredients and actual sleep research</h3>'+icon('arrow')+'</a><a href="legal/cannabis-federal-property-rules-guide/"><p class="kicker">FEDERAL PROPERTY + 2026 LAW</p><h3>Identify the managing agency before crossing the boundary</h3>'+icon('arrow')+'</a><a href="guides/cannabis-social-hosting-guest-safety-plan/"><p class="kicker">SOCIAL HOSTING + SAFETY</p><h3>Plan consent, product control, sober rides and emergency response</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/terpenes/"><p class="kicker">TERPENE PANELS + CLAIMS</p><h3>Read the lot, units, aroma, human evidence, and limits</h3>'+icon('arrow')+'</a><a href="gear/cannabis-loupe-pocket-microscope-guide/"><p class="kicker">OPTICS FIT + OWNERSHIP COST</p><h3>Compare field of view, working distance, setup, and service</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-cbd-liver-health-safety-guide/"><p class="kicker">CBD + LIVER HEALTH</p><h3>Separate the product, medicines, alcohol, symptoms, labs, and evidence</h3>'+icon('arrow')+'</a><a href="gear/cannabis-humidity-pack-hygrometer-guide/"><p class="kicker">HUMIDITY SYSTEM + COST</p><h3>Compare recurring packs, instruments, service, and ownership cost</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-cbd-chronic-pain-evidence-guide/"><p class="kicker">CHRONIC PAIN + EVIDENCE</p><h3>Match the condition, exact product, function, harms, and review plan</h3>'+icon('arrow')+'</a><a href="gear/cannabis-rolling-tray-buying-guide/"><p class="kicker">ROLLING TRAY FIT + COST</p><h3>Compare task clearance, locked-storage fit, usable area, and delivered cost</h3>'+icon('arrow')+'</a><a href="guides/cannabis-cbd-cancer-claims-evidence-guide/"><p class="kicker">CANCER CLAIMS + EVIDENCE</p><h3>Separate treatment claims, symptom support, interactions, and the exact product</h3>'+icon('arrow')+'</a><a href="gear/smell-proof-storage/"><p class="kicker">LOCKBOX FIT + STORAGE</p><h3>Compare three usable interiors before judging the lock and odor claims</h3>'+icon('arrow')+'</a><a href="strains/stem-cell-cbg/"><p class="kicker">STEM CELL CBG + LOT EVIDENCE</p><h3>Trace the breeder, producer, package, report, and current rule</h3>'+icon('arrow')+'</a><a href="guides/cannabis-exercise-workout-heat-safety/"><p class="kicker">EXERCISE + HEAT SAFETY</p><h3>Plan the activity, symptoms, weather, supervision, and sober trip home</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-cbd-epilepsy-seizure-care-guide/"><p class="kicker">CBD + EPILEPSY</p><h3>Separate prescription cannabidiol, retail CBD, seizure first aid, and the care record</h3>'+icon('arrow')+'</a><a href="gear/cannabis-tool-cleaning-kit/"><p class="kicker">CLEANING KIT + COST</p><h3>Match compatible supplies and calculate the real maintenance burden</h3>'+icon('arrow')+'</a><a href="guides/cannabis-glaucoma-eye-pressure-vision-guide/"><p class="kicker">EYE HEALTH + GLAUCOMA</p><h3>Separate a temporary pressure effect from proven optic-nerve care</h3>'+icon('arrow')+'</a><a href="guides/cbd-patches-transdermal-label-evidence-guide/"><p class="kicker">CBD PATCHES + EVIDENCE</p><h3>Separate the patch, skin-contact system, lot, and delivery claim</h3>'+icon('arrow')+'</a><a href="guides/cannabis-package-seal-tamper-evidence-checklist/"><p class="kicker">PACKAGE SEAL + TAMPER EVIDENCE</p><h3>Inspect the unopened package and preserve the evidence</h3>'+icon('arrow')+'</a><a href="gear/air-purifier-cannabis-smoke-odor-guide/"><p class="kicker">AIR CLEANER SIZING + COST</p><h3>Calculate room CADR, air changes, filters, electricity, and ownership cost</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-edible-label-math-checker/"><p class="kicker">EDIBLE LABEL MATH</p><h3>Cross-check serving, piece, and package totals without inventing a dose</h3>'+icon('arrow')+'</a><a href="guides/cannabis-child-resistant-packaging-home-storage-guide/"><p class="kicker">PACKAGING + HOME SAFETY</p><h3>Audit child resistance, reclosure, locked storage, and the household routine</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-official-source-directory/"><p class="kicker">OFFICIAL SOURCE DIRECTORY</p><h3>Use the agency or service that can actually answer the question</h3>' + icon('arrow') + '</a><a href="guides/cannabis-gummies-drinks-oils-capsules-comparison/"><p class="kicker">ORAL FORMAT COMPARISON</p><h3>Compare route, units, ingredients, handling, and value</h3>' + icon('arrow') + '</a><a href="guides/new-york-cannabis-delivery-online-order-verification-guide/"><p class="kicker">NEW YORK DELIVERY + VERIFICATION</p><h3>Match the license, website, order, handoff, and receipt</h3>' + icon('arrow') + '</a><a href="guides/cannabis-flower-freshness-package-date-buying-guide/"><p class="kicker">FLOWER FRESHNESS + DATES</p><h3>Audit the package and lot before trusting “fresh”</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/vapes/"><p class="kicker">VAPE OIL + HARDWARE</p><h3>Audit the source, label, lot, device, symptoms, and disposal route</h3>'+icon('arrow')+'</a><a href="gear/cannabis-accessory-return-warranty-recall-guide/"><p class="kicker">RETURNS + WARRANTIES + RECALLS</p><h3>Capture the exact terms and calculate early review checkpoints</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-and-alcohol-mixing-risks/"><p class="kicker">ALCOHOL + CANNABIS SAFETY</p><h3>Keep both exposure clocks visible and prepare an emergency handoff record</h3>'+icon('arrow')+'</a><a href="gear/indoor-cannabis-grow-light-buying-cost-planner/"><p class="kicker">GROW-LIGHT COST + EVIDENCE</p><h3>Compare three exact systems across load, setup, support, and ownership cost</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-next-day-impairment-evidence-guide/"><p class="kicker">NEXT-DAY FUNCTION + EVIDENCE</p><h3>Separate residual symptoms, task demands, testing, and what the research cannot certify</h3>'+icon('arrow')+'</a><a href="guides/storage/"><p class="kicker">STORAGE BY PRODUCT TYPE</p><h3>Keep identity, condition, environment, access, and routine in one chain</h3>'+icon('arrow')+'</a><a href="gear/cannabis-accessibility-tools-buying-guide/"><p class="kicker">ACCESSIBILITY + GEAR FIT</p><h3>Reduce grip, vision, tremor, reach, and one-handed barriers without defeating package safety</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="gear/cannabis-home-testing-kit-buying-guide/"><p class="kicker">HOME TESTING + EVIDENCE</p><h3>Choose the question, sample, controls, limits, and licensed-lab exit before the device</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="legal/marijuana-rescheduling-status-november-2026/"><p class="kicker">FEDERAL STATUS · NOV. 2026</p><h3>Separate the narrow Schedule III rule from the broader unfinished proceeding</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="strains/tjs-cbd-hemp/"><p class="kicker">CBD HEMP + RESEARCH MAP</p><h3>Follow TJ’s CBD across five different scientific questions without turning a study into a retail promise</h3>'+icon('arrow')+'</a><a href="guides/cannabis-strain-cultivar-chemotype-chemovar-lot-guide/"><p class="kicker">IDENTITY + TERMINOLOGY</p><h3>Separate strain, cultivar, accession, chemotype, chemovar, batch, and lot</h3>'+icon('arrow')+'</a><a href="strains/baox-hemp/"><p class="kicker">CBD HEMP FIELD NOTE</p><h3>Follow BaOx from spelling history to USDA accession and finished-lot boundaries</h3>'+icon('arrow')+'</a><a href="gear/cannabis-product-photo-documentation-kit-buying-guide/"><p class="kicker">PACKAGE PHOTOS + GEAR</p><h3>Build a clear, private, original-file record before buying a documentation kit</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="strains/nbs-cbd-1-hemp/"><p class="kicker">CBD HEMP + OFFICIAL RECORD</p><h3>Trace NBS CBD-1 from variety certificate to exact-lot boundaries</h3>'+icon('arrow')+'</a><a href="guides/cannabis-health-evidence-library/"><p class="kicker">HEALTH EVIDENCE + DECISIONS</p><h3>Route the question, separate research from the product, and prepare the clinical handoff</h3>'+icon('arrow')+'</a><a href="gear/cannabis-replacement-parts-compatibility-guide/"><p class="kicker">REPAIR + COMPATIBILITY</p><h3>Match the exact model, part, interface, safety scope, cost, and exit path</h3>'+icon('arrow')+'</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-research-study-reading-checklist/"><p class="kicker">RESEARCH LITERACY + AUTHORITY</p><h3>Read a cannabis study without losing its population, product, outcome, harms, or limits</h3>' + icon('arrow') + '</a><a href="gear/cannabis-rosin-press-buying-safety-guide/"><p class="kicker">ROSIN PRESS + MACHINERY SAFETY</p><h3>Compare the whole press—not a tonnage headline</h3>' + icon('arrow') + '</a><a href="guides/cannabis-product-response-experience-log/"><p class="kicker">PRODUCT RESPONSE + HANDOFF</p><h3>Preserve the exact lot, clock, observations, function, and help route</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-tools-calculators-checklists-hub/"><p class="kicker">CALCULATORS + CHECKLISTS</p><h3>Choose the smallest decision tool that fits the question</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-cbd-kidney-health-safety-guide/"><p class="kicker">KIDNEY HEALTH + EVIDENCE</p><h3>Keep CKD, symptoms, medicines, products, and clinical decisions in separate lanes</h3>' + icon('arrow') + '</a><a href="gear/cannabis-erig-enail-buying-safety-guide/"><p class="kicker">E-RIG + E-NAIL BUYING</p><h3>Compare the complete heated system before the temperature badge</h3>' + icon('arrow') + '</a><a href="guides/cannabis-rental-housing-lease-smoke-documentation-guide/"><p class="kicker">RENTAL HOUSING + RECORDS</p><h3>Audit the program, lease, smoke path, household controls, and documentation route</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-depression-bipolar-mood-evidence-safety-guide/"><p class="kicker">MOOD + EVIDENCE</p><h3>Separate depression, mania, withdrawal, medicines, function, and crisis signs</h3>' + icon('arrow') + '</a><a href="gear/home-grow-tent-room-fit-buying-guide/"><p class="kicker">GROW TENT + ROOM FIT</p><h3>Compare the complete enclosure, air, moisture, power, access, and cost system</h3>' + icon('arrow') + '</a><a href="guides/cannabis-menopause-symptoms-evidence-safety-guide/"><p class="kicker">MENOPAUSE + EVIDENCE</p><h3>Separate symptom reports, treatment evidence, products, medicines, safety, and the clinical handoff</h3>' + icon('arrow') + '</a><a href="gear/cannabis-vape-battery-cartridge-disposal-guide/"><p class="kicker">VAPE END OF LIFE</p><h3>Route the battery, device, cartridge, residue, damage state, and recall without improvising</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/home-grow-between-cycle-sanitation-reset-checklist/"><p class="kicker">HOME GROW + SANITATION</p><h3>Preserve the evidence, reset the room, and open a new scouting baseline</h3>' + icon('arrow') + '</a><a href="guides/cannabis-tinnitus-hearing-evidence-safety-guide/"><p class="kicker">TINNITUS + HEARING</p><h3>Protect urgent hearing decisions before the cannabis evidence debate</h3>' + icon('arrow') + '</a><a href="strains/maverick-cbd-hemp/"><p class="kicker">CBD HEMP + UNIVERSITY TRIALS</p><h3>Compare Maverick across two 2020 trial contexts without inventing a permanent profile</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-clinical-trial-finder-record-reading-guide/"><p class="kicker">RESEARCH + PARTICIPATION</p><h3>Find a cannabis clinical trial and read the registry record without turning a listing into proof</h3>' + icon('arrow') + '</a><a href="gear/home-grow-humidifier-buying-safety-guide/"><p class="kicker">HOME GROW + HUMIDITY</p><h3>Measure the moisture job before comparing humidifier water, cleaning, controls, and cost</h3>' + icon('arrow') + '</a><a href="guides/"><p class="kicker">EVIDENCE + TOOLS PATH</p><h3>Move from a registered study or claim to the right evidence, official source, or calculator</h3>' + icon('arrow') + '</a>',
        1,
    )
    main = main.replace(
        '<div class="story-stack">',
        '<div class="story-stack"><a href="guides/cannabis-coa-retest-amended-report-comparison/"><p class="kicker">COA VERSION HISTORY</p><h3>Compare corrected, retested, resampled, and post-remediation reports without erasing the trail</h3>' + icon('arrow') + '</a><a href="gear/cannabis-infusion-kitchen-thermometer-buying-guide/"><p class="kicker">KITCHEN TEMPERATURE TOOLS</p><h3>Match the measurement point, probe, verification, care, and full cost before buying</h3>' + icon('arrow') + '</a><a href="strains/crs-1-grain-hemp/"><p class="kicker">GRAIN HEMP + SITE-YEAR EVIDENCE</p><h3>Keep CRS-1’s approved-list status, seed lot, field trial, compliance sample, and product claims separate</h3>' + icon('arrow') + '</a>',
        1,
    )
    return page, layout(page, main)


def newsletter(prefix: str) -> str:
    return f'''<section class="newsletter"><div><p class="eyebrow">THE CLEAR-HEADED DROP</p><h2>One useful email.<br>No dispensary confetti.</h2><p>New guides, law-review reminders, and practical gear notes.</p></div><form class="newsletter-form" action="https://formsubmit.co/{CONTACT_EMAIL}" method="post"><label class="sr-only" for="newsletter-email">Email address</label><input id="newsletter-email" type="email" name="email" placeholder="you@example.com" required><input type="hidden" name="_subject" value="Big Bud Man newsletter signup"><input type="hidden" name="_next" value="{DOMAIN}/thank-you/"><input type="text" name="_honey" class="honeypot" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="button button--primary" type="submit">Join the list</button><p>Form delivery requires one-time inbox activation after launch. Unsubscribe requests are honored.</p></form></section>'''


def card(route: str, category: str, title: str, desc: str, icon_name: str = "book", prefix: str = "") -> str:
    search_text = f"{title} {desc} {category}".lower()
    path = route.rstrip("/") + "/index.html"
    source = next((item for item in GUIDE_PAGES + OTHER_ARTICLES if item["path"] == path), None)
    reviewed = source.get("updated", "August 17, 2026") if source else "August 17, 2026"
    reviewed_iso = datetime.strptime(reviewed, "%B %d, %Y").strftime("%Y-%m-%d")
    return f'''<a class="library-card" data-guide-card data-category="{escape(category.lower())}" data-search="{escape(search_text)}" data-title="{escape(title.lower())}" data-updated="{reviewed_iso}" href="{local(prefix, route)}"><div class="library-card__icon">{icon(icon_name)}</div><span>{escape(category)}</span><small class="library-card__reviewed">Reviewed <time datetime="{reviewed_iso}">{escape(reviewed)}</time></small><h2>{escape(title)}</h2><p>{escape(desc)}</p><b>Read guide {icon('arrow')}</b></a>'''


def add_collection_itemlist(html: str, page: Page, name: str, card_class: str) -> str:
    """Publish the visible hub membership as non-ranking ItemList data."""
    pattern = re.compile(
        rf'<a class="[^"]*\b{re.escape(card_class)}\b[^"]*"[^>]*href="([^"]+)"[^>]*>.*?<h2>(.*?)</h2>',
        re.DOTALL,
    )
    base = canonical(page.path)
    members = [
        {
            "@type": "ListItem",
            "position": position,
            "name": clean_text(title),
            "url": urljoin(base, href),
        }
        for position, (href, title) in enumerate(pattern.findall(html), start=1)
    ]
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "@id": f"{base}#collection",
        "name": name,
        "numberOfItems": len(members),
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "itemListElement": members,
    }
    script = f'<script type="application/ld+json">{json.dumps(data, separators=(",", ":"))}</script>\n'
    return html.replace("</head>", script + "</head>", 1)


def render_guides_hub() -> tuple[Page,str]:
    page=Page("guides/index.html","Practical Cannabis Guides | Big Bud Man","Search cannabis guides by health decision, evidence, official source, product format, label, safety, testing, storage, and responsible-use need.","Guide library","The guide library.","Start with the decision in front of you, then search or sort the complete library.","",updated="December 18, 2026",kind="website")
    p="../"
    cards="".join([
      card("guides/cannabis-product-format-route-label-decision-map/","FORMATS + ROUTES","Cannabis product-format decision map","Compare flower, pre-rolls, vapes, concentrates, edibles, drinks, oils, capsules, sprays, lozenges and skin products by route, label unit, ingredients, equipment and storage.","tag",p),
      card("guides/cannabis-package-net-weight-short-fill-evidence-guide/","PACKAGE + EVIDENCE","Cannabis net weight and short-fill guide","Preserve the unopened record, distinguish gross, actual tare and observed net, document scale limits, and route a suspected quantity discrepancy without overclaiming.","scale",p),
      card("guides/cannabis-otc-cold-flu-medicine-label-safety-guide/","OTC MEDICINES + LABELS","Cannabis and OTC cold medicine","List every active ingredient, duplicate exposure, warning, cannabinoid product and safety-critical duty before a pharmacist review.","heart",p),
      card("guides/medical-cannabis-visiting-patient-reciprocity-verification-guide/","MEDICAL ACCESS + TRAVEL","Medical cannabis reciprocity for visitors","Verify recognition, registration, purchase access, implementation, product limits, use locations and border boundaries from destination primary sources.","scale",p),
      card("guides/cannabis-metered-dose-inhaler-oral-spray-label-guide/","FORMATS + LABELS","Cannabis inhalers and oral sprays","Separate respiratory inhalation, vaporization, oral, sublingual and oromucosal routes; reconcile actuation math and exact-device instructions.","tag",p),
      card("guides/cannabis-dentist-dental-appointment-sedation-safety-guide/","HEALTH + DENTAL CARE","Cannabis before a dentist appointment","Prepare the product, timing, medication, procedure, sedation, transport and oral-health handoff without self-clearing the visit.","heart",p),
      card("guides/cannabis-camping-hiking-outdoor-trip-safety-checklist/","OUTDOORS + TRAVEL","Cannabis camping and hiking safety","Verify every land owner and current rule, then assign sober transport, navigation, fire, water, storage and emergency tasks.","alert",p),
      card("guides/cannabis-testing-laboratory-license-accreditation-verification-guide/","LAB REPORTS + VERIFICATION","Verify a cannabis testing laboratory","Match the regulator license, premises, accreditation certificate and scope, method, sampling chain, report identity, status, and complaint route.","search",p),
      card("guides/organic-cannabis-ocal-clean-grown-claims-verification-guide/","LABELS + CERTIFICATION CLAIMS","Verify organic cannabis and OCal claims","Separate USDA-eligible hemp, California OCal, private clean-grown language, certificate scope, lot evidence, and unsupported conclusions.","tag",p),
      card("guides/medical-cannabis-telehealth-certification-verification-guide/","MEDICAL PROGRAM + VERIFICATION","Medical cannabis telehealth and certification verification","Verify the state program, practitioner license, cannabis-program role, fee, privacy route, certification record, and renewal path before sharing records or paying.","check",p),
      card("guides/adult-use-cannabis-meaning-law-verification-guide/","LAW + TERMINOLOGY","What adult-use cannabis means","Treat adult-use as a jurisdiction-specific category, then verify the person, product, source, quantity, place, conduct, and date.","scale",p),
      card("guides/cannabis-ski-resort-winter-sports-safety-policy-checklist/","WINTER TRAVEL + SAFETY","Cannabis at ski resorts and winter trips","Verify resort, lodging, vehicle, event, and public-land rules; protect sober activity, cold-exposure decisions, transport, and emergency handoffs.","alert",p),
      card("guides/cannabis-college-campus-dorm-policy-verification-guide/","CAMPUS + POLICY","Cannabis on campus and in dorms","Verify law, conduct, housing, program, employment, accessibility and discipline sources without guessing an exception.","scale",p),
      card("guides/cannabis-cbd-organ-transplant-care-safety-guide/","HEALTH + TRANSPLANT","Cannabis, CBD, and organ transplant care","Separate program criteria from medicines, monitoring, infection exposure, impairment and the team handoff.","heart",p),
      card("guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/","VAPES + PRODUCT PROBLEMS","Vape leaks, clogs, damage, and returns","Classify leaking, clogging, unusual taste, cracks, heat, error codes, symptoms, evidence, remedy lanes, and the verified exit without risky repair.","alert",p),
      card("guides/homemade-cannabis-infused-food-storage-safety-checklist/","EDIBLES + HOUSEHOLD SAFETY","Homemade infused-food storage","Keep food safety, batch identity, allergens, cold-chain and outage decisions, locked access, secure discard, and Poison Help evidence together.","lock",p),
      card("guides/cannabis-autism-evidence-caregiver-safety-guide/","HEALTH + EVIDENCE","Cannabis and autism evidence","Separate core traits, co-occurring conditions, exact products, caregiver observations, adverse effects, daily function, and clinician decisions.","heart",p),
      card("guides/thcv-products-label-evidence-guide/","CANNABINOIDS + LABELS","THCV products and evidence","Rebuild compound identity, unit math, whole-product chemistry, lot evidence, small human studies, marketing claims, impairment, and testing.","tag",p),
      card("guides/cannabis-adhd-evidence-medication-safety-guide/","HEALTH + EVIDENCE","Cannabis and ADHD evidence","Separate treatment claims, attention effects, medicines, sleep, other substances, task function, impairment, and the clinician handoff.","heart",p),
      card("guides/cannabis-hotel-vacation-rental-safety-checklist/","TRAVEL + TEMPORARY LODGING","Cannabis at hotels and vacation rentals","Verify jurisdiction, property, booking, smoke, storage, guests, fire safety, batteries, transport, and checkout before the trip.","lock",p),
      card("guides/cannabis-asthma-copd-respiratory-symptom-guide/","HEALTH + RESPIRATORY","Cannabis, asthma, and COPD safety","Use the urgent gate, current action plan, exact smoke or vape exposure, baseline change, other triggers, response, function, and clinician handoff.","heart",p),
      card("guides/cannabis-workplace-policy-testing-safety-handoff/","WORKPLACE + RECORDS","Cannabis workplace policy, testing, and safety","Classify the job and policy; separate testing, observable safety, medicines, confidentiality, employment questions, and the proper handoff.","check",p),
      card("guides/home-grow-crop-waste-compost-disposal-guide/","HOME GROW + WASTE","Crop waste, compost, and disposal","Sort plant material, media, liquids, chemicals, sharps, lamps, batteries, electronics, and packaging before choosing a verified local route.","leaf",p),
      card("guides/cannabis-mints-lozenges-dissolvables-label-guide/","FORMATS + LABELS","Cannabis mints, lozenges, and dissolvables","Identify the exact form and route wording, then compare serving math, ingredients, lot evidence, claims, storage, and exit without assuming fast absorption.","tag",p),
      card("guides/live-resin-live-rosin-distillate-comparison/","CONCENTRATES + LABELS","Live resin vs live rosin vs distillate","Compare starting material, process, finished ingredients, lot evidence, claims, and checkout gates without ranking effects or quality.","search",p),
      card("guides/cannabis-dispensary-return-refund-product-problem-checklist/","SHOPPING + PROBLEM ROUTES","Dispensary return and product-problem checklist","Preserve the item, package, lot, receipt, policy, photos, and contacts; separate return, recall, health, regulator, and payment routes.","check",p),
      card("guides/cannabis-coa-retest-amended-report-comparison/","LAB REPORTS + VERSION HISTORY","Cannabis CoA retest and amended reports","Separate correction, reanalysis, retest, resampling, remediation and later reports while preserving sample identity, methods, results, authority and disposition.","search",p),
      card("guides/home-grow-between-cycle-sanitation-reset-checklist/","HOME GROW + SANITATION","Home-grow sanitation and reset checklist","Preserve the outgoing crop record, clean before labeled disinfection, screen reusable materials, dry-run the room, and open a new scouting baseline.","leaf",p),
      card("guides/cannabis-tinnitus-hearing-evidence-safety-guide/","HEALTH + EVIDENCE","Cannabis and tinnitus evidence","Protect sudden-hearing decisions, separate observational association from treatment or cause, and build a product, medicine, noise, hearing, and function timeline.","heart",p),
      card("guides/cannabis-depression-bipolar-mood-evidence-safety-guide/","HEALTH + EVIDENCE","Cannabis, depression, and bipolar disorder","Separate treatment evidence, association, depression, mania, withdrawal, medicines, function, crisis signs, and the clinical handoff.","heart",p),
      card("guides/cannabis-menopause-symptoms-evidence-safety-guide/","HEALTH + EVIDENCE","Cannabis and menopause symptoms","Separate symptom reports, treatment evidence, product identity, medicines, function, urgent signs, and the clinician handoff.","heart",p),
      card("guides/cannabis-cbd-kidney-health-safety-guide/","HEALTH + EVIDENCE","Cannabis, CBD, and kidney health","Separate kidney-function evidence, severe-CKD pharmacokinetics, vomiting and dehydration, transplant medicines, urgent signs, product records, and the kidney-team handoff.","heart",p),
      card("guides/cannabis-rental-housing-lease-smoke-documentation-guide/","HOUSING + DOCUMENTATION","Cannabis in rental housing","Classify the housing program, audit the lease and smoke policy, map shared air, preserve a neutral record, and use current primary sources.","scale",p),
      card("guides/cannabis-fast-acting-edibles-claims-guide/","EDIBLES + CLAIMS","Fast-acting cannabis edibles claims","Separate fast, rapid-onset, nano, water-soluble, and bioavailability language from exact-product evidence, timing uncertainty, warnings, and redosing decisions.","clock",p),
      card("guides/cannabis-tools-calculators-checklists-hub/","TOOLS + DECISIONS","Cannabis calculators, checklists, and tools","Choose a package-math calculator, recall check, evidence worksheet, response log, buying plan, storage checklist, or official-source route without duplicating the underlying guide.","check",p),
      card("guides/cannabis-water-activity-moisture-mold-guide/","LAB REPORTS + FLOWER","Cannabis water activity and moisture","Separate water activity, moisture, room humidity, microbial evidence, lot identity, package condition, and jurisdiction-specific limits.","search",p),
      card("guides/cannabis-flower-buds-smalls-shake-trim-comparison/","FLOWER + BUYING","Buds vs smalls vs shake vs trim","Compare the verified material, package identity, lot evidence, condition, intended job, checkout total, and usable value.","leaf",p),
      card("guides/first-cannabis-dispensary-visit-checklist/","BUYING + FIRST VISIT","First cannabis dispensary visit","Verify the store, prepare a short shopping brief, inspect the package, reconcile the receipt, and plan lawful transport and locked storage.","search",p),
      card("guides/cannabis-power-outage-evacuation-safety-plan/","EMERGENCY + HOUSEHOLD","Cannabis power-outage and evacuation plan","Pre-decide life safety, storage, battery, medical, pet, transport, damage-quarantine, and return-home gates.","alert",p),
      card("guides/cannabis-research-study-reading-checklist/","RESEARCH LITERACY + EVIDENCE","How to read cannabis research","Identify design, population, product, route, outcome, result, harms, conflicts, uncertainty, and transfer limits.","book",p),
      card("guides/cannabis-product-response-experience-log/","RESPONSIBLE USE + RECORDS","Cannabis product response log","Record exact product and lot identity, route, clock, context, observations, function, urgent help, and the clinical handoff.","shield",p),
      card("guides/cannabis-dispensary-payment-receipt-guide/","SHOPPING + PAYMENT","Dispensary payment and receipt guide","Identify the transaction, total fees, receipt fields, statement descriptor, privacy trail, error record, and stop-payment red flags.","tag",p),
      card("guides/cannabis-smoke-odor-neighbor-shared-air-plan/","RESPONSIBLE USE + SHARED AIR","Cannabis smoke and odor shared-air plan","Triage danger, document the episode and pathway, request source control, limit cleaner claims, and use the correct property route.","shield",p),
      card("guides/cannabis-health-evidence-library/","HEALTH + EVIDENCE","Cannabis health evidence library","Route urgent, medicine, population, condition, product, and claim questions through the right evidence lane, source, record, and clinical handoff.","heart",p),
      card("guides/cannabis-cut-down-quit-support-plan/","RESPONSIBLE USE + SUPPORT","Cannabis cut-down or quit support plan","Turn a change goal into an exact baseline, support map, withdrawal handoff, safety gates, review process, and verified treatment routes.","shield",p),
      card("guides/cannabis-lab-report-detection-quantitation-limits-guide/","LAB REPORTS + MEASUREMENT","Cannabis lab report limits: ND, LOD and LOQ","Translate detection, quantitation, reporting limits, qualifiers, units, uncertainty, pass/fail rules, and exact-sample boundaries without inventing zero.","search",p),
      card("guides/cannabis-seed-storage-record-guide/","HOME GROW + STORAGE","Cannabis seed storage and inventory","Build a lawful cool, dry, dark, stable system with source identity, access control, opening history, condition checks, and a planting decision record.","leaf",p),
      card("guides/cannabis-warning-symbol-package-icon-guide/","LABELS + OFFICIAL SOURCES","Cannabis warning symbols and package icons","Compare New York, California, Colorado, and Minnesota official systems, then keep every mark inside its jurisdiction, product category, rule version, and evidence boundary.","tag",p),
      card("guides/cannabis-sleep-apnea-osa-evidence-safety-guide/","HEALTH + SLEEP","Cannabis and sleep apnea","Separate sedation and subjective sleep from measured airway events, oxygen burden, treatment use, next-day function, and the sleep-clinic handoff.","heart",p),
      card("guides/cannabis-ptsd-evidence-safety-guide/","HEALTH + EVIDENCE","Cannabis and PTSD evidence","Separate reported short-term relief from treatment evidence, long-term function, use-pattern concerns, concurrent care, urgent warning signs, and the clinician handoff.","heart",p),
      card("guides/cannabis-diabetes-blood-sugar-dka-safety/","HEALTH + DIABETES","Cannabis and diabetes safety","Separate low-glucose look-alikes, DKA and vomiting red flags, medicines, product claims, monitoring, emergency response, and the clinician handoff.","heart",p),
      card("guides/cannabis-moving-day-relocation-checklist/","LAW + HOUSEHOLD PLANNING","Cannabis moving day checklist","Classify the move, verify origin, route, destination, property and carrier rules, then control disposition, packing, transport, access, and arrival.","scale",p),
      card("guides/cannabis-caregiving-sober-adult-handoff-plan/","RESPONSIBLE USE + CARE","Cannabis and caregiving handoff plan","Name the care job, sober adult, transport, medicines, locked storage, infant-feeding boundary, exposure response, and failure plan.","shield",p),
      card("guides/cannabis-migraine-headache-evidence-guide/","HEALTH + EVIDENCE","Cannabis and migraine evidence","Keep one acute vaporized-cannabis trial inside its population, route, formulation, comparator, time window, emergency, and clinical boundaries.","heart",p),
      card("guides/cannabis-memory-attention-cognition-evidence-guide/","HEALTH + COGNITION","Cannabis, memory, and attention evidence","Separate cognitive domains, acute and residual windows, confounders, task records, claim limits, and the clinical or safety handoff.","heart",p),
      card("guides/indica-sativa-hybrid-label-evidence-guide/","FLOWER + EVIDENCE","Indica, sativa, and hybrid labels","Use the new 2026 systematic review, product identity, exact-lot chemistry, route, and context without turning shorthand into an effect guarantee.","leaf",p),
      card("guides/cannabis-fertility-preconception-evidence-guide/","HEALTH + PRECONCEPTION","Cannabis and fertility evidence","Separate sperm, ovulation, conception, pregnancy, and treatment endpoints; build an exact exposure record for the clinical visit.","heart",p),
      card("guides/cannabis-product-dates-condition-decision-guide/","PACKAGING + DECISIONS","Product dates and condition guide","Interpret package, expiration, use-by, best-by, and opened dates with the exact format, lot, storage, condition, recall, and exit route.","clock",p),
      card("guides/cannabis-shared-kitchen-edible-safety-plan/","HOME + EDIBLES","Shared-kitchen edible safety plan","Keep cannabis identity, ingredients, allergens, access, handoffs, service, leftovers, cleanup, waste, and emergency response in one chain.","lock",p),
      card("guides/new-york-cannabis-seed-clone-buying-guide/","BUYING + NEW YORK","New York cannabis seeds and clones","Verify the seller, starter type, source identity, plant-health evidence, label, care record, plant count, delivered condition, and rejection path.","leaf",p),
      card("guides/cannabis-home-fire-safety-plan/","HOME + FIRE SAFETY","Cannabis home fire safety plan","Put alarms, escape, flames, embers, lithium batteries, indoor-grow electrical loads, medical oxygen, and household roles on one page.","alert",p),
      card("guides/cannabis-nicotine-tobacco-co-use-guide/","HEALTH + CO-USE","Cannabis and nicotine co-use","Separate cannabis, cigarettes, tobacco wraps, nicotine vapes, timing, symptoms, withdrawal concerns, and quit support in one record.","heart",p),
      card("guides/cannabis-allergy-symptom-exposure-guide/","HEALTH + EXPOSURE","Cannabis allergy and exposure record","Separate emergency signs, plant contact, smoke or dust, ingredients, workplace conditions, symptom timing, testing limits, and the clinician handoff.","heart",p),
      card("guides/how-to-talk-to-doctor-about-cannabis/","HEALTH + PREPARATION","Talk to a doctor about cannabis","Build the exact product, whole medicine list, timeline, questions, urgent lane, and follow-up record.","heart",p),
      card("guides/new-york-cannabis-showcase-event-verification-guide/","BUYING + NEW YORK","New York cannabis showcase events","Verify the event permit, seller, participants, product, total price, receipt, transport plan, and boundary between inspection and consumption.","search",p),
      card("guides/cannabis-next-day-impairment-evidence-guide/","SCIENCE + RESPONSIBLE USE","Cannabis next-day impairment evidence","Separate residual symptoms, driving and work demands, testing, sleep and co-use, evidence limits, and a conservative morning decision gate.","shield",p),
      card("guides/new-york-home-cannabis-harvest-drying-curing-log/","SAFETY + HOME GROW","New York harvest, drying, and curing log","Keep one batch identity, room and condition record, narrow mass-change trend, container transition, stop gate, and final storage trail.","leaf",p),
      card("guides/cannabis-product-disposal-decision-guide/","SAFETY + WASTE","Cannabis product disposal decision guide","Separate recall evidence, product, battery electronics, glass or sharps, packaging, and chemical residue into locally verified routes.","alert",p),
      card("guides/cannabis-dispensary-loyalty-rewards-value-privacy-guide/","BUYING + PRIVACY","Loyalty rewards value and privacy","Calculate usable rewards and break-even spend, then audit expiry, exclusions, current rules, data collection, consent, and exit.","search",p),
      card("guides/storage/","HOME + STORAGE","Store cannabis safely by product type","Keep the original package, lot, condition, exact handling instructions, environment, locked access, household routine, and exit route together.","lock",p),
      card("guides/cannabis-claim-fact-check-worksheet/","EVIDENCE + SOURCES","Cannabis claim fact-check worksheet","Match the exact claim, product, source, study, limits, conflicting evidence, current rule, and unresolved gaps before acting.","search",p),
      card("guides/cbg-dominant-cannabis-chemotype-guide/","CBD + CANNABINOIDS","CBG-dominant cannabis","Separate chemotype, cultivar provenance, package identity, exact-lot CBG and CBGA results, claims, and legal category.","search",p),
      card("guides/cannabis-intoxication-impairment-detection/","SCIENCE + RESPONSIBLE USE","Intoxication, impairment, and detection","Keep acute effects, task function, toxicology findings, poisoning response, and legal conclusions in separate evidence lanes.","shield",p),
      card("guides/cbn-products-label-evidence-guide/","CBD + CANNABINOIDS","CBN products: labels and evidence","Reconcile CBN, THC, CBD and other ingredients; match the lot; audit sleep claims against the actual human study.","search",p),
      card("guides/cannabis-social-hosting-guest-safety-plan/","RESPONSIBLE USE + HOME","Cannabis social hosting","Plan adult-only access, consent, product control, locked storage, sober rides, urgent response and cleanup.","shield",p),
      card("guides/cannabis-cbd-liver-health-safety-guide/","HEALTH + CBD","Cannabis, CBD, and liver health","Separate the new CBD liver-enzyme evidence, prescription monitoring, retail uncertainty, medicines, alcohol, symptoms, labs, and clinician decisions.","heart",p),
      card("guides/cannabis-cbd-chronic-pain-evidence-guide/","HEALTH + EVIDENCE","Cannabis, CBD, and chronic pain","Match the condition, exact product, route, evidence, function, harms, medicine plan, and review date without inventing a treatment recommendation.","heart",p),
      card("guides/cannabis-cbd-cancer-claims-evidence-guide/","HEALTH + EVIDENCE","Cannabis, CBD, and cancer claims","Separate cancer-treatment claims, symptom-support questions, approved-medicine boundaries, interactions, exact-product evidence, and oncology decisions.","heart",p),
      card("guides/cannabis-menu-package-receipt-match-checklist/","BUYING + VERIFICATION","Menu-to-package match checklist","Match the seller, menu, cart, substitution, sealed package, lot evidence, final price, and receipt before opening.","tag",p),
      card("guides/cannabis-exercise-workout-heat-safety/","HEALTH + RESPONSIBLE USE","Cannabis, exercise, and heat safety","Plan around coordination, heart symptoms, heat, hydration, equipment, medicines, transport, and competition rules without performance claims.","heart",p),
      card("guides/new-york-home-cannabis-pest-mold-ipm-guide/","SAFETY + HOME GROW","New York home-grow pests, mold, and IPM","Build a dated scouting record, separate look-alikes, correct moisture and prevention failures, and stop at the exact pesticide label.","leaf",p),
      card("guides/cannabis-cbd-epilepsy-seizure-care-guide/","HEALTH + CBD","Cannabis, CBD, epilepsy, and seizure care","Use seizure first aid, separate prescription cannabidiol from retail CBD, and prepare one medicine, product, event, and monitoring record.","heart",p),
      card("guides/cannabis-glaucoma-eye-pressure-vision-guide/","HEALTH + EYE CARE","Cannabis, glaucoma, and eye symptoms","Separate a temporary pressure effect from proven treatment; record symptoms, products, medicines, measurements, and urgent signs.","heart",p),
      card("guides/cbd-patches-transdermal-label-evidence-guide/","CBD + BUYING","CBD patches and transdermal products","Compare classification, per-patch math, ingredients, skin instructions, lot evidence, delivery claims, and pharmacist questions.","search",p),
      card("guides/cannabis-package-seal-tamper-evidence-checklist/","PACKAGING + BUYING","Package seal and tamper evidence","Inspect the unopened seal, closure, label, lot, condition, report, recall, and complaint route without destroying the trail.","shield",p),
      card("guides/cbda-on-cannabis-hemp-labels/","CBD + LAB REPORTS","CBDA on cannabis and hemp labels","Separate CBDA from CBD, read compatible units and total-CBD calculations, and keep a cannabinoid row from becoming a medical claim.","search",p),
      card("guides/cannabis-dry-mouth-dental-oral-health-guide/","HEALTH + ORAL CARE","Cannabis, dry mouth, and dental visits","Build a symptom, route, product, medicine, and last-use record; know urgent signs and prepare for the dental visit.","heart",p),
      card("guides/cannabis-edible-label-math-checker/","BUYING + LABELS","Edible label math checker","Cross-check THC and CBD per serving, per piece, package totals, and a selected number of pieces without turning math into dose advice.","search",p),
      card("guides/cbg-products-label-evidence-guide/","CBD + CANNABINOIDS","CBG products: label and evidence","Identify the form, reconcile CBG and CBGA with the exact lot, and separate early human research from retail promises.","search",p),
      card("guides/cannabis-contaminant-test-results-guide/","LAB REPORTS + SAFETY","Cannabis contaminant test results","Read microbial, mycotoxin, pesticide, metal, solvent, physical-chemistry, and foreign-material panels without inventing zero or safe.","shield",p),
      card("guides/cannabis-child-resistant-packaging-home-storage-guide/","PACKAGING + HOME SAFETY","Child-resistant packaging and storage","Audit the retail package, reclosure, locked enclosure, placement, visitor routine, and accidental-exposure plan.","lock",p),
      card("guides/cannabis-official-source-directory/","SAFETY + SOURCES","Cannabis official source directory","Route emergencies, health evidence, product problems, recalls, fraud, driving, workplace testing, travel, hemp, and state rules to the source that owns the question.","shield",p),
      card("guides/cannabis-gummies-drinks-oils-capsules-comparison/","FORMAT + BUYING","Gummies, drinks, oils, and capsules","Compare intended route, label unit, timing uncertainty, ingredients, measuring steps, storage, exact-lot evidence, and total cost.","search",p),
      card("guides/new-york-cannabis-delivery-online-order-verification-guide/","BUYING + NEW YORK","New York delivery and online orders","Verify the license, website, payment, service area, ID check, handoff, receipt, package, and complaint route.","search",p),
      card("guides/cannabis-flower-freshness-package-date-buying-guide/","FLOWER + BUYING","Flower freshness and package dates","Compare dates, seal, exact-lot report, moisture evidence, condition, storage, recalls, and return policy.","leaf",p),
      card("guides/delta-8-thc-label-safety-guide/","SAFETY + LABELS","Delta-8 THC labels and safety","Separate psychoactive THC from hemp and CBD framing; check identity, exact-lot evidence, claims, household safety, and help routes.","alert",p),
      card("guides/cannabis-edible-allergen-ingredient-label-guide/","BUYING + ALLERGENS","Edible allergens and ingredients","Check gummies, chocolates, baked goods, drinks, and capsules for ingredients, major allergens, cross-contact language, and label gaps.","tag",p),
      card("guides/cbd-drinks-powders-label-buying-guide/","CBD + BUYING","CBD drinks and powders","Compare ready-to-drink products, concentrates, and powders by serving math, ingredients, lot evidence, claims, and storage.","search",p),
      card("guides/cannabis-product-complaint-adverse-event-reporting/","SAFETY + REPORTING","Product complaint and adverse-event reporting","Protect the person, preserve the package and lot, classify the problem, and use the official route that can act on it.","alert",p),
      card("guides/disposable-vape-vs-510-cartridge-comparison/","FORMAT + BUYING","Disposable vape versus 510 cartridge","Compare product identity, battery, compatibility, serviceability, ownership cost, storage, and end-of-life routes.","search",p),
      card("guides/cbd-hemp-flower-label-legal-guide/","CBD + HEMP","CBD flower and hemp flower","Verify the package, lot, total-THC basis, report, state rule, smoke risk, claims, and drug-testing uncertainty.","leaf",p),
      card("guides/cannabis-anxiety-paranoia-psychosis-warning-signs/","HEALTH + SAFETY","Anxiety, paranoia, and psychosis warning signs","Use the crisis gate, separate symptoms without diagnosing, preserve the product record, and prepare a useful clinical handoff.","heart",p),
      card("guides/cannabis-product-price-label-comparison-calculator/","BUYING + LABELS","Product price and label calculator","Compare compatible checkout totals by unit count, net quantity, and labeled cannabinoid total, then keep package fit and no-purchase visible.","search",p),
      card("guides/cannabis-smoke-vape-lung-health-guide/","HEALTH + SAFETY","Smoke, vaping, and lung health","Compare smoke, aerosol, dabs, and non-inhaled routes; use the symptom gate and build a clinician-ready exposure record.","heart",p),
      card("guides/cannabis-pre-roll-infused-label-buying-guide/","FORMAT + BUYING","Pre-roll and infused pre-rolls","Separate flower from added concentrate, match the lot, normalize package math, and reject fake quality signals.","search",p),
      card("guides/cannabis-terms-label-lab-glossary/","TERMS + LAB REPORTS","Cannabis terms and label glossary","Search 48 plain-language definitions across cannabinoids, labels, lab notation, formats, plant terms, and safety.","book",p),
      card("guides/cannabis-overconsumption-poisoning-response/","SAFETY + URGENT RESPONSE","Too much or accidental exposure","Use the emergency gate, contact Poison Control, preserve the product record, skip fake antidotes, and repair the prevention failure.","alert",p),
      card("guides/cannabis-emergency-care-handoff-record/","SAFETY + EMERGENCY HANDOFF","Emergency care handoff record","Get help first, then preserve the person, exposure clock, exact product, co-exposures, observations, package, and care handoff.","alert",p),
      card("guides/new-york-home-cannabis-grow-planner/","SAFETY + HOME GROW","New York home-grow planner","Check plant limits, residence and access rules, electrical load, moisture, starter sources, records, and harvest storage before starting.","leaf",p),
      card("guides/cannabis-older-adults-medication-fall-safety/","HEALTH + SAFETY","Cannabis and older adults","Connect the exact product to medicines, standing dizziness, falls, driving, daily function, caregiver boundaries, and clinician review.","heart",p),
      card("guides/cannabis-101/","CANNABIS BASICS","Cannabis 101","THC, CBD, formats, potency, categories, quality, and the questions worth asking.","book",p),
      card("guides/read-a-label/","BUYING + LABELS","Rebuild the product from the label","Use the identity, serving and package math, potency basis, dates, ingredients, warnings, batch code, and exact-lot report as one evidence record.","tag",p),
      card("guides/cannabis-certificate-of-analysis-coa-guide/","BUYING + LAB REPORTS","Read a certificate of analysis","Match the exact lot, then interpret units, reporting limits, panels, status, and report dates.","search",p),
      card("guides/cannabis-product-recall-batch-checker/","SAFETY + BUYING","Recall and batch checker","Match producer, product, lot, package, dates, and jurisdiction to the current official notice.","alert",p),
      card("guides/cannabis-drug-testing-thc-results-guide/","WORKPLACE + TESTING","Cannabis drug-test results","Understand specimens, screens, confirmation, THC metabolites, CBD risk, result records, and why no universal countdown exists.","search",p),
      card("guides/dot-cannabis-cbd-drug-testing-safety-sensitive-workers/","WORKPLACE + TESTING","DOT cannabis and CBD testing","Separate safety-sensitive scope, CBD label risk, laboratory review, removal, and the return-to-duty process.","shield",p),
      card("guides/terpenes/","AROMA","Terpenes without astrology","Use aroma chemistry without turning it into a guaranteed personality forecast.","spark",p),
      card("guides/edibles/","FORMAT + BUYING","Edible labels, timing, and buying","Audit serving and package math, ingredients, timing uncertainty, exact-lot evidence, the licensed seller, storage, and an exit plan.","clock",p),
      card("guides/cannabis-beverages-label-timing-buying-guide/","FORMAT + BUYING","Cannabis beverages","Read THC per serving and container, ingredients, timing claims, batch evidence, storage, and the no-alcohol rule.","clock",p),
      card("guides/cbd-gummies-label-buying-guide/","CBD + BUYING","CBD gummies","Compare per-piece and package math, ingredients, lot evidence, THC risk, claims, and locked storage.","search",p),
      card("guides/cbd-capsules-softgels-label-buying-guide/","CBD + BUYING","CBD capsules and softgels","Compare per-unit math, shell and carrier ingredients, lot evidence, THC risk, claims, and storage.","search",p),
      card("guides/flower/","FORMAT + BUYING","Cannabis flower buying checklist","Verify the seller, package, lot report, dates, condition, storage fit, route, exit plan, and complete ownership needs.","leaf",p),
      card("guides/vapes/","FORMAT","Vape red flags","Oil, potency, licensing, hardware, heat, batteries, and lung symptoms.","alert",p),
      card("guides/cannabis-concentrates-dabs-label-safety-guide/","FORMAT + BUYING","Concentrates and dabs","Decode wax, shatter, rosin, resin, potency, batch evidence, equipment heat, and storage.","alert",p),
      card("responsible-use/","SAFETY","Responsible use","The checklist for driving, pacing, storage, emergencies, and honest patterns.","shield",p),
      card("guides/cannabis-cbd-medication-interactions/","SAFETY","Cannabis and medications","A better pharmacist conversation about CBD, THC, labels, sedation, and interaction risk.","heart",p),
      card("guides/cannabis-tolerance-dependence-withdrawal/","RESPONSIBLE USE","Tolerance, dependence, and withdrawal","Separate the terms, audit the real-life pattern, and know when professional help is efficient.","shield",p),
      card("guides/cannabis-cbd-and-sleep/","SCIENCE","Cannabis, CBD, and sleep","Separate sleepiness from sleep quality, morning function, durable benefit, and treatment claims.","clock",p),
      card("guides/cannabis-before-surgery-anesthesia/","HEALTH + SAFETY","Cannabis before surgery","Build the exact product record, disclose recent use, and get the stop-and-resume plan from the surgical team.","heart",p),
      card("guides/secondhand-cannabis-smoke-indoor-air/","RESPONSIBLE USE","Secondhand smoke and indoor air","Build a no-indoor-smoke rule and understand what ventilation and filtration cannot promise.","shield",p),
      card("guides/full-spectrum-broad-spectrum-cbd-isolate/","CBD + HEMP","Full-spectrum, broad-spectrum, or isolate","Use the ingredients and batch report to test the spectrum badge, THC claim, and drug-test risk.","search",p),
      card("guides/thca-vs-thc-cannabis-labels/","SCIENCE + LABELS","THCA versus THC","Separate the analytes, total-THC formula, dry-weight basis, uncertainty, and legal rule.","tag",p),
      card("guides/cannabis-and-pets-accidental-exposure/","PET SAFETY","Cannabis and pets","Call promptly, preserve the package evidence, recognize urgent signs, and prevent the next exposure.","shield",p),
      card("guides/cbd-products-for-pets-veterinarian-label-guide/","CBD + PET SAFETY","CBD products for pets","Start with the veterinarian, then audit product identity, lot evidence, ingredients, claims, monitoring, and storage.","heart",p),
      card("guides/cbd-topicals-label-buying-guide/","CBD + HEMP","CBD topical labels","Audit intended use, ingredients, batch evidence, spectrum language, skin tolerance, and treatment claims.","search",p),
      card("guides/cannabis-and-alcohol-mixing-risks/","RESPONSIBLE USE","Cannabis and alcohol","Understand combined impairment, mismatched timing, transportation, distress response, and myth-free stop rules.","alert",p),
      card("guides/cbd-oil-tincture-label-buying-guide/","CBD + HEMP","CBD oil and tincture labels","Compare concentration, serving math, ingredients, lot evidence, THC risk, claims, and storage.","search",p),
      card("guides/hemp-seed-oil-vs-cbd-oil/","CBD + HEMP","Hemp seed oil versus CBD oil","Use ingredients, cannabinoid amounts, lot evidence, and intended use to separate two products that share the word hemp.","tag",p),
      card("guides/cannabis-driving-impairment-sober-timer/","RESPONSIBLE USE","Cannabis and driving","Why no timer, blood number, or feeling can certify driving readiness—and how to plan the ride.","alert",p),
      card("guides/cannabis-pregnancy-breastfeeding-guidance/","PUBLIC HEALTH","Cannabis, pregnancy, and breastfeeding","Current CDC and FDA guidance on routes, evidence limits, CBD, disclosure, household safety, and professional support.","heart",p),
      card("guides/cannabis-heart-rate-blood-pressure-safety/","HEART + SAFETY","Cannabis, heart rate, and blood pressure","Separate immediate cardiovascular effects, evidence limits, emergency signs, home measurements, and clinician questions.","heart",p),
      card("guides/cannabinoid-hyperemesis-syndrome-warning-signs/","HEALTH + SAFETY","Cannabinoid hyperemesis syndrome","Recognize recurrent-vomiting warning signs, emergency red flags, evidence limits, hot-water risks, and the role of cessation.","alert",p),
    ])
    cards = card(
        "guides/cannabis-blood-donation-eligibility-guide/",
        "HEALTH + DONOR ELIGIBILITY",
        "Cannabis and blood donation",
        "Separate cannabis use, current function, health screening, medicines, synthetic cannabinoids, donation type, and the blood center's final decision.",
        "heart",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-qr-code-coa-verification-safety-guide/",
        "BUYING + DIGITAL SAFETY",
        "Cannabis QR code and CoA verification",
        "Preview the destination, match the package to the exact-lot report, reject suspicious requests, and preserve an accessible recovery route.",
        "search",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-potency-units-percent-mg-g-ml-serving-guide/",
        "BUYING + LABEL MATH",
        "Cannabis potency units: %, mg/g, and mg/mL",
        "Translate compatible concentration, serving, and package units without mixing analytes, mass and volume bases, routes, or dose advice.",
        "search",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-strain-cultivar-chemotype-chemovar-lot-guide/",
        "TERMS + EVIDENCE",
        "Strain, cultivar, chemotype, and lot",
        "Translate ten identity layers into the evidence each term can and cannot carry.",
        "book",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-cold-weather-storage-transport-checklist/",
        "STORAGE + TRANSPORT",
        "Cold-weather storage and transport",
        "Plan the lawful trip, closed-package transition, condensation check, battery inspection, locked handoff, and damage exit.",
        "shield",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-nausea-appetite-digestive-symptoms-evidence-guide/",
        "HEALTH + EVIDENCE",
        "Cannabis, nausea, appetite, and digestive symptoms",
        "Separate prescription cannabinoid evidence, retail products, digestive outcomes, CHS, dehydration, and the clinician handoff.",
        "heart",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-clinical-trial-finder-record-reading-guide/",
        "RESEARCH + PARTICIPATION",
        "Find and read a cannabis clinical trial",
        "Search ClinicalTrials.gov, preserve the NCT record, translate status and design, separate recruitment from results, and prepare participation questions.",
        "book",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-concert-festival-stadium-venue-safety-checklist/",
        "RESPONSIBLE USE + EVENTS",
        "Cannabis at concerts, festivals, and stadiums",
        "Verify jurisdiction, property, venue, ticket, entry, reentry, crowd, heat, sober transport, emergency, and group-handoff plans.",
        "shield",
        p,
    ) + cards
    cards = card(
        "guides/cannabis-caffeine-co-use-energy-drinks-guide/",
        "HEALTH + CO-USE",
        "Cannabis and caffeine",
        "Separate both products, labels, clocks, overlapping symptoms, task demands, urgent help, and the limit that alertness is not sobriety.",
        "heart",
        p,
    ) + cards
    guide_count = cards.count('data-guide-card')
    decision_router=f'''<section class="container guide-paths"><div class="section-head"><p class="eyebrow">START WITH THE DECISION</p><h2>Seven high-stakes paths. One useful next page.</h2><p>These paths move a reader from the hub to the task—not to a product ranking. Search Console is one guardrail; the library keeps broader reader needs visible when samples are weak.</p></div><div class="comparison-grid"><div><span>FIRST PURCHASE</span><h3>Plan before the menu</h3><p>Set purpose, hard limits, format, budget, seller verification, storage, transport, and a no-buy exit.</p><a href="../start-here/">Open the first-purchase planner →</a></div><div><span>PACKAGE IN HAND</span><h3>Rebuild the label</h3><p>Match identity, route, serving and package math, ingredients, dates, lot, report, warnings, and storage.</p><a href="read-a-label/">Open the label guide →</a></div><div><span>SCAN + VERIFY</span><h3>Preview the route, then match the lot</h3><p>Check the destination owner, exact report, suspicious requests, accessible alternative, and recovery route.</p><a href="cannabis-qr-code-coa-verification-safety-guide/">Open the QR verification guide →</a></div><div><span>PRODUCT PROBLEM</span><h3>Protect the person first</h3><p>Use the urgency gate, preserve product and lot evidence, then choose the official reporting owner.</p><a href="cannabis-product-complaint-adverse-event-reporting/">Open the reporting guide →</a></div><div><span>PUBLIC EVENT</span><h3>Verify the temporary sale</h3><p>Check the event permit, seller, participant roles, package, total price, receipt, and use boundary.</p><a href="new-york-cannabis-showcase-event-verification-guide/">Open the event checklist →</a></div><div><span>WORK + TESTING</span><h3>Identify the policy and specimen</h3><p>Keep employer policy, test stage, laboratory result, CBD risk, review, and legal advice in separate lanes.</p><a href="cannabis-drug-testing-thc-results-guide/">Open the drug-test guide →</a></div><div><span>USE + TRANSPORT</span><h3>Build the sober exit</h3><p>Plan around driving, other substances, obligations, locked storage, urgent help, and patterns worth discussing.</p><a href="../responsible-use/">Open responsible use →</a></div></div><p class="micro">No paid placement, product, merchant, ticket, price, coupon, rating, or affiliate link appears in this router. The repository contains no approved affiliate program or tracking ID.</p></section>'''
    evidence_path=f'''<section class="container guide-paths"><div class="section-head"><p class="eyebrow">EVIDENCE + TOOLS</p><h2>Move from a question to the source that can answer it.</h2><p>Keep a registered study, published result, health claim, official rule, and calculator output in the evidence lane it actually belongs to.</p></div><div class="comparison-grid"><div><span>01 · REGISTERED STUDY</span><h3>Find the current record</h3><p>Search by condition, intervention, recruitment status, and location; preserve the NCT identity and last update.</p><a href="cannabis-clinical-trial-finder-record-reading-guide/">Open the clinical-trial finder →</a></div><div><span>02 · PUBLISHED STUDY</span><h3>Read design before headline</h3><p>Check population, intervention, comparator, outcome, result, harms, conflicts, and transfer limits.</p><a href="cannabis-research-study-reading-checklist/">Open the study checklist →</a></div><div><span>03 · HEALTH QUESTION</span><h3>Choose the condition lane</h3><p>Start with urgency, current evidence, exact product, medicines, function, and clinician handoff.</p><a href="cannabis-health-evidence-library/">Open the health-evidence library →</a></div><div><span>04 · CLAIM</span><h3>Make it falsifiable</h3><p>Capture the exact wording, speaker, product, source, match, limitations, and controlling rule.</p><a href="cannabis-claim-fact-check-worksheet/">Open the claim worksheet →</a></div><div><span>05 · OFFICIAL OWNER</span><h3>Find the right agency</h3><p>Route legal, label, recall, health, workplace, travel, poison, and complaint questions to their source owner.</p><a href="cannabis-official-source-directory/">Open the source directory →</a></div><div><span>06 · CALCULATOR</span><h3>Use math without inventing facts</h3><p>Choose a package, price, storage, tolerance, measurement, or response tool and keep inputs visible.</p><a href="cannabis-tools-calculators-checklists-hub/">Open tools and calculators →</a></div></div></section>'''
    health_map=f'''<section class="container guide-paths"><div class="section-head"><p class="eyebrow">HEALTH DECISION MAP</p><h2>Start with the decision—not a condition claim.</h2><p>Urgency, medicines, life stage, symptoms, mental health, breathing, and clinical preparation need different evidence and handoffs. These routes connect the health library without implying that cannabis treats a condition.</p></div><div class="comparison-grid"><div><span>URGENT CHANGE</span><h3>Protect the person first</h3><p>Use observable emergency signs, Poison Help or 911, exact exposure, and a fast handoff before product analysis.</p><a href="cannabis-emergency-care-handoff-record/">Open the emergency handoff →</a></div><div><span>BREATHING</span><h3>Asthma, COPD, smoke, or vape</h3><p>Follow the current action plan; separate baseline, exact exposure, other triggers, response, and function.</p><a href="cannabis-asthma-copd-respiratory-symptom-guide/">Open respiratory safety →</a></div><div><span>MEDICINES</span><h3>Interaction and monitoring questions</h3><p>Bring the complete medicine list, exact product, route, timing, symptoms, and monitoring plan to a clinician or pharmacist.</p><a href="cannabis-cbd-medication-interactions/">Open the interaction guide →</a></div><div><span>PREGNANCY + FEEDING</span><h3>Use public-health guidance</h3><p>Keep conception, pregnancy, breastfeeding, infant exposure, product claims, and clinical decisions in separate lanes.</p><a href="cannabis-pregnancy-breastfeeding-guidance/">Open the pregnancy guide →</a></div><div><span>MOOD + PERCEPTION</span><h3>Anxiety, mania, psychosis, or crisis</h3><p>Use the immediate safety gate, exact symptom, product record, support person, and professional route.</p><a href="cannabis-anxiety-paranoia-psychosis-warning-signs/">Open mental-health warning signs →</a></div><div><span>CLINICAL VISIT</span><h3>Turn uncertainty into questions</h3><p>Bring the exact product, goal, medicine list, timeline, function, risks, and follow-up record.</p><a href="how-to-talk-to-doctor-about-cannabis/">Prepare the clinician handoff →</a></div></div><p class="micro">This map routes readers to evidence and professional care. It does not diagnose, recommend cannabis, rank products, or replace emergency services.</p></section>'''
    main=f'''<main id="main-content"><section class="hub-hero"><div class="container"><p class="eyebrow">PRACTICAL CANNABIS EDUCATION</p><h1>THE GUIDE<br><em>LIBRARY.</em></h1><p>No endless blog roll. Every page answers a decision an adult can actually have in front of them.</p></div></section><section class="container hub-feature"><a href="../start-here/"><div><p class="kicker">THE BEST FIRST PAGE</p><h2>Start here. Skip the folklore.</h2><p>Six decisions for new and returning adults: purpose, format, batch, context, storage, and exit plan.</p><b>Open the orientation {icon('arrow')}</b></div><img src="../assets/images/guide-field-notes.webp" alt="Unbranded cannabis package, sample jar, notebook, and magnifying glass arranged for close inspection"></a></section>{decision_router}{health_map}{evidence_path}<section class="container guide-library" data-guide-library><div class="guide-tools"><label><span>FIND A GUIDE</span><input type="search" data-guide-search placeholder="Try: delivery, package date, lab report…" autocomplete="off"></label><div class="guide-filters" aria-label="Filter guide library"><button class="is-active" type="button" data-guide-filter="all">All guides</button><button type="button" data-guide-filter="format">Formats</button><button type="button" data-guide-filter="buying">Buying &amp; labels</button><button type="button" data-guide-filter="safety">Safety</button><button type="button" data-guide-filter="cbd">CBD &amp; hemp</button></div><label class="guide-sort"><span>SORT</span><select data-guide-sort><option value="editorial">Editorial order</option><option value="recent">Recently reviewed</option><option value="title">Title A–Z</option></select></label><p aria-live="polite"><span data-guide-count>{guide_count}</span> guides shown</p></div><p class="guide-empty" data-guide-empty hidden>No guide matched that search and filter. Clear the search or choose all guides.</p><div class="library-grid">{cards}</div></section><section class="container guide-paths"><div class="section-head"><p class="eyebrow">READ IN ORDER</p><h2>Thirty useful paths</h2></div><div class="path-list"><a href="../start-here/"><span>New or returning after years</span><b>START HERE → CANNABIS 101 → LABEL</b></a><a href="flower/"><span>Comparing packaged cannabis flower</span><b>SELLER → PACKAGE → LOT REPORT → CONDITION → STORAGE → EXIT</b></a><a href="new-york-home-cannabis-grow-planner/"><span>Planning a New York home grow</span><b>LAW → SPACE → LOAD → STARTER SOURCE → RECORDS → STORAGE</b></a><a href="new-york-home-cannabis-harvest-drying-curing-log/"><span>Carrying a lawful New York home grow through harvest</span><b>BATCH ID → ROOM → CONDITION LOG → CONTAINER → STORAGE</b></a><a href="cannabis-certificate-of-analysis-coa-guide/"><span>Holding a certificate of analysis or QR-linked lab report</span><b>PACKAGE → LOT MATCH → UNITS → PANELS → STATUS</b></a><a href="cbd-capsules-softgels-label-buying-guide/"><span>Comparing CBD capsules or softgels</span><b>UNIT MATH → FORMULA → LOT → CLAIMS → STORAGE</b></a><a href="cannabinoid-hyperemesis-syndrome-warning-signs/"><span>Repeated nausea or vomiting with frequent cannabis use</span><b>STOP USE → URGENCY CHECK → DISCLOSE → CLINICAL FOLLOW-UP</b></a><a href="cannabis-drug-testing-thc-results-guide/"><span>Facing a workplace, home, or program drug test</span><b>POLICY → SPECIMEN → SCREEN → CONFIRM → REVIEW</b></a><a href="cannabis-product-recall-batch-checker/"><span>Checking a recall, quarantine, or safety notice</span><b>PRESERVE PACKAGE → MATCH LOT → FOLLOW OFFICIAL ACTION</b></a><a href="edibles/"><span>Holding a gummy or chocolate</span><b>EDIBLES → LABEL → STORAGE</b></a><a href="cannabis-beverages-label-timing-buying-guide/"><span>Comparing a cannabis seltzer, tonic, or drink</span><b>BEVERAGES → LABEL → LICENSE → STORAGE</b></a><a href="vapes/"><span>Holding a cart or disposable</span><b>VAPES → SHOP LEGAL → RESPONSIBLE USE</b></a><a href="cannabis-concentrates-dabs-label-safety-guide/"><span>Comparing wax, shatter, rosin, resin, or dabs</span><b>CONCENTRATES → LABEL → LICENSE → STORAGE</b></a></div></section>{newsletter('../')}</main>'''
    main = main.replace("Twenty-nine useful paths", "Useful paths through the library")
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-fertility-preconception-evidence-guide/"><span>Planning conception or a fertility visit</span><b>ENDPOINT → EXPOSURE → CO-EXPOSURES → EVIDENCE → CLINICAL PLAN</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-product-dates-condition-decision-guide/"><span>Deciding what a cannabis product date means</span><b>IDENTITY → DATE WORDING → CONDITION → STORAGE → LOT → EXIT</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-cbd-epilepsy-seizure-care-guide/"><span>Sorting prescription cannabidiol from retail CBD in seizure care</span><b>FIRST AID → MEDICINE → PRODUCT → INTERACTIONS → PLAN</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-claim-fact-check-worksheet/"><span>Checking a cannabis health, safety, product, legal, or comparative claim</span><b>CLAIM → SPEAKER → PRODUCT → SOURCE → MATCH → LIMITS → RULE</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-cbd-liver-health-safety-guide/"><span>Checking a cannabis, CBD, or liver-health claim</span><b>SYMPTOMS → EXACT PRODUCT → MEDICINES → LAB CONTEXT → CLINICIAN</b></a><a href="cannabis-cbd-chronic-pain-evidence-guide/"><span>Checking a cannabis or CBD chronic-pain claim</span><b>URGENCY → CONDITION → EVIDENCE → FUNCTION → HARMS → REVIEW</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-cbd-cancer-claims-evidence-guide/"><span>Checking a cannabis, CBD, or cannabinoid cancer claim</span><b>URGENT PLAN → EXACT CLAIM → EVIDENCE RUNG → PRODUCT → ONCOLOGY TEAM</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cannabis-exercise-workout-heat-safety/"><span>Planning exercise, outdoor activity, or a workout around cannabis</span><b>FUNCTION → SETTING → SYMPTOMS → HEAT → TRANSPORT → RULES</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="new-york-home-cannabis-pest-mold-ipm-guide/"><span>Investigating pests, moisture, or mold in a New York home grow</span><b>LAW → OBSERVE → IDENTIFY → PREVENT → LABEL GATE → VERIFY</b></a>', 1)
    main = main.replace('<div class="path-list">', '<div class="path-list"><a href="cbd-patches-transdermal-label-evidence-guide/"><span>Comparing a CBD patch or transdermal claim</span><b>CLASSIFY → LABEL MATH → INGREDIENTS → LOT → CLAIMS → PHARMACIST</b></a><a href="cannabis-package-seal-tamper-evidence-checklist/"><span>Inspecting a seal or damaged cannabis package</span><b>STOP GATE → SEAL → CLOSURE → LOT → REPORT → EXIT ROUTE</b></a><a href="cannabis-glaucoma-eye-pressure-vision-guide/"><span>Checking a cannabis-and-glaucoma claim or preparing for an eye visit</span><b>URGENCY → SYMPTOM → PRODUCT → MEDICINES → MEASUREMENT → EYE CARE</b></a><a href="cannabis-dry-mouth-dental-oral-health-guide/"><span>Preparing for a dental visit or persistent dry mouth</span><b>URGENCY → SYMPTOM → ROUTE → PRODUCT → MEDICINES → DENTIST</b></a><a href="cannabis-edible-label-math-checker/"><span>Checking an edible label that lists servings and pieces</span><b>SERVING → UNIT → PACKAGE → LOT → SOURCE</b></a><a href="cbg-products-label-evidence-guide/"><span>Checking a CBG oil, gummy, capsule, flower, or other product</span><b>FORM → LABEL → LOT → EVIDENCE → CLAIMS</b></a><a href="cannabis-contaminant-test-results-guide/"><span>Reading a pesticide, microbial, metal, solvent, or other contaminant panel</span><b>PRODUCT → LOT → PANEL → LIMIT → STATUS → LIVE CHECK</b></a><a href="cannabis-child-resistant-packaging-home-storage-guide/"><span>Auditing cannabis packaging and household access</span><b>PACKAGE → RECLOSE → LOCK → PLACE → ROUTINE → RESPONSE</b></a><a href="cannabis-official-source-directory/"><span>Looking for the agency or service that owns a cannabis question</span><b>QUESTION → SOURCE OWNER → JURISDICTION → STATUS → EXIT ROUTE</b></a><a href="cannabis-gummies-drinks-oils-capsules-comparison/"><span>Comparing gummies, drinks, oils, capsules, lozenges, sprays, or powders</span><b>ROUTE → UNIT → INGREDIENTS → LOT → CONTROL → VALUE</b></a>', 1)
    main = main.replace('<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="new-york-home-cannabis-grow-planner/">', '<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="new-york-cannabis-delivery-online-order-verification-guide/"><span>Ordering cannabis delivery in New York</span><b>LICENSE → DOMAIN → CART → PAYMENT → HANDOFF → RECEIPT</b></a><a href="cannabis-flower-freshness-package-date-buying-guide/"><span>Comparing flower freshness and package dates</span><b>IDENTITY → DATES → SEAL → LOT → CONDITION → RETURN</b></a><a href="new-york-home-cannabis-grow-planner/">')
    main = main.replace(
        '<button class="is-active" type="button" data-guide-filter="all">All guides</button><button type="button" data-guide-filter="format">Formats</button><button type="button" data-guide-filter="buying">Buying &amp; labels</button><button type="button" data-guide-filter="safety">Safety</button><button type="button" data-guide-filter="cbd">CBD &amp; hemp</button>',
        '<button class="is-active" type="button" data-guide-filter="all" aria-pressed="true">All guides</button><button type="button" data-guide-filter="health" aria-pressed="false">Health</button><button type="button" data-guide-filter="format" aria-pressed="false">Formats</button><button type="button" data-guide-filter="buying" aria-pressed="false">Buying &amp; labels</button><button type="button" data-guide-filter="safety" aria-pressed="false">Safety</button><button type="button" data-guide-filter="responsible" aria-pressed="false">Responsible use</button><button type="button" data-guide-filter="workplace" aria-pressed="false">Workplace</button><button type="button" data-guide-filter="cbd" aria-pressed="false">CBD &amp; hemp</button>',
    )
    main = main.replace(
        '<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="new-york-home-cannabis-grow-planner/">',
        '<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="cannabis-anxiety-paranoia-psychosis-warning-signs/"><span>Responding to anxiety, paranoia, disorientation, or losing touch with reality</span><b>SAFETY GATE → EXACT SYMPTOM → PRODUCT RECORD → HELP → FOLLOW-UP</b></a><a href="cannabis-product-price-label-comparison-calculator/"><span>Comparing prices across like-for-like cannabis packages</span><b>FORMAT → LABEL BASIS → PRICE MATH → LOT EVIDENCE → CHECKOUT</b></a><a href="cannabis-smoke-vape-lung-health-guide/"><span>Comparing cannabis smoke, vaping, or another route</span><b>SYMPTOMS → ROUTE → PRODUCT → EVIDENCE → CLINICIAN</b></a><a href="cannabis-pre-roll-infused-label-buying-guide/"><span>Comparing plain and infused pre-rolls</span><b>IDENTITY → INGREDIENTS → WEIGHT → LOT → CHECKOUT</b></a><a href="cannabis-terms-label-lab-glossary/"><span>Decoding an unfamiliar label or laboratory term</span><b>TERM → OBJECT → UNIT → CAVEAT → PRIMARY SOURCE</b></a><a href="cannabis-older-adults-medication-fall-safety/"><span>Reviewing cannabis for an older adult</span><b>PRODUCT → MEDICINES → FALLS → FUNCTION → FOLLOW-UP</b></a><a href="cbd-products-for-pets-veterinarian-label-guide/"><span>Considering a CBD product for a dog, cat, or other pet</span><b>VETERINARIAN → ANIMAL → PRODUCT → LOT → MONITORING</b></a><a href="dot-cannabis-cbd-drug-testing-safety-sensitive-workers/"><span>Working in a DOT safety-sensitive role</span><b>SCOPE → POLICY → CBD RISK → REVIEW → RETURN TO DUTY</b></a><a href="new-york-home-cannabis-grow-planner/">',
    )
    main = main.replace(
        '<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="cannabis-anxiety-paranoia-psychosis-warning-signs/">',
        '<b>START HERE → CANNABIS 101 → LABEL</b></a><a href="delta-8-thc-label-safety-guide/"><span>Checking a delta-8 THC product</span><b>IDENTITY → INTOXICATION → LOT → PANELS → RULE → HELP</b></a><a href="cannabis-edible-allergen-ingredient-label-guide/"><span>Checking an edible for allergens and ingredients</span><b>EMERGENCY PLAN → INGREDIENTS → ALLERGENS → LOT → CHECKOUT</b></a><a href="cbd-drinks-powders-label-buying-guide/"><span>Comparing a CBD drink, liquid concentrate, or powder</span><b>FORMAT → SERVING MATH → INGREDIENTS → LOT → STORAGE</b></a><a href="cannabis-product-complaint-adverse-event-reporting/"><span>Reporting a product problem, label mismatch, seller concern, or adverse event</span><b>SAFETY GATE → PERSON → PACKAGE → LOT → ROUTE → CASE</b></a><a href="disposable-vape-vs-510-cartridge-comparison/"><span>Choosing between an integrated vape pen and a 510 cartridge system</span><b>SOURCE → IDENTITY → COMPATIBILITY → SUPPORT → EXIT</b></a><a href="cbd-hemp-flower-label-legal-guide/"><span>Comparing CBD flower or hemp flower</span><b>PACKAGE → LOT → TOTAL THC → RULE → SMOKE + TEST RISK</b></a><a href="cannabis-anxiety-paranoia-psychosis-warning-signs/">',
    )
    main = main.replace('data-guide-search placeholder=', 'data-guide-search aria-controls="guide-results" placeholder=')
    main = main.replace('<div class="guide-filters" aria-label="Filter guide library">', '<div class="guide-filters" role="group" aria-label="Filter guide library" aria-describedby="guide-result-status">')
    main = main.replace('aria-pressed="true">All guides', 'aria-pressed="true" aria-controls="guide-results">All guides')
    main = main.replace('aria-pressed="false">', 'aria-pressed="false" aria-controls="guide-results">')
    main = main.replace('<select data-guide-sort>', '<select data-guide-sort aria-controls="guide-results" aria-describedby="guide-result-status">')
    main = main.replace('<p aria-live="polite"><span data-guide-count>', '<p id="guide-result-status" aria-live="polite"><span data-guide-count>')
    main = main.replace('<div class="library-grid">', '<div class="library-grid" id="guide-results">', 1)
    path_block = main.split('<div class="path-list">', 1)[1].split('</div>', 1)[0]
    main = main.replace('Twenty-nine useful paths', f'{path_block.count("<a href=")} useful paths')
    html = layout(page, main, [("Guides",None)])
    return page, add_collection_itemlist(html, page, "Big Bud Man cannabis guide library", "library-card")


def render_strains_hub() -> tuple[Page,str]:
    page=Page("strains/index.html",f"{len(STRAINS)} Cannabis Strain Field Notes | Big Bud Man",f"Search {len(STRAINS)} THC, CBD, CBDV, CBG, hemp, grain/fiber, and mixed-ratio field notes with lineage, batch, and evidence caveats.","Strain library","Famous names.<br>Honest caveats.","Strain culture is useful history and terrible quality control. Use the name to begin the question—not end it.","",updated="December 13, 2026",kind="website")
    items=[]
    for strain in sorted(STRAINS, key=lambda item: item["name"].lower()):
      aliases = " ".join(strain.get("aliases", []))
      cannabinoid_label = CANNABINOID_LABELS[strain["cannabinoid"]]
      search_text = f"{strain['name']} {aliases} {strain['shorthand']} {strain['lineage']} {strain['era']} {cannabinoid_label}".lower()
      if strain["cannabinoid"] == "cbd":
          photo_alt = f"Representative CBD-rich hemp flower photograph for the {strain['name']} field note; not a verified cultivar or batch image"
      elif strain["cannabinoid"] == "cbg":
          photo_alt = f"Representative hemp flower photograph for the {strain['name']} field note; not a verified cultivar or batch image"
      elif strain["cannabinoid"] == "ratio":
          photo_alt = f"Representative mixed THC and CBD cannabis flower photograph for the {strain['name']} field note; not a verified cultivar or batch image"
      elif strain["cannabinoid"] in {"industrial", "hemp"}:
          photo_alt = f"No verified cultivar photograph is published for the {strain['name']} field note"
      else:
          photo_alt = f"Representative cannabis flower photograph for the {strain['name']} field note; not a verified cultivar or batch image"
      if strain["image"]:
          card_art=f'''<div class="strain-card__art"><img src="../assets/images/{strain['image']}" alt="{photo_alt}" loading="lazy" decoding="async"><span>{cannabinoid_label.upper()}</span><small>REPRESENTATIVE PHOTO</small></div>'''
      else:
          card_art=f'''<div class="strain-card__art strain-card__art--no-image"><span>{cannabinoid_label.upper()}</span><b>NO VERIFIED CULTIVAR IMAGE</b><small>EVIDENCE-FIRST PROFILE</small></div>'''
      hub_label = strain.get("hub_label", f"{strain['lean'].upper()} RETAIL SHORTHAND")
      items.append(f'''<a class="strain-card strain-card--{strain['color']}" data-strain-card data-lean="{strain['lean']}" data-cannabinoid="{strain['cannabinoid']}" data-search="{escape(search_text)}" href="{strain['slug']}/">{card_art}<div><p class="kicker">FIELD NOTE</p><h2>{strain['name']}</h2><b>{hub_label} · {strain['shorthand']}</b><p>{strain['reality']}</p><em>Read the honest note {icon('arrow')}</em></div></a>''')
    main=f'''<main id="main-content"><section class="hub-hero strain-hub-hero"><div class="container"><p class="eyebrow">{len(STRAINS)} STRAIN FIELD NOTES</p><h1>FAMOUS NAMES.<br><em>HONEST CAVEATS.</em></h1><p>History, aroma language, reputation, cannabinoid context, batch questions, and the warning every strain page should carry.</p><div class="strain-disclaimer">{icon('alert')}<span>No strain name guarantees an effect, potency, cannabinoid ratio, lineage, or medical outcome. Products vary by producer, batch, format, storage, and person.</span></div></div></section><section class="container strain-library"><div class="cbd-library-note"><div><span>HEMP IS IN THE LIBRARY</span><h2>CBD-rich, CBDV-focused, CBG-dominant, and mixed-ratio flower belongs in the same honest conversation.</h2></div><p>Use the cannabinoid filter to find CBD-forward, CBDV-focused, CBG-dominant, and THC:CBD ratio names. Then verify the current certificate of analysis: the cultivar name cannot prove cannabinoid content, legality, or a medical outcome.</p></div><div class="strain-tools" data-strain-filter><label class="strain-search"><span>SEARCH THE LIBRARY</span><input type="search" data-strain-search placeholder="Try Lantz, CBDV, citrus, Kush…" autocomplete="off"></label><div class="filter-bar"><div class="strain-filter-groups"><div class="filter-group"><span>RETAIL SHORTHAND</span><button class="is-active" data-filter="all">All effects</button><button data-filter="balanced">Balanced</button><button data-filter="bright">Bright</button><button data-filter="heavy">Heavy</button></div><div class="filter-group"><span>CANNABINOID PROFILE</span><button class="is-active" data-cannabinoid-filter="all">All profiles</button><button data-cannabinoid-filter="thc">THC-dominant</button><button data-cannabinoid-filter="cbd">CBD-rich</button><button data-cannabinoid-filter="cbdv">CBDV-focused</button><button data-cannabinoid-filter="cbg">CBG-dominant</button><button data-cannabinoid-filter="ratio">THC:CBD ratio</button></div></div><p aria-live="polite"><span data-strain-count>{len(STRAINS)}</span> field notes</p></div></div><p class="strain-empty" data-strain-empty hidden>No field note matched that combination. Clear a filter or try a family, aroma word, or alternate spelling.</p><div class="strain-grid">{''.join(items)}</div></section><section class="container strain-method"><div class="section-head"><p class="eyebrow">THE METHOD</p><h2>How to use a strain page</h2></div><div class="method-grid"><div><span>01</span><h3>Read the story</h3><p>Learn why the name matters culturally.</p></div><div><span>02</span><h3>Check the caveat</h3><p>See where standardization ends.</p></div><div><span>03</span><h3>Inspect the batch</h3><p>Producer, format, potency, date, aroma.</p></div><div><span>04</span><h3>Write your note</h3><p>Record what actually happened in context.</p></div></div></section>{newsletter('../')}</main>'''
    main = main.replace(
        '<button data-cannabinoid-filter="ratio">THC:CBD ratio</button>',
        '<button data-cannabinoid-filter="ratio">THC:CBD ratio</button><button data-cannabinoid-filter="hemp">Documented hemp</button><button data-cannabinoid-filter="industrial">Grain / fiber hemp</button>',
        1,
    )
    main = main.replace('data-strain-search placeholder=', 'data-strain-search aria-controls="strain-results" placeholder=')
    main = main.replace('<div class="filter-group"><span>RETAIL SHORTHAND</span>', '<div class="filter-group" role="group" aria-label="Filter by retail shorthand" aria-describedby="strain-result-status"><span>RETAIL SHORTHAND</span>')
    main = main.replace('<div class="filter-group"><span>CANNABINOID PROFILE</span>', '<div class="filter-group" role="group" aria-label="Filter by cannabinoid profile" aria-describedby="strain-result-status"><span>CANNABINOID PROFILE</span>')
    main = main.replace('<button class="is-active" data-filter="all">', '<button class="is-active" type="button" data-filter="all" aria-pressed="true" aria-controls="strain-results">')
    main = main.replace('<button data-filter="', '<button type="button" aria-pressed="false" aria-controls="strain-results" data-filter="')
    main = main.replace('<button class="is-active" data-cannabinoid-filter="all">', '<button class="is-active" type="button" data-cannabinoid-filter="all" aria-pressed="true" aria-controls="strain-results">')
    main = main.replace('<button data-cannabinoid-filter="', '<button type="button" aria-pressed="false" aria-controls="strain-results" data-cannabinoid-filter="')
    main = main.replace('<p aria-live="polite"><span data-strain-count>', '<p id="strain-result-status" aria-live="polite"><span data-strain-count>')
    main = main.replace('<div class="strain-grid">', '<div class="strain-grid" id="strain-results">')
    html = layout(page, main, [("Strains",None)])
    return page, add_collection_itemlist(html, page, "Big Bud Man cannabis strain field-note library", "strain-card")


def render_gear_hub() -> tuple[Page,str]:
    items = [
        ("cannabis-filter-tip-crutch-buying-guide/","compare preparation care","PRE-ROLL TIP + CLAIMS","Choose a filter tip or crutch","Compare paper, card, glass and ceramic tips by measured fit, material evidence, filtration and environmental claims, cleaning, reuse, storage and cost.","leaf",None,None),
        ("home-grow-seedling-propagation-tray-heat-mat-buying-guide/","compare powered preparation care","HOME GROW + PROPAGATION","Choose a seedling tray and heat-mat system","Measure the tray stack, dome, heat mat, controller, root-zone check, light, water/electrical boundaries, sanitation, replacements, and full cost.","leaf",None,None),
        ("home-grow-nutrient-fertilizer-label-mixing-buying-guide/","compare preparation care","HOME GROW + FERTILIZER EVIDENCE","Choose a nutrient and fertilizer system","Compare guaranteed analysis, media and water fit, label-directed mixing, measurement burden, safety, waste, returns, and full-cycle cost.","leaf",None,None),
        ("home-grow-carbon-filter-ducting-odor-control-buying-guide/","compare powered care","HOME GROW + AIR PATH","Choose a carbon-filter and ducting system","Compare the source, carbon evidence, installed fan duty, duct, fittings, noise, electrical fit, replacement path, returns, and first-year burden.","spark",None,None),
        ("home-grow-pots-containers-saucers-buying-guide/","compare preparation care","HOME GROW + ROOT-ZONE SYSTEM","Choose pots, containers, and saucers","Compare measured dimensions, drainage, media, watering, capture, wet load, cleaning, return testing, and first-year burden.","leaf",None,None),
        ("home-grow-shelving-rack-storage-buying-guide/","compare storage care","HOME GROW + STORAGE SYSTEM","Choose shelving, racks and work surfaces","Map every load and keep the exit clear; compare dimensions, ratings, stability, anchoring, moisture, cleanup, return testing, and full cost.","gear",None,None),
        ("home-grow-heater-thermostat-freeze-protection-buying-guide/","compare powered care","HOME GROW + WINTER HEAT","Choose grow-room heat and freeze protection","Measure the cold and room loss, then compare systems, electrical load, fire clearance, controls, supervision, failure response, return testing, cost, and no purchase.","spark",None,None),
        ("home-grow-camera-timelapse-remote-monitor-privacy-buying-guide/","compare powered care","HOME GROW + PRIVACY","Choose a camera or timelapse system","Define the minimum monitoring job, then compare field of view, local/cloud storage, security, support, return testing, cost, and no purchase.","search",None,None),
        ("home-grow-noise-vibration-measurement-control-buying-guide/","compare powered care","HOME GROW + NOISE CONTROL","Measure and control grow-room noise","Map the source, mode and structure path, compare measurement and control options, protect system duties, run a return test, and price the complete path.","search",None,None),
        ("home-grow-water-quality-test-treatment-buying-guide/","compare powered care","HOME GROW + WATER EVIDENCE","Choose water tests and treatment from evidence","Separate household safety from irrigation questions, then compare reports, certified labs, meters, treatment, waste, verification, and no purchase.","search",None,None),
        ("cannabis-parchment-silicone-nonstick-surface-buying-guide/","compare preparation care","CONTACT SURFACE + EVIDENCE","Choose parchment or a reusable work surface","Compare parchment, silicone, PTFE, and other surfaces by contact, food-contact evidence, heat, pressure, chemistry, release, reuse, cleaning, and failure.","check",None,None),
        ("home-grow-leak-detector-water-shutoff-buying-guide/","compare powered care","HOME GROW + WATER RISK","Choose leak detection and shutoff protection","Compare point alarms, sensor cables, flow monitors, point-of-use valves, and whole-home shutoff by leak map, fit, alerts, fail state, testing, and cost.","alert",None,None),
        ("cannabis-accessory-gift-buying-guide/","compare storage preparation powered care","GIFT FIT + EXIT","Choose an accessory gift without guessing","Start with lawful-adult consent and the exact job, then compare compatibility, privacy, safety, care, recalls, returns, ownership cost, and no purchase.","check",None,None),
        ("home-grow-electrical-load-circuit-planner/","compare powered care","HOME GROW + ELECTRICAL","Plan a home-grow electrical system","Inventory every load, map simultaneous use, compare monitoring, keep energy math separate from safety, and prepare an electrician handoff.","spark",None,None),
        ("home-grow-humidifier-buying-safety-guide/","compare powered care","HOME GROW + HUMIDITY","Choose a humidifier system","Verify the measurement and building moisture limit, then compare type, water, cleaning, controls, leaks, electrical fit, recalls, return testing, and cost.","clock",None,None),
        ("home-grow-ppe-eye-hand-respiratory-protection-guide/","compare powered care","HOME GROW + PPE SELECTION","Choose eye, hand, and respiratory protection","Control the source, map the exact task and hazard, then compare fit, compatibility, standards, care, recalls, clean acceptance testing, and cost.","shield",None,None),
        ("cannabis-infusion-kitchen-thermometer-buying-guide/","compare preparation care","MEASUREMENT + KITCHEN","Choose an infusion kitchen thermometer","Match the exact measurement point, sensor, range, accuracy, probe, verification, cleaning, recall check, return test, and first-year cost.","clock",None,None),
        ("home-grow-tent-room-fit-buying-guide/","compare powered care","HOME GROW + ROOM FIT","Choose a home-grow tent system","Compare the service envelope, frame loads, air, moisture, power, access, cleaning, support, returns, and first-year system cost.","leaf",None,None),
        ("cannabis-erig-enail-buying-safety-guide/","compare powered care","CONCENTRATES + HEATED HARDWARE","Choose an e-rig or e-nail system","Compare the exact heater, sensor, controller, power, battery, glass, temperature claims, care, recalls, returns, service, and ownership cost.","spark",None,None),
        ("home-grow-soil-coco-hydro-media-comparison/","compare preparation care","HOME GROW + ROOT ZONE","Compare soil, coco, and hydro systems","Choose the root-zone system by media identity, water, air, monitoring, drainage, sanitation, failure recovery, waste, and first-cycle cost.","leaf",None,None),
        ("cannabis-rosin-press-buying-safety-guide/","compare powered care","CONCENTRATES + MACHINERY","Choose a rosin press system","Compare the lawful job, drive system, force evidence, plate geometry, controls, guarding, utilities, service, recalls, return test, and ownership cost.","gear",None,None),
        ("cannabis-replacement-parts-compatibility-guide/","compare powered care","REPAIR + COMPATIBILITY","Match a replacement part","Verify the parent model, revision, part number, interfaces, materials, safety scope, warranty, recalls, ownership cost, acceptance test, and exit.","gear",None,None),
        ("home-grow-plant-support-trellis-buying-guide/","compare preparation care","HOME GROW + PLANT SUPPORT","Choose a plant-support system","Compare stakes, ties, cages, mesh, frames, and clips by room access, load path, materials, cleaning, safe release, harvest exit, returns, and first-cycle cost.","leaf",None,None),
        ("cbd-oil-dropper-replacement-bottle-fit-guide/","compare preparation care","CBD OIL + REPLACEMENT HARDWARE","Replace a CBD oil dropper","Match the bottle neck finish, closure function, pipette geometry, materials, markings, access control, care, prescription boundary, and return path.","scale",None,None),
        ("cannabis-product-photo-documentation-kit-buying-guide/","compare preparation care","PACKAGE PHOTOS + RECORDS","Choose a product-photo documentation kit","Compare the no-buy setup, phone and stand geometry, lighting, glare, backdrop, scale reference, file privacy, return test, and delivered cost.","search",None,None),
        ("cannabis-drying-rack-buying-guide/","compare preparation care","HOME GROW + DRYING SUPPORT","Choose a drying rack system","Compare support format, usable area, room fit, spacing, air-path boundaries, materials, cleaning, access, return testing, and first-year cost.","leaf",None,None),
        ("cannabis-infusion-appliance-buying-guide/","compare preparation powered care","KITCHEN + INFUSION APPLIANCE","Choose an infusion appliance","Compare the exact kitchen job, capacity, food-contact path, heat, cleaning, cross-contact, recalls, returns, service, and first-year cost.","gear",None,None),
        ("home-grow-dehumidifier-buying-guide/","compare powered care","HOME GROW + MOISTURE","Choose a dehumidifier system","Compare measured moisture load, capacity conditions, efficiency, drainage, heat, electrical fit, recalls, return testing, and first-year cost.","clock",None,None),
        ("cannabis-device-charger-cable-buying-guide/","compare powered care","POWER + COMPATIBILITY","Choose a charger and cable system","Match the exact device, battery, input, port, cable, power source, condition, recall status, attended setup, disposal route, returns, and total cost.","spark",None,None),
        ("cannabis-concentrate-container-buying-guide/","compare storage care","CONCENTRATES + STORAGE","Choose a concentrate container","Preserve the original package, then compare contact materials, usable fit, closure claims, label identity, cleaning, locked storage, returns, and cost.","lock",None,None),
        ("home-grow-watering-tools-buying-guide/","compare powered care","HOME GROW + WATER PATH","Choose a watering tool system","Compare source-to-plant fit, filled handling, measured delivery, vessels, pumps, tubing, runoff, wet safety, cleaning, recalls, and first-year cost.","scale",None,None),
        ("home-grow-soil-moisture-meter-sensor-buying-guide/","compare powered care","HOME GROW + ROOT ZONE","Choose a soil-moisture measurement system","Compare no-purchase checks, sensor technology, medium, placement, response testing, data, returns, and first-year cost.","search",None,None),
        ("cannabis-lockbox-buying-guide/","compare storage care","STORAGE + ACCESS CONTROL","Choose a cannabis lockbox","Compare users, original-package capacity, lock and relock behavior, recovery, mounting, evidence, recalls, return terms, and first-year cost.","lock",None,None),
        ("home-grow-ventilation-fan-buying-guide/","compare powered care","HOME GROW + AIRFLOW","Choose a ventilation fan system","Compare the air job, installed resistance, fan-curve evidence, authorized controls, environment, electrical safety, recalls, acceptance test, and cost.","spark",None,None),
        ("cannabis-smoke-air-quality-monitor-buying-guide/","compare powered care","INDOOR AIR + MEASUREMENT","Choose an indoor-air monitor","Match PM, VOC, CO2, CO, temperature, or humidity to the question; compare evidence, placement, data, privacy, upkeep, and cost.","spark",None,None),
        ("cannabis-liquid-measuring-tool-buying-guide/","compare preparation care","MEASUREMENT + LABELS","Choose a liquid measuring tool","Compare the instructed mL task, device type, graduations, capacity, package fit, accessibility, care, return test, and first-year cost.","scale",None,None),
        ("cannabis-label-magnifier-task-light-buying-guide/","compare preparation care","ACCESSIBILITY + LABELS","Choose a label magnifier and task light","Compare the reading task, field, working distance, glare, package stability, privacy, power, return test, and first-year burden.","search",None,None),
        ("cannabis-harvest-trimming-scissors-buying-guide/","compare preparation care","HARVEST + HAND TOOLS","Choose harvest and trimming scissors","Match the cutting job, hand fit, blade, spring, lock, cleaning, return test, inspection, and ownership cost.","leaf",None,None),
        ("home-grow-timer-controller-buying-guide/","compare powered care","HOME GROW + CONTROL","Choose a timer or controller system","Match exact loads, ratings, control methods, environment, outage and fault states, recalls, support, return test, and ownership cost.","clock",None,None),
        ("home-grow-ph-ec-meter-buying-guide/","compare powered care","HOME GROW + WATER MEASUREMENT","Choose a pH and EC meter system","Separate pH, conductivity, alkalinity, temperature, standards, probe care, acceptance checks, records, and first-year cost.","search",None,None),
        ("home-grow-temperature-humidity-monitor-buying-guide/","compare powered care","HOME GROW + MEASUREMENT","Choose a temperature and humidity monitor","Compare accuracy claims, logging, alarms, placement, verification, power loss, export, and first-year cost.","clock",None,None),
        ("cannabis-home-testing-kit-buying-guide/","compare care","HOME TESTING + EVIDENCE","Choose a home testing system","Match the question, matrix, sample, method, controls, limits, records, cost, support, and licensed-laboratory exit.","search",None,None),
        ("used-cannabis-accessory-buying-safety-guide/","compare powered care","SECONDHAND + RECALLS","Screen used gear before handoff","Verify exact identity, recall status, residue, wear, battery condition, missing parts, warranty transfer, adjusted cost, and exit route.","check",None,None),
        ("cannabis-accessibility-tools-buying-guide/","compare storage preparation care","ACCESSIBILITY + FIT","Choose an accessibility aid without defeating package safety","Compare the exact task, package fit, full use cycle, reclosure, locked storage, cleaning, support, returns, and delivered cost.","check",None,None),
        ("dry-herb-vaporizer-dosing-capsule-guide/","compare preparation powered care","COMPATIBILITY + COST","Choose a dosing capsule system","Verify exact-device fit, adapter, loading, single-use or reuse instructions, cleaning, storage, recalls, and total cost.","check",None,None),
        ("cannabis-accessory-return-warranty-recall-guide/","compare care","RETURNS + WARRANTY + RECALLS","Plan the after-sale exit","Capture exact-model return terms, warranty coverage, recall identity, evidence, support, and early date checkpoints.","check",None,None),
        ("cannabis-gear-comparison-worksheet/","compare","COMPARISON + CHECKOUT","Compare gear honestly","Put three exact models through the same fit, materials, safety, care, support, recall, and first-year-cost screen.","check",None,None),
        ("indoor-cannabis-grow-light-buying-cost-planner/","compare powered","HOME GROW + ENERGY","Compare a grow light and its cost","Audit actual watts, maps, controls, mounting, environment, support, total load, and estimated light-only energy cost.","spark",None,None),
        ("cannabis-inventory-label-record-kit/","storage care","INVENTORY + LABELS","Build an inventory and record kit","Preserve original packaging, lot identity, dates, reports, receipts, photos, and a private locked-location code.","tag",None,None),
        ("smell-proof-storage/","storage compare","LOCKBOX FIT + STORAGE","Compare lockbox fit and storage","Compare three usable interiors, upright package clearance, delivered cost, lock design, odor claims, child-resistance scope, and placement.","lock","../assets/images/lockbox-v2.webp","Matte black lockbox photographed in a dark studio"),
        ("cannabis-stash-jar-buying-guide/","storage","SECONDARY STORAGE","Choose a stash jar","Compare usable volume, opening, materials, closure claims, light control, cleaning, labeling, and child safety.","lock",None,None),
        ("cannabis-pre-roll-tube-case-buying-guide/","storage","PORTABLE STORAGE","Choose a pre-roll tube or case","Check interior fit, crush protection, closure claims, materials, cleaning, labeling, locked storage, and travel limits.","lock",None,None),
        ("cannabis-humidity-pack-hygrometer-guide/","compare storage care","HUMIDITY SYSTEM + COST","Compare a hygrometer and humidity-pack system","Compare three exact systems by pack use, package rounding, instruments, service, ownership cost, specifications, and safety limits.","clock",None,None),
        ("grinders/","compare preparation care","PREPARATION + OWNERSHIP","Choose a grinder","Compare grip, chambers, contact surfaces, teeth, threads, screens, cleaning, warranty, recalls, total cost, and maintenance time.","gear","../assets/images/grinder-v2.webp","Open four-piece metal grinder photographed in a dark studio"),
        ("cannabis-rolling-tray-buying-guide/","compare preparation storage","PREPARATION FIT + COST","Compare rolling tray fit","Compare three trays by task clearance, locked-storage fit, usable area, delivered cost, materials, cleaning, and safety limits.","gear",None,None),
        ("cannabis-rolling-paper-cone-guide/","compare preparation","CONSUMABLE + COST","Compare rolling papers and cones","Compare dimensions, material and gum disclosure, delivered price, usable count, storage, smoke limits, and the fire-safety gate.","leaf",None,None),
        ("cannabis-rolling-machine-buying-guide/","preparation","PREPARATION FIT","Choose a rolling machine","Match bed length, paper dimensions, roller diameter, apron tension, cleaning, replacement parts, and storage.","gear",None,None),
        ("cannabis-loupe-pocket-microscope-guide/","compare preparation care","INSPECTION FIT + COST","Compare a loupe or pocket microscope","Compare three exact models by field of view, working distance, setup, annual service, ownership cost, and evidence limits.","search",None,None),
        ("digital-scale-buying-calibration-guide/","preparation care","MEASUREMENT + COST","Check repeatability and ownership cost","Compare capacity and five readings, then calculate mean, spread, maximum deviation, tolerance fit, and ownership cost.","scale",None,None),
        ("cannabis-tool-cleaning-kit/","compare care","MAINTENANCE + COST","Plan a cleaning kit and its cost","Match supplies to the exact tool, compare evidence, and calculate first-year cost, recurring cost, and maintenance time.","gear",None,None),
        ("air-purifier-cannabis-smoke-odor-guide/","powered care","INDOOR AIR","Choose an air purifier","Compare smoke CADR, room volume, HEPA, activated carbon, ozone, noise, filter cost, placement, and hard limits.","spark",None,None),
        ("510-thread-vape-battery-safety/","powered","BATTERY SAFETY","Choose a 510-thread battery","Verify compatibility, documented protections, charging, damage signs, locked storage, and responsible recycling.","alert",None,None),
        ("cannabis-vape-battery-cartridge-disposal-guide/","compare powered care","VAPE END OF LIFE","Route every vape component","Use a format-specific matrix for the battery, device, cartridge, residue, package, damage state, recall, local receipt, and next checkout.","alert",None,None),
        ("dry-herb-vaporizer-buying-safety-guide/","powered","HEATED HARDWARE","Choose a dry-herb vaporizer","Compare operating format, materials, controls, temperature claims, batteries, cleaning, parts, and legal limits.","alert",None,None),
        ("cannabis-lighter-flame-safety-guide/","powered","IGNITION + FIRE SAFETY","Choose and store a lighter","Check intended use, child resistance, fuel or battery design, condition, clear zones, storage, and disposal.","alert",None,None),
        ("cannabis-ashtray-ember-disposal-guide/","care","FIRE-SAFE DISPOSAL","Choose an ashtray","Compare stability, depth, materials, wind, placement, extinguishing, cleaning, waste, and smoke-exposure limits.","alert",None,None),
        ("cannabis-glass-pipe-water-pipe-buying-guide/","compare preparation care","GLASSWARE FIT + COST","Compare a pipe or water pipe","Compare exact identity, material map, complete-system fit, stability, serviceability, unused acceptance, first-year cost, recalls, and retirement.","search",None,None),
    ]
    page=Page("gear/index.html","Cannabis Gear Guides | Big Bud Man",f"Search {len(items)} independent cannabis accessory guides by job: measurement, home testing, comparison, storage, accessibility, powered hardware, returns, and care.","Gear library","Gear that solves<br> a real problem.","Start with the job, then compare fit, accessibility, materials, measurement evidence, safety, maintenance, disposal, support, returns, warranty, recalls, and total cost—without affiliate pressure.","",updated="December 18, 2026",kind="website")
    cards=[]
    for href, categories, kicker, title, description, icon_name, image_src, image_alt in items:
        art = f'<div><img src="{image_src}" alt="{image_alt}"></div>' if image_src else f'<div class="gear-card__icon-art" aria-hidden="true">{icon(icon_name)}</div>'
        search = escape(f"{kicker} {title} {description} {categories}".lower(), quote=True)
        cards.append(f'''<a class="gear-card" data-gear-card data-category="{categories}" data-search="{search}" href="{href}">{art}<span class="kicker">{kicker}</span><h2>{title}</h2><p>{description}</p><b>Open guide {icon('arrow')}</b></a>''')
    job_paths='''<section class="container guide-paths gear-job-map"><div class="section-head"><p class="eyebrow">JOB-FIRST SHOPPING MAP</p><h2>Start with the problem. Keep “buy nothing” on the table.</h2><p>Choose the lane that describes the job in front of you. Each path ends in measured fit, evidence, total cost, and a safe exit—not a sponsored ranking.</p></div><div class="comparison-grid"><div><span>COMPARE OPTIONS</span><h3>Three exact models</h3><p>Use one record for fit, materials, safety scope, recalls, support, and first-year cost.</p><a href="cannabis-gear-comparison-worksheet/">Open the comparison worksheet →</a></div><div><span>CONTROL ACCESS</span><h3>Lock and organize</h3><p>Preserve the original package, measure usable interior space, and separate odor claims from security.</p><a href="smell-proof-storage/">Compare locked storage →</a></div><div><span>USE THE PACKAGE</span><h3>Improve hand access</h3><p>Name the exact opening, measuring, gripping, seeing, or organizing task without defeating reclosure.</p><a href="cannabis-accessibility-tools-buying-guide/">Match an accessibility aid →</a></div><div><span>MAINTAIN WHAT EXISTS</span><h3>Clean before replacing</h3><p>Check the maker's compatible method, hidden surfaces, drying, wear parts, and retirement line.</p><a href="cannabis-tool-cleaning-kit/">Build a maintenance plan →</a></div><div><span>POWER + HEAT</span><h3>Verify the whole system</h3><p>Match battery, charger, device, controls, damage signs, instructions, storage, and recalls.</p><a href="510-thread-vape-battery-safety/">Audit battery compatibility →</a></div><div><span>END OF LIFE</span><h3>Dispose without hiding the hazard</h3><p>Separate battery, device, residue, packaging, recall status, and the local collection route.</p><a href="cannabis-vape-battery-cartridge-disposal-guide/">Plan responsible disposal →</a></div></div><p class="micro">No affiliate links, sponsored placements, merchant rankings, prices, coupons, or stock claims appear in this map because the repository has no approved affiliate program or tracking ID.</p></section>'''
    checkout_path='''<section class="container guide-paths"><div class="section-head"><p class="eyebrow">CHECKOUT PATH</p><h2>Four gates between a shortlist and a purchase.</h2><p>A relevant accessory earns a checkout only after the exact model survives the same evidence, exit, and ownership questions. The sequence is independent of brand, retailer, commission, and list price.</p></div><div class="comparison-grid"><div><span>01 · FIT</span><h3>Measure the real job</h3><p>Record the object, hands, space, clearances, power, environment, cleaning route, and locked-storage constraint.</p><a href="cannabis-gear-comparison-worksheet/">Compare three exact models →</a></div><div><span>02 · IDENTITY</span><h3>Match model and revision</h3><p>Require the same identity on the listing, maker page, manual, label, recall search, parts, and support route.</p><a href="cannabis-accessory-return-warranty-recall-guide/">Capture returns, warranty, and recalls →</a></div><div><span>03 · OWNERSHIP</span><h3>Price the whole horizon</h3><p>Add required accessories, filters, batteries, cleaning, parts, electricity, service, shipping, time, and disposal.</p><a href="cannabis-tool-cleaning-kit/">Map care and recurring cost →</a></div><div><span>04 · EXIT</span><h3>Protect the no-purchase option</h3><p>Reject an unknown specification, unsupported claim, poor return path, unavailable wear part, unsafe fit, or cannabis-themed markup.</p><a href="used-cannabis-accessory-buying-safety-guide/">Screen an alternative or used option →</a></div></div><p class="micro">Active affiliate links: none. A safe existing tool, repair, rental, professional service, verified used option, or buying nothing can be the strongest conversion outcome.</p></section>'''
    main=f'''<main id="main-content"><section class="hub-hero gear-hero"><div class="container"><p class="eyebrow">{len(items)} INDEPENDENT ACCESSORY GUIDES</p><h1>GEAR THAT SOLVES<br><em>A REAL PROBLEM.</em></h1><p>Search by task. Compare the exact model. Keep affiliate math out of the conclusion.</p></div></section><section class="container gear-principles"><div><span>01</span><h2>Name the job</h2><p>Storage, records, preparation, measurement, cleaning, access control, or powered hardware—not “cannabis lifestyle.”</p></div><div><span>02</span><h2>Match the evidence</h2><p>Dimensions, materials, instructions, safety scope, warranty, recalls, and replacement parts must belong to the exact model.</p></div><div><span>03</span><h2>Price ownership</h2><p>Include required accessories, filters, batteries, cleaning, consumables, parts, and realistic service life.</p></div></section>{job_paths}{checkout_path}<section class="container guide-paths"><div class="section-head"><p class="eyebrow">SECONDHAND DECISION</p><h2>A used price does not erase a used history.</h2><p>Before a marketplace handoff, match the exact model and serial, search recalls, keep residue and battery unknowns visible, price missing parts and care, and preserve a real return and disposal path.</p></div><p><a class="inline-cta" href="used-cannabis-accessory-buying-safety-guide/">Open the used-accessory identity, safety, and adjusted-cost screen <span>→</span></a></p></section><section class="container gear-library" data-gear-library><div class="guide-tools"><label><span>FIND GEAR BY JOB OR FEATURE</span><input type="search" data-gear-search aria-controls="gear-results" placeholder="Try: label, lock, battery, cleaning…" autocomplete="off"></label><div class="guide-filters" role="group" aria-label="Filter cannabis gear guides"><button class="is-active" type="button" data-gear-filter="all" aria-pressed="true" aria-controls="gear-results">All {len(items)}</button><button type="button" data-gear-filter="compare" aria-pressed="false" aria-controls="gear-results">Compare</button><button type="button" data-gear-filter="storage" aria-pressed="false" aria-controls="gear-results">Storage</button><button type="button" data-gear-filter="preparation" aria-pressed="false" aria-controls="gear-results">Preparation</button><button type="button" data-gear-filter="powered" aria-pressed="false" aria-controls="gear-results">Powered</button><button type="button" data-gear-filter="care" aria-pressed="false" aria-controls="gear-results">Care</button></div><p id="gear-result-status" aria-live="polite"><span data-gear-count>{len(items)}</span> guides shown</p></div><p class="guide-empty" data-gear-empty hidden>No gear guide matched that job or feature. Clear the search or choose all guides.</p><div class="gear-grid" id="gear-results">{''.join(cards)}</div></section><section class="container review-code"><div><p class="eyebrow">REVIEW CODE</p><h2>What earns a recommendation</h2></div><ol><li><b>Clear purpose</b><span>Solves a real problem better than a simpler option.</span></li><li><b>Safe materials</b><span>Construction and finish are appropriate for intended contact and care.</span></li><li><b>Scoped claims</b><span>Security, filtration, heat, calibration, and durability claims say exactly what they cover.</span></li><li><b>Serviceable</b><span>The owner can inspect, clean, maintain, and replace realistic wear parts.</span></li><li><b>Fair total cost</b><span>Value includes ownership cost, not a cannabis-themed markup or invented discount.</span></li></ol></section>{newsletter('../')}</main>'''
    main = main.replace(
        'role="group" aria-label="Filter cannabis gear guides"',
        'role="group" aria-label="Filter cannabis gear guides" aria-describedby="gear-result-status"',
    )
    html = layout(page, main, [("Gear",None)])
    return page, add_collection_itemlist(html, page, "Big Bud Man cannabis gear guide library", "gear-card")


def render_legal_hub() -> tuple[Page,str]:
    page=Page("legal/index.html","Cannabis Laws in All 50 States (2026) | Big Bud Man","Search reviewed cannabis laws for all 50 states plus current federal rescheduling, federal property, housing, mailing, and flying rules.","50-state legal library","Know your state.<br>Then verify it.","A practical 50-state starting point for possession, home grow, medical access, retail status, federal scheduling and property rules, housing, mailing, air travel, and official sources.","",updated=HEMP_DATE,kind="website")
    cards=[]
    for item in STATE_LAWS:
        search_text=(item['name']+' '+item['code']+' '+STATUS_LABELS[item['status']]+' '+item['summary']+' '+item['policy_pulse']['direction']).lower()
        cards.append(f'''<a class="state-card state-card--{item['status']}" data-state-card data-status="{item['status']}" data-search="{escape(search_text)}" href="{item['slug']}/"><div class="state-card__top"><b>{item['code']}</b><span>{STATUS_LABELS[item['status']]}</span></div><span class="state-card__signal">Six-month signal · {escape(item['policy_pulse']['direction'])}</span><h2>{item['name']}</h2><p>{escape(item['summary'])}</p><em>Open state guide {icon('arrow')}</em></a>''')
    counts={key:sum(item["status"]==key for item in STATE_LAWS) for key in STATUS_LABELS}
    main=f'''<main id="main-content"><section class="hub-hero legal-hero"><div class="container"><p class="eyebrow">ALL 50 STATES · OFFICIAL LINKS · PURCHASE CREDENTIALS</p><h1>KNOW YOUR STATE.<br><em>THEN VERIFY IT.</em></h1><p>Every state page now separates recreational ID rules from medical cards, certifications, registry enrollment, official application steps, and states where patient retail is not actually available.</p><span class="legal-date">50 STATE PAGES REVIEWED <b>{REVIEW_DATE.upper()}</b></span></div></section>
<section class="container legal-overview"><div class="legal-summary"><div><b>{counts['adult']}</b><span>adult-use states</span></div><div><b>{counts['medical']}</b><span>medical-only states</span></div><div><b>{counts['limited']}</b><span>limited CBD / defense</span></div><div><b>{counts['restricted']}</b><span>no public program</span></div></div><div class="federal-banner">{icon('alert')}<p><b>December 11 federal hemp changes:</b> Most amended restrictions are scheduled to apply December 11. <a href="federal-hemp-cannabinoid-ban-december-2026/">Read the current federal cannabinoid law bulletin.</a> State program categories below do not determine federal hemp status.</p></div><div class="federal-banner">{icon('alert')}<p><b>Federal law changed narrowly on April 28, 2026.</b> FDA-approved marijuana drug products and marijuana within the final rule's qualifying state medical-license scope moved to Schedule III; the broader proposal remains a separate proceeding. <a href="marijuana-rescheduling-status-november-2026/">Read the dated November 2026 status guide</a> and verify the current <a href="{DEA_SOURCE}" rel="noopener">DEA record</a>.</p></div></section>
<section class="container state-library" data-state-library><div class="state-tools"><label><span>FIND A STATE</span><input type="search" data-state-search placeholder="Type a state or abbreviation…" autocomplete="off"></label><div class="state-filters" aria-label="Filter states by cannabis law status"><button class="is-active" data-state-filter="all">All 50</button><button data-state-filter="adult">Adult use</button><button data-state-filter="medical">Medical only</button><button data-state-filter="limited">Limited CBD</button><button data-state-filter="restricted">No public program</button></div><p aria-live="polite"><span data-state-count>50</span> state guides</p></div><p class="state-empty" data-state-empty hidden>No state matched that search and filter.</p><div class="state-grid">{''.join(cards)}</div></section>
<section class="container legal-method"><div><p class="eyebrow">HOW TO READ THE MAP</p><h2>Legal is not one switch.</h2></div><div class="legal-method__grid">{''.join(f'<article><span>{STATUS_LABELS[key]}</span><p>{STATUS_DESCRIPTIONS[key]}</p></article>' for key in STATUS_LABELS)}</div></section>
<section class="container legal-sources"><div><p class="eyebrow">RESEARCH BASELINE</p><h2>Current law first. Direction second.</h2><p>Program categories were cross-checked against NCSL and every page points to a state regulator, health department, commission, statute, or legislature. The six-month signal covers March 1–September 1, 2026 and labels proposals, vetoes, failed bills, and implementation separately from current law.</p></div><a class="button button--dark" href="{NCSL_SOURCE}" rel="noopener">Open the NCSL 50-state report {icon('arrow')}</a></section>
<section class="container legal-grid legal-grid--secondary"><a class="legal-card legal-card--feature" href="new-york/"><div><img src="../assets/images/new-york-v2.svg" alt="Editorial map graphic of New York State with Central New York highlighted"></div><span>DEEP DIVE · NEW YORK</span><h2>Adult-use basics</h2><p>Age, possession, sales, public use, vehicles, travel, growing, work, and housing.</p><b>Open New York guide {icon('arrow')}</b></a><a class="legal-card" href="shop-legal/"><div class="legal-card__icon">{icon('check')}</div><span>NEW YORK LICENSED MARKET</span><h2>Verify a shop</h2><p>Match the exact name and address on OCM’s live list, then verify the product.</p><b>Open verification guide {icon('arrow')}</b></a><a class="legal-card" href="cannabis-federal-property-rules-guide/"><div class="legal-card__icon">{icon('alert')}</div><span>FEDERAL PROPERTY · 2026</span><h2>Crossing a federal boundary?</h2><p>Identify the managing agency, exact product, current schedule and property-specific rule.</p><b>Open federal-property guide {icon('arrow')}</b></a><a class="legal-card" href="cannabis-federally-assisted-housing-guide/"><div class="legal-card__icon">{icon('alert')}</div><span>FEDERALLY ASSISTED HOUSING · 2026</span><h2>Which housing rule controls?</h2><p>Separate program, admission or tenancy, lease, smoke-free policy, conduct, notice, and review route.</p><b>Open federal-housing guide {icon('arrow')}</b></a><a class="legal-card" href="mailing-cannabis-cbd-usps-rules/"><div class="legal-card__icon">{icon('alert')}</div><span>FEDERAL MAIL RULES</span><h2>Can you mail cannabis or CBD?</h2><p>Separate controlled substances from qualifying domestic hemp, then check records and the international ban.</p><b>Open mailing explainer {icon('arrow')}</b></a><a class="legal-card" href="flying-with-cannabis-cbd-tsa-rules/"><div class="legal-card__icon">{icon('alert')}</div><span>FEDERAL AIR TRAVEL</span><h2>Flying with cannabis or CBD</h2><p>Separate TSA screening from federal status, airport jurisdiction, destination law, airline policy, and battery safety.</p><b>Open flying explainer {icon('arrow')}</b></a></section>
<section class="container legal-warning"><div>{icon('alert')}</div><div><h2>Education, not legal advice</h2><p>Laws, regulations, court decisions, local rules, tribal law, property policies, employer policies, and federal consequences can change the answer. These pages identify the issue and official source; they do not replace a lawyer.</p></div></section>{newsletter('../')}</main>'''
    main = main.replace(
        '<a class="legal-card" href="cannabis-federal-property-rules-guide/">',
        '<a class="legal-card" href="marijuana-rescheduling-status-november-2026/"><div class="legal-card__icon">'+icon('scale')+'</div><span>FEDERAL STATUS · NOV. 2026</span><h2>What changed—and what did not?</h2><p>Separate the narrow April rule, qualifying medical-license scope, and broader unfinished proceeding.</p><b>Open dated rescheduling guide '+icon('arrow')+'</b></a><a class="legal-card" href="cannabis-federal-property-rules-guide/">',
        1,
    )
    main = main.replace('data-state-search placeholder=', 'data-state-search aria-controls="state-results" placeholder=')
    main = main.replace('<div class="state-filters" aria-label="Filter states by cannabis law status">', '<div class="state-filters" role="group" aria-label="Filter states by cannabis law status" aria-describedby="state-result-status">')
    main = main.replace('<button class="is-active" data-state-filter="all">', '<button class="is-active" type="button" data-state-filter="all" aria-pressed="true" aria-controls="state-results">')
    main = main.replace('<button data-state-filter="', '<button type="button" aria-pressed="false" aria-controls="state-results" data-state-filter="')
    main = main.replace('<p aria-live="polite"><span data-state-count>', '<p id="state-result-status" aria-live="polite"><span data-state-count>')
    main = main.replace('<div class="state-grid">', '<div class="state-grid" id="state-results">')
    html = layout(page, main, [("Legal",None)])
    return page, add_collection_itemlist(html, page, "Big Bud Man 50-state cannabis law library", "state-card")


def render_state_page(item: dict) -> tuple[Page,str]:
    label=STATUS_LABELS[item["status"]]
    review_date=item.get("updated", REVIEW_DATE)
    page=Page(
        f"legal/{item['slug']}/index.html",
        f"{item['name']} Cannabis Laws (2026) | Big Bud Man",
        f"{item['name']} cannabis laws for 2026: {label.lower()}, purchase and medical-card rules, possession, home grow, retail access, and official state sources.",
        f"{item['name']} cannabis law",
        f"{item['name']}<br>cannabis laws.",
        item["summary"],
        "",
        updated=max(review_date, HEMP_DATE, key=lambda d: datetime.strptime(d, "%B %d, %Y")),
        read_time=item.get("read_time", "7 min read"),
    )
    status_box=f'''<div class="state-status state-status--{item['status']}"><div><span>STATE</span><b>{item['code']}</b></div><div><span>STATUS</span><b>{label}</b></div><div><span>ADULT POSSESSION</span><b>{'Legal within limits' if item['status']=='adult' else 'Not generally legal'}</b></div><div><span>HOME GROW</span><b>{escape(item['home_grow_label'])}</b></div></div>'''
    sections=[
        ("status", "The status, in one screen", f'''{status_box}<p>{escape(item['summary'])}</p><div class="callout"><div>{icon('scale')}</div><div><h3>What this label does—and does not—mean</h3><p>{escape(STATUS_DESCRIPTIONS[item['status']])} It does not answer public use, driving, employment, housing, federal property, tribal jurisdiction, or a city's business rules.</p></div></div>'''),
        ("possession", "Possession and use", f'''<p>{escape(item['possession'])}</p><ul class="checklist"><li>Public consumption can remain prohibited even when possession is legal.</li><li>Never drive, bike in traffic, boat, or operate machinery while impaired.</li><li>Keep products in their original package and outside the passenger area when transporting within the state.</li><li>Local ordinances and property policies can add restrictions without changing statewide status.</li></ul>'''),
        ("home-grow", "Home cultivation", f'''<p>{escape(item['home_grow'])}</p><p>Plant counts are only the first layer. Lease terms, owner permission, visibility, locked-area rules, nuisance law, processing limits, and possession of harvested cannabis can each change the practical answer.</p>'''),
        ("medical", "Medical access", f'''<p>{escape(item['medical'])}</p><p>A recommendation, registry card, out-of-state card, or diagnosis does not create identical rights everywhere. Confirm patient eligibility, reciprocity, purchase limits, approved forms, renewal rules, and caregiver rights with the official program.</p>'''),
        ("market", "Buying and retail status", f'''<p>{escape(item['market'])}</p><p>Use the state regulator's live license lookup where available. A website, delivery claim, hemp label, social-media account, or storefront sign is not proof of a marijuana license.</p>'''),
        ("purchase-access", "What you need to buy legally", render_purchase_access(item)),
        ("travel", "Travel, work, housing, and federal edges", f'''<ul class="red-list"><li><b>STATE LINES</b><span>Do not take cannabis across a state border—even between two adult-use states.</span></li><li><b>FEDERAL PROPERTY</b><span>State permission does not control federal buildings, lands, installations, or federal transportation rules.</span></li><li><b>WORK</b><span>Legal possession does not guarantee workplace use or protection from a lawful drug policy.</span></li><li><b>HOUSING</b><span>Smoking, cultivation, and possession can be restricted by leases, federal housing rules, or property policy.</span></li><li><b>TRIBAL LAND</b><span>Tribal law and jurisdiction can differ from the surrounding state; verify with the relevant tribal authority.</span></li></ul>'''),
        ("direction", "Six-month legal direction", render_policy_pulse(item)),
    ]
    sections.insert(1, hemp_section())
    sections.extend(item.get("extra_sections", []))
    sections.append(("sources", "Official sources", f'''<div class="official-links"><a href="{item['source_url']}" rel="noopener"><b>{escape(item['source_label'])}</b><span>Primary state source for current program rules and updates ↗</span></a><a href="{NCSL_SOURCE}" rel="noopener"><b>National Conference of State Legislatures</b><span>50-state program classification and statutory overview ↗</span></a><a href="{DEA_SOURCE}" rel="noopener"><b>U.S. Drug Enforcement Administration</b><span>Current federal marijuana scheduling actions and records ↗</span></a></div><p class="micro">Research review: {review_date}. Check the linked agency again before acting; laws and implementation can change after review.</p>'''))
    peers=[peer for peer in STATE_LAWS if peer["status"] == item["status"]]
    peer_position=next(index for index, peer in enumerate(peers) if peer["code"] == item["code"])
    previous=peers[(peer_position - 1) % len(peers)]
    following=peers[(peer_position + 1) % len(peers)]
    related=[
        (f"legal/{previous['slug']}/", "SAME STATUS", f"{previous['name']} cannabis laws"),
        (f"legal/{following['slug']}/", "SAME STATUS", f"{following['name']} cannabis laws"),
        ("legal/", "ALL 50 STATES", "Return to the law library"),
    ]
    notice=f'''<span class="live-dot"></span> State-program review {review_date}; federal hemp update {HEMP_DATE}. Educational overview, not legal advice. Verify current rules with <a href="{item['source_url']}" rel="noopener">{escape(item['source_label'])}</a>.'''
    html=render_article(page,[item["summary"],item["possession"],item["home_grow"]],sections,related,[("Legal","legal/"),(item["name"],None)],notice)
    return page,html


def render_contact() -> tuple[Page,str]:
    page=Page("contact/index.html","Contact Big Bud Man","Contact Big Bud Man with a correction, legal update, guide suggestion, gear question, partnership inquiry, or general message.","Contact","Say the useful thing.","Corrections, guide ideas, gear questions, partnerships, and legal updates are welcome. Cannabis sales requests are not.","",updated="October 16, 2026",kind="website")
    p="../"
    main=f'''<main id="main-content"><section class="contact-hero"><div class="container contact-grid"><div><p class="eyebrow">CONTACT BIG BUD MAN</p><h1>SAY THE<br>USEFUL THING.</h1><p>Include the page URL, the exact statement, and the best source you have when submitting a correction.</p><div class="contact-direct"><span>DIRECT EMAIL</span><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><p>Do not send medical records, ID, payment details, confidential legal information, or requests to buy cannabis.</p></div></div><form class="contact-form" action="https://formsubmit.co/{CONTACT_EMAIL}" method="post"><input type="hidden" name="_subject" value="Big Bud Man contact form"><input type="hidden" name="_next" value="{DOMAIN}/thank-you/"><input type="text" name="_honey" class="honeypot" tabindex="-1" autocomplete="off" aria-hidden="true"><label>Name<input name="name" autocomplete="name" required></label><label>Email<input type="email" name="email" autocomplete="email" required></label><label>Topic<select name="topic" required><option value="">Choose one</option><option>Correction</option><option>Legal update</option><option>Guide idea</option><option>Gear question</option><option>Partnership</option><option>General message</option></select></label><label>Message<textarea name="message" rows="7" required></textarea></label><label class="consent-check"><input type="checkbox" required><span>I understand this form is not for buying or selling cannabis and does not create a medical, legal, or professional relationship.</span></label><button class="button button--primary" type="submit">Send message</button><p class="micro">FormSubmit requires a one-time activation email before messages deliver.</p></form></div></section></main>'''
    return page, layout(page, main, [("Contact",None)])


def render_site_index(pages: list[Page]) -> tuple[Page, str]:
    latest_date = max(datetime.strptime(item.updated, "%B %d, %Y") for item in pages if item.kind == "article")
    latest_label = latest_date.strftime("%B %d, %Y").replace(" 0", " ")
    page = Page(
        "site-index/index.html",
        "Complete Site Index | Big Bud Man",
        "Browse every indexable Big Bud Man guide, strain field note, gear page, legal resource, and publication page with visible review dates.",
        "Site index",
        "Every useful page.<br>One clean index.",
        "A dated, human-readable crawl path for the complete publication, with a fourteen-day update view and an optional local filter.",
        "",
        updated=latest_label,
        kind="website",
    )
    visible = [item for item in pages if item.path not in {"404.html", "thank-you/index.html"}]
    if not any(item.path == page.path for item in visible):
        visible.append(page)
    groups = [
        ("Guides and responsible use", lambda item: item.path.startswith("guides/") or item.path in {"start-here/index.html", "responsible-use/index.html"}),
        ("Gear", lambda item: item.path.startswith("gear/")),
        ("Law and licensed access", lambda item: item.path.startswith("legal/")),
        ("Strain field notes", lambda item: item.path.startswith("strains/")),
        ("About, policies, and contact", lambda item: not any((item.path.startswith("guides/"), item.path.startswith("gear/"), item.path.startswith("legal/"), item.path.startswith("strains/"))) and item.path not in {"start-here/index.html", "responsible-use/index.html"}),
    ]

    def route_for(item: Page) -> str:
        if item.path == "index.html":
            return "../"
        return f"../{item.path[:-10]}" if item.path.endswith("/index.html") else f"../{item.path}"

    recent_cutoff = latest_date - timedelta(days=13)
    recent = sorted(
        (
            item for item in visible
            if item.kind == "article" and datetime.strptime(item.updated, "%B %d, %Y") >= recent_cutoff
        ),
        key=lambda item: (datetime.strptime(item.updated, "%B %d, %Y"), clean_text(item.title).lower()),
        reverse=True,
    )
    recent_links = "".join(
        f'<li><a href="{route_for(item)}"><span>{escape(clean_text(item.title).removesuffix(" | Big Bud Man"))}</span>'
        f'<time datetime="{datetime.strptime(item.updated, "%B %d, %Y").strftime("%Y-%m-%d")}">Reviewed {escape(item.updated)}</time></a></li>'
        for item in recent
    )

    sections = []
    for heading, predicate in groups:
        members = sorted((item for item in visible if predicate(item)), key=lambda item: clean_text(item.title).lower())
        links = "".join(
            f'<li data-site-index-item data-search="{escape((clean_text(item.title) + " " + clean_text(item.category)).lower(), quote=True)}">'
            f'<a href="{route_for(item)}"><span>{escape(clean_text(item.title).removesuffix(" | Big Bud Man"))}</span>'
            f'<time datetime="{datetime.strptime(item.updated, "%B %d, %Y").strftime("%Y-%m-%d")}">Reviewed {escape(item.updated)}</time></a></li>'
            for item in members
        )
        sections.append(
            f'<section data-site-index-group><h2>{heading} '
            f'<small>(<span data-site-index-group-count>{len(members)}</span>)</small></h2>'
            f'<ul class="site-index-list">{links}</ul></section>'
        )
    body = f'''<p class="update-line">Generated from the publication source · {latest_label}</p><p>This page is built from the same source catalog as site search, the Atom feed, the content inventory, and the XML sitemap. Every route below is present in the initial HTML; the filter is an optional reading aid and never creates or hides a crawl path from the source.</p><section class="site-index-recent" data-site-index-recent><h2>Reviewed in the last 14 days <small>({len(recent)})</small></h2><p>New and materially reviewed articles from {recent_cutoff.strftime("%B %d, %Y").replace(" 0", " ")} through {latest_label}.</p><ul class="site-index-list">{recent_links}</ul></section><div class="site-index-tools" data-site-index-filter><label for="site-index-search"><span>FILTER THE COMPLETE INDEX</span><input id="site-index-search" type="search" placeholder="Try PTSD, charger, storage, or New York" autocomplete="off" data-site-index-search aria-controls="site-index-results"></label><button type="button" data-site-index-clear>Clear</button><p data-site-index-status role="status" aria-live="polite"><b>{len(visible)}</b> pages shown</p></div><p class="site-index-empty" data-site-index-empty hidden>No matching pages. Clear the filter or try a broader term.</p><div id="site-index-results" data-site-index-results>{"".join(sections)}</div><section><h2>Machine-readable discovery</h2><p>The public diagnostic records the release date, canonical sitemap URL, standards-compliant sitemap index, indexable-page count, SHA-256 hashes, robots declarations, content inventory, Atom feed, release source ledger, and legacy compatibility endpoint. The sitemap index points to the canonical URL sitemap and both are declared in robots.txt. These files can expose publication drift and create crawl paths; they cannot clear, resubmit or certify a sitemap inside a search-engine account.</p><p><a class="inline-cta" href="../discovery-status.json">Open the discovery-status record <span>→</span></a></p><p><a class="inline-cta" href="../content-inventory.json">Open the canonical coverage and link inventory <span>→</span></a></p><p><a class="inline-cta" href="../release-source-ledger.json">Open the release source-review ledger <span>→</span></a></p><p><a class="inline-cta" href="../sitemap-index.xml">Open the XML sitemap index <span>→</span></a></p><p><a class="inline-cta" href="../sitemap.xml">Open the human-readable canonical URL sitemap <span>→</span></a></p><p><a class="inline-cta" href="../feed.xml">Open the Atom update feed <span>→</span></a></p></section>'''
    main = f'''<main id="main-content"><header class="standard-hero"><div class="container"><p class="eyebrow">SITE INDEX</p><h1>{page.h1}</h1><p>{page.dek}</p></div></header><div class="container standard-shell"><article class="prose prose--standard">{body}</article></div></main>'''
    return page, layout(page, main, [("Site index", None)])


def render_updates(pages: list[Page]) -> tuple[Page, str]:
    latest_date = max(datetime.strptime(item.updated, "%B %d, %Y") for item in pages if item.kind == "article")
    latest_label = latest_date.strftime("%B %d, %Y").replace(" 0", " ")
    page = Page(
        "updates/index.html",
        "Publication Updates | Big Bud Man",
        "See newly published and materially reviewed Big Bud Man guides, gear resources, legal explainers, and collection updates in date order.",
        "Publication updates",
        "What changed.<br>And when.",
        "A dated, crawlable record of new and materially reviewed pages—without requiring an account, social feed, or JavaScript.",
        "",
        updated=latest_label,
        kind="website",
    )
    recent = sorted(
        (item for item in pages if item.kind == "article" and datetime.strptime(item.updated, "%B %d, %Y") >= datetime(2026, 9, 4)),
        key=lambda item: (datetime.strptime(item.updated, "%B %d, %Y"), clean_text(item.title)),
        reverse=True,
    )
    grouped: dict[str, list[Page]] = {}
    for item in recent:
        grouped.setdefault(item.updated, []).append(item)

    sections = []
    for date_label, items in grouped.items():
        entries = "".join(
            f'<li><a href="../{item.path[:-10]}"><b>{escape(clean_text(item.title).removesuffix(" | Big Bud Man"))}</b><span>{escape(item.description)}</span></a></li>'
            for item in sorted(items, key=lambda item: clean_text(item.title).lower())
        )
        sections.append(f'<section><h2>{escape(date_label)}</h2><ul class="update-list">{entries}</ul></section>')
    body = f'''<p class="update-line">Source-generated · Last refreshed {latest_label}</p><p>This record uses each page's editorial review date. Small formatting-only changes are excluded; new pages and material content reviews are included.</p><p><a class="inline-cta" href="../feed.xml">Subscribe with the Atom feed <span>→</span></a></p>{"".join(sections)}'''
    main = f'''<main id="main-content"><header class="standard-hero"><div class="container"><p class="eyebrow">PUBLICATION UPDATES</p><h1>{page.h1}</h1><p>{page.dek}</p></div></header><div class="container standard-shell"><article class="prose prose--standard">{body}</article></div></main>'''
    return page, layout(page, main, [("Updates", None)])


def render_thanks() -> tuple[Page,str]:
    page=Page("thank-you/index.html","Message Received | Big Bud Man","Your Big Bud Man contact or newsletter form has been submitted. Return to the guide library or continue reading practical cannabis education.","Thank you","Message received.","Your submission left this site through the configured form service.","",kind="website")
    p="../"
    main=f'''<main id="main-content" class="thanks-page"><div class="container"><div class="thanks-mark">{icon('check')}</div><p class="eyebrow">FORM SUBMITTED</p><h1>MESSAGE RECEIVED.</h1><p>If this is the first submission after launch, the recipient inbox may need to approve FormSubmit’s activation email before delivery begins.</p><div class="hero-actions"><a class="button button--primary" href="{p}guides/">Browse guides</a><a class="button button--outline" href="{p}">Return home</a></div></div></main>'''
    return page, layout(page, main)


def render_404() -> tuple[Page,str]:
    page=Page("404.html","Page Not Found | Big Bud Man","The requested Big Bud Man page could not be found. Search the cannabis guide library or return to the home page.","Not found","That page wandered off.","Use search or head back to a page that exists.","",updated="November 13, 2026",kind="website")
    main=f'''<main id="main-content" class="not-found"><div class="container"><p class="eyebrow">ERROR 404</p><div class="error-code">4<img src="/assets/images/logo-mark.svg" alt="">4</div><h1>THAT PAGE WANDERED OFF.</h1><p>The URL may be old, mistyped, or too high to find its way home.</p><div class="hero-actions"><a class="button button--primary" href="/">Return home</a><button class="button button--outline" type="button" data-search-open>Search the library</button></div></div></main>'''
    return page, layout(page, main)


def write_page(page: Page, html: str) -> None:
    write_text(OUT, page.path, optimize_images(OUT, page.path, html))


def write_content_inventory(pages: list[Page]) -> None:
    """Publish canonical coverage, dates, angles, and main-content link paths."""
    canonical_pages = {canonical(page.path): page for page in pages}
    outgoing: dict[str, list[str]] = {}
    incoming: dict[str, set[str]] = {url: set() for url in canonical_pages}
    for source_url, page in canonical_pages.items():
        markup = (OUT / page.path).read_text(encoding="utf-8")
        main_match = re.search(r"<main\b[^>]*>(.*?)</main>", markup, re.I | re.S)
        main_markup = main_match.group(1) if main_match else ""
        targets: set[str] = set()
        for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', main_markup, re.I):
            resolved = urlsplit(urljoin(source_url, href))
            if resolved.scheme not in {"http", "https"} or resolved.netloc != "bigbudman.com":
                continue
            target = f"https://bigbudman.com{resolved.path or '/'}"
            if target in canonical_pages and target != source_url:
                targets.add(target)
                incoming[target].add(source_url)
        outgoing[source_url] = sorted(targets)
    records = []
    for url, page in sorted(canonical_pages.items()):
        route = urlsplit(url).path.strip("/")
        department = route.split("/", 1)[0] if route else "home"
        records.append({
            "url": url,
            "slug": route or "/",
            "title": clean_text(page.title).removesuffix(" | Big Bud Man"),
            "topic": clean_text(page.category),
            "core_angle": clean_text(page.description),
            "department": department,
            "published": datetime.strptime(page.published, "%B %d, %Y").strftime("%Y-%m-%d"),
            "updated": datetime.strptime(page.updated, "%B %d, %Y").strftime("%Y-%m-%d"),
            "contextual_inlinks": sorted(incoming[url]),
            "contextual_outlinks": outgoing[url],
        })
    payload = {
        "generated": DEC10_PUBLICATION_MANIFEST["publication_date"],
        "scope": "Every indexable canonical BigBudMan.com page. Links are unique internal destinations inside main content; global header and footer navigation are excluded.",
        "page_count": len(records),
        "pages": records,
    }
    write_text(OUT, "content-inventory.json", json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def bundle_stylesheets(output_root: Path) -> None:
    """Ship one CSS request and remain safe to rerun on an existing bundle."""
    css_dir = output_root / "assets" / "css"
    entry = css_dir / "styles.css"
    chunks = sorted(
        css_dir.glob("styles-*.css"),
        key=lambda path: int(path.stem.rsplit("-", 1)[-1]),
    )
    if not chunks:
        if entry.exists() and "@import" in entry.read_text(encoding="utf-8"):
            raise RuntimeError("styles.css imports chunks that are not available to bundle")
        return
    bundle = ["/* Production bundle generated from the maintained styles-*.css modules. */\n"]
    for chunk in chunks:
        bundle.append(f"\n/* {chunk.name} */\n")
        bundle.append(chunk.read_text(encoding="utf-8").rstrip() + "\n")
    entry.write_text("".join(bundle), encoding="utf-8")
    for chunk in chunks:
        chunk.unlink()


def build() -> None:
    if OUT.exists():
        rmtree(OUT)
    OUT.mkdir(parents=True)
    source_assets=SOURCE/"assets"
    if source_assets.exists():
        copytree(source_assets, OUT/"assets", dirs_exist_ok=True)
        # The stash-jar planner ships with the October 21 interaction and
        # age-gate accessibility work. Give that page a versioned bundle so a
        # previously cached app.js cannot leave the new controls inert during
        # the normal GitHub Pages/CDN cache window.
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261021.js")
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261022.js")
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261102.js")
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261110.js")
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261111.js")
        copy2(source_assets/"js/app.js", OUT/"assets/js/app-20261129.js")
    write_svg_assets(OUT)
    bundle_stylesheets(OUT)

    pages: list[Page] = []
    page, html = render_home()
    html = html.replace("assets/js/app.js", "assets/js/app-20261110.js")
    write_page(page,html); pages.append(page)

    for data in GUIDE_PAGES + STRAIN_PAGES + OTHER_ARTICLES:
        page=make_page(data)
        label=page.h1.replace("<br>"," ").replace(".","").strip()
        sections=data["sections"]
        if page.path == "legal/new-york/index.html":
            ny=next(item for item in STATE_LAWS if item["code"] == "NY")
            sections=list(sections)
            sections.insert(-1, ("purchase-access", "What you need to buy legally", render_purchase_access(ny)))
            sections.insert(-1, ("direction", "Six-month legal direction", render_policy_pulse(ny)))
        html=render_article(page,data["takeaways"],sections,data["related"],crumb_for(page.path,label),data.get("notice",""))
        if page.path == "gear/cannabis-stash-jar-buying-guide/index.html":
            html = html.replace("assets/js/app.js", "assets/js/app-20261021.js")
        if page.path == "guides/cannabis-dispensary-loyalty-rewards-value-privacy-guide/index.html":
            html = html.replace("assets/js/app.js", "assets/js/app-20261022.js")
        if page.path == "guides/cannabis-product-price-label-comparison-calculator/index.html":
            html = html.replace("assets/js/app.js", "assets/js/app-20261102.js")
        write_page(page,html); pages.append(page)

    for data in STANDARD_PAGES:
        page=make_page(data,kind="website")
        label=page.h1.replace("<br>"," ").replace(".","").strip()
        html=render_standard(page,data["body"],crumb_for(page.path,label))
        write_page(page,html); pages.append(page)

    # New York keeps its deeper editorial page; the other 49 state summaries
    # complete the national library without creating a duplicate route.
    for item in STATE_LAWS:
        if item["code"] == "NY":
            continue
        page,html=render_state_page(item); write_page(page,html); pages.append(page)

    for renderer in (render_guides_hub,render_strains_hub,render_gear_hub,render_legal_hub,render_contact,render_thanks,render_404):
        page,html=renderer(); write_page(page,html); pages.append(page)

    page, html = render_updates(pages)
    write_page(page, html)
    pages.append(page)

    page, html = render_site_index(pages)
    html = html.replace("assets/js/app-20261129.js", "assets/js/app-20261129.js")
    write_page(page, html)
    pages.append(page)

    write_text(OUT,"CNAME","bigbudman.com\n")
    write_text(OUT,".nojekyll","\n")
    write_text(OUT,"robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\nSitemap: {DOMAIN}/sitemap-index.xml\n# Human-readable index: {DOMAIN}/site-index/\n# Machine-readable coverage: {DOMAIN}/content-inventory.json\n# Release source ledger: {DOMAIN}/release-source-ledger.json\n# Discovery diagnostic: {DOMAIN}/discovery-status.json\n# Publication updates: {DOMAIN}/updates/\n")
    manifest={"name":"Big Bud Man","short_name":"Big Bud Man","start_url":"/","display":"standalone","background_color":"#101712","theme_color":"#101712","icons":[{"src":"/assets/images/favicon.svg","sizes":"any","type":"image/svg+xml"}]}
    write_text(OUT,"site.webmanifest",json.dumps(manifest,indent=2)+"\n")
    publication_manifest={
        "publication_date":"2026-11-12",
        "page_count":3,
        "pages":[
            {"title":"Cherry Blonde CBD Hemp Field Note","url":"https://bigbudman.com/strains/cherry-blonde-cbd/","department":"strains","portfolio_label":"Authority-expansion","search_intent":"verify a named CBD-hemp cultivar through breeder attribution, independent trial identity, name-collision checks, finished-lot evidence, and current legal boundaries"},
            {"title":"Cannabis and Sleep Apnea Evidence and Safety Guide","url":"https://bigbudman.com/guides/cannabis-sleep-apnea-osa-evidence-safety-guide/","department":"guides","portfolio_label":"Authority-expansion","search_intent":"separate perceived sleep and sedation from measured airway, oxygen, treatment, next-day function, and clinician decisions"},
            {"title":"Home-Grow Dehumidifier Buying Guide","url":"https://bigbudman.com/gear/home-grow-dehumidifier-buying-guide/","department":"gear","portfolio_label":"Exploration","search_intent":"compare exact dehumidifiers by measured moisture load, rated conditions, efficiency, drainage, heat, electrical fit, recalls, return testing, and first-year cost"},
        ],
        "monetization":{"affiliate_links_added":0,"reason":"No approved affiliate program or tracking ID is configured in the repository. The conversion improvement is a product-neutral dehumidifier decision and acceptance-test system covering measured moisture load, capacity conditions, efficiency, drainage, operating range, electrical fit, recalls, returns, and first-year cost. No merchant, model, live price, discount, ranking, availability claim, fabricated test, product image, paid placement, or generic product link was added; correcting the moisture source, using supported existing equipment, or buying nothing remains a valid outcome."},
        "image_qa":{"editorial_placements":0,"affiliate_or_product_images":0,"note":"The three new pages and Arkansas supporting expansion use original text, evidence tables, checklists, and existing brand interface assets. The Cherry Blonde page explicitly withholds a cultivar photo because no exact licensed image was verified. No patient, cannabis product, PAP device, dehumidifier, merchant, affiliate, stock image, product photo, or generated image was added or changed, so there is no exact-product mismatch or new licensing issue."},
        "search_console":{"report_date":"2026-11-11","decision":"The October 12–November 8 report is one day old and valid: 815 impressions, three clicks, 0.368% CTR, and average position 24.093. The Arkansas legal page had six impressions, one click, 16.7% CTR, and average position 9.667—the only page-level signal with more than a token sample in the target 4–20 band—so the analytics-led action preserves that established URL and adds current patient, renewal, caregiver, visiting-patient, dispensary, and primary-source workflows rather than creating a cannibalizing page. ‘510 vs disposable’ had two impressions at position 12 but already maps to an existing page; Delaware had two impressions and one click; Blue Dream had 33 impressions near position 48; single-impression legal and health rows were too weak. Those signals were deliberately ignored as duplicative, tiny, or out of range. None of the three new pages is presented as primarily Data-led."},
        "authority":{"action":"Published two citation-worthy evidence assets: a sleep-apnea outcome translator with a study-transfer screen and clinician handoff, and a Cherry Blonde CBD field note that separates a commercial breeder record from an independent University of Vermont trial and the finished-lot evidence chain. Reciprocal links strengthen the sleep, next-day impairment, CBD-hemp, CoA, product-complaint, and named-cultivar clusters. The Arkansas page also adds a primary-source role map. No speculative outreach target was logged and no outreach was sent."},
        "freshness_surfaces":{
            "https://bigbudman.com/legal/":"2026-11-12",
            "https://bigbudman.com/legal/arkansas/":"2026-11-12",
            "https://bigbudman.com/strains/":"2026-12-06",
            "https://bigbudman.com/strains/cherry-blonde-cbd/":"2026-11-12",
            "https://bigbudman.com/strains/cherry-wine/":"2026-11-12",
            "https://bigbudman.com/guides/cbd-hemp-flower-label-legal-guide/":"2026-11-12",
            "https://bigbudman.com/guides/cannabis-certificate-of-analysis-coa-guide/":"2026-11-12",
            "https://bigbudman.com/guides/":"2026-11-12",
            "https://bigbudman.com/guides/cannabis-sleep-apnea-osa-evidence-safety-guide/":"2026-11-12",
            "https://bigbudman.com/guides/cannabis-cbd-and-sleep/":"2026-11-12",
            "https://bigbudman.com/guides/cannabis-next-day-impairment-evidence-guide/":"2026-11-12",
            "https://bigbudman.com/guides/how-to-talk-to-doctor-about-cannabis/":"2026-11-12",
            "https://bigbudman.com/gear/":"2026-11-12",
            "https://bigbudman.com/gear/home-grow-dehumidifier-buying-guide/":"2026-11-12",
            "https://bigbudman.com/gear/home-grow-ventilation-fan-buying-guide/":"2026-11-12",
            "https://bigbudman.com/gear/home-grow-temperature-humidity-monitor-buying-guide/":"2026-11-12",
            "https://bigbudman.com/gear/cannabis-gear-comparison-worksheet/":"2026-11-12",
            "https://bigbudman.com/updates/":"2026-11-12",
            "https://bigbudman.com/site-index/":"2026-11-12"
        },
        "surfaces":["Cherry Blonde breeder-versus-trial evidence map, name-collision table, finished-lot chain, and source boundaries","Cherry Wine, CBD-hemp, CoA, and product-complaint reciprocal links","Arkansas patient, renewal, caregiver, visiting-patient, dispensary, and primary-source workflow","sleep-apnea outcome matrix, study-transfer screen, clinician handoff, conservative next-day gate, and official clinical sources","sleep, next-day impairment, and clinician-conversation reciprocal links","dehumidifier moisture-job map, exact-model comparison, drainage plan, cost scenario, return-window acceptance test, and official efficiency and recall sources","ventilation, temperature-humidity monitoring, and gear-comparison reciprocal links","strain, legal, guide, and gear hubs","publication updates","complete site index","Atom feed","search index","canonical and legacy XML sitemap surfaces","robots sitemap declaration","checksum-verified source archive and publication gates"],
    }
    publication_manifest = NOV13_PUBLICATION_MANIFEST
    publication_manifest = NOV14_PUBLICATION_MANIFEST
    publication_manifest = NOV14_BATCH_PUBLICATION_MANIFEST
    publication_manifest = NOV15_PUBLICATION_MANIFEST
    publication_manifest = NOV16_PUBLICATION_MANIFEST
    publication_manifest = NOV17_PUBLICATION_MANIFEST
    publication_manifest = NOV18_PUBLICATION_MANIFEST
    publication_manifest = NOV19_PUBLICATION_MANIFEST
    publication_manifest = NOV20_PUBLICATION_MANIFEST
    publication_manifest = NOV21_PUBLICATION_MANIFEST
    publication_manifest = NOV22_PUBLICATION_MANIFEST
    publication_manifest = NOV23_PUBLICATION_MANIFEST
    publication_manifest = NOV24_PUBLICATION_MANIFEST
    publication_manifest = NOV25_PUBLICATION_MANIFEST
    publication_manifest = NOV26_PUBLICATION_MANIFEST
    publication_manifest = NOV27_PUBLICATION_MANIFEST
    publication_manifest = NOV28_PUBLICATION_MANIFEST
    publication_manifest = NOV29_PUBLICATION_MANIFEST
    publication_manifest = NOV30_PUBLICATION_MANIFEST
    publication_manifest = DEC1_PUBLICATION_MANIFEST
    publication_manifest = DEC2_PUBLICATION_MANIFEST
    publication_manifest = DEC3_PUBLICATION_MANIFEST
    publication_manifest = DEC4_PUBLICATION_MANIFEST
    publication_manifest = DEC5_PUBLICATION_MANIFEST
    publication_manifest = DEC6_PUBLICATION_MANIFEST
    publication_manifest = DEC7_PUBLICATION_MANIFEST
    publication_manifest = DEC8_PUBLICATION_MANIFEST
    publication_manifest = DEC9_PUBLICATION_MANIFEST
    publication_manifest = DEC10_PUBLICATION_MANIFEST
    publication_manifest = DEC13_PUBLICATION_MANIFEST
    publication_manifest = DEC14_PUBLICATION_MANIFEST
    publication_manifest = DEC15_PUBLICATION_MANIFEST
    publication_manifest = DEC16_PUBLICATION_MANIFEST
    publication_manifest = DEC17_PUBLICATION_MANIFEST
    publication_manifest = DEC18_PUBLICATION_MANIFEST
    write_text(OUT,"publication-manifest.json",json.dumps(publication_manifest,indent=2)+"\n")
    write_text(OUT,"release-source-ledger.json",json.dumps(DEC18_RELEASE_SOURCE_LEDGER,indent=2)+"\n")
    indexable=[p for p in pages if p.path not in {"404.html","thank-you/index.html"}]
    write_content_inventory(indexable)
    strain_aliases = {
        f"strains/{strain['slug']}/index.html": " ".join(strain.get("aliases", []))
        for strain in STRAINS
    }
    editorial_keywords = {
        data["path"]: data.get("keywords", "")
        for data in GUIDE_PAGES + STRAIN_PAGES + OTHER_ARTICLES + STANDARD_PAGES
    }
    search_entries = [{
        "title": clean_text(page.title).removesuffix(" | Big Bud Man"),
        "description": clean_text(page.description),
        "category": clean_text(page.category),
        "keywords": " ".join(filter(None, (strain_aliases.get(page.path, ""), editorial_keywords.get(page.path, "")))),
        "url": "/" if page.path == "index.html" else f"/{page.path[:-10]}" if page.path.endswith("/index.html") else f"/{page.path}",
        "updated": datetime.strptime(page.updated, "%B %d, %Y").strftime("%Y-%m-%d"),
        "updatedLabel": page.updated,
    } for page in indexable]
    search_payload = f"window.BBM_SEARCH_INDEX = {json.dumps(search_entries, ensure_ascii=False, separators=(',', ':'))};\n"
    write_text(OUT,"assets/js/search-index.js",search_payload)
    sitemap='''<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'''+"".join(f"  <url><loc>{canonical(p.path)}</loc><lastmod>{datetime.strptime(p.updated, '%B %d, %Y').strftime('%Y-%m-%d')}</lastmod></url>\n" for p in sorted(indexable,key=lambda x:x.path))+"</urlset>\n"
    write_text(OUT,"sitemap.xml",sitemap)
    sitemap_index=f'''<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <sitemap><loc>{DOMAIN}/sitemap.xml</loc><lastmod>{DEC18_PUBLICATION_MANIFEST["publication_date"]}</lastmod></sitemap>\n</sitemapindex>\n'''
    write_text(OUT,"sitemap-index.xml",sitemap_index)
    # Search Console still lists the site's former WordPress sitemap endpoint.
    # GitHub Pages serves this static XML payload at that exact path (the query
    # string does not change the file lookup), so a future recrawl can recover
    # without weakening the canonical sitemap or robots.txt discovery path.
    write_text(OUT,"index.php",sitemap)
    sitemap_xsl='''<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9">
<xsl:output method="html" encoding="UTF-8"/>
<xsl:template match="/"><html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><title>Big Bud Man XML Sitemap</title><style>body{margin:0;background:#101712;color:#eef5ef;font:16px/1.55 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:3rem 1rem}a{color:#a6e575}h1{font-size:clamp(2rem,6vw,4rem);line-height:1}p{max-width:70ch}.meta{color:#b7c5ba}table{width:100%;border-collapse:collapse;background:#18231b}th,td{padding:.75rem;text-align:left;border-bottom:1px solid #38513f}th{background:#223129}@media(max-width:650px){table,thead,tbody,tr,th,td{display:block}thead{position:absolute;left:-9999px}tr{padding:.75rem;border-bottom:1px solid #38513f}td{border:0;padding:.25rem}td:last-child:before{content:'Reviewed: ';font-weight:700}}@media(forced-colors:active){a{color:LinkText}}</style></head><body><main><p class="meta">BIG BUD MAN · CANONICAL DISCOVERY FILE</p><h1>XML sitemap</h1><p>This human-readable view contains the same URL and last-modified records search crawlers receive. It does not prove crawl or index status. See the <a href="/discovery-status.json">discovery diagnostic</a> or <a href="/site-index/">complete site index</a>.</p><p><b><xsl:value-of select="count(s:urlset/s:url)"/></b> canonical URLs</p><table><thead><tr><th>Canonical URL</th><th>Last material review</th></tr></thead><tbody><xsl:for-each select="s:urlset/s:url"><tr><td><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></td><td><xsl:value-of select="s:lastmod"/></td></tr></xsl:for-each></tbody></table></main></body></html></xsl:template>
</xsl:stylesheet>
'''
    write_text(OUT,"sitemap.xsl",sitemap_xsl)
    discovery_status={
        "generated": DEC18_PUBLICATION_MANIFEST["publication_date"],
        "canonical_sitemap": f"{DOMAIN}/sitemap.xml",
        "sitemap_index": f"{DOMAIN}/sitemap-index.xml",
        "canonical_url_count": len(indexable),
        "sitemap_sha256": hashlib.sha256(sitemap.encode("utf-8")).hexdigest(),
        "sitemap_index_sha256": hashlib.sha256(sitemap_index.encode("utf-8")).hexdigest(),
        "legacy_sitemap_sha256": hashlib.sha256(sitemap.encode("utf-8")).hexdigest(),
        "search_index_url_count": len(search_entries),
        "search_index_sha256": hashlib.sha256(search_payload.encode("utf-8")).hexdigest(),
        "content_inventory_url_count": len(indexable),
        "content_inventory_sha256": hashlib.sha256((OUT / "content-inventory.json").read_bytes()).hexdigest(),
        "robots": f"{DOMAIN}/robots.txt",
        "robots_sitemap_declarations": [f"Sitemap: {DOMAIN}/sitemap.xml", f"Sitemap: {DOMAIN}/sitemap-index.xml"],
        "human_index": f"{DOMAIN}/site-index/",
        "content_inventory": f"{DOMAIN}/content-inventory.json",
        "release_source_ledger": f"{DOMAIN}/release-source-ledger.json",
        "release_source_ledger_sha256": hashlib.sha256((OUT / "release-source-ledger.json").read_bytes()).hexdigest(),
        "atom_feed": f"{DOMAIN}/feed.xml",
        "legacy_compatibility_endpoint": f"{DOMAIN}/index.php?xml_sitemap=params=",
        "legacy_payload_matches_canonical": True,
        "scope_note": "This publication diagnostic verifies generated discovery surfaces and byte-level synchronization across the canonical sitemap, sitemap index, legacy sitemap payload, search index, and content inventory; it cannot report or change a search engine account's submission, crawl, index, or ranking state.",
        "search_console_state": "The December 16 analytics export lists the legacy WordPress-style submission with two errors and last download in 2025, and the canonical sitemap submission with one error and pending status since 2023. This build verifies current canonical, index and legacy payload parity but cannot alter the Search Console account; a verified user should remove the obsolete legacy submission and resubmit or inspect the canonical sitemap.",
        "legacy_endpoint_note": "The legacy WordPress-style route carries the canonical XML bytes for compatibility. Its live Content-Type is host-controlled and does not replace the canonical /sitemap.xml endpoint declared in robots.txt."
    }
    write_text(OUT,"discovery-status.json",json.dumps(discovery_status,indent=2)+"\n")
    feed_items = sorted(
        (p for p in pages if p.kind == "article"),
        key=lambda p: (datetime.strptime(p.updated, "%B %d, %Y"), clean_text(p.title)),
        reverse=True,
    )[:30]
    feed_entries = "".join(
        f'''  <entry>\n    <title>{escape(clean_text(p.title).removesuffix(" | Big Bud Man"))}</title>\n    <id>{canonical(p.path)}</id>\n    <link href="{canonical(p.path)}"/>\n    <updated>{datetime.strptime(p.updated, "%B %d, %Y").strftime("%Y-%m-%dT00:00:00Z")}</updated>\n    <published>{datetime.strptime(p.published, "%B %d, %Y").strftime("%Y-%m-%dT00:00:00Z")}</published>\n    <summary>{escape(p.description)}</summary>\n  </entry>\n'''
        for p in feed_items
    )
    feed_updated = max(datetime.strptime(p.updated, "%B %d, %Y") for p in feed_items).strftime("%Y-%m-%dT00:00:00Z")
    atom = f'''<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n  <title>Big Bud Man updates</title>\n  <id>{DOMAIN}/</id>\n  <link href="{DOMAIN}/feed.xml" rel="self"/>\n  <link href="{DOMAIN}/"/>\n  <updated>{feed_updated}</updated>\n  <author><name>Big Bud Man Editorial Team</name><uri>{DOMAIN}/about/</uri></author>\n  <subtitle>New and materially reviewed cannabis guides, gear resources, and legal explainers.</subtitle>\n{feed_entries}</feed>\n'''
    write_text(OUT,"feed.xml",atom)
    print(f"Built {len(pages)} HTML pages in {OUT}")


def canonical(path: str) -> str:
    if path=="index.html": return f"{DOMAIN}/"
    if path.endswith("/index.html"): return f"{DOMAIN}/{path[:-10]}"
    return f"{DOMAIN}/{path}"


if __name__ == "__main__":
    build()
