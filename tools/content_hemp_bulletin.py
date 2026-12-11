"""Dated federal hemp legal bulletin and cross-publication corrections."""
from copy import deepcopy
from datetime import datetime
import re
from content_guides import table

DATE = "December 10, 2026"
ISO = "2026-12-10"
PATH = "legal/federal-hemp-cannabinoid-ban-december-2026/index.html"
ROUTE = "legal/federal-hemp-cannabinoid-ban-december-2026/"
URL = "https://bigbudman.com/" + ROUTE
LAW = "https://www.govinfo.gov/content/pkg/PLAW-119publ37/html/PLAW-119publ37.htm"
DELAY = "https://www.govinfo.gov/content/pkg/PLAW-119publ103/pdf/PLAW-119publ103.pdf"
CRS = "https://www.everycrsreport.com/files/2026-09-28_IF13136_aa36fad7d69289127cbbbafef54e2aede431b2c4.html"
FDA = "https://www.fda.gov/news-events/public-health-focus/fda-regulation-cannabis-and-cannabis-derived-products-including-cannabidiol-cbd"
NY = "https://cannabis.ny.gov/cannabinoid-hemp"
NEWS = "https://www.cannabisbusinesstimes.com/hemp/news/16580864/house-passes-funding-bill-omits-hemp-product-rescue-plan-senate-could-follow"
SOURCES = [(LAW, "Public Law 119-37, Division B §781", "Enacted definition, exclusions, product and packaging scope"), (DELAY, "Public Law 119-103, §2019", "Split implementation and December 11 deadline"), (CRS, "Congressional Research Service IF13136 · September 28, 2026", "Independent legislative analysis and policy context"), (FDA, "FDA: Cannabis-derived products", "Separate federal food, drug and supplement requirements"), (NY, "New York OCM: Cannabinoid Hemp", "State program and specific federal deadline warning"), (NEWS, "Cannabis Business Times · December 9, 2026", "Recent reporting on the funding bill, not enacted statutory authority")]
def links(items):
    return '<div class="official-links">' + ''.join(f'<a href="{url}" rel="noopener"><b>{label}</b><span>{role} ↗</span></a>' for url,label,role in items) + '</div>'

BASE = """<p><b>Federal hemp update · December 10, 2026:</b> Under Public Law 119-37 §781 and Public Law 119-103 §2019, products containing cannabinoids the plant cannot naturally produce lost federal hemp classification on November 12. The remaining exclusions and changes are scheduled for December 11, 2026. The general definition changes to 0.3% total THC (including THCA) by dry weight; final cannabinoid products with more than 0.4 mg combined total THC and other HHS-determined THC-like cannabinoids per retail container are excluded, as are specified cannabinoids manufactured outside the plant. The old delta-9-only percentage is not a sufficient test.</p><p>State cannabis program status is separate from federal hemp classification. A state permit, hemp label, historical crop test or seller claim does not establish federal compliance. <a href="../../legal/federal-hemp-cannabinoid-ban-december-2026/">Read the full federal law update and timeline.</a> This is a dated federal review, not legal advice or a fresh verification of every state rule.</p>"""
def section(extra=""):
    return ("federal-hemp-december-2026", "Federal hemp law: December 11, 2026", BASE+extra+links(SOURCES[:2]))

NY_NOTE = '<p>New York OCM separately regulates cannabinoid hemp and warns of the December 11 federal change. Its adult-use and medical cannabis programs are distinct state systems; the federal hemp amendment does not repeal the MRTA. State hemp authorization is not a federal exemption. <a href="'+NY+'" rel="noopener">Current OCM cannabinoid hemp guidance.</a></p>'

BULLETIN = {
"path": PATH, "title": "Federal Hemp Ban: December 11, 2026 | Big Bud Man",
"description": "December 11 federal hemp restrictions: THC gummies, drinks, THCA, delta-8, CBD, industrial hemp, state law and primary sources.",
"category": "Federal hemp law and cannabinoid restrictions", "h1": "The federal hemp rules change December 11.",
"dek": "A dated, source-linked explanation of the two-stage federal hemp definition change, what products are affected, and what remains a state-law question.",
"keywords": "December 11 2026 cannabinoid ban hemp ban delta-8 delta-9 THCA CBD HHC THC-O THC beverage 0.4 mg federal law Congress",
"updated": DATE, "published": DATE, "read_time": "10 min read",
"takeaways": [
"December 11 is the scheduled start of most amended federal hemp restrictions; the non-naturally-occurring cannabinoid exclusion already began November 12.",
"The 0.4 mg limit concerns the combined amount in a finished retail container, not a serving or a percentage.",
"Federal hemp classification, state marijuana licensing, FDA requirements and federal controlled-substance rules are separate questions."
],
"sections": [
("status","What is happening—and when", """<p>As of the December 10 review, the operative enacted extension sets December 11, 2026 for the outstanding provisions. We found no later enacted extension in the records and recent reporting reviewed. A December 9 report states that the House passed a funding measure without a new hemp delay; that is context, not proof of final enactment. Check the latest public laws and regulator notices before relying on this date.</p>"""+table(["Date","Legal event"],[
["2018","The Farm Bill established the federal hemp carve-out using a delta-9 THC concentration standard."],
["November 12, 2025","P.L. 119-37 signed; Division B §781 rewrites the definition in 7 U.S.C. §1639o."],
["September 2, 2026","P.L. 119-103 §2019 delays most changes until December 11."],
["November 12, 2026","Intermediate and finished products with cannabinoids not naturally producible by cannabis are excluded from hemp."],
["December 11, 2026","Remaining §781 changes scheduled to apply unless Congress changes the law."]
])),
("definition","The new definition: five distinct questions", """<p>The law does not simply ban one chemical or every hemp plant. It changes the federal hemp definition and adds exclusions. Under the Controlled Substances Act, products outside the hemp carve-out may be regulated as marijuana or THC; product identity and applicable scheduling matter. The amendment is not a blanket repeal of state cannabis laws.</p>"""+table(["Question","Scheduled federal rule"],[
["Plant and derivatives","No more than 0.3% total tetrahydrocannabinols on a dry-weight basis, expressly including THCA."],
["Viable seed","Seeds originating from plants exceeding the total-THC threshold are excluded."],
["Origin and manufacture","Intermediate and final cannabinoid products with substances not naturally producible by cannabis, or naturally possible cannabinoids synthesized or manufactured outside the plant, are excluded."],
["Intermediate product","Excluded if the combined THC/THCA and other HHS-determined THC-like cannabinoid concentration exceeds 0.3%."],
["Final cannabinoid product","Excluded above 0.4 mg combined total THC/THCA and other HHS-determined THC-like cannabinoids in the container."]
])+"""<p>The statute calls for federal identification of naturally occurring cannabinoids, THC-class compounds and other THC-like substances, including those marketed for similar effects. Do not treat an informal list of cannabinoid names as a definitive HHS determination. The new product definition includes forms intended for people or animals, through ingestion, inhalation, topical application or other means; FDA-approved drugs are specifically excluded from that product definition.</p>"""),
("container","Why 0.4 mg per container changes the market", """<p>For a final cannabinoid product, the statute uses the innermost retail packaging touching the product, not a serving size or a bulk shipping carton. The federal ceiling is tiny compared with ordinary intoxicating product packages. These examples show the scale of the change; they are not product, dosing, manufacturing or packaging instructions.</p>"""+table(["Illustrative package","Amount of THC","Comparison with 0.4 mg"],[
["Low-dose THC beverage","2.5 mg","6.25 times"],
["THC beverage","5 mg","12.5 times"],
["One THC gummy","10 mg","25 times"],
["Package containing 100 mg THC","100 mg","250 times"]
])+"""<p>A product may meet the amount limit but fail another exclusion, state restriction or FDA requirement. Conversely, a historical agricultural test cannot certify a finished retail product. The rule applies across formats, not just foods or beverages.</p>"""),
("products","Which products are affected?", table(["Category","Federal hemp outlook under the new definition"],[
["Delta-8 / delta-10 THC","Common manufactured products and intoxicating finished products are expected to fall outside hemp; assess the substance, origin and amount."],
["Delta-9 THC gummies, drinks, vapes","Typical intoxicating retail packages exceed the finished-product limit."],
["THCA flower","High-THCA flower generally fails the new total-THC definition; delta-9-only labels do not resolve legality."],
["THC-O, HHC and similar products","Products containing non-naturally-producible or externally manufactured cannabinoids face origin-based exclusion; exact identities and the HHS determination matter."],
["Full-spectrum CBD","May contain enough trace THC across the entire container to exceed the federal limit, even without intoxication."],
["Broad-spectrum CBD / CBD isolate","Not automatically banned or legal; composition, production method and all other rules still matter."],
["CBG, CBDA, CBN, THCV","No categorical permission based on name; origin, combined amounts, HHS determinations and applicable product rules control."],
["Industrial hemp","Qualifying fiber, stalk, grain, seed-derived non-cannabinoid uses and specified research uses remain within the definition."],
["FDA-approved drugs","The statutory cannabinoid-product definition excludes qualifying FDA-approved drugs; separate drug laws apply."]
])+"""<p>Hemp seed oil and CBD oil are not interchangeable categories. Industrial uses of seed and stalk are treated separately from products marketed for cannabinoid content. Topical or pet-product marketing is not a blanket exception. FDA also maintains separate rules on CBD and THC in food, dietary supplements and drugs, regardless of hemp status.</p>"""),
("states","State laws, dispensaries and New York", """<p>The change is federal. An adult-use state can authorize possession or sales under its own law without making the activity federally authorized. A state-only hemp rule does not override the federal threshold. It is also possible for states to impose stricter rules even on federally qualifying hemp. Marijuana scheduling and federal hemp classification are different legal questions.</p>"""+NY_NOTE+"""<p>Our <a href="../">50-state library</a> distinguishes state marijuana program status from this federal update. Older state-level review dates remain relevant: implementation can change individually, so consult the agency cited in each state article. No nationwide claim is made that any product is available or lawful in all states.</p>"""),
("next","What consumers, retailers and farmers should know", """<ul><li>Do not rely on a pre-December 11 legal statement, an online shipping offer or a marketing claim of federal legality.</li><li>Do not assume an older inventory purchase, state license or historical crop certificate grants federal exemption or a sell-through period.</li><li>Retailers and processors should obtain qualified legal guidance and current regulator instructions before distributing affected inventory.</li><li>Growers should consult USDA and their licensing authority regarding crop, seed and testing requirements. Industrial hemp remains a distinct statutory category.</li><li>Patients using a prescribed product should discuss any interruption with their prescriber; legal reclassification is not medical advice.</li><li>Keep existing products secured from children and pets; follow regulator or local waste guidance rather than assuming mail or interstate transport is lawful.</li></ul><p>Congress may still amend, delay or repeal §781. A proposed bill, press release or passed measure awaiting enactment does not itself change the operative law. This page records the enacted timeline verified December 10 and will need rechecking after any new public law or agency announcement.</p>"""),
("sources","Sources and review scope", links(SOURCES)+f'<p class="micro">Sources reviewed {DATE}. Primary law controls; CRS and industry reporting supply context. This is general legal education, not individualized legal advice, a product approval, or a statement of enforcement priorities.</p>')
],
"related":[("legal/","ALL 50 STATES","State cannabis-law library"),("guides/delta-8-thc-label-safety-guide/","DELTA-8","Delta-8 label and safety guide"),("guides/thca-vs-thc-cannabis-labels/","THCA","THCA versus THC labels"),("guides/full-spectrum-broad-spectrum-cbd-isolate/","CBD","Full spectrum, broad spectrum and isolate"),("legal/new-york/","NEW YORK","New York cannabis law")],
"notice": "Federal law review December 10, 2026. Scheduled effective date December 11; verify any later enactment."
}

# Match actual product/legal topics, not every incidental hemp reference.
GUIDE_SLUGS = {
"delta-8-thc-label-safety-guide","thca-vs-thc-cannabis-labels","cbd-hemp-flower-label-legal-guide","full-spectrum-broad-spectrum-cbd-isolate","hemp-seed-oil-vs-cbd-oil","cbda-on-cannabis-hemp-labels","cbg-dominant-cannabis-chemotype-guide","cbg-products-label-evidence-guide","cbn-products-label-evidence-guide","thcv-products-label-evidence-guide","cannabis-beverages-label-timing-buying-guide","cannabis-gummies-drinks-oils-capsules-comparison","cannabis-certificate-of-analysis-coa-guide","cannabis-potency-units-percent-mg-g-ml-serving-guide","cannabis-terms-label-lab-glossary","cannabis-claim-fact-check-worksheet","cannabis-strain-cultivar-chemotype-chemovar-lot-guide","read-a-label","cannabis-101","edibles","flower","vapes","cannabis-official-source-directory"
}
LEGAL_SLUGS = {"new-york","shop-legal","cannabis-federal-property-rules-guide","flying-with-cannabis-cbd-tsa-rules","mailing-cannabis-cbd-usps-rules","marijuana-rescheduling-status-november-2026","cannabis-federally-assisted-housing-guide"}
def applies(item):
    p=item["path"].split("/")
    if len(p)!=3: return False
    group,slug,_=p
    if group=="legal": return slug in LEGAL_SLUGS
    if group=="guides": return slug in GUIDE_SLUGS or slug.startswith("cbd-") or slug.startswith("cannabis-cbd-") or slug.startswith("new-york-cannabis-seed") or slug=="dot-cannabis-cbd-drug-testing-safety-sensitive-workers"
    if group=="strains":
        return bool(re.search(r'\bhemp\b|\bCBD[- ](?:dominant|rich|hemp)\b|\bCBG[- ]dominant\b', ' '.join([slug,item.get("category",""),item.get("description",""),item.get("dek","")]),re.I))
    return False

def amend(item):
    if not applies(item): return item
    item=deepcopy(item)
    slug=item["path"].split("/")[1]
    extra=""
    if slug=="new-york": extra=NY_NOTE
    elif slug=="delta-8-thc-label-safety-guide": extra="<p>Common commercial delta-8 manufactured from CBD is implicated by the outside-the-plant exclusion, independently of the finished-package THC limit. The older hemp-law debate does not establish lawful status on December 11.</p>"
    elif slug=="thca-vs-thc-cannabis-labels": extra="<p>The statutory test now explicitly includes THCA. Do not infer federal hemp status from a low delta-9 number or confuse historical production testing with finished-product classification.</p>"
    elif slug=="flying-with-cannabis-cbd-tsa-rules" or slug=="mailing-cannabis-cbd-usps-rules": extra="<p>Older TSA or USPS percentage-based guidance cannot override the new statutory definition; confirm the current agency rules for the exact activity. Do not infer transport permission from a hemp label.</p>"
    elif "cbd" in slug or "cbg" in slug or "cbn" in slug or "thcv" in slug or "cbda" in slug: extra="<p>Non-intoxicating or naturally occurring does not by itself establish federal hemp status. Trace THC across the entire finished container, cannabinoid origin and separate FDA/state restrictions remain material.</p>"
    elif item["path"].startswith("strains/"): extra="<p>The cultivar's historical agricultural or trial results are not evidence of current finished-product legality. Treat any earlier hemp classification as dated to its source and material.</p>"
    fixed=[]
    for sid,title,html in item["sections"]:
        html=html.replace("the statutory hemp definition changes on November 12, 2026", "the statutory hemp definition begins changing on November 12, 2026, with most remaining changes scheduled for December 11, 2026")
        html=html.replace("TSA's special instructions reference products that contain no more than the federal hemp threshold on a dry-weight basis or are approved by FDA.", "TSA's published special instructions historically referenced a dry-weight threshold or FDA approval; the revised federal hemp definition contains additional exclusions scheduled for December 11, 2026.")
        html=html.replace("The 2018 Farm Bill's hemp provisions did not remove FDA requirements.", "The 2018 Farm Bill's hemp provisions did not remove FDA requirements; the December 2026 amendments narrow hemp classification further.")
        fixed.append((sid,title,html))
    item["sections"]=[section(extra),*fixed]
    item["updated"]=max(item.get("updated", DATE), DATE, key=lambda d: datetime.strptime(d, "%B %d, %Y"))
    item["related"]=[(ROUTE,"FEDERAL HEMP UPDATE","December 11 federal restrictions and product outlook"),*item.get("related",[])]
    return item

def release(manifest,ledger):
    manifest=deepcopy(manifest); ledger=deepcopy(ledger)
    manifest["supplemental_legal_bulletin"]=URL
    manifest["pages"].append({"title":"Federal Hemp Cannabinoid Ban: December 11, 2026","url":URL,"department":"legal","portfolio_label":"Authority-expansion","search_intent":"verify effective dates, statutory thresholds, affected cannabinoid categories and federal/state legal distinction"})
    manifest["page_count"]=len(manifest["pages"])
    manifest["freshness_surfaces"].update({URL:ISO,"https://bigbudman.com/legal/":ISO,"https://bigbudman.com/":ISO,"https://bigbudman.com/legal/new-york/":ISO})
    manifest["surfaces"].append("Supplemental federal hemp bulletin, all 50 state pages, cannabinoid guides and discovery surfaces")
    ledger["entries"].append({"page":URL,"label":"Authority-expansion","reviewed":ISO,"official_sources":[{"url":u,"role":role} for u,_,role in SOURCES[:-1]]})
    return manifest,ledger
