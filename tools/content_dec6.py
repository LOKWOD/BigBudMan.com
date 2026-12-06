"""December 6, 2026 editorial release.

The release spans emergency-care communication, product-neutral root-zone
measurement, and publisher-trust metadata. Search Console is used as a
duplication guardrail rather than a reason to repeat a thin query family.
"""

from content_guides import table


EMERGENCY_HANDOFF_GUIDE = {
    "path": "guides/cannabis-emergency-care-handoff-record/index.html",
    "title": "Cannabis Emergency Care Handoff Record | Big Bud Man",
    "description": "Build a fast cannabis exposure record for Poison Control, 911, urgent care, or the emergency department without delaying emergency help.",
    "category": "Cannabis emergency care and Poison Control handoff record",
    "keywords": "cannabis emergency room ER urgent care poison control exposure handoff record edible THC symptoms product package medicines alcohol 911",
    "h1": "Get help first.<br>Build the handoff second.",
    "dek": "A product name is not an emergency record. Preserve the person, clock, route, amount if known, symptoms, other substances, medicines, package, and help already contacted—without delaying care.",
    "read_time": "18 min read",
    "published": "December 6, 2026",
    "updated": "December 6, 2026",
    "notice": "General U.S. emergency-handoff education—not diagnosis, first-aid certification, individualized medical advice, a severity prediction, or a substitute for Poison Control, 911, or a clinician. If someone collapses, has a seizure, has trouble breathing, or cannot be awakened, call 911 now. For a suspected poisoning in the United States, call Poison Help at 1-800-222-1222; do not wait to finish this worksheet.",
    "takeaways": [
        "Help comes before documentation. Call 911 for collapse, seizure, trouble breathing, or inability to awaken; call Poison Help for a suspected poisoning even when the amount or symptoms are uncertain.",
        "Use one exposure clock: earliest possible use, last known well, first symptom, product time, help call, changes, and arrival. Mark estimates as estimates.",
        "Identify the exact product and route when possible. Preserve the original package, label, lot, receipt, and a clear photo; do not taste, smell, or test an unknown product.",
        "List alcohol, nicotine, prescriptions, over-the-counter medicines, supplements, and other substances without guessing which one caused the event.",
        "Report observable changes—breathing, wakefulness, seizure, walking, vomiting, confusion, injury—not a homemade diagnosis, dose calculation, or promise that the person is safe.",
    ],
    "sections": [
        (
            "act-first",
            "Use the help lane before the record lane",
            table(
                ["What is happening now", "Action", "Record only after help is moving"],
                [
                    ["Collapsed, seizure, trouble breathing, cannot be awakened", "Call 911 immediately", "Time found · last known well · exact location · observed change · dispatcher instructions"],
                    ["Suspected cannabis or other poisoning; breathing and responsive", "Call Poison Help at 1-800-222-1222 in the U.S. for case-specific guidance", "Age · weight if known · substance/product · route · possible amount · time · symptoms"],
                    ["Already sent to urgent care or an emergency department", "Follow the clinician or dispatcher route; do not drive if unsafe or impaired", "Destination · transport · product/package · medicines · contact person · changes en route"],
                    ["Not sure whether it is an emergency", "Call Poison Help or a qualified medical service instead of using a web checklist to decide", "What is uncertain · who was called · advice given · change that triggers escalation"],
                ],
            ) + '<p>Poison Control states that it is always appropriate to call about a suspected poisoning and asks for the container when available. This page cannot see the person, verify the product, rule out another condition, or decide whether home observation is safe.</p>',
        ),
        (
            "exposure-record",
            "Build the exposure record without inventing precision",
            table(
                ["Field", "Best evidence", "If unknown"],
                [
                    ["Person", "Age · approximate weight · pregnancy if volunteered · relevant conditions · allergies", "Say unknown; do not estimate a private fact in public"],
                    ["Product", "Original package · exact name · format · cannabinoids · serving/package basis · ingredients · lot · dates", "Photograph what exists and say unidentified"],
                    ["Route", "Swallowed · inhaled · under tongue · skin/eye contact · mixed or uncertain", "Describe what was seen; do not infer from packaging alone"],
                    ["Amount", "Count before/after · measured remainder · labeled unit · witness statement", "Give a possible range and how it was derived; never convert guesswork into a dose"],
                    ["Clock", "Earliest possible exposure · last known well · first symptom · last use · current time", "Use windows and label each estimate"],
                    ["Co-exposures", "Alcohol container · medicine list · nicotine · supplements · other substances", "State that co-exposure is unknown; do not assume cannabis alone"],
                    ["Course", "Wakefulness · breathing · seizure · walking · vomiting · confusion · pain · injury · direct statements", "Describe changes in ordinary words without diagnosing"],
                ],
            ),
        ),
        (
            "timeline",
            "Write one timeline that another person can continue",
            '''<ol class="numbered-list"><li><b>Anchor the earliest reliable time.</b><p>Use a receipt, message, camera timestamp, package opening, witness, medication log, or last-known-well time. Preserve the source.</p></li><li><b>Separate possible exposure from observed exposure.</b><p>“Could have occurred between 7:00 and 8:30” is different from “witness saw one labeled piece swallowed at 8:12.”</p></li><li><b>Log changes, not conclusions.</b><p>Record “needed repeated voice prompts to open eyes” rather than “mild overdose,” and “vomited twice” rather than “detoxing.”</p></li><li><b>Keep every substance on its own clock.</b><p>Cannabis, alcohol, prescriptions, nonprescription medicines, nicotine, supplements, and unknown substances can have different times and routes.</p></li><li><b>Add every handoff.</b><p>Note the 911 or Poison Help call time, case number if supplied, instructions, transport, arrival, and who received the package or list.</p></li></ol>''',
        ),
        (
            "package",
            "Preserve product evidence safely",
            '''<ul class="checklist"><li>Keep the original package, remaining contents, wrappers, receipt, label, lot/batch, ingredient panel, and laboratory-report link together and away from children and pets.</li><li>Photograph the front, back, cannabinoid panel, serving/package basis, ingredients/allergens, lot, dates, warnings, damage, and remaining count under clear light.</li><li>If directed to bring the container, close it and transport it as emergency personnel instruct. Do not put loose product in an unlabeled food bag.</li><li>Do not taste, inhale, burn, smell closely, mix, wash, discard, or run an unvalidated home test on an unknown product.</li><li>Do not delay emergency transport to search for a receipt, certificate, or perfect photograph. State what is missing.</li></ul><p>The package records what a seller or label claims; it does not prove the person consumed that product, that the contents match the label, or that cannabis caused every symptom.</p>''',
        ),
        (
            "handoff-card",
            "Copy or print the one-page handoff card",
            '''<div class="note-template"><div><span>HELP NOW</span><i>911/Poison Help/clinician · call time · case/instructions · current location</i></div><div><span>PERSON</span><i>Age · approximate weight · relevant conditions · allergies · pregnancy if volunteered</i></div><div><span>LAST KNOWN WELL</span><i>Date/time · source · earliest possible exposure · observed exposure</i></div><div><span>PRODUCT</span><i>Exact name · form · cannabinoids · serving/package basis · ingredients · lot · dates</i></div><div><span>EXPOSURE</span><i>Route · observed/possible amount · how estimated · remaining count · witness</i></div><div><span>OTHER SUBSTANCES</span><i>Alcohol · nicotine · prescriptions · OTC · supplements · other/unknown · separate clocks</i></div><div><span>OBSERVATIONS</span><i>Breathing · wakefulness · seizure · walking · vomiting · confusion · pain/injury · changes</i></div><div><span>EVIDENCE</span><i>Original package · photos · receipt · medicine list · contact · items missing</i></div><div><span>HANDOFF</span><i>Transport · destination · arrival · receiver · changes en route · next owner</i></div></div><p><button class="print-button" type="button" onclick="window.print()">Print this handoff record</button></p><p>Leave blank fields blank. A short, qualified record is safer than a complete-looking record built from assumptions.</p>''',
        ),
        (
            "after",
            "Keep emergency care, product reporting, and follow-up separate",
            table(
                ["Lane", "Purpose", "Do not substitute"],
                [
                    ["Emergency or poison care", "Assess and manage the person now", "A retailer complaint, internet post, or product test"],
                    ["Clinical follow-up", "Review symptoms, medicines, injuries, function, and the care plan", "A strain story, label promise, or anonymous dosing rule"],
                    ["Product complaint/adverse-event report", "Preserve the exact product, lot, evidence, and correct regulator/manufacturer route", "A diagnosis or guarantee of causation"],
                    ["Household prevention", "Correct storage, packaging, count, access, and supervision failures", "Blame, concealment, or disposing of evidence before instructed"],
                ],
            ) + '<p>After the immediate event is stable, the <a href="../cannabis-product-complaint-adverse-event-reporting/">product complaint and adverse-event guide</a> separates care from regulator, manufacturer, retailer, recall, and record-preservation routes.</p>',
        ),
        (
            "sources",
            "Authoritative emergency and poisoning sources",
            '''<div class="official-links"><a href="https://www.poison.org/first-aid-for-poisonings" rel="noopener"><b>Poison Control: First Aid for Poisonings</b><span>911 red flags and immediate Poison Control routes ↗</span></a><a href="https://www.poison.org/how-to-get-help-from-poison-control" rel="noopener"><b>Poison Control: How to Get Help</b><span>24/7 U.S. help, information specialists ask for, and container guidance ↗</span></a><a href="https://www.cdc.gov/cannabis/faq/" rel="noopener"><b>CDC: Cannabis Frequently Asked Questions</b><span>Severe reactions, co-use risk, Poison Help, and emergency escalation ↗</span></a><a href="https://www.cdc.gov/cannabis/health-effects/poisoning.html" rel="noopener"><b>CDC: Cannabis and Poisoning</b><span>Edible timing, unpredictability, child exposures, and help routes ↗</span></a><a href="https://medlineplus.gov/ency/patientinstructions/000718.htm" rel="noopener"><b>MedlinePlus: Poisoning</b><span>Information to have ready and what an emergency evaluation may include ↗</span></a></div><p class="micro">Sources reviewed December 6, 2026. The emergency thresholds above come from Poison Control and CDC. This worksheet adds record structure; it does not add a diagnosis, treatment, or home-observation rule.</p>''',
        ),
    ],
    "related": [
        ("guides/cannabis-overconsumption-poisoning-response/", "IMMEDIATE RESPONSE", "Use the response sequence for suspected overconsumption before building a detailed record"),
        ("guides/cannabis-product-response-experience-log/", "PRODUCT + RESPONSE LOG", "Preserve the exact lot, clock, observations, function, and help route"),
        ("guides/cannabis-product-complaint-adverse-event-reporting/", "REPORTING ROUTES", "Keep clinical care, product evidence, complaints, recalls, and causation claims separate"),
        ("guides/how-to-talk-to-doctor-about-cannabis/", "CLINICAL FOLLOW-UP", "Bring exact products, medicines, symptoms, function, and questions to a clinician"),
    ],
}


SOIL_MOISTURE_GUIDE = {
    "path": "gear/home-grow-soil-moisture-meter-sensor-buying-guide/index.html",
    "title": "Home-Grow Soil Moisture Meter & Sensor Guide | Big Bud Man",
    "description": "Compare no-purchase checks, moisture probes, capacitance sensors, resistance blocks, and tensiometers by medium, placement, reference testing, care, and cost.",
    "category": "Home-grow soil moisture meter and sensor buying guide",
    "keywords": "home grow soil moisture meter sensor probe capacitance resistance tensiometer root zone watering coco media calibration placement buying guide",
    "h1": "Measure the root zone.<br>Not the gadget story.",
    "dek": "A three-color dial, a percent display, and a tensiometer answer different questions. Start with the medium, container, root zone, reference check, and decision the reading must support.",
    "read_time": "20 min read",
    "published": "December 6, 2026",
    "updated": "December 6, 2026",
    "notice": "Independent, product-neutral measurement and shopping education for lawful adults 21+—not cultivation permission, a crop recipe, an irrigation setpoint, electrical certification, laboratory calibration, or a claim that one sensor reading proves plant health. No meter, sensor, merchant, model, product image, live price, rating, or affiliate offer was purchased, tested, ranked, or endorsed. Follow the exact device instructions and current law, property, water, electrical, and disposal rules.",
    "takeaways": [
        "Define the decision first: spot-check, trend, watering-event verification, dry-down comparison, or automated override. A display feature is not a decision protocol.",
        "Match the technology to the medium and measurement: container weight and feel, volumetric water content, electrical resistance, or soil-water tension are not interchangeable units.",
        "Placement and contact can dominate the reading. Record depth, distance from stem and container wall, emitter position, medium, compaction, temperature, and salinity limits.",
        "Run a repeatable wet-to-dry reference check in the actual container system before trusting thresholds. Do not label a response check as laboratory calibration.",
        "Compare the whole system: sensor, reader/interface, data logging, batteries, cables, app/cloud dependency, maintenance, replacement, support, return test, and no-purchase baseline.",
    ],
    "sections": [
        (
            "question",
            "Name the measurement question before the device",
            table(
                ["Question", "Possible low-complexity method", "When a sensor may add value"],
                [
                    ["Is this one container much lighter than its own watered baseline?", "Consistent lift/weight record on the same container", "Grip, scale access, container size, or repeatability makes weight impractical"],
                    ["Is water reaching the intended depth?", "Observe applied volume, runoff if appropriate, container mass, and a consistent manual check", "A placed sensor can show a trend at a defined depth"],
                    ["How does this zone change between events?", "Dated observations at the same points", "Logging reveals the direction and timing of change"],
                    ["Should a controller allow or interrupt an event?", "Manual decision record", "A compatible sensor/interface/controller system is documented for that job"],
                    ["Is the plant healthy?", "Inspect plant, roots when visible, pests, disease, environment, water, and media as separate evidence", "A moisture trend is one input; no sensor diagnoses the plant"],
                ],
            ),
        ),
        (
            "technology",
            "Keep sensor types and claims in separate lanes",
            table(
                ["Method", "What it measures or estimates", "Primary boundary"],
                [
                    ["Container mass / lift", "Change in the whole container system", "Includes plant, pot, media, hardware, drainage, and handling; it is not root-zone moisture at one depth"],
                    ["Simple resistance probe", "Electrical response between electrodes, often mapped to an unlabeled scale", "Salts, temperature, contact, corrosion, medium, and maker mapping can change the result"],
                    ["Capacitance/FDR/TDR", "Water-content estimate from dielectric/electromagnetic response", "Needs medium-specific interpretation, adequate contact, placement, and a stated output basis"],
                    ["Granular-matrix/resistance block", "Electrical resistance related to soil-water tension", "Response can be slower and affected by soil texture, temperature, salinity, installation, and calibration"],
                    ["Tensiometer", "Soil-water tension through a water-filled tube and porous tip", "Has an operating range, needs contact and maintenance, and does not directly report percent water content"],
                    ["Automated sensor/controller", "Uses sensor input to allow, delay, or interrupt irrigation under its logic", "Compatibility, fail state, placement, programming, and manual verification matter more than app polish"],
                ],
            ) + '<p>University of Minnesota Extension groups soil-moisture instruments into volumetric-water-content and soil-water-tension families and documents different placement, response, salinity, texture, maintenance, and calibration limits. Keep the maker’s exact technology and output units attached to every comparison.</p>',
        ),
        (
            "fit",
            "Audit medium, container, and placement fit",
            '''<div class="note-template"><div><span>DECISION</span><i>Spot check · trend · event verification · dry-down comparison · controller input</i></div><div><span>MEDIUM</span><i>Soil/coco/mix · texture · amendments · salts · compaction · temperature range</i></div><div><span>CONTAINER</span><i>Dimensions · drainage · fabric/rigid · emitter · root-zone depth · access</i></div><div><span>SENSOR</span><i>Technology · output/unit · probe geometry · sensing volume · range · limits</i></div><div><span>PLACEMENT</span><i>Depth · wall/stem/emitter distance · orientation · contact · representative/edge zone</i></div><div><span>REFERENCE</span><i>Known container states · repeated readings · independent observation · variance</i></div><div><span>SYSTEM</span><i>Reader · logger · cable · battery · app/cloud · export · fail state · support</i></div><div><span>EXIT</span><i>Unused return · wet-media test permission · warranty · replacement · e-waste</i></div></div><p>A probe inserted wherever there is room can repeatedly measure the wrong zone. If one container has distinct wet and dry areas, use a documented sampling pattern or multiple fixed locations; do not average unlike locations into false precision.</p>''',
        ),
        (
            "reference-check",
            "Run a response and repeatability check",
            '''<ol class="numbered-list"><li><b>Read the maker protocol.</b><p>Confirm allowed media, insertion method, warm-up, cleaning, storage, temperature and salinity limits, and whether the device is designed for permanent placement or spot checks.</p></li><li><b>Choose fixed points.</b><p>Mark depth, orientation, and distance from the wall, stem, and emitter. Avoid cables, roots, and force that could damage the plant or probe.</p></li><li><b>Create documented reference states.</b><p>Use the normal container system and lawful watering method. Record applied volume, drainage observation, container mass if practical, time, temperature, and medium condition.</p></li><li><b>Repeat without cherry-picking.</b><p>Take the same number of readings at the same points and interval. Record spread, failed readings, drift, and contact problems.</p></li><li><b>Compare direction before threshold.</b><p>Ask whether readings move consistently with independently observed wetting and dry-down. Do not invent a universal green zone from one container.</p></li><li><b>Name the limit honestly.</b><p>This is a field response/repeatability check, not an accredited calibration, crop prescription, or proof of accuracy across other media and containers.</p></li></ol>''',
        ),
        (
            "compare",
            "Compare three complete options",
            table(
                ["Decision row", "Option A", "Option B", "No-purchase baseline"],
                [
                    ["Exact identity", "Maker · model · revision · seller", "Maker · model · revision · seller", "Weight/lift · manual check · existing records"],
                    ["Measurement", "Technology · output · range · stated accuracy", "Technology · output · range · stated accuracy", "What is observed and how it is repeated"],
                    ["Media fit", "Approved media · texture/salt/temp limits", "Approved media · texture/salt/temp limits", "Works only if the manual method is repeatable"],
                    ["Placement", "Probe geometry · sensing volume · fixed/portable", "Probe geometry · sensing volume · fixed/portable", "Marked locations and depth"],
                    ["Verification", "Maker check · field response test · reference/service", "Maker check · field response test · reference/service", "Container mass and observations"],
                    ["System burden", "Reader · logger · power · app · cloud · export", "Reader · logger · power · app · cloud · export", "Hands-on time and record discipline"],
                    ["Exit", "Return test · warranty · parts · support · e-waste", "Return test · warranty · parts · support · e-waste", "No new device or account"],
                ],
            ) + '<p>An unknown medium limit, data-export rule, subscription, replacement sensor, return condition, or fail state remains unknown. Do not score it as average or assume a product marketed for “plants” fits a specific root-zone system.</p>',
        ),
        (
            "ownership",
            "Price the measurement system, not the probe",
            '''<p><b>First-year cost = delivered sensor + required reader/interface + mounting or access hardware + batteries/power + logger or subscription + reference-check supplies + cleaning/storage + expected replacement + return/service shipping + disposal.</b></p><ul class="checklist"><li>Record the number of sensing locations and depths; one inexpensive probe can become an expensive manual routine, while an array adds hardware and data burden.</li><li>Confirm whether historical data can be exported without a subscription and what happens if the vendor app or cloud service ends.</li><li>Price replacement probes, porous tips, blocks, cables, batteries, seals, and reader compatibility before treating a low starter price as low ownership cost.</li><li>Preserve the no-purchase option. A repeatable container-weight and observation record may answer the actual question with fewer failure points.</li></ul><p>No affiliate link was added. The repository has no approved affiliate program or tracking ID, so the conversion improvement is a high-intent comparison and acceptance framework rather than a merchant recommendation.</p>''',
        ),
        (
            "acceptance",
            "Preserve the return path while testing fit",
            '''<ol class="numbered-list"><li><b>Capture the listing and terms.</b><p>Save the exact identity, specifications, included parts, media claims, app requirements, privacy terms, support, warranty, and return deadline.</p></li><li><b>Inspect dry.</b><p>Check model, probe, cable, connector, display, power, damage, corrosion, instructions, and all parts before placing anything in media.</p></li><li><b>Ask before a wet-media test.</b><p>Soil contact, moisture, scratches, consumable tips, account activation, or opened packaging may change return eligibility. Obtain the seller’s written condition rule.</p></li><li><b>Use a non-destructive setup check.</b><p>Confirm reach, depth, clearance, cable route, display readability, accessibility, data export, and storage without forcing a probe or defeating electrical protection.</p></li><li><b>Decide on evidence.</b><p>Accept, return, exchange, or use the no-purchase method before the deadline. Keep serial number, photos, support messages, return authorization, and tracking.</p></li></ol>''',
        ),
        (
            "sources",
            "Authoritative soil-moisture measurement sources",
            '''<div class="official-links"><a href="https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/irrigation/soil-moisture-sensors-for-irrigation-scheduling" rel="noopener"><b>University of Minnesota Extension: Soil Moisture Sensors</b><span>Technology families, units, placement, calibration, salinity, texture, response, and maintenance limits ↗</span></a><a href="https://www.epa.gov/watersense/soil-moisture-based-irrigation-controllers" rel="noopener"><b>EPA WaterSense: Soil Moisture-Based Controllers</b><span>Direct moisture measurement and controller purpose in landscape irrigation ↗</span></a><a href="https://www.epa.gov/sites/production/files/2021-02/documents/watersense_specification_for_soil_moisture-based_irrigation_controllers.pdf" rel="noopener"><b>EPA WaterSense Specification</b><span>Sensor mechanism, interface, controller types, and performance scope ↗</span></a><a href="https://www.ars.usda.gov/research/publications/publication/?seqNo115=337720" rel="noopener"><b>USDA ARS: Soil Moisture Monitoring Technologies</b><span>Major sensor families and irrigation-management use ↗</span></a><a href="https://www.nrcs.usda.gov/getting-assistance/other-topics/organic/nrcs-assistance-for-organic-farmers/irrigation-and-water-management" rel="noopener"><b>USDA NRCS: Irrigation and Water Management</b><span>Soil moisture sensors as one tool inside a site-specific water-management system ↗</span></a></div><p class="micro">Sources reviewed December 6, 2026. Agricultural and landscape sources explain measurement principles; they do not provide a cannabis crop setpoint, guarantee a consumer device, or replace the exact maker protocol and lawful local cultivation rules.</p>''',
        ),
    ],
    "related": [
        ("gear/home-grow-watering-tools-buying-guide/", "WATERING SYSTEM", "Match source, delivery, measurement, drainage, cleaning, and records before buying tools"),
        ("gear/home-grow-soil-coco-hydro-media-comparison/", "MEDIA FIT", "Compare water behavior, salts, root-zone tools, failure recovery, and end of life"),
        ("gear/home-grow-ph-ec-meter-buying-guide/", "OTHER MEASUREMENTS", "Keep pH, EC, moisture, temperature, and plant observations in separate units and records"),
        ("gear/cannabis-gear-comparison-worksheet/", "BUYING WORKSHEET", "Compare exact models, fit, verification, return, service, and ownership cost"),
    ],
}


NEW_GUIDES = [EMERGENCY_HANDOFF_GUIDE]
NEW_GEAR = [SOIL_MOISTURE_GUIDE]


RECIPROCAL_LINKS = {
    "guides/cannabis-overconsumption-poisoning-response/index.html": [
        ("guides/cannabis-emergency-care-handoff-record/", "EMERGENCY HANDOFF", "Preserve the person, product, exposure clock, symptoms, co-exposures, package, and help route without delaying care"),
    ],
    "guides/cannabis-product-response-experience-log/index.html": [
        ("guides/cannabis-emergency-care-handoff-record/", "URGENT CARE RECORD", "Use the shorter emergency handoff when Poison Control, 911, urgent care, or the emergency department is involved"),
    ],
    "guides/cannabis-and-alcohol-mixing-risks/index.html": [
        ("guides/cannabis-emergency-care-handoff-record/", "CO-EXPOSURE HANDOFF", "Keep cannabis, alcohol, medicines, other substances, clocks, symptoms, and emergency contacts in separate fields"),
    ],
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": [
        ("guides/cannabis-emergency-care-handoff-record/", "EMERGENCY-CARE HANDOFF", "Prepare the exact exposure and symptom record for urgent care without turning it into a diagnosis"),
    ],
    "gear/home-grow-watering-tools-buying-guide/index.html": [
        ("gear/home-grow-soil-moisture-meter-sensor-buying-guide/", "ROOT-ZONE MEASUREMENT", "Choose the measurement question, technology, placement, reference check, system cost, and no-purchase baseline"),
    ],
    "gear/home-grow-soil-coco-hydro-media-comparison/index.html": [
        ("gear/home-grow-soil-moisture-meter-sensor-buying-guide/", "MOISTURE SENSOR FIT", "Match the sensor and output to the exact medium, container, depth, salts, temperature, and decision"),
    ],
    "gear/home-grow-ph-ec-meter-buying-guide/index.html": [
        ("gear/home-grow-soil-moisture-meter-sensor-buying-guide/", "MOISTURE AS A SEPARATE SIGNAL", "Keep moisture, pH, EC, temperature, media, placement, and plant observations in distinct records"),
    ],
    "guides/new-york-home-cannabis-grow-planner/index.html": [
        ("gear/home-grow-soil-moisture-meter-sensor-buying-guide/", "ROOT-ZONE TOOL", "Compare no-purchase checks and sensor systems without inventing a crop setpoint"),
    ],
}

REVIEWED_RELATED_PATHS = set(RECIPROCAL_LINKS)


EDITORIAL_POLICY_APPEND = '''<section><h2>Publisher identity and trust-schema boundary</h2><p>Big Bud Man now identifies its publisher as a <code>NewsMediaOrganization</code> in structured data and links that identity to the same public About, ownership, editorial-principles, ethics, and correction pages readers can inspect. The markup does not claim professional licensure, awards, memberships, fact-check certification, outside oversight, a larger staff, or accuracy that the visible publication cannot support. Automated checks require those trust properties and reject hidden or off-site policy destinations.</p><h2>December 6 emergency-handoff and root-zone measurement protocol</h2><p>Emergency content leads with 911 and Poison Help, then records observable facts, exact products, qualified estimates, other substances, and handoffs without diagnosing, delaying care, or supplying a home-treatment rule. Soil-moisture coverage keeps container weight, volumetric water content, resistance, tension, placement, response checks, calibration claims, controller logic, and plant health in separate evidence lanes. The current Search Console report prevented another already-reinforced vape-disposal page; its small legal, branded, strain, and distant-position samples were too weak to redirect this release.</p></section>'''


PUBLICATION_MANIFEST = {
    "publication_date": "2026-12-06",
    "page_count": 3,
    "pages": [
        {
            "title": "Cannabis Emergency Care Handoff Record",
            "url": "https://bigbudman.com/guides/cannabis-emergency-care-handoff-record/",
            "department": "guides",
            "portfolio_label": "Authority-expansion",
            "search_intent": "prepare a fast, source-backed exposure record for Poison Control, 911, urgent care, or the emergency department without delaying help or diagnosing",
        },
        {
            "title": "Home-Grow Soil Moisture Meter & Sensor Guide",
            "url": "https://bigbudman.com/gear/home-grow-soil-moisture-meter-sensor-buying-guide/",
            "department": "gear",
            "portfolio_label": "Exploration",
            "search_intent": "compare no-purchase checks and root-zone sensor systems by technology, medium, placement, verification, ownership cost, and return fit",
        },
        {
            "title": "Publisher Identity and Trust Schema",
            "url": "https://bigbudman.com/editorial-policy/",
            "department": "trust",
            "portfolio_label": "Authority-expansion",
            "search_intent": "connect machine-readable publisher identity, editorial principles, ownership, ethics, and corrections to the same visible trust pages readers can audit",
        },
    ],
    "search_console": {
        "report_generated": "2026-12-03",
        "window": "2026-11-03 through 2026-11-30",
        "decision": "No item is primarily data-led. The actionable position-8 vape-disposal page had already been materially reinforced on November 29, so the report prevented a duplicate rather than directing another page.",
        "ignored_as_weak_or_irrelevant": "Arkansas, Illinois, and The Wife had only two to five impressions; branded navigation was not editorial demand; Blue Dream terms remained around positions 49-56. Those samples were too small, duplicative, or distant to steer this release.",
    },
    "authority": {"action": "Published a citation-ready emergency-care handoff card; connected it to established poisoning, co-use, response-log, and clinical-handoff pages; and exposed honest publisher principles, ownership, ethics, and correction URLs through validated trust schema. No outreach was sent and no speculative target was logged."},
    "monetization": {"affiliate_links_added": 0, "reason": "No approved affiliate program or tracking ID is configured. The moisture-meter guide supplies a high-intent technology comparison, exact-system record, response test, first-year cost, return-window acceptance check, and no-purchase baseline without a merchant, model, live price, rating, stock, discount, image, or paid placement."},
    "image_qa": {"editorial_placements": 0, "affiliate_or_product_images": 0, "note": "No new or changed image was needed. The emergency record, sensor tables, and established brand assets communicate the work more accurately than an unverified hospital, patient, plant, device, merchant, or product photograph."},
    "freshness_surfaces": {
        "https://bigbudman.com/guides/": "2026-12-06",
        "https://bigbudman.com/gear/": "2026-12-06",
        "https://bigbudman.com/guides/cannabis-emergency-care-handoff-record/": "2026-12-06",
        "https://bigbudman.com/gear/home-grow-soil-moisture-meter-sensor-buying-guide/": "2026-12-06",
        "https://bigbudman.com/guides/cannabis-overconsumption-poisoning-response/": "2026-12-06",
        "https://bigbudman.com/guides/cannabis-product-response-experience-log/": "2026-12-06",
        "https://bigbudman.com/guides/cannabis-and-alcohol-mixing-risks/": "2026-12-06",
        "https://bigbudman.com/guides/how-to-talk-to-doctor-about-cannabis/": "2026-12-06",
        "https://bigbudman.com/gear/home-grow-watering-tools-buying-guide/": "2026-12-06",
        "https://bigbudman.com/gear/home-grow-soil-coco-hydro-media-comparison/": "2026-12-06",
        "https://bigbudman.com/gear/home-grow-ph-ec-meter-buying-guide/": "2026-12-06",
        "https://bigbudman.com/guides/new-york-home-cannabis-grow-planner/": "2026-12-06",
        "https://bigbudman.com/editorial-policy/": "2026-12-06",
        "https://bigbudman.com/updates/": "2026-12-06",
        "https://bigbudman.com/site-index/": "2026-12-06"
    },
    "surfaces": [
        "emergency escalation, exposure timeline, exact-product evidence, co-exposures, observations, printable handoff, and Poison Control/CDC/MedlinePlus sources",
        "soil-moisture measurement families, medium and placement fit, response testing, three-option comparison, ownership cost, acceptance, and EPA/USDA/Extension sources",
        "NewsMediaOrganization identity, publishing principles, ethics, corrections, masthead, ownership, automated trust-schema validation, and visible editorial policy",
        "guide and gear hubs, reciprocal topic-cluster links, updates, site index, search, feed, sitemap, inventory, source ledger, and discovery status"
    ],
}


RELEASE_SOURCE_LEDGER = {
    "generated": "2026-12-06",
    "scope_note": "This ledger covers only official or primary sources materially reviewed for the December 6, 2026 release. It is not a claim that every historical source on BigBudMan.com was rechecked on this date, and it cannot certify later changes on an external site.",
    "entries": [
        {
            "page": "https://bigbudman.com/guides/cannabis-emergency-care-handoff-record/",
            "label": "Authority-expansion",
            "reviewed": "2026-12-06",
            "official_sources": [
                {"url": "https://www.poison.org/first-aid-for-poisonings", "role": "Emergency red flags and immediate response"},
                {"url": "https://www.poison.org/how-to-get-help-from-poison-control", "role": "Poison Help questions and container record"},
                {"url": "https://www.cdc.gov/cannabis/faq/", "role": "Severe cannabis reactions and help route"},
                {"url": "https://www.cdc.gov/cannabis/health-effects/poisoning.html", "role": "Edible poisoning and child-exposure risks"},
                {"url": "https://medlineplus.gov/ency/patientinstructions/000718.htm", "role": "Poisoning information and emergency evaluation"},
            ],
        },
        {
            "page": "https://bigbudman.com/gear/home-grow-soil-moisture-meter-sensor-buying-guide/",
            "label": "Exploration",
            "reviewed": "2026-12-06",
            "official_sources": [
                {"url": "https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/irrigation/soil-moisture-sensors-for-irrigation-scheduling", "role": "Sensor families, placement, calibration, and limitations"},
                {"url": "https://www.epa.gov/watersense/soil-moisture-based-irrigation-controllers", "role": "Soil-moisture controller purpose"},
                {"url": "https://www.epa.gov/sites/production/files/2021-02/documents/watersense_specification_for_soil_moisture-based_irrigation_controllers.pdf", "role": "Sensor/controller scope and specification"},
                {"url": "https://www.ars.usda.gov/research/publications/publication/?seqNo115=337720", "role": "Major sensor technologies"},
                {"url": "https://www.nrcs.usda.gov/getting-assistance/other-topics/organic/nrcs-assistance-for-organic-farmers/irrigation-and-water-management", "role": "Site-specific irrigation-management context"},
            ],
        },
        {
            "page": "https://bigbudman.com/editorial-policy/",
            "label": "Authority-expansion",
            "reviewed": "2026-12-06",
            "official_sources": [
                {"url": "https://schema.org/NewsMediaOrganization", "role": "Publisher type and trust-policy properties"},
                {"url": "https://schema.org/docs/news.html", "role": "News publisher markup model and policy properties"},
            ],
        },
    ],
}
