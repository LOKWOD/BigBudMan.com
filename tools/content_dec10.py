"""December 10, 2026 editorial release."""

from copy import deepcopy

from content_guides import table
from content_oct22 import GUIDE_OVERRIDES as OCT22_GUIDE_OVERRIDES
from content_other import OTHER_ARTICLES


def page_from(collection: list[dict], path: str) -> dict:
    return deepcopy(next(item for item in collection if item["path"] == path))


# Data-led cluster reinforcement: preserve both established URLs and add a
# package-to-exit path rather than publishing a second disposal article.
VAPE_GUIDE = page_from(OCT22_GUIDE_OVERRIDES, "guides/vapes/index.html")
VAPE_GUIDE.update({
    "title": "Cannabis Vape Guide: Labels, Hardware & Exit | Big Bud Man",
    "description": "Identify a cannabis vape, oil, ingredients, lot, battery and charger; use stop-use, symptom, return and verified end-of-life decision paths.",
    "category": "Cannabis vape products, labels, hardware, health and lifecycle",
    "dek": "A vape decision is a chain: lawful product, oil and ingredients, exact lot, compatible hardware, charging, symptoms, remedy, and an end-of-life route. A small package can fail at any link.",
    "read_time": "20 min read",
    "updated": "December 10, 2026",
    "takeaways": [
        "Name the whole system: cartridge, disposable, pod, oil, battery, charger, seller, producer, lot, condition, support route, and jurisdiction are separate facts.",
        "Buy only through a lawful, verifiable channel. A familiar logo, QR code, social account, package style, or test-result screenshot does not establish a licensed source or authentic lot.",
        "A threaded fit is not a compatibility decision. Match cartridge dimensions and guidance, battery controls, output range, charger/input, instructions, and recall identity.",
        "Stop using a leaking, swollen, damaged, recalled, unusually hot, burnt-tasting, mismatched, or unexplained product. New or worsening breathing symptoms need prompt medical attention.",
        "Require the return, recall, damaged-device, cartridge-residue, battery, and local collection paths before checkout; unsupported disposal is part of the product burden.",
    ],
})
_vs = {key: (key, title, body) for key, title, body in VAPE_GUIDE["sections"]}
_vs["lifecycle"] = (
    "lifecycle", "Use the five-stop vape lifecycle map",
    table(["Decision stop", "Evidence to keep", "Route when the chain breaks"], [
        ["1 · Product identity", "Lawful seller · responsible business · exact name · format · lot · sealed package · receipt", "Do not use an untraceable, open, counterfeit-looking, or lot-mismatched product; preserve it for the retailer or regulator route"],
        ["2 · Oil and report", "Ingredients · cannabinoid basis · net contents · exact-lot report · sample and method limits", "A report can support listed analytes for its sample; it cannot authenticate unknown hardware or prove every aerosol constituent was tested"],
        ["3 · Hardware fit", "Cartridge/device model · connector · supported electrical range · airflow · controls · manual", "Physical fit without documented electrical and dimensional compatibility is a stop, not a trial"],
        ["4 · Power and condition", "Battery model · input · maker-specified charging path · lockout · serial/lot · inspection · recall result", "Heat, swelling, leakage, odor, noise, damage, wetness, or recall sends the device to the stop-use and remedy path"],
        ["5 · Remedy and exit", "Return deadline · warranty · recall instruction · residue route · battery/device destination · verified date", "Keep the item intact; separate emergency, return, recall, hazardous-waste, e-waste, and cartridge decisions"],
    ]) + '''<p>Use the <a href="../../gear/510-thread-vape-battery-safety/">510 battery system card</a> for reusable hardware and the <a href="../../gear/cannabis-vape-battery-cartridge-disposal-guide/">vape disposal call sheet</a> for the actual device in hand. If the seller cannot supply identity, manual, support, remedy, and exit evidence, a different lawful format or no purchase is a valid conclusion.</p>''',
)
_vs["handoff"] = (
    "handoff", "Keep one package-to-exit handoff card",
    '''<div class="note-template"><div><span>PRODUCT</span><i>Lawful seller · producer · exact name · form · lot · receipt · seal</i></div><div><span>OIL</span><i>Ingredients · THC/CBD basis · net contents · exact-lot report · unknowns</i></div><div><span>HARDWARE</span><i>Cartridge/pod/device model · connector · supported range · manual · revision</i></div><div><span>POWER</span><i>Battery model · input · cable/charger · controls · serial · recall result</i></div><div><span>CONDITION</span><i>Leak · heat · swelling · damage · odor/noise · wetness · date observed</i></div><div><span>RESPONSE</span><i>Stop-use sign · symptom · Poison Help/911/clinician route · case</i></div><div><span>REMEDY</span><i>Return deadline · warranty · recall instruction · seller/manufacturer contact</i></div><div><span>EXIT</span><i>Cartridge/residue route · battery/device program · acceptance verified · completion</i></div></div><p>The card is not proof that a vape is safe, authentic, compatible, lawful, nonimpairing, or accepted by a recycler. It prevents the exact identity from disappearing between a product, power, symptom, remedy, or waste decision.</p>''',
)
VAPE_GUIDE["sections"] = [_vs[k] for k in ("classify", "lifecycle", "source", "oil-label", "ingredients", "report-limits", "hardware", "stop", "symptoms", "record", "handoff", "storage-disposal", "sources")]


BATTERY_GUIDE = page_from(OTHER_ARTICLES, "gear/510-thread-vape-battery-safety/index.html")
BATTERY_GUIDE.update({
    "title": "510 Vape Battery Safety & System Guide | Big Bud Man",
    "description": "Match a 510 cartridge, battery, controls and charger; compare return, recall, service, total-cost and verified disposal paths before checkout.",
    "category": "510 vape battery compatibility, charging and lifecycle guide",
    "dek": "A 510 thread only describes a connector family. Build the exact cartridge–battery–charger–control–condition–remedy–exit record before treating physical fit as a supported system.",
    "read_time": "17 min read", "updated": "December 10, 2026",
    "takeaways": [
        "A threaded fit does not prove electrical, dimensional, airflow, voltage, control, or charger compatibility.",
        "Require an exact model, readable manual, supported input, lockout, warranty, recall route, replacement boundary, and end-of-life path before purchase.",
        "Use the battery maker's charging instructions; charge where you can see the device, away from combustible materials, and stop for damage or unusual heat.",
        "A clean return-window check can verify documented controls and ordinary condition without inhaling, heating oil, defeating a safety feature, or voiding the remedy.",
        "Stop using a battery that swells, leaks, changes shape or color, smells unusual, makes odd noises, becomes excessively hot, is damaged, wet, or recalled.",
    ],
})
_bs = {key: (key, title, body) for key, title, body in BATTERY_GUIDE["sections"]}
_bs["system-card"] = (
    "system-card", "Build the exact system card before checkout",
    table(["Field", "Evidence to record", "Reject or resolve"], [
        ["Cartridge", "Exact product and hardware maker · dimensions · connector · resistance or supported range if supplied · airflow needs", "No exact identity, damaged connector, leak, unsupported adapter, or seller-only compatibility claim"],
        ["Battery", "Maker · model/revision · output modes · control labels · lockout · automatic timeout", "No manual, unclear output, exposed cell, counterfeit warning, damage, or missing responsible business"],
        ["Charging", "Input marking · maker-specified cable/power source · indicator · temperature and supervision instructions", "Generic fast-charger promise, damaged port/cable, extension workaround, or incompatible input"],
        ["Remedy", "Return deadline · hygiene/opened-item terms · warranty · serial/lot · support route · recall result", "The compatibility check destroys return eligibility or there is no practical defect route"],
        ["Exit", "Cartridge/residue route · integrated or removable battery · normal/damaged destination · acceptance date", "The seller treats a recycling logo or generic battery box as a complete route"],
    ]) + '<p>Keep a photograph of the markings and package while the return path is open. Do not connect an unknown cartridge merely to discover what it is, and do not force a fit the makers do not document.</p>',
)
_bs["acceptance"] = (
    "acceptance", "Run a product-free return-window acceptance check",
    '''<ol class="numbered-list"><li><b>Match the shipment.</b><p>Confirm maker, model, revision, markings, supplied parts, manual, seals, damage, and seller listing against the order.</p></li><li><b>Read before powering.</b><p>Locate the exact input, indicator, lockout, controls, automatic behavior, temperature limits, warranty exclusions, and stop-use signs.</p></li><li><b>Check the recall identity.</b><p>Search the exact model and serial or date range through CPSC and the maker. A no-result search is not a lifetime safety guarantee.</p></li><li><b>Inspect without a cartridge.</b><p>Check threads, contact, housing, port, buttons, display, movement, residue, corrosion, smell, heat, swelling, and damage. Do not open the housing.</p></li><li><b>Verify documented charging.</b><p>Use only the maker-supported input and ordinary supervision. Stop for unusual heat, smell, noise, swelling, smoke, damage, or inconsistent indicators.</p></li><li><b>Test controls only as documented.</b><p>Confirm lockout and display/control behavior without attaching oil or defeating a feature. A dry control check does not certify output accuracy or cartridge compatibility.</p></li><li><b>Record the exit.</b><p>Save the return deadline, support case, warranty, recall route, and locally verified device destination before the packaging disappears.</p></li></ol><p><b>First-year system burden =</b> delivered battery + required charging parts + supported cartridge hardware + replacement parts + care + return/service shipping + verified end-of-life time and cost. Unknown life is not zero cost. Existing supported hardware, another lawful format, or no purchase remains valid.</p>''',
)
BATTERY_GUIDE["sections"] = [_bs[k] for k in ("compatibility", "record", "system-card", "formats", "buy", "acceptance", "charging", "daily", "stop", "storage", "oil", "faq", "sources")]


INFUSED_FOOD_GUIDE = {
    "path": "guides/homemade-cannabis-infused-food-storage-safety-checklist/index.html",
    "title": "Homemade Cannabis Edible Storage Checklist | Big Bud Man",
    "description": "Store homemade cannabis-infused food with a batch and allergen record, cold-chain decision, locked access, outage plan and poison handoff.",
    "category": "Homemade cannabis-infused food storage and household safety",
    "keywords": "homemade cannabis edible storage leftovers refrigerator freezer label lock child safety batch allergen food safety power outage",
    "h1": "Protect the food.<br>Protect the household.",
    "dek": "A homemade infused brownie, sauce, butter, meal, or beverage has two independent safety systems: ordinary food safety and controlled household access. Keep both attached to the exact batch without inventing potency or shelf life.",
    "read_time": "18 min read", "published": "December 10, 2026", "updated": "December 10, 2026",
    "notice": "General U.S. food-storage and household-safety education for lawful adults 21+—not a recipe, manufacturing instruction, dose, potency calculation, food-process validation, medical advice, or statement that home production, possession, sharing, transport, or labeling is lawful. Follow current state/local cannabis rules and exact food-safety guidance. Call 911 for severe breathing trouble, seizure, collapse, unresponsiveness, or another emergency; U.S. Poison Help is 1-800-222-1222.",
    "takeaways": [
        "Food safety and cannabis access are separate gates. Refrigeration does not make a batch child-resistant, and a lock does not make unsafe food safe.",
        "Preserve the batch date, exact ingredients and allergens, source cannabis identity, known label amounts, uncertainty, container, storage temperature, and owner.",
        "Do not claim an even cannabinoid distribution, per-piece amount, shelf life, or freezer stability unless a qualified process and valid measurement support it.",
        "Use official food-safety limits for the underlying food; an infused ingredient does not extend safe time or rescue temperature-abused food.",
        "Use a closed, plainly identified, locked container separate from ordinary food, and preserve the record for Poison Control or clinical handoff after exposure.",
    ],
    "sections": [
        ("two-gates", "Run two independent gates", table(["Gate", "Questions to answer", "What does not answer it"], [
            ["Food safety", "What ingredients and process? Perishable? When prepared? How cooled? Actual appliance temperature? Power interruption?", "Cannabis content, smell, mold-free appearance, a lock, or a guessed shelf life"],
            ["Cannabis identity", "What exact source product and lot? Known labeled cannabinoid basis? What remains unknown? Who owns the batch?", "Strain name, color, recipe math, a generic CoA, or one apparently mild serving"],
            ["Household access", "Who can reach it? Is the container locked, distinct, closed, and separate from ordinary food?", "A high shelf, freezer, warning sticker, or verbal rule alone"],
            ["Legal control", "Does current law allow production, possession, storage, transport, transfer, and location?", "A legal retail ingredient, another state's rule, or a website checklist"],
            ["Exposure response", "Is anyone symptomatic or unexpectedly exposed? Are the package, record, timeline, and remaining amount preserved?", "Waiting for certainty, inducing vomiting, a home remedy, or driving an impaired person"],
        ])),
        ("batch-record", "Create the batch identity before storage", '''<div class="note-template"><div><span>BATCH</span><i>Neutral name · preparer/owner · preparation date/time · lawful jurisdiction</i></div><div><span>FOOD</span><i>Exact food · source record · perishable ingredients · cooling method · container count</i></div><div><span>ALLERGENS</span><i>Milk · egg · wheat · soy · peanut · tree nut · sesame · other/cross-contact</i></div><div><span>CANNABIS INPUT</span><i>Responsible business/source · exact product · lot · THC/CBD label basis · amount actually used · unknowns</i></div><div><span>NO POTENCY CLAIM</span><i>Distribution not verified · per-piece amount unknown unless valid evidence exists · no dose advice</i></div><div><span>STORAGE</span><i>Container · lock · location · appliance thermometer · stored date/time</i></div><div><span>CHECKS</span><i>Temperature · opening/transfer · outage · condition · discard decision and owner</i></div><div><span>EMERGENCY</span><i>Poison Help 1-800-222-1222 · 911 signs · pet route · record location</i></div></div><p>Keep the source package or clear photographs, receipt, and exact-lot report when available. Recipe arithmetic may preserve known input math, but it does not prove extraction, retention, distribution, bioavailability, or a reliable amount in one portion.</p>'''),
        ("cold-chain", "Use the underlying food's cold-chain rule", '''<p>Federal food-safety guidance says a refrigerator should hold 40°F (4°C) or below and a freezer 0°F (-18°C) or below. Refrigerate perishable food within two hours, or one hour above 90°F (32°C), and divide large leftovers into shallow containers for faster cooling. USDA generally advises using refrigerated leftovers within three to four days or freezing them for longer storage.</p>''' + table(["Decision", "Record", "Guardrail"], [
            ["Room-temperature hold", "Finished time · refrigeration time · room/outdoor temperature when known", "Do not restart the clock or use cannabis, reheating, freezing, smell, or appearance as a rescue"],
            ["Refrigerator", "Appliance thermometer · container depth · air circulation · stored date", "A cold display does not prove prompt cooling or every interruption"],
            ["Freezer", "0°F or below target · package/date · thaw history · ice crystals after outage", "Freezing does not destroy every harmful germ or validate quality/potency"],
            ["Food-specific time", "FoodKeeper or official guidance for the actual ingredients and preparation", "Do not apply one shelf life to brownies, dairy sauce, butter, meat, drinks, or cut produce"],
            ["Discard", "Reason · date/time · person · secure waste route", "Do not taste-test questionable food or leave it accessible to people or animals"],
        ])),
        ("container", "Make the container do four jobs", table(["Job", "Evidence", "Failure signal"], [
            ["Food contact", "Clean intact container suitable for food, temperature, moisture, fat, and reuse", "Crack, chip, unknown material, damaged seal, retained residue, or prohibited reuse"],
            ["Identity", "Plain batch name · contains cannabis · date · allergens · owner · no ordinary-food branding", "Lookalike package, missing warning, or separated label"],
            ["Access control", "Closed container inside a locked cold-storage plan that fits the household", "Key/code available to children, container left out, or lock that defeats safe temperature"],
            ["Separation", "Dedicated zone away from leftovers, children's food, pet food, medicine, and unlabeled containers", "Someone must open or taste the item to identify it"],
        ]) + '<p>Child-resistant is not child-proof. Cold storage, opacity, a warning symbol, or a difficult lid does not replace a lock and adult control.</p>'),
        ("outage", "Write the power-outage decision before the outage", '''<ol class="numbered-list"><li><b>Keep doors closed.</b><p>Track outage start and temperature. Do not move the batch into an unlocked cooler or shared container.</p></li><li><b>Use measured temperature and official rules.</b><p>FDA says refrigerated food may be safe if it stayed at or below 40°F or was above 40°F for no more than two hours; if time is unknown, discard rather than guess. Frozen food with ice crystals or at 40°F or below may be refrozen or cooked, though quality may change.</p></li><li><b>Do not taste to decide.</b><p>Appearance, smell, cannabis odor, texture, and a small sample cannot clear temperature-abused food.</p></li><li><b>Secure the discard.</b><p>Keep it inaccessible while following current local cannabis and waste instructions. Do not compost, share, donate, flush, or leave it loose on website advice.</p></li><li><b>Close the record.</b><p>Write the outage, temperatures, time, decision, disposal route, and remaining count.</p></li></ol>'''),
        ("exposure", "Use the exposure handoff—not a home remedy", '''<ul class="red-list"><li><b>CALL 911</b><span>Severe trouble breathing, seizure, collapse, blue/gray color, unresponsiveness, inability to wake, severe chest pain, or another rapidly worsening emergency.</span></li><li><b>CALL POISON HELP</b><span>For a possible U.S. human exposure, call 1-800-222-1222 or use Poison Control. For a pet, call a veterinarian or veterinary poison service.</span></li><li><b>PRESERVE EVIDENCE</b><span>Batch record, source package, ingredients/allergens, known label amounts, preparation time, count, remaining food, exposure window, symptoms, medicines, and caller instructions.</span></li><li><b>DO NOT IMPROVISE</b><span>Do not induce vomiting, force food or drink, make the person walk, drive an impaired person, or delay help while calculating an invented dose.</span></li></ul>'''),
        ("handoff", "Print the storage closeout", '''<ol class="numbered-list"><li><b>Identify every container.</b><p>Match each container to the batch record; count it at storage, transfer, opening, serving, return, and discard.</p></li><li><b>Verify cold and locked.</b><p>Record thermometer, location, lock, key/code owner, and access.</p></li><li><b>Set a food-specific review date.</b><p>Use the official rule for the actual food, not a universal shelf-life claim.</p></li><li><b>Plan absence and outage.</b><p>Name the sober adult who owns the batch, power-loss decision, emergency record, and secure disposal.</p></li><li><b>Close without assumptions.</b><p>Record consumption only when known; otherwise record transfer, discard, spill, exposure, or unresolved count honestly.</p></li></ol><p><button class="print-button" type="button" onclick="window.print()">Print the infused-food storage checklist</button></p>'''),
        ("sources", "Official food-safety and poisoning sources", '''<div class="official-links"><a href="https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety" rel="noopener"><b>FoodSafety.gov: Four Steps to Food Safety</b><span>Clean, separate, cook and chill; temperatures; time limits; shallow-container cooling ↗</span></a><a href="https://www.fda.gov/food/buy-store-serve-safe-food/refrigerator-thermometers-cold-facts-about-food-safety" rel="noopener"><b>FDA: Refrigerator Thermometers and Outages</b><span>Cold storage, leftovers, power interruption, ice-crystal and discard decisions ↗</span></a><a href="https://ask.fsis.usda.gov/article/How-do-I-handle-leftovers-safely" rel="noopener"><b>USDA FSIS: Handle Leftovers Safely</b><span>Prompt refrigeration, shallow containers and three-to-four-day guidance ↗</span></a><a href="https://www.foodsafety.gov/keep-food-safe/foodkeeper-app" rel="noopener"><b>FoodSafety.gov: FoodKeeper</b><span>Food-specific storage quality and freshness reference ↗</span></a><a href="https://www.cdc.gov/cannabis/health-effects/poisoning.html" rel="noopener"><b>CDC: Cannabis and Poisoning</b><span>Edible unpredictability, child exposure, locked storage and U.S. help routes ↗</span></a></div><p class="micro">Sources reviewed December 10, 2026. Food-safety rules apply to the underlying food and are not federal approval of a cannabis edible. The editorial tools do not validate a recipe, potency, uniformity, shelf life, legality, safety, or dose.</p>'''),
    ],
    "related": [
        ("guides/storage/", "CANNABIS STORAGE", "Match format to identity, environment, access and exit controls"),
        ("guides/cannabis-shared-kitchen-edible-safety-plan/", "SHARED KITCHEN", "Separate food, allergen, cannabis, equipment, cleanup and access zones"),
        ("guides/cannabis-edible-allergen-ingredient-label-guide/", "INGREDIENTS + ALLERGENS", "Preserve ingredients, cross-contact, package evidence and reaction routes"),
        ("guides/cannabis-overconsumption-poisoning-response/", "EXPOSURE RESPONSE", "Use Poison Help, emergency signs, exact evidence and a sober handoff"),
    ],
}


NOISE_GUIDE = {
    "path": "gear/home-grow-noise-vibration-measurement-control-buying-guide/index.html",
    "title": "Home-Grow Noise & Vibration Control Guide | Big Bud Man",
    "description": "Compare lawful home-grow equipment noise by source, operating mode, structure path, meter limits, safe controls, return testing and cost.",
    "category": "Lawful home-grow noise and vibration measurement and control buying guide",
    "keywords": "home grow fan noise vibration sound level meter isolation mount duct pump quiet equipment buying guide",
    "h1": "Measure the source.<br>Control the path.",
    "dek": "A quieter fan claim cannot tell whether the problem is airborne sound, structure-borne vibration, duct turbulence, a loose part, a pump, a compressor, or several devices together. Map the source and path before buying a meter, mount, enclosure, controller, or replacement.",
    "read_time": "19 min read", "published": "December 10, 2026", "updated": "December 10, 2026",
    "notice": "Product-neutral planning for lawful adults 21+—not acoustic engineering, occupational or environmental compliance testing, hearing evaluation, construction, structural, electrical, fire-code, ventilation, equipment-modification, or landlord/legal advice. Do not obstruct required airflow, cooling, guards, sensors, drainage, access, or fire protection. Follow the exact manual, lease, code, qualified professional, and current local noise rule.",
    "takeaways": [
        "Find the source and transmission path before buying a control. Airborne sound, structure vibration, duct noise, rattles, cavitation and electrical faults need different responses.",
        "A phone app can support screening and before/after consistency; it is not automatically a calibrated legal, code, lease, occupational, or hearing-risk measurement.",
        "Record the same equipment mode, position, distance, time window, room condition and instrument settings before comparing a change.",
        "Maintenance, placement, supported control, flexible connection, isolation, enclosure and replacement can trade against airflow, heat, moisture, fire, structure and warranty.",
        "Use a clean return-window test with no cannabis crop claim: verify identity, operating modes, controls, heat, vibration, sound, service access, support and safe failure behavior.",
    ],
    "sections": [
        ("source-map", "Map the source, path and receiver", table(["Observed problem", "Possible lane to verify", "Evidence before buying"], [
            ["Steady hum or whine", "Motor, fan, pump, transformer, speed/control interaction", "Exact model · operating mode · frequency character · distance · manual"],
            ["Rattle or buzz", "Loose guard, duct, fastener, tray, cable, wall contact, worn part", "Power-off visual check within manual · service history · when sound starts/stops"],
            ["Low-frequency vibration", "Unbalanced equipment, rigid mount, floor/wall/duct transmission", "Touch-free observation · mounting surface · structure path · speed/load change"],
            ["Water-path noise", "Pump, air entrainment, cavitation, restriction, reservoir contact", "Water level/flow · manual limits · leak/electrical status · maintenance"],
            ["Neighbor or room complaint", "Source plus building path, background, time and receiver position", "Neutral time/place log · equipment modes · other sources · current lease/local route"],
            ["New harsh or changing sound", "Damage, obstruction, bearing/fan failure, electrical fault", "Stop-use signs · heat/odor/smoke · recall/service route; do not hide a fault"],
        ])),
        ("measurement", "Build a repeatable screening measurement", '''<div class="note-template"><div><span>QUESTION</span><i>Source finding · before/after · room disturbance · professional handoff · not legal proof</i></div><div><span>EQUIPMENT</span><i>Exact models · modes/speeds · load · controller · duct/water configuration · maintenance</i></div><div><span>INSTRUMENT</span><i>Phone/app or meter · model · microphone · calibration/check · settings · limitations</i></div><div><span>POSITION</span><i>Marked location · height · distance · orientation · doors/windows · receiver position</i></div><div><span>TIME</span><i>Date · start/end · duration · background · other sources · building activity</i></div><div><span>RESULT</span><i>Metric/weighting/response · minimum/average/maximum if available · vibration observation</i></div><div><span>CHANGE</span><i>One change only · safe/manual-supported · same operating and measurement conditions</i></div><div><span>DECISION</span><i>Keep · revert · service · professional measurement · return · unresolved</i></div></div><p>NIOSH's iOS Sound Level Meter app has been laboratory tested for occupational screening, while NIOSH says Android app accuracy cannot be generally verified. OSHA distinguishes general-purpose Type 2/Class 2 and precision Type 1/Class 1 instruments. Those are useful boundaries—not proof that an app or consumer meter answers a home, lease, nuisance, code, or legal question.</p>'''),
        ("options", "Compare controls in order", table(["Option", "Useful when verified", "Tradeoff or stop gate"], [
            ["No purchase: identify/maintain", "A loose contact, dirty part, obstruction, worn supported part, placement issue, or mode explains the change", "Power down and use the manual/service route; do not open powered equipment or improvise repair"],
            ["Reposition or decouple contact", "The maker permits placement and the structure path is documented", "Preserve stability, load rating, level, drainage, cords, access, airflow and clearance"],
            ["Isolation mount/pad/connector", "Known mass, mounting geometry, environment and manufacturer compatibility", "Wrong stiffness/load can amplify motion; moisture, chemicals, heat and restraint matter"],
            ["Supported speed/control change", "The exact motor/pump and controller document the combination and minimum operation", "Do not create overheating, stalling, poor ventilation/flow, electrical mismatch or humidity risk"],
            ["Duct/path redesign", "Noise follows turbulence, sharp transitions, rigid coupling or a poor route", "Requires airflow, pressure, condensation, cleaning, fire and structural review"],
            ["Enclosure/barrier", "Qualified design preserves cooling, intake/exhaust, service, fire, moisture and electrical safety", "Never wrap or box equipment on generic advice; heat, ignition, mold and warranty can worsen"],
            ["Quieter replacement", "Exact duty point, published test basis, dimensions, controls, support and return path compare", "Headline dB values from different distances, modes or methods are not comparable"],
            ["Professional design", "Complaint, hearing concern, structure transmission, code/lease dispute or multi-source system", "A retailer estimate or phone screenshot is not diagnosis or compliance evidence"],
        ])),
        ("meter", "Screen a sound meter without buying false certainty", table(["Field", "Require", "Do not infer"], [
            ["Purpose", "Screening, before/after consistency, source mapping, occupational survey, or formal assessment", "One device is valid for every purpose"],
            ["Class/standard claim", "Exact IEC/ANSI standard edition, class/type, range and conditions", "Professional, calibrated, precision, or OSHA wording proves scope"],
            ["Calibration", "Field-check/calibrator compatibility, interval, record and adjustment boundary", "A factory sticker stays valid after drops, moisture or years"],
            ["Metrics", "A/C/Z weighting, slow/fast response, Leq/average, maximum/peak only as needed", "One changing number captures low-frequency vibration or annoyance"],
            ["Environment", "Operating temperature/humidity, microphone protection, position support, storage and care", "Use outside scope produces decision-grade evidence"],
            ["Data", "Timestamp, duration, settings, export, privacy, app support and retention", "Cloud access, an account or a colorful graph improves accuracy"],
            ["Exit", "Return test, warranty, service/calibration, battery and e-waste plan", "A cheap meter has no ownership or disposal cost"],
        ])),
        ("compatibility", "Protect the grow system while reducing noise", '''<ul class="checklist"><li><b>Air:</b> preserve ventilation, cooling, filter loading, duct area, pressure path and clearance; quieter is not proof of adequate air exchange.</li><li><b>Water:</b> preserve rated flow, pump submergence/priming, leak control, drainage, sanitation and electrical separation.</li><li><b>Power:</b> match voltage, current, controls, grounding/GFCI scope, cords and circuit plan; stop for heat, odor, arcing, discoloration, tripping or damage.</li><li><b>Structure:</b> verify weight, anchors, suspension and floor/wall/ceiling capacity with the qualified owner; foam and improvised hangers can create fall hazards.</li><li><b>Fire:</b> do not cover motors, power supplies, chargers, luminaires, heaters, alarms, sprinklers, vents or listed clearances.</li><li><b>Moisture:</b> choose materials and locations that tolerate actual humidity, water, cleaning and chemicals without trapping moisture.</li><li><b>Access:</b> preserve inspection, emergency shutoff, part replacement, cleaning, leak response and recall-label visibility.</li></ul>'''),
        ("return-test", "Run the return-window acceptance test", '''<ol class="numbered-list"><li><b>Freeze the baseline.</b><p>Record the source map, modes, background, marked positions, instrument/settings and decision threshold before unboxing.</p></li><li><b>Verify identity and scope.</b><p>Match model, revision, ratings, manual, environment, parts, support, return terms, warranty and recall search.</p></li><li><b>Inspect before power.</b><p>Check shipping damage, housing, fasteners, guards, mounting parts, cords/connectors, labels, moisture exposure and missing parts without disassembly.</p></li><li><b>Use supported operation.</b><p>Test only documented modes and loads. Record sound, vibration, heat, airflow/flow, control behavior and any rattle, odor, leak or fault.</p></li><li><b>Repeat the measurement.</b><p>Use the same positions, duration, background and system condition. Change one variable and keep unknowns visible.</p></li><li><b>Protect the real job.</b><p>Reject noise improvement that weakens ventilation, water delivery, cooling, electrical safety, structure, fire protection, cleaning or service.</p></li><li><b>Close the remedy.</b><p>Record keep/return/service, support case, shipping burden, warranty and end-of-life route.</p></li></ol><p>No plant, yield, odor, hearing, neighbor, code, lease, or compliance result is claimed by this test.</p>'''),
        ("cost", "Price the complete control path", '''<p><b>First-year control cost =</b> measurement/professional survey + control/replacement + compatible parts + installation + electrical/structural/duct work + monitoring + maintenance + parts + energy/airflow penalty + return/service shipping + end-of-life cost.</p>''' + table(["Cost lane", "Record", "Guardrail"], [
            ["No-buy baseline", "Maintenance, supported repositioning, scheduling, existing meter/app and professional question", "Do not purchase until the source/path is identified"],
            ["Compatibility", "Weight/load, dimensions, controls, environment, mounting, airflow/flow and access", "The wrong isolation or enclosure can cost more and perform worse"],
            ["Performance", "Comparable mode, duty point, distance, method, metric and test condition", "Do not compare unmatched headline dB numbers"],
            ["Operating burden", "Energy, filter/flow changes, inspection, cleaning, calibration, replacement and downtime", "A quiet result that undermines the system is not a saving"],
            ["Exit", "Return deadline, warranty, parts, repair, recall and disposal", "Unknown support and life are costs, not zeros"],
        ]) + '<p>No merchant or product link appears because the repository has no approved affiliate program or tracking ID. Maintenance, professional diagnosis, an existing supported solution, or no purchase can win.</p>'),
        ("sources", "Measurement and product-safety sources", '''<div class="official-links"><a href="https://www.cdc.gov/niosh/noise/about/app.html" rel="noopener"><b>NIOSH: Sound Level Meter App</b><span>Laboratory-tested iOS screening tool, settings, accuracy scope and platform limits ↗</span></a><a href="https://www.cdc.gov/niosh/noise/prevent/understand.html" rel="noopener"><b>NIOSH: Understand Noise Exposure</b><span>Source mapping, repeatable area measurements and equipment focus ↗</span></a><a href="https://www.osha.gov/otm/section-3-health-hazards/chapter-5" rel="noopener"><b>OSHA Technical Manual: Noise</b><span>Source isolation, meter classes, calibration and engineering controls ↗</span></a><a href="https://www.osha.gov/noise/standards" rel="noopener"><b>OSHA: Occupational Noise Standards</b><span>Workplace scope and referenced meter performance standards ↗</span></a><a href="https://www.cpsc.gov/Recalls" rel="noopener"><b>U.S. CPSC: Recalls</b><span>Exact model, serial/date range, hazard and remedy lookup ↗</span></a></div><p class="micro">Sources reviewed December 10, 2026. NIOSH/OSHA material supplies transferable measurement and control principles, not a home legal limit. No instrument, mount, fan, pump, controller, enclosure, merchant, price, personal test or endorsement is claimed.</p>'''),
    ],
    "related": [
        ("gear/home-grow-ventilation-fan-buying-guide/", "VENTILATION DUTY", "Keep airflow, pressure, filter, duct, controls, sound and cost together"),
        ("gear/home-grow-electrical-load-circuit-planner/", "ELECTRICAL HANDOFF", "Inventory loads, simultaneous use, warnings and the electrician route"),
        ("gear/home-grow-tent-room-fit-buying-guide/", "ROOM + STRUCTURE", "Map access, loads, air, water, power, cleaning and neighbor boundaries"),
        ("gear/cannabis-gear-comparison-worksheet/", "COMPARE SYSTEMS", "Compare fit, safety, care, support, returns, recalls, cost and no purchase"),
    ],
}


VAPE_PROBLEM_GUIDE = {
    "path": "guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/index.html",
    "title": "Cannabis Vape Leak, Clog & Damage Guide | Big Bud Man",
    "description": "Route a leaking, clogged, burnt-tasting, cracked, hot or blinking cannabis vape through stop-use, evidence, return, recall, complaint and disposal decisions.",
    "category": "Cannabis vape defect, stop-use, return and disposal decision guide",
    "keywords": "cannabis vape leaking clogged burnt taste cartridge hot blinking cracked return warranty complaint disposal",
    "h1": "Stop the symptom.<br>Preserve the evidence.",
    "dek": "A leak, clog, burnt taste, crack, hot battery, blinking light, or weak draw can point to different product, hardware, power, storage, or damage questions. Classify the observation before cleaning, charging, reconnecting, returning, or discarding anything.",
    "read_time": "16 min read", "published": "December 10, 2026", "updated": "December 10, 2026",
    "notice": "General U.S. consumer-safety education for lawful adults 21+—not a repair, cleaning, charging, medical, fire-response, warranty, waste, or legal instruction. Do not puncture, pry, heat, drain, transfer, refill, disassemble, bypass, or keep testing a suspect vape on website advice. Follow the exact maker, recall, retailer, regulator, fire authority and local hazardous-waste instructions. Call 911 for fire, smoke, severe breathing trouble, collapse, seizure, inability to wake, severe chest pain, or another emergency.",
    "takeaways": [
        "Stop use before troubleshooting when there is heat, swelling, hissing, smoke, fire, rapid leakage, battery damage, a crack near powered hardware, or a recall match.",
        "Keep oil/product symptoms separate from power symptoms: a clog, leak, burnt taste, hot battery, blinking code, and breathing symptom do not share one fix.",
        "Preserve the sealed package, lot, receipt, exact device and battery model, charger/input, photographs, timeline, condition and support instructions.",
        "A retailer return, manufacturer warranty, official recall, cannabis complaint, injury/adverse-event report, and waste route are different lanes.",
        "Do not create a leak or dismantle an integrated battery to make return or disposal easier; verify what the accepting program wants intact.",
    ],
    "sections": [
        ("stop", "Use the stop-use gate first", '''<ul class="red-list"><li><b>FIRE, SMOKE, HISSING, RAPID HEAT, OR SWELLING</b><span>Move away when safe, warn others, and use emergency/fire-service instructions. Do not touch, charge, transport, cool in water, or place in household trash.</span></li><li><b>SEVERE BREATHING OR MEDICAL SIGNS</b><span>Call 911 for severe breathing trouble, blue/gray color, collapse, seizure, inability to wake, severe chest pain, or rapid deterioration. Do not drive an impaired or unstable person.</span></li><li><b>LEAK ON SKIN/EYES OR POSSIBLE INGESTION</b><span>Stop exposure, preserve the exact package, and contact Poison Help or the appropriate clinician/emergency route. Do not invent a neutralizing or vomiting remedy.</span></li><li><b>RECALL OR STOP-USE MATCH</b><span>Follow the exact official notice before charging, cleaning, shipping, returning, opening, or discarding the product.</span></li></ul>'''),
        ("classify", "Classify what actually happened", table(["Observation", "Evidence to preserve", "Do not conclude or attempt"], [
            ["Oil around mouthpiece, seam or connector", "Where first seen · amount/trend · package/lot · orientation · temperature history · device match", "Do not taste, heat, blow through, transfer, pry, or assume harmless condensation"],
            ["Restricted draw or apparent clog", "Airflow before/after · exact cartridge/device · storage · temperature · maker instructions · visible damage", "Do not insert a sharp object, force pressure, overheat, or keep inhaling to clear it"],
            ["Burnt, metallic, chemical or unusual taste/odor", "First occurrence · product/lot · battery/output setting · prior behavior · device condition", "Do not use taste to identify a contaminant or raise power to test a theory"],
            ["Crack, loose connection or damaged mouthpiece", "Location · shipping/drop history · leak · battery proximity · photographs before handling", "Do not glue, tape, seal, refill, or reconnect damaged powered hardware"],
            ["Battery unusually hot, swollen, wet or noisy", "Model/serial · input/cable/charger · timing · surface/location · recall search", "Do not recharge, squeeze, puncture, open, freeze, immerse, mail, or carry normally"],
            ["Blinking light, error, intermittent power", "Exact code/pattern · manual · cartridge match · charge state only as documented · damage", "Do not guess that every blink means charging, resistance, short circuit, or empty oil"],
            ["Cough, chest, breathing or systemic symptom", "Symptom clock · exact product/lot · route · other exposures · medical/Poison instructions", "Do not treat hardware troubleshooting as a medical assessment"],
        ])),
        ("record", "Freeze the product-to-device record", '''<div class="note-template"><div><span>PRODUCT</span><i>Lawful seller · producer · exact name · lot · ingredients · cannabinoid basis · receipt</i></div><div><span>CARTRIDGE/DEVICE</span><i>Format · maker · model/revision · connector · package · manual · serial</i></div><div><span>BATTERY/POWER</span><i>Battery model · controls/setting · input · cable/charger · charge time · recall result</i></div><div><span>OBSERVATION</span><i>Leak/clog/taste/crack/heat/code · first time · trend · photos · no diagnosis</i></div><div><span>CONTEXT</span><i>Storage orientation · temperature · transport/drop/wetness · prior ordinary behavior</i></div><div><span>HEALTH</span><i>Symptoms · onset · function · other exposures · Poison/clinical case and instructions</i></div><div><span>REMEDY</span><i>Return policy · warranty · recall · retailer/maker/regulator contact · case</i></div><div><span>EXIT</span><i>Preserve/return · cartridge/residue · battery/device · acceptance verified · completion</i></div></div><p>Photograph the item where it is safe without staging, opening, cleaning or reconnecting it. Preserve unknown as unknown. The record supports the next decision; it does not prove cause, authenticity, contamination, defect, user error, or warranty coverage.</p>'''),
        ("lanes", "Choose the right remedy lane", table(["Lane", "Use when", "Keep separate"], [
            ["Retail return", "Wrong, damaged, leaking, nonfunctional or policy-covered item within the seller's route", "Store policy is not a safety recall, laboratory finding or regulator ruling"],
            ["Manufacturer warranty/support", "Exact hardware model has documented troubleshooting or defect coverage", "Do not follow generic seller advice that conflicts with the exact manual or stop-use signs"],
            ["Official recall", "Exact model, serial/date range, lot or product matches the issuing notice", "Follow the remedy; do not discard evidence or substitute a normal return"],
            ["Cannabis regulator/product complaint", "Package/lot, label, licensed source, contamination, quality or regulated-product issue", "Keep the cannabis product question distinct from battery/electronics jurisdiction"],
            ["CPSC/SaferProducts", "Consumer hardware incident, defect, fire, injury or product-safety report fits the federal route", "A report is not an emergency response or automatic recall"],
            ["Medical/adverse event", "Unexpected health symptom, exposure or injury needs Poison, clinician or regulatory reporting", "Do not delay care to finish a retailer form"],
            ["Waste/collection", "No remedy requires preservation and the exact component/condition has a verified destination", "Normal and damaged batteries, residue-bearing cartridges and integrated devices can require different routes"],
        ])),
        ("handoff", "Ask support without authorizing a risky test", '''<blockquote>“I have [exact product/lot] connected to [exact device/battery model]. I observed [neutral description] at [time] under [documented setting/condition]. The item is now [intact/leaking/damaged/hot/recalled]. I stopped using it and have the package, receipt, photos and manual. What is the official stop-use, return/recall, shipping or local handoff instruction? Please do not ask me to puncture, drain, open, reconnect, charge or mail a damaged lithium-ion device.”</blockquote><p>Record the person or page, date, case number, exact instruction, conflicts, return eligibility, packaging/transport boundary, and which components remain unresolved.</p>'''),
        ("exit", "Close every component without hiding the hazard", '''<ol class="numbered-list"><li><b>Protect the remedy first.</b><p>Do not destroy, clean, discard or separate evidence until the retailer, maker, recall, regulator, clinician or fire authority says what must be preserved—unless immediate safety requires emergency action.</p></li><li><b>Keep the device intact.</b><p>Do not drain residue, remove an integrated cell, pry a cartridge, puncture a housing, or cut a cord on generic advice.</p></li><li><b>Verify exact acceptance.</b><p>Tell the local program whether the item is a battery, integrated vape, cartridge/pod, residue-bearing item, recalled unit, or damaged battery. A directory category is not acceptance proof.</p></li><li><b>Use the exception route.</b><p>Damaged, swollen, leaking, hot, wet, smoking or recalled devices may have different emergency, packaging, transport and destination instructions.</p></li><li><b>Record completion.</b><p>Keep the return receipt, recall confirmation, complaint case, collection date and unresolved parts. Do not claim recycling without an accepting route.</p></li></ol>'''),
        ("sources", "Official health, battery, recall and disposal sources", '''<div class="official-links"><a href="https://www.cdc.gov/tobacco/e-cigarettes/health-effects.html" rel="noopener"><b>CDC: E-Cigarette Health Effects</b><span>Transferable aerosol and lung-health boundaries; not cannabis-product equivalence ↗</span></a><a href="https://www.fda.gov/safety/medical-product-safety-information/tetrahydrocannabinol-thc-containing-vaping-products-vaping-illnesses" rel="noopener"><b>FDA: Vaping Illness Update</b><span>Symptoms, product-source uncertainty, stop-use and reporting context ↗</span></a><a href="https://www.cpsc.gov/Newsroom/News-Releases/2021/CPSC-Issues-Consumer-Safety-Warning-Serious-Injury-or-Death-Can-Occur-if-Lithium-Ion-Battery-Cells-Are-Separated-from-Battery-Packs-and-Used-to-Power-Devices" rel="noopener"><b>CPSC: Loose Lithium-Ion Cell Warning</b><span>Exposed terminals, inappropriate charging, thermal runaway and vape-device context ↗</span></a><a href="https://www.cpsc.gov/Recalls" rel="noopener"><b>CPSC: Recalls</b><span>Exact model, serial/date range, hazard and remedy lookup ↗</span></a><a href="https://www.epa.gov/hw/how-safely-dispose-e-cigarettes-information-individuals" rel="noopener"><b>EPA: Safely Dispose of E-Cigarettes</b><span>Transferable whole-device battery and hazardous-waste route; cannabis residue adds local questions ↗</span></a></div><p class="micro">Sources reviewed December 10, 2026. Nicotine-device sources supply transferable battery, aerosol and device baselines; they do not prove cannabis-product equivalence. The observation matrix, frozen record, remedy map, support script and exit closeout are original tools—not a defect diagnosis, repair, warranty decision, contamination finding or local acceptance instruction.</p>'''),
    ],
    "related": [
        ("guides/vapes/", "VAPE SYSTEM", "Identify lawful product, oil, lot, hardware, charging, symptoms, remedy and exit"),
        ("gear/510-thread-vape-battery-safety/", "510 BATTERY", "Match cartridge, battery, controls, charging, condition, return and disposal"),
        ("gear/cannabis-accessory-return-warranty-recall-guide/", "RETURN + RECALL", "Preserve exact identity, evidence, remedy, shipping boundary and support case"),
        ("gear/cannabis-vape-battery-cartridge-disposal-guide/", "SAFE EXIT", "Route intact, damaged and recalled batteries, devices, cartridges and residue"),
    ],
}


NEW_GUIDES = [VAPE_PROBLEM_GUIDE, INFUSED_FOOD_GUIDE]
NEW_GEAR = [NOISE_GUIDE]
GUIDE_OVERRIDES = [VAPE_GUIDE]
GEAR_OVERRIDES = [BATTERY_GUIDE]

RECIPROCAL_LINKS = {
    "guides/vapes/index.html": [("guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/", "LEAK, CLOG OR DAMAGE", "Classify the observation, stop for danger, preserve evidence, choose the remedy lane, and verify the exit")],
    "gear/510-thread-vape-battery-safety/index.html": [("guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/", "HARDWARE PROBLEM", "Separate cartridge leakage, restricted airflow, unusual taste, battery heat, error codes, symptoms and remedies")],
    "gear/cannabis-accessory-return-warranty-recall-guide/index.html": [("guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/", "VAPE DEFECT RECORD", "Preserve the lot, device, battery, charger, observation, condition, timeline, remedy and safe handoff")],
    "guides/storage/index.html": [("guides/homemade-cannabis-infused-food-storage-safety-checklist/", "HOMEMADE INFUSED FOOD", "Keep food safety, batch identity, cold storage, locked access, outages and exposure response together")],
    "guides/cannabis-shared-kitchen-edible-safety-plan/index.html": [("guides/homemade-cannabis-infused-food-storage-safety-checklist/", "STORAGE CLOSEOUT", "Carry food, allergen, cannabis and access records from cleanup into cold storage")],
    "guides/cannabis-edible-allergen-ingredient-label-guide/index.html": [("guides/homemade-cannabis-infused-food-storage-safety-checklist/", "INFUSED FOOD BATCH", "Preserve ingredients, allergens, source product, uncertainty, container, temperature, access and emergency evidence")],
    "guides/cannabis-overconsumption-poisoning-response/index.html": [("guides/homemade-cannabis-infused-food-storage-safety-checklist/", "STORAGE PREVENTION", "Use a locked, counted, identified batch record and preserve the exposure handoff")],
    "gear/home-grow-ventilation-fan-buying-guide/index.html": [("gear/home-grow-noise-vibration-measurement-control-buying-guide/", "NOISE + VIBRATION", "Map source, mode and transmission without sacrificing airflow, cooling, electrical safety or service")],
    "gear/home-grow-electrical-load-circuit-planner/index.html": [("gear/home-grow-noise-vibration-measurement-control-buying-guide/", "EQUIPMENT SOUND", "Treat a new buzz, hum, heat or changing sound as a diagnostic and safety question before masking it")],
    "gear/home-grow-tent-room-fit-buying-guide/index.html": [("gear/home-grow-noise-vibration-measurement-control-buying-guide/", "ROOM TRANSMISSION", "Map equipment, duct, floor, wall, ceiling and receiver paths before isolation or enclosure")],
    "gear/cannabis-gear-comparison-worksheet/index.html": [("gear/home-grow-noise-vibration-measurement-control-buying-guide/", "QUIET-SYSTEM EVIDENCE", "Compare exact duty, test method, controls, mounting, service, return, recall and burden")],
    "guides/disposable-vape-vs-510-cartridge-comparison/index.html": [("guides/vapes/", "VAPE LIFECYCLE", "Carry product, oil, lot, hardware, charging, condition, remedy and verified exit through the format decision")],
    "gear/cannabis-vape-battery-cartridge-disposal-guide/index.html": [("guides/vapes/", "PACKAGE TO EXIT", "Use one product-to-power handoff before cartridge, device, residue and battery separate")],
    "gear/cannabis-device-charger-cable-buying-guide/index.html": [("gear/510-thread-vape-battery-safety/", "510 POWER SYSTEM", "Match cartridge, battery, controls, input, cable, charger, condition, remedy and exit")],
}
REVIEWED_RELATED_PATHS = set(RECIPROCAL_LINKS) | {"guides/vapes/index.html", "gear/510-thread-vape-battery-safety/index.html"}

EDITORIAL_POLICY_APPEND = '''<section><h2>December 10 lifecycle, food-storage, and noise protocol</h2><p>Vape coverage keeps lawful identity, oil and ingredients, exact-lot evidence, hardware fit, battery and charging instructions, condition, symptoms, return, recall, and every end-of-life component in one chain; a 510 thread, QR code, report, package, or recycling symbol is not system clearance. Homemade infused-food storage keeps ordinary food safety, batch and ingredient identity, potency uncertainty, locked access, cold-chain and outage decisions, exposure response, and current law separate; it provides no recipe, dose, shelf-life claim, process validation, or permission. Home-grow noise coverage identifies source, mode, transmission path, method, control tradeoffs, return test, and ownership cost while protecting airflow, water, electricity, structure, fire safety, moisture, and access; occupational sources do not become a home legal limit.</p></section>'''

PUBLICATION_MANIFEST = {
    "publication_date": "2026-12-10", "page_count": 3,
    "pages": [
        {"title": "Cannabis Vape Leak, Clog & Damage Guide", "url": "https://bigbudman.com/guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/", "department": "guides", "portfolio_label": "Data-led", "search_intent": "route a leaking, clogged, burnt-tasting, cracked, hot or blinking cannabis vape through stop-use, evidence, return, recall, complaint and disposal decisions without risky repair"},
        {"title": "Homemade Cannabis Edible Storage Checklist", "url": "https://bigbudman.com/guides/homemade-cannabis-infused-food-storage-safety-checklist/", "department": "guides", "portfolio_label": "Authority-expansion", "search_intent": "store a lawful homemade cannabis-infused food with food-safety controls, exact batch identity, allergens, cold-chain and outage decisions, locked access and poison-response evidence"},
        {"title": "Home-Grow Noise & Vibration Control Guide", "url": "https://bigbudman.com/gear/home-grow-noise-vibration-measurement-control-buying-guide/", "department": "gear", "portfolio_label": "Exploration", "search_intent": "identify and measure lawful home-grow equipment noise and vibration, compare safe controls and quieter replacements, protect system duties, run a clean return test and calculate first-year burden"},
    ],
    "improvements": [
        {"portfolio_label": "Data-led", "name": "Vape lifecycle map, handoff card, 510 system card and product-free return-window test"},
        {"portfolio_label": "Authority-expansion", "name": "Infused-food batch, cold-chain, locked-access, outage, exposure and closeout checklist"},
        {"portfolio_label": "Exploration", "name": "Grow noise source/path map, measurement record, control comparison, meter screen and cost model"},
    ],
    "search_console": {
        "report_generated": "2026-12-10", "window": "2026-11-10 through 2026-12-07",
        "decision": "The vape-disposal page is the clearest supported target-range signal at 29 impressions, one click, 3.45% CTR and average position 13.55; the vapes hub also earned one click from three impressions at position 4.67. The Data-led action preserves and materially expands the established vapes hub, strengthens its 510 battery decision path, and links to the proven disposal asset instead of publishing another disposal URL.",
        "ignored_as_weak_or_irrelevant": "The 510 page's ten impressions at position 26.7 support cluster reinforcement but not a competing URL. Adult-use cannabis had eight impressions at position 13.75 but belongs to the legal-review system; Blue Dream was around positions 48-60; The Wife and Illinois had tiny samples; home, about and contact were navigational. Those signals were too small, distant, duplicative, legal-review-bound or irrelevant to redirect the rest of the portfolio.",
    },
    "authority": {"action": "Published a citation-ready infused-food storage asset binding federal food-safety temperature and leftover rules to a separate cannabis batch, access, outage and poisoning record without inventing potency or shelf life. Reciprocal links strengthen storage, shared-kitchen, allergen and poisoning-response paths. The noise guide adds a source-preserving NIOSH/OSHA measurement translator and safety-bounded system screen. No speculative outreach target was logged and no outreach was sent."},
    "monetization": {"affiliate_links_added": 0, "reason": "No approved affiliate program or tracking ID is configured. The active conversion improvements are a product-neutral 510 battery system and clean return-window test plus a noise-control comparison that can choose maintenance, an existing supported tool, professional diagnosis, a compatible control/replacement, or no purchase. No merchant, model recommendation, live price, stock, discount, rating, fabricated test, product image, generic shopping link or commission-weighted conclusion was added."},
    "image_qa": {"editorial_placements": 0, "affiliate_or_product_images": 0, "note": "No new or changed image was needed. The pages depend on exact records, tables, checklists and existing licensed brand/interface assets. No homemade food, child, vape, battery, fan, pump, meter, isolation product, merchant, affiliate, stock or generated image was introduced."},
    "freshness_surfaces": {
        "https://bigbudman.com/guides/": "2026-12-10", "https://bigbudman.com/gear/": "2026-12-10",
        "https://bigbudman.com/guides/vapes/": "2026-12-10", "https://bigbudman.com/gear/510-thread-vape-battery-safety/": "2026-12-10", "https://bigbudman.com/guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/": "2026-12-10",
        "https://bigbudman.com/guides/homemade-cannabis-infused-food-storage-safety-checklist/": "2026-12-10",
        "https://bigbudman.com/gear/home-grow-noise-vibration-measurement-control-buying-guide/": "2026-12-10",
        "https://bigbudman.com/guides/storage/": "2026-12-10", "https://bigbudman.com/guides/cannabis-shared-kitchen-edible-safety-plan/": "2026-12-10",
        "https://bigbudman.com/guides/cannabis-edible-allergen-ingredient-label-guide/": "2026-12-10", "https://bigbudman.com/guides/cannabis-overconsumption-poisoning-response/": "2026-12-10",
        "https://bigbudman.com/gear/home-grow-ventilation-fan-buying-guide/": "2026-12-10", "https://bigbudman.com/gear/home-grow-electrical-load-circuit-planner/": "2026-12-10",
        "https://bigbudman.com/gear/home-grow-tent-room-fit-buying-guide/": "2026-12-10", "https://bigbudman.com/gear/cannabis-gear-comparison-worksheet/": "2026-12-10",
        "https://bigbudman.com/guides/disposable-vape-vs-510-cartridge-comparison/": "2026-12-10", "https://bigbudman.com/gear/cannabis-vape-battery-cartridge-disposal-guide/": "2026-12-10",
        "https://bigbudman.com/gear/cannabis-device-charger-cable-buying-guide/": "2026-12-10", "https://bigbudman.com/editorial-policy/": "2026-12-10",
        "https://bigbudman.com/updates/": "2026-12-10", "https://bigbudman.com/site-index/": "2026-12-10"
    },
    "surfaces": [
        "vape lifecycle map, handoff, 510 system card, product-free return test, burden and reciprocal disposal/charger paths",
        "infused-food safety map, batch record, cold-chain and container screen, outage decision, exposure route, printable closeout and federal sources",
        "noise source/path map, screening record, controls, meter screen, system guardrails, return test, cost model and NIOSH/OSHA/CPSC sources",
        "homepage, hubs, reciprocal clusters, policy, updates, site index, search, feed, canonical and compatibility sitemaps, robots, inventory, source ledger and discovery status",
    ],
}

RELEASE_SOURCE_LEDGER = {
    "generated": "2026-12-10",
    "scope_note": "Official sources materially reviewed for the December 10, 2026 release. This cannot certify future product, program, food-safety, measurement, legal, or collection changes.",
    "entries": [
        {"page": "https://bigbudman.com/guides/cannabis-vape-leak-clog-burnt-taste-return-decision-guide/", "label": "Data-led", "reviewed": "2026-12-10", "official_sources": [
            {"url": "https://www.cdc.gov/tobacco/e-cigarettes/health-effects.html", "role": "Transferable aerosol and lung-health boundaries without equating nicotine and cannabis products"},
            {"url": "https://www.fda.gov/safety/medical-product-safety-information/tetrahydrocannabinol-thc-containing-vaping-products-vaping-illnesses", "role": "Vaping illness warning signs, source uncertainty and reporting context"},
            {"url": "https://www.cpsc.gov/Newsroom/News-Releases/2021/CPSC-Issues-Consumer-Safety-Warning-Serious-Injury-or-Death-Can-Occur-if-Lithium-Ion-Battery-Cells-Are-Separated-from-Battery-Packs-and-Used-to-Power-Devices", "role": "Loose-cell, exposed-terminal, charger and thermal-runaway boundary"},
            {"url": "https://www.epa.gov/recycle/used-household-batteries", "role": "Lithium-ion device collection and damaged-battery guidance"},
            {"url": "https://www.cpsc.gov/Recalls", "role": "Exact consumer-product recall and remedy lookup"},
        ]},
        {"page": "https://bigbudman.com/guides/homemade-cannabis-infused-food-storage-safety-checklist/", "label": "Authority-expansion", "reviewed": "2026-12-10", "official_sources": [
            {"url": "https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety", "role": "Cold-storage temperatures, time limits and shallow-container cooling"},
            {"url": "https://www.fda.gov/food/buy-store-serve-safe-food/refrigerator-thermometers-cold-facts-about-food-safety", "role": "Refrigerator thermometers, prompt chilling and power-outage decisions"},
            {"url": "https://ask.fsis.usda.gov/article/How-do-I-handle-leftovers-safely", "role": "USDA leftover cooling, temperature and refrigerated-time guidance"},
            {"url": "https://www.foodsafety.gov/keep-food-safe/foodkeeper-app", "role": "Food-specific storage reference provenance and scope"},
            {"url": "https://www.cdc.gov/cannabis/health-effects/poisoning.html", "role": "Edible poisoning, child exposure, locked storage and help routes"},
        ]},
        {"page": "https://bigbudman.com/gear/home-grow-noise-vibration-measurement-control-buying-guide/", "label": "Exploration", "reviewed": "2026-12-10", "official_sources": [
            {"url": "https://www.cdc.gov/niosh/noise/about/app.html", "role": "NIOSH app validation, settings, accuracy and platform limits"},
            {"url": "https://www.cdc.gov/niosh/noise/prevent/understand.html", "role": "Noise mapping, repeatable area measurement and source control"},
            {"url": "https://www.osha.gov/otm/section-3-health-hazards/chapter-5", "role": "Meter classes, source isolation, calibration and engineering controls"},
            {"url": "https://www.osha.gov/noise/standards", "role": "Occupational scope and referenced meter standards"},
            {"url": "https://www.cpsc.gov/Recalls", "role": "Exact fan, pump, meter, controller and accessory recall lookup"},
        ]},
    ],
}
