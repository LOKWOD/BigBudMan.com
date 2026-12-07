"""December 7, 2026 editorial release.

This release adds a respiratory-safety handoff for people with asthma or
COPD, a product-neutral home-grow leak-protection buying guide, and a clearer
health decision map on the guide hub. Search Console is used as a restraint:
the available samples are too small, distant, or recently reinforced to
justify another page in those query families.
"""

from content_guides import table


RESPIRATORY_GUIDE = {
    "path": "guides/cannabis-asthma-copd-respiratory-symptom-guide/index.html",
    "title": "Cannabis, Asthma & COPD: Respiratory Safety | Big Bud Man",
    "description": "Separate cannabis smoke and vape exposure from asthma or COPD symptoms, urgent warning signs, action plans, exact-product records, and the clinician handoff.",
    "category": "Cannabis, asthma, COPD, and respiratory symptom safety",
    "keywords": "cannabis asthma COPD smoke vape wheeze cough shortness of breath flare action plan inhaler clinician handoff lung health",
    "h1": "Protect the breath.<br>Preserve the evidence.",
    "dek": "A cough, wheeze, chest symptom, or change in breathing needs an urgency lane before a cannabis debate. Separate the person’s established action plan, exact exposure, observable change, other triggers, response, and clinical handoff.",
    "read_time": "19 min read",
    "published": "December 7, 2026",
    "updated": "December 7, 2026",
    "notice": "General U.S. respiratory-safety education—not diagnosis, an asthma or COPD action plan, a treatment recommendation, a route recommendation, or individualized medical advice. Follow the person’s current clinician-written plan. Call 911 for severe trouble breathing, inability to speak normally because of breathlessness, blue or gray lips or nails, confusion or reduced alertness, or when the prescribed emergency plan says to call. Do not delay help to finish this page.",
    "takeaways": [
        "Use the urgent-care gate first. A webpage cannot grade a flare, check oxygen, hear breath sounds, or decide whether a prescribed rescue plan worked.",
        "Cannabis smoke contains many of the same toxins and irritants as tobacco smoke and is linked with cough, mucus, and bronchitis symptoms; evidence about COPD development is still incomplete.",
        "Vaping avoids combustion but is not a clean-air control and has its own product, device, aerosol, and lung-injury uncertainties. Do not translate ‘not smoke’ into ‘safe for asthma or COPD.’",
        "Keep the exact cannabis product, route, device or combustion method, tobacco or nicotine, environmental trigger, medicine/action-plan step, symptoms, clock, and response in separate fields.",
        "A route change is a clinician conversation, not a treatment claim. Non-inhaled products introduce different timing, impairment, interaction, and poisoning risks and are not automatically appropriate.",
    ],
    "sections": [
        (
            "urgent",
            "Use the breathing-safety gate before the worksheet",
            table(
                ["Observed situation", "Action", "Record after help is moving"],
                [
                    ["Severe trouble breathing; cannot speak normally because of breathlessness; blue or gray lips/nails; confusion or reduced alertness", "Call 911 now", "Time found · location · last known baseline · observed change · dispatcher instructions"],
                    ["Prescribed asthma or COPD emergency treatment is not helping, or the written action plan directs emergency care", "Follow the current clinician-written plan and emergency route", "Plan version · medicine/device used · time · observed response · next instruction"],
                    ["New or worsening cough, wheeze, chest tightness, mucus, or breathlessness without the emergency signs above", "Stop the exposure, move away from smoke or aerosol, and contact the clinician or plan-designated service promptly", "Baseline · exact change · exposure · other triggers · medicines · function"],
                    ["No symptoms; planning a conversation about cannabis and lung disease", "Bring the exact product and exposure pattern to the clinician who manages the respiratory condition", "Purpose · route · frequency · smoke/vape source · medicines · action plan · questions"],
                ],
            ) + '<p>NHLBI advises people with asthma to use a clinician-created written action plan, and its COPD guidance lists emergency signs such as difficulty catching breath or talking, blue or gray lips or nails, reduced alertness, a very fast heartbeat, or prescribed treatment not working. Those sources inform the gate; this page does not create personal thresholds.</p>',
        ),
        (
            "route-evidence",
            "Keep route evidence and uncertainty visible",
            table(
                ["Exposure lane", "What the evidence can support", "What it cannot prove"],
                [
                    ["Smoked cannabis", "Combustion exposes the lungs to irritants, toxins, and carcinogens; regular smoking is associated with cough, mucus, and bronchitis symptoms", "That one exposure caused a particular flare, or that the absence of immediate symptoms means no harm"],
                    ["Vaped cannabis", "No combustion does not mean no lung exposure; aerosol, device, ingredients, source, and product integrity matter", "That a vape is safe for asthma/COPD, or that an unverified device or oil is equivalent to a studied product"],
                    ["Tobacco or nicotine co-use", "Separate products, wraps, cigarettes, nicotine vapes, timing, and symptoms because mixed exposure changes interpretation", "That cannabis alone explains the event"],
                    ["Non-inhaled cannabis", "It removes smoke or aerosol from that use event", "That it is safe, medically suitable, fast, dose-equivalent, or free of impairment, interaction, or poisoning risk"],
                    ["Household or occupational exposure", "Source, room, ventilation state, proximity, task, dust, fragrance, cleaning chemical, mold, pollen, and smoke can be logged", "That an air cleaner or one sensor eliminates the source or identifies the medical cause"],
                ],
            ),
        ),
        (
            "baseline-change",
            "Separate the usual baseline from the change",
            '''<div class="note-template"><div><span>USUAL BASELINE</span><i>Typical cough/wheeze/mucus/breathlessness · sleep · stairs/walking · work or care tasks</i></div><div><span>ACTION PLAN</span><i>Clinician · condition · plan date/version · emergency route · prescribed devices/medicines</i></div><div><span>EXACT CHANGE</span><i>First symptom · time · severity in ordinary words · function lost · trend · recovery</i></div><div><span>CANNABIS EXPOSURE</span><i>Product · route · source · THC/CBD label · amount if known · time · smoke/device · lot</i></div><div><span>OTHER EXPOSURES</span><i>Tobacco/nicotine · infection symptoms · dust/mold/pollen · fragrances/chemicals · heat/cold · exertion</i></div><div><span>MEDICINE + RESPONSE</span><i>Prescribed step · device · time · observed response · side effect · advice received</i></div><div><span>MEASURES ALREADY USED</span><i>Only established personal readings or clinician-directed monitoring · device · time · limitations</i></div><div><span>HANDOFF</span><i>Who was called · time · instructions · transport · next review · questions</i></div></div><p>Do not invent a peak-flow, pulse-oximeter, respiratory-rate, or symptom threshold from a general website. If the person already has clinician-directed measurements, preserve the device, technique, baseline, time, value, and action-plan interpretation together.</p>''',
        ),
        (
            "action-plan",
            "Keep the written action plan in control",
            '''<ol class="numbered-list"><li><b>Find the current plan.</b><p>Record its date, clinician, emergency instructions, prescribed medicines and devices, and where the authoritative copy is kept.</p></li><li><b>Do not rewrite it around cannabis.</b><p>A product label, budtender comment, online dose rule, strain name, or perceived short-term relief cannot replace respiratory treatment or a clinician’s plan.</p></li><li><b>Record what actually happened.</b><p>Use times and observable changes. Do not use “worked” unless the intended outcome, time window, and remaining symptoms are stated.</p></li><li><b>Flag technique and access questions.</b><p>Bring the actual inhaler, spacer, nebulizer component, instructions, refill status, and barriers to the clinician or pharmacist; this page cannot assess technique.</p></li><li><b>Close the loop.</b><p>Record who reviewed the event, what changed in the plan, what remains uncertain, and when the next check occurs.</p></li></ol>''',
        ),
        (
            "handoff",
            "Copy or print the respiratory exposure handoff",
            '''<div class="note-template"><div><span>URGENT GATE</span><i>911/plan/clinician route · call time · instructions · current location</i></div><div><span>PERSON + CONDITION</span><i>Asthma/COPD/other diagnosis if known · usual baseline · clinician · plan version</i></div><div><span>SYMPTOM CLOCK</span><i>Last usual baseline · exposure time · first change · worst point · current state</i></div><div><span>EXACT PRODUCT</span><i>Name · form · source · cannabinoids · ingredients · lot · label photos</i></div><div><span>INHALATION SYSTEM</span><i>Smoke/device · cartridge/material · temperature/settings if known · cleaning/change history</i></div><div><span>OTHER TRIGGERS</span><i>Tobacco/nicotine · infection signs · dust/mold/pollen · fragrance/chemical · weather · exertion</i></div><div><span>PLAN RESPONSE</span><i>Prescribed medicine/device · time · observed change · advice · treatment not working?</i></div><div><span>FUNCTION + SAFETY</span><i>Talking · walking · sleep · driving/work/care tasks · transport · sober support</i></div><div><span>QUESTIONS</span><i>Cause uncertainty · route discussion · action-plan review · technique · follow-up</i></div></div><p><button class="print-button" type="button" onclick="window.print()">Print this respiratory handoff</button></p><p>Blank and “unknown” are valid. A qualified record is safer than false precision.</p>''',
        ),
        (
            "household",
            "Use source control before cleaner claims",
            table(
                ["Control layer", "Practical question", "Boundary"],
                [
                    ["Avoid the source", "Can smoking or vaping occur away from the person and shared air, where lawful?", "A cracked window or fragrance does not remove the source"],
                    ["Separate the space", "Is there a truly separate air path, door, schedule, and household agreement?", "Air can move through doors, halls, ducts, and pressure differences"],
                    ["Ventilation and filtration", "Is equipment correctly sized, placed, maintained, and safe for the space?", "Filtration does not make indoor smoking or vaping safe and does not treat asthma or COPD"],
                    ["Record recurrence", "Do date, room, source, duration, symptom, plan response, and building condition show a pattern?", "A pattern supports a conversation; it does not prove medical causation"],
                ],
            ) + '<p>For a shared-air problem, use the <a href="../cannabis-smoke-odor-neighbor-shared-air-plan/">smoke and odor shared-air plan</a>. For equipment claims, use the <a href="../../gear/air-purifier-cannabis-smoke-odor-guide/">air-purifier guide</a> without treating a purchase as source control.</p>',
        ),
        (
            "sources",
            "Authoritative respiratory sources",
            '''<div class="official-links"><a href="https://www.cdc.gov/cannabis/health-effects/lung-health.html" rel="noopener"><b>CDC: Cannabis and Lung Health</b><span>Smoke constituents, lung-tissue harm, bronchitis symptoms, and evidence limits ↗</span></a><a href="https://www.nhlbi.nih.gov/health/asthma/treatment-action-plan" rel="noopener"><b>NHLBI: Asthma Treatment and Action Plan</b><span>Clinician-written action plans, trigger control, and emergency planning ↗</span></a><a href="https://www.nhlbi.nih.gov/health/asthma/attacks" rel="noopener"><b>NHLBI: Asthma Attack</b><span>Action-plan use and emergency escalation ↗</span></a><a href="https://www.nhlbi.nih.gov/health/copd/symptoms" rel="noopener"><b>NHLBI: COPD Symptoms</b><span>Flare triggers, symptom changes, and emergency signs ↗</span></a><a href="https://www.cdc.gov/cannabis/faq/" rel="noopener"><b>CDC: Cannabis Frequently Asked Questions</b><span>THC vaping and EVALI background, product evidence, and uncertainty ↗</span></a><a href="https://medlineplus.gov/asthma.html" rel="noopener"><b>MedlinePlus: Asthma</b><span>Symptoms, triggers, diagnosis, and treatment overview ↗</span></a></div><p class="micro">Sources reviewed December 7, 2026. The page translates official emergency, exposure, and action-plan guidance into a record; it does not add a diagnosis, personal threshold, treatment, or safe-use claim.</p>''',
        ),
    ],
    "related": [
        ("guides/cannabis-smoke-vape-lung-health-guide/", "LUNG EVIDENCE", "Compare smoke, aerosol, product, route, symptom, and evidence boundaries"),
        ("guides/cannabis-allergy-symptom-exposure-guide/", "ALLERGY + EXPOSURE", "Separate respiratory symptoms from plant, smoke, dust, ingredient, and workplace exposures"),
        ("guides/cannabis-nicotine-tobacco-co-use-guide/", "NICOTINE + TOBACCO", "Keep cigarettes, wraps, nicotine vapes, cannabis, timing, symptoms, and support in distinct records"),
        ("guides/how-to-talk-to-doctor-about-cannabis/", "CLINICIAN HANDOFF", "Bring the exact product, medicine list, action plan, timeline, function, and questions"),
    ],
}


LEAK_GUIDE = {
    "path": "gear/home-grow-leak-detector-water-shutoff-buying-guide/index.html",
    "title": "Home-Grow Leak Detector & Water Shutoff Guide | Big Bud Man",
    "description": "Compare water alarms, sensor cables, flow monitors, and shutoff systems by leak map, installation, alerts, fail state, testing, and cost.",
    "category": "Home-grow leak detector and automatic water shutoff buying guide",
    "keywords": "home grow water leak detector alarm sensor cable flow monitor automatic shutoff valve irrigation flood prevention buying guide",
    "h1": "Map the leak.<br>Then choose the control.",
    "dek": "A floor puck, sensor cable, flow monitor, point-of-use valve, and whole-home shutoff solve different failure modes. Start with water paths, damage consequences, plumbing boundaries, alert ownership, fail state, and a real acceptance test.",
    "read_time": "20 min read",
    "published": "December 7, 2026",
    "updated": "December 7, 2026",
    "notice": "Independent, product-neutral shopping and property-risk education for lawful adults 21+—not cultivation permission, plumbing or electrical instruction, an insurance promise, code approval, a crop recipe, or a guarantee against leaks, flooding, fire, mold, or property damage. No product, model, merchant, image, price, rating, or affiliate offer was tested, ranked, or endorsed. Follow current law, lease, insurance, plumbing, electrical, fire-sprinkler, building, and manufacturer requirements; use qualified trades where required.",
    "takeaways": [
        "Map credible leak sources, water travel, drains, electrical hazards, occupied space, neighboring property, and the person who can act before choosing hardware.",
        "A point sensor detects water only where it touches; a cable covers a path; a flow monitor infers abnormal use; a valve must be correctly sized and authorized to stop the intended supply.",
        "Do not place a whole-home device where it could disable a fire-sprinkler supply or another critical system. Confirm the plumbing layout and code/installer boundary first.",
        "Compare local audible alarms, remote alerts, power and internet loss, valve position, manual override, accessibility, data retention, batteries, maintenance, support, returns, and recalls.",
        "Run an authorized acceptance test before the return window closes: detect, alert, identify the owner, verify valve action if applicable, restore safely, and record the result without creating uncontrolled water damage.",
    ],
    "sections": [
        (
            "leak-map",
            "Build the leak and consequence map",
            table(
                ["Map field", "What to record", "Why it changes the purchase"],
                [
                    ["Water sources", "Supply line · reservoir · pump · irrigation tubing · drain · condensate · humidifier/dehumidifier · sink", "Determines whether contact, flow, pressure, or equipment-state detection fits"],
                    ["Failure modes", "Loose fitting · split tube · overflow · blocked drain · siphon · stuck valve · pump run-on · cracked container", "One sensor type rarely covers every failure"],
                    ["Water travel", "Low points · wall penetrations · trays · flooring · ceiling below · neighboring unit", "A sensor must be where early water will actually arrive"],
                    ["Consequences", "People · electrical equipment · structure · belongings · mold-prone material · other units", "Sets response time, shutoff, and escalation needs"],
                    ["Response owner", "On-site adult · remote owner · landlord · building staff · plumber · emergency route", "An alert without a capable responder is only a notification"],
                    ["Constraints", "Lease · insurance · plumbing type · valve access · fire sprinkler · internet · cellular signal · disability access", "May rule out installation, cloud-only alerts, or inaccessible controls"],
                ],
            ),
        ),
        (
            "technology",
            "Match the technology to the failure",
            table(
                ["System", "Best question", "Primary blind spot"],
                [
                    ["Point moisture alarm", "Did water reach this exact low point?", "Misses water that travels elsewhere; usually cannot identify source or stop flow"],
                    ["Rope/cable sensor", "Did water contact any part of this defined path?", "Coverage depends on routing, contact, reset, cleaning, and controller limits"],
                    ["Reservoir level/overflow sensor", "Did level cross a defined point?", "Does not prove a downstream leak or safe plumbing state"],
                    ["Flow monitor", "Is the measured pattern abnormal for the system?", "Thresholds can miss slow leaks or flag normal irrigation; may depend on learning, power, and cloud service"],
                    ["Point-of-use shutoff", "Can this branch or appliance supply be stopped?", "Does not protect upstream or unrelated sources and must fail safely for the job"],
                    ["Point-of-entry automatic shutoff", "Can the building supply be stopped after detected or inferred leakage?", "Installation, sprinkler separation, false shutoff, access, code, and household consequences are substantial"],
                ],
            ) + '<p>EPA WaterSense distinguishes point-of-use devices near a fixture or appliance from point-of-entry devices on the main supply. EPA does not label these products; evaluate the exact system and installer requirements instead of treating WaterSense as a product certification here.</p>',
        ),
        (
            "shutoff-boundary",
            "Draw the shutoff boundary before buying",
            '''<ul class="checklist"><li>Identify the exact pipe, branch, valve, normal flow, pressure, diameter, material, orientation, clearance, and accessible manual shutoff.</li><li>Confirm whether the proposed valve is inline, clamp-on, motorized around an existing valve, or part of another controller—and whether a licensed plumber or permit is required.</li><li>Identify every service downstream: drinking water, toilets, appliances, irrigation, medical needs, tenants, pets, boilers, humidification, and any other critical use.</li><li>Protect fire-sprinkler and fire-suppression supplies. EPA warns that homes with sprinkler systems may need a fire-sprinkler professional so a leak device does not interfere with suppression.</li><li>Define the fail state for power loss, low battery, lost internet, sensor fault, frozen valve, controller restart, and false alarm. “Smart” is not a fail-safe description.</li><li>Make manual override reachable, labeled, illuminated if needed, and usable by the actual responder. Do not hide the only control behind an app or inaccessible equipment.</li></ul>''',
        ),
        (
            "alerts-data",
            "Audit the alert and data chain",
            table(
                ["Layer", "Acceptance question", "Exit condition"],
                [
                    ["Local alarm", "Can the right person hear or see it through doors, fans, hearing needs, and sleep?", "No accessible local signal where immediate action is needed"],
                    ["Remote alert", "Which phones/accounts receive push, text, email, or call alerts, and what happens after a service change?", "Alert depends on unverified internet, subscription, permission, or account owner"],
                    ["Location identity", "Does the alert name the exact room/zone/sensor rather than only a device nickname?", "Responder cannot find the source quickly"],
                    ["Power", "Battery life, replacement warning, backup, outlet/GFCI fit, restart behavior, and low-power test?", "Silent failure or unknown state after outage"],
                    ["Data", "What is stored locally or in cloud, for how long, who can access/export/delete it, and what does it reveal?", "Required history or privacy controls are absent"],
                    ["Support", "Can the maker supply instructions, firmware policy, reset path, compatibility, parts, warranty, and recall route?", "The control becomes unsupported before the property risk ends"],
                ],
            ),
        ),
        (
            "compare",
            "Compare three complete options—including no purchase",
            table(
                ["Option", "System record", "First-year cost"],
                [
                    ["A · No new device", "Trays/secondary containment · hose and fitting inspection · manual shutoff access · on-site checks · written response", "Containment/labels/maintenance · labor/time · remaining uncovered loss"],
                    ["B · Local detection", "Point/cable/level sensors · placement map · audible/visible alarm · batteries · test schedule · response owner", "Hardware + batteries + mounting + maintenance + replacement"],
                    ["C · Connected detection/shutoff", "Sensors/flow monitor · valve and installer · network/account · local/remote alerts · override · fail state · service", "Hardware + install/permit + subscription + batteries/power + maintenance + support/replacement"],
                ],
            ) + '<p>Compare the same credible failure and response time across all three. Do not reward an option merely for having an app, more sensors, a claimed savings percentage, or a shutoff it is not authorized to control.</p>',
        ),
        (
            "acceptance",
            "Run the return-window acceptance test",
            '''<ol class="numbered-list"><li><b>Preserve the return right.</b><p>Record seller, exact model, serial, included parts, condition, return deadline, fees, warranty, support, and installation limits before altering plumbing or packaging.</p></li><li><b>Verify the installed map.</b><p>Match every sensor, cable, controller, valve, account, and label to the documented source and response owner.</p></li><li><b>Use a controlled maker-approved test.</b><p>Test contact or flow simulation without releasing uncontrolled water, energizing wet equipment, bypassing protection, or creating property damage.</p></li><li><b>Observe the whole chain.</b><p>Record detection time, local and remote alerts, location name, recipient, valve position if applicable, manual override, restoration, and fault messages.</p></li><li><b>Test loss states safely.</b><p>Use documented procedures for low battery, offline service, restart, and sensor fault. Do not disconnect critical systems or defeat fire protection.</p></li><li><b>Decide before the deadline.</b><p>Keep, correct, return, or escalate based on the original leak map—not sunk cost or app polish.</p></li></ol>''',
        ),
        (
            "wet-response",
            "Respond safely when water is already present",
            '''<div class="callout"><h3>People first; electricity and structure second; equipment evidence after.</h3><p>Do not enter standing water near energized equipment or touch wet electrical devices. Use the building’s emergency, utility, landlord, electrician, plumber, and insurance routes as the situation requires. If it is safe and authorized, stop the water at the known manual control. Preserve photos, alert times, valve state, affected areas, device history, and instructions without delaying emergency response.</p></div><p>CPSC advises keeping electrical equipment away from wet locations and using qualified evaluation for wet electrical systems. A leak detector does not certify a wet space safe to enter, dry, re-energize, or reuse.</p>''',
        ),
        (
            "sources",
            "Official water and electrical safety sources",
            '''<div class="official-links"><a href="https://www.epa.gov/watersense/leak-detection-and-flow-monitoring-devices" rel="noopener"><b>EPA WaterSense: Leak Detection and Flow Monitoring Devices</b><span>Device categories, notifications, shutoff features, installation, and product-label boundary ↗</span></a><a href="https://www.epa.gov/system/files/documents/2026-02/ws-products-leak-flow-guide.pdf" rel="noopener"><b>EPA WaterSense: Leak Detection Guide for Homeowners</b><span>Selection, installation, alerts, testing, maintenance, and sprinkler-system cautions ↗</span></a><a href="https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10180TF.txt" rel="noopener"><b>EPA WaterSense Labeled Homes Technical Sheet</b><span>Point-of-entry and point-of-use technologies and fire-sprinkler considerations ↗</span></a><a href="https://www.cpsc.gov/safety-education/safety-guides/electronics-and-electrical-home/gfci-fact-sheet" rel="noopener"><b>CPSC: GFCI Fact Sheet</b><span>Wet-location shock protection and testing context ↗</span></a><a href="https://www.cpsc.gov/safety-education/safety-guides/home/electrical-safety" rel="noopener"><b>CPSC: Electrical Safety</b><span>Home electrical hazard and qualified-repair guidance ↗</span></a></div><p class="micro">Sources reviewed December 7, 2026. The comparison framework is original editorial analysis built from official device and safety guidance. No product was tested, ranked, linked for sale, or certified by Big Bud Man.</p>''',
        ),
    ],
    "related": [
        ("gear/home-grow-watering-tools-buying-guide/", "WATERING SYSTEM", "Map containers, pumps, tubing, fittings, runoff, cleaning, and manual inspection beside detection"),
        ("gear/home-grow-electrical-load-circuit-planner/", "ELECTRICAL BOUNDARY", "Keep water paths, GFCI protection, circuit loads, placement, and qualified work in one room record"),
        ("guides/cannabis-home-fire-safety-plan/", "HOME EMERGENCY PLAN", "Connect leak response to alarms, escape, wet electrical equipment, batteries, and household roles"),
        ("gear/cannabis-gear-comparison-worksheet/", "COMPARISON WORKSHEET", "Compare exact systems, evidence, support, recalls, returns, and ownership cost"),
    ],
}


NEW_GUIDES = [RESPIRATORY_GUIDE]
NEW_GEAR = [LEAK_GUIDE]


RECIPROCAL_LINKS = {
    "guides/cannabis-smoke-vape-lung-health-guide/index.html": [
        ("guides/cannabis-asthma-copd-respiratory-symptom-guide/", "ASTHMA + COPD HANDOFF", "Use the urgent gate, written action plan, exact exposure, baseline change, other triggers, response, and clinician handoff"),
    ],
    "guides/cannabis-allergy-symptom-exposure-guide/index.html": [
        ("guides/cannabis-asthma-copd-respiratory-symptom-guide/", "RESPIRATORY ACTION PLAN", "Separate allergy questions from asthma/COPD baseline, smoke or vape exposure, emergency signs, and the current clinician-written plan"),
    ],
    "guides/cannabis-nicotine-tobacco-co-use-guide/index.html": [
        ("guides/cannabis-asthma-copd-respiratory-symptom-guide/", "BREATHING-SYMPTOM RECORD", "Keep cannabis, cigarettes, wraps, nicotine vapes, environmental triggers, medicines, symptoms, and response on distinct clocks"),
    ],
    "guides/how-to-talk-to-doctor-about-cannabis/index.html": [
        ("guides/cannabis-asthma-copd-respiratory-symptom-guide/", "ASTHMA + COPD VISIT", "Bring the exact exposure, action plan, baseline, symptom change, medicines, function, and questions"),
    ],
    "gear/home-grow-watering-tools-buying-guide/index.html": [
        ("gear/home-grow-leak-detector-water-shutoff-buying-guide/", "LEAK PROTECTION", "Map credible failures, water paths, sensors, alerts, shutoff boundary, response owner, acceptance test, and ownership cost"),
    ],
    "gear/home-grow-electrical-load-circuit-planner/index.html": [
        ("gear/home-grow-leak-detector-water-shutoff-buying-guide/", "WATER + ELECTRICITY", "Keep leak paths, wet-location hazards, power loss, GFCI context, manual shutoff, and qualified work in the room plan"),
    ],
    "guides/cannabis-home-fire-safety-plan/index.html": [
        ("gear/home-grow-leak-detector-water-shutoff-buying-guide/", "WATER-DAMAGE RESPONSE", "Connect alarms and escape planning to wet electrical equipment, leak isolation, fire-sprinkler boundaries, and the response owner"),
    ],
    "gear/cannabis-gear-comparison-worksheet/index.html": [
        ("gear/home-grow-leak-detector-water-shutoff-buying-guide/", "LEAK-SYSTEM COMPARISON", "Compare no purchase, local detection, and connected shutoff by fit, fail state, test, service, return, and first-year cost"),
    ],
}

REVIEWED_RELATED_PATHS = set(RECIPROCAL_LINKS)


EDITORIAL_POLICY_APPEND = '''<section><h2>December 7 respiratory and leak-control protocol</h2><p>Respiratory coverage puts emergency signs and the person’s clinician-written asthma or COPD action plan ahead of route comparisons, keeps smoke and aerosol evidence inside current source limits, and records the exact exposure, baseline change, other triggers, prescribed response, function, and handoff without diagnosing or recommending a substitute route. Leak-control coverage separates point sensors, cable sensors, level sensors, flow monitors, point-of-use valves, and whole-home shutoffs; requires the plumbing, fire-sprinkler, power, alert, manual-override, acceptance-test, and response-owner boundaries; and keeps no purchase valid. The guide hub now exposes a health decision map so urgent, medicine, pregnancy, mental-health, respiratory, and clinician-handoff needs reach established pages through explicit crawl paths. Search Console’s small legal, strain, branded, and distant-position samples were too weak or recently addressed to redirect the release.</p></section>'''


PUBLICATION_MANIFEST = {
    "publication_date": "2026-12-07",
    "page_count": 2,
    "pages": [
        {
            "title": "Cannabis, Asthma & COPD: Respiratory Safety",
            "url": "https://bigbudman.com/guides/cannabis-asthma-copd-respiratory-symptom-guide/",
            "department": "guides",
            "portfolio_label": "Authority-expansion",
            "search_intent": "separate urgent respiratory signs, a current asthma or COPD action plan, cannabis smoke or vape exposure, other triggers, response, function, and the clinician handoff",
        },
        {
            "title": "Home-Grow Leak Detector & Water Shutoff Guide",
            "url": "https://bigbudman.com/gear/home-grow-leak-detector-water-shutoff-buying-guide/",
            "department": "gear",
            "portfolio_label": "Exploration",
            "search_intent": "compare local water alarms, sensor cables, flow monitors, point-of-use valves, and whole-home shutoff systems by leak map, fit, fail state, response, testing, and ownership cost",
        },
    ],
    "improvements": [
        {"portfolio_label": "Authority-expansion", "name": "Respiratory safety and clinician-handoff asset"},
        {"portfolio_label": "Exploration", "name": "Leak detection and automatic shutoff buying guide"},
        {"portfolio_label": "Authority-expansion", "name": "Health decision map and reciprocal crawl-path upgrade"},
    ],
    "search_console": {
        "report_generated": "2026-12-03",
        "window": "2026-11-03 through 2026-11-30",
        "decision": "No item is primarily Data-led. The position-8 vape-disposal opportunity was materially reinforced on November 29 and is not repeated; the report therefore served as a duplication guardrail while the release expands distinct respiratory and property-risk needs.",
        "ignored_as_weak_or_irrelevant": "Arkansas, Illinois, The Wife, and adult-use terms had two to five impressions; branded navigation is not editorial demand; Blue Dream terms were around positions 49-56. Those samples were too small, duplicative, branded, or distant to steer the batch.",
    },
    "authority": {"action": "Published a citation-ready respiratory exposure and symptom handoff card, added an explicit health decision map to the guide hub, and created reciprocal contextual paths from established lung-health, allergy, nicotine, clinician, watering, electrical, fire-safety, and gear-comparison pages. No outreach was sent and no speculative target was logged."},
    "monetization": {"affiliate_links_added": 0, "reason": "No approved affiliate program or tracking ID is configured. The commercial improvement is a high-intent, product-neutral leak-system comparison with a leak map, no-purchase baseline, three-option framework, first-year cost fields, exact-system fit, return-window acceptance test, recalls/support checks, and clear exit conditions—without a merchant, model, live price, rating, stock claim, discount, or paid placement."},
    "image_qa": {"editorial_placements": 0, "affiliate_or_product_images": 0, "note": "No new or changed image was needed. Evidence tables, decision maps, and printable records communicate the work without an unverifiable patient, device, plumbing, grow-room, merchant, or product photograph. Existing brand assets remain unchanged."},
    "freshness_surfaces": {
        "https://bigbudman.com/guides/": "2026-12-07",
        "https://bigbudman.com/gear/": "2026-12-07",
        "https://bigbudman.com/guides/cannabis-asthma-copd-respiratory-symptom-guide/": "2026-12-07",
        "https://bigbudman.com/gear/home-grow-leak-detector-water-shutoff-buying-guide/": "2026-12-07",
        "https://bigbudman.com/guides/cannabis-smoke-vape-lung-health-guide/": "2026-12-07",
        "https://bigbudman.com/guides/cannabis-allergy-symptom-exposure-guide/": "2026-12-07",
        "https://bigbudman.com/guides/cannabis-nicotine-tobacco-co-use-guide/": "2026-12-07",
        "https://bigbudman.com/guides/how-to-talk-to-doctor-about-cannabis/": "2026-12-07",
        "https://bigbudman.com/gear/home-grow-watering-tools-buying-guide/": "2026-12-07",
        "https://bigbudman.com/gear/home-grow-electrical-load-circuit-planner/": "2026-12-07",
        "https://bigbudman.com/guides/cannabis-home-fire-safety-plan/": "2026-12-07",
        "https://bigbudman.com/gear/cannabis-gear-comparison-worksheet/": "2026-12-07",
        "https://bigbudman.com/editorial-policy/": "2026-12-07",
        "https://bigbudman.com/updates/": "2026-12-07",
        "https://bigbudman.com/site-index/": "2026-12-07"
    },
    "surfaces": [
        "respiratory emergency gate, smoke and vape evidence boundaries, baseline-change record, action-plan boundary, printable handoff, household source control, and CDC/NHLBI/MedlinePlus sources",
        "leak-source map, technology comparison, shutoff and fire-sprinkler boundary, alert and data chain, three-option comparison, first-year cost, acceptance test, wet-electrical response, and EPA/CPSC sources",
        "guide-hub health decision map, guide and gear cards, reciprocal topic-cluster paths, editorial policy, updates, site index, search, feed, canonical and legacy sitemap, inventory, source ledger, and discovery status"
    ],
}


RELEASE_SOURCE_LEDGER = {
    "generated": "2026-12-07",
    "scope_note": "This ledger covers official sources materially reviewed for the December 7, 2026 release. It does not claim that every historical external source was rechecked on this date and cannot certify later changes.",
    "entries": [
        {
            "page": "https://bigbudman.com/guides/cannabis-asthma-copd-respiratory-symptom-guide/",
            "label": "Authority-expansion",
            "reviewed": "2026-12-07",
            "official_sources": [
                {"url": "https://www.cdc.gov/cannabis/health-effects/lung-health.html", "role": "Cannabis smoke constituents, respiratory symptoms, and evidence limits"},
                {"url": "https://www.nhlbi.nih.gov/health/asthma/treatment-action-plan", "role": "Clinician-written asthma action plans"},
                {"url": "https://www.nhlbi.nih.gov/health/asthma/attacks", "role": "Asthma-attack escalation"},
                {"url": "https://www.nhlbi.nih.gov/health/copd/symptoms", "role": "COPD flare triggers and emergency signs"},
                {"url": "https://www.cdc.gov/cannabis/faq/", "role": "THC vaping and EVALI background"},
                {"url": "https://medlineplus.gov/asthma.html", "role": "Asthma symptoms, triggers, and care overview"},
            ],
        },
        {
            "page": "https://bigbudman.com/gear/home-grow-leak-detector-water-shutoff-buying-guide/",
            "label": "Exploration",
            "reviewed": "2026-12-07",
            "official_sources": [
                {"url": "https://www.epa.gov/watersense/leak-detection-and-flow-monitoring-devices", "role": "Device categories, alerts, shutoff, installation, and label boundary"},
                {"url": "https://www.epa.gov/system/files/documents/2026-02/ws-products-leak-flow-guide.pdf", "role": "Homeowner selection, testing, maintenance, and sprinkler cautions"},
                {"url": "https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10180TF.txt", "role": "Point-of-entry and point-of-use system considerations"},
                {"url": "https://www.cpsc.gov/safety-education/safety-guides/electronics-and-electrical-home/gfci-fact-sheet", "role": "GFCI wet-location electrical safety context"},
                {"url": "https://www.cpsc.gov/safety-education/safety-guides/home/electrical-safety", "role": "Household electrical safety and qualified repair"},
            ],
        },
        {
            "page": "https://bigbudman.com/guides/",
            "label": "Authority-expansion",
            "reviewed": "2026-12-07",
            "official_sources": [
                {"url": "https://www.nhlbi.nih.gov/health/asthma/treatment-action-plan", "role": "Respiratory action-plan routing boundary"},
                {"url": "https://www.cdc.gov/cannabis/health-effects/lung-health.html", "role": "Respiratory exposure routing boundary"},
            ],
        },
    ],
}
