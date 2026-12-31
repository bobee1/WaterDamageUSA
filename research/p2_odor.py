"""Build 8 Part 2, page 2: Water damage smell / odor removal (#276). Writes the page source file."""
import json
from pathlib import Path

FM = {
    "seo": {
        "primary": "water damage smell",
        "competitor": "steamaticrrv.com (Water damage smell)",
        "competitor_words": 800,
        "terms": ["water damage smell", "musty", "mold", "mVOC", "mildew", "sewage", "hydrogen sulfide", "rotten egg",
                  "natural gas", "carpet pad", "drywall", "subfloor", "crawl space", "ductwork", "dehumidifier",
                  "HEPA", "ozone", "hydroxyl", "fogging", "sealer", "moisture meter"],
    },
    "path": "/services/water-damage-odor-removal/",
    "type": "service",
    "parents": [["Services", "/services/"]],
    "title": "Water Damage Smell: Causes & Odor Removal | DryRestorians",
    "description": "Water damage smell won't go away? Learn what musty, sour or rotten-egg odors mean, where they hide and how odor removal after a leak works.",
    "h1": "Water Damage Smell: Causes and Odor Removal",
    "crumb": "Water damage odor removal",
    "priority": "0.8",
    "reviewed": "December 31, 2026",
    "lead": "A musty smell after a leak means something is still wet, and often that mold has started to grow. Fans and air fresheners won't fix it. DryRestorians crews find the wet materials, dry or remove them and clean the air, so the smell goes away and stays away.",
    "chips": ["Find the source, not just the smell", "Drying, cleaning and air scrubbing", "No guessing: moisture readings"],
    "service": {"name": "Water damage odor removal", "serviceType": "Odor removal and deodorization after water damage"},
    "about": [["Water damage", "https://en.wikipedia.org/wiki/Water_damage"]],
    "mentions": [["Mold", "https://en.wikipedia.org/wiki/Mold"],
                 ["Hydrogen sulfide", "https://en.wikipedia.org/wiki/Hydrogen_sulfide"],
                 ["Odor", "https://en.wikipedia.org/wiki/Odor"]],
    "hero": {"src": "/img/man-holding-nose-at-bad-smell-indoors.webp", "src_small": "/img/man-holding-nose-at-bad-smell-indoors-800.webp",
             "w": 1400, "h": 1050, "alt": "Man pinching his nose and frowning at a bad smell indoors"},
    "faq_title": "Water damage smell questions",
    "faq": [
        {"q": "What does water damage smell like?",
         "a": "Most people describe it as musty, earthy or like wet socks or a damp basement. A sour smell often comes from wet carpet pad or drywall. A rotten-egg or sewer smell points to sewage or sewer gas, or to a natural gas leak, which is an emergency."},
        {"q": "Is a water damage smell harmful?",
         "a": "The smell itself is a warning sign. A musty odor often means mold is growing, and the EPA says a moldy smell should be investigated. Sewer gas contains hydrogen sulfide, which is toxic at high levels. People with asthma, allergies or weak immune systems should stay out of musty or sewage-smelling areas until they are cleaned."},
        {"q": "How long does the smell last after water damage?",
         "a": "If the area is dried fast and nothing grew, a light damp smell often fades within a few days of drying. If the smell is still there a week or more after the leak, something is likely still wet or mold has grown, and it won't fade on its own."},
        {"q": "Why does my house still smell after the water was cleaned up?",
         "a": "Usually because water is still trapped where you can't see it: under flooring, in carpet pad, inside walls, under cabinets or in a crawl space. Surface drying with fans can leave these areas wet. Moisture readings show where the water is."},
        {"q": "Will an air freshener or ozone machine get rid of the smell?",
         "a": "Air fresheners only cover the smell for a while. The EPA says ozone at safe levels does not remove many odor-causing chemicals or mold, and high levels are only used in empty, controlled spaces. The fix is to dry and clean the source, then treat what's left."},
        {"q": "Can baking soda and vinegar remove a musty smell?",
         "a": "They can freshen a small, already dry area, like a closet or a rug that was damp for a short time. They won't fix wet drywall, soaked carpet pad, a wet subfloor or mold. If the smell comes back, the source is still there."},
        {"q": "Does insurance pay for odor removal after water damage?",
         "a": "If the water damage is covered, the drying, cleaning and deodorizing needed to restore the home are usually part of the claim. Odor from long-term leaks, mold limits or flood may be treated differently. Check your policy and talk to your adjuster before work starts."},
    ],
    "sources": [
        ["EPA: What does mold smell like?", "https://www.epa.gov/mold/what-does-mold-smell"],
        ["EPA: Ozone generators that are sold as air cleaners", "https://www.epa.gov/indoor-air-quality-iaq/ozone-generators-are-sold-air-cleaners"],
        ["OSHA: Hydrogen sulfide", "https://www.osha.gov/hydrogen-sulfide"],
        ["PHMSA: Recognizing and responding to natural gas emergencies", "https://primis.phmsa.dot.gov/comm/emergencyresponse.htm"],
        ["EPA: Mold remediation guide, Table 1 (responding to water damage within 24 to 48 hours)", "https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4"],
    ],
}

BODY = """
<p class="quick"><strong>Quick answer:</strong> A water damage smell is usually musty and earthy. It comes from wet materials and from mold that starts growing on them. The <a href="https://www.epa.gov/mold/what-does-mold-smell">EPA says</a> a moldy odor suggests mold is growing and should be checked. To remove it for good, the hidden water has to be found and dried, ruined materials removed, and the area cleaned before any deodorizing. Call {{phone}} if the smell won't go away.</p>

<h2>What the smell is telling you</h2>
<div class="table-scroll"><table>
<thead><tr><th>What you smell</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Musty, earthy, like a damp basement</td><td>Mold or mildew growing on wet materials</td><td>Find the moisture; see <a href="/services/mold-remediation/">mold remediation</a></td></tr>
<tr><td>Sour, like wet socks or a wet dog</td><td>Wet carpet pad, rugs, drywall or insulation</td><td>Dry or remove the wet materials soon</td></tr>
<tr><td>Rotten eggs or sewer</td><td>Sewer gas from a dry drain trap, a broken drain line or a sewage backup</td><td>See <a href="/services/sewage-cleanup/">sewage cleanup</a>; first rule out a gas leak</td></tr>
<tr><td>Rotten eggs near gas appliances</td><td>Possible natural gas leak</td><td>Leave now and call the gas company or 911</td></tr>
<tr><td>Stale, swampy or like standing water</td><td>Water pooled in a crawl space, basement or under a floor</td><td>Remove the water and dry the space</td></tr>
<tr><td>Burning or hot plastic after water reached outlets</td><td>Water in wiring or an appliance</td><td>Turn off power at the breaker if safe, and call an electrician</td></tr>
</tbody></table></div>

<h2>Rotten eggs? Rule out a gas leak first</h2>
<p>Natural gas has no smell of its own. Gas companies add an odorant so a leak smells like rotten eggs, the same smell as sewer gas. If you smell it near a gas stove, furnace, water heater or dryer, don't switch lights on or off and don't use anything that could make a spark. <a href="https://primis.phmsa.dot.gov/comm/emergencyresponse.htm">PHMSA's advice</a> is to leave the area and call 911 from somewhere well away from the leak. Call the gas company too. Only after the gas company says it isn't gas should you treat it as a water or sewer problem.</p>
<p>Sewer gas is a hazard too. It contains hydrogen sulfide, which <a href="https://www.osha.gov/hydrogen-sulfide">OSHA warns</a> can dull your sense of smell, so a fading smell doesn't always mean the gas is gone. Air out the area and keep people out until the source is fixed.</p>
{{cta:Musty or sewer smell after a leak? Call DryRestorians to find the source and remove it, 24/7.}}

<h2>Why the smell won't go away</h2>
<p>Molds give off gases called microbial volatile organic compounds, or mVOCs. The <a href="https://www.epa.gov/mold/what-does-mold-smell">EPA explains</a> that these gases are the source of the musty smell people link with mold. As long as something stays wet, mold and bacteria keep growing and the smell keeps coming back.</p>
<ul>
<li><strong>Water is hidden.</strong> Carpet pad, the subfloor, the inside of walls and cabinet bases can stay wet long after the surface feels dry.</li>
<li><strong>Drying was too slow.</strong> Mold can start in 24 to 48 hours. A room dried with a box fan over a week may have mold even if it looks fine.</li>
<li><strong>Porous materials soaked it up.</strong> Drywall, insulation, carpet pad and particleboard hold odor and moisture. Many can't be cleaned well enough and need to be cut out.</li>
<li><strong>The source is still leaking.</strong> A slow drip from a pipe, roof or drain keeps feeding the problem.</li>
<li><strong>Your nose got used to it.</strong> People who live with a smell stop noticing it. Ask a visitor, or step outside for a few minutes and come back in.</li>
</ul>
<p>Air fresheners, candles and sprays cover the smell for a few hours. They don't remove the cause, and the smell returns when they wear off.</p>

<h2>Where water damage odors hide</h2>
<figure class="figure"><img src="/img/blistered-peeling-paint-on-damp-wall-800.webp" srcset="/img/blistered-peeling-paint-on-damp-wall-800.webp 800w, /img/blistered-peeling-paint-on-damp-wall.webp 1400w" sizes="(max-width: 900px) 100vw, 640px" width="800" height="533" loading="lazy" decoding="async" alt="Close-up of a wall with blistered, flaking white paint and patches of bare plaster"><figcaption>Bubbling or flaking paint often means water is trapped in the wall behind it, a common source of a musty smell.</figcaption></figure>
<ul class="checklist">
<li>Carpet pad and the tack strip under wall-to-wall carpet</li>
<li>The bottom few inches of drywall and the insulation behind it</li>
<li>Under vinyl, laminate and hardwood floors, and the subfloor below</li>
<li>Sink and dishwasher cabinet bases and toe kicks</li>
<li>Crawl spaces, basements and the space under stairs</li>
<li>Ceiling cavities below bathrooms, laundry rooms and AC units</li>
<li>Ductwork and the drain pan of the furnace or air handler</li>
<li>Closets, stored boxes and upholstered furniture</li>
</ul>
<p>If the smell is strongest in one room or gets worse when the heat or AC runs, start there. A smell that spreads through the house when the system turns on points to the ductwork or the <a href="/services/hvac-water-damage/">HVAC system</a>. For walls, see <a href="/blog/signs-of-water-damage-in-walls/">signs of water damage in walls</a>.</p>

<h2>What you can do right now</h2>
<ol class="steps">
<li><strong>Check for gas.</strong> If the smell is like rotten eggs near gas appliances, leave and call for help first.</li>
<li><strong>Stop any leak.</strong> Close the water valve to the fixture or the main valve if water is still coming in.</li>
<li><strong>Air it out.</strong> Open windows when the air outside is drier than inside. Run bathroom and kitchen fans.</li>
<li><strong>Run a dehumidifier.</strong> Keep indoor humidity below about 50 percent. Empty the bucket often. See <a href="/blog/dehumidifier-for-water-damage/">choosing a dehumidifier for water damage</a>.</li>
<li><strong>Remove wet soft goods.</strong> Pull wet rugs, cushions, clothes and boxes out of the room. Wash what can be washed.</li>
<li><strong>Don't cover it up.</strong> Skip the sprays and candles for now, so you can tell whether the smell is getting better.</li>
<li><strong>Call for an inspection</strong> if the smell is still there after two or three days of drying, or if you see stains, swelling or mold. Call {{phone}}.</li>
</ol>

<h2>How we remove water damage odor</h2>
<h3>1. Find the source</h3>
<p>Technicians use a moisture meter and a thermal camera to find wet materials behind walls and under floors, and they trace the smell to where it is strongest. If there is an active leak, <a href="/services/water-leak-detection/">leak detection</a> finds it so it can be fixed.</p>
<h3>2. Dry the structure</h3>
<p>Dehumidifiers and air movers dry walls, floors and framing to a set moisture goal. This is the step that stops new odor from forming. See <a href="/services/water-mitigation/">water mitigation and structural drying</a>.</p>
<h3>3. Remove what can't be saved</h3>
<p>Soaked carpet pad, wet insulation and drywall that wicked up water or grew mold are cut out and bagged. The <a href="https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4">EPA's water damage table</a> lists wet insulation and ceiling tiles as materials to discard and replace.</p>
<h3>4. Clean and treat surfaces</h3>
<p>Framing, subfloors and hard surfaces are cleaned. Areas hit by sewage or floodwater get disinfected. Mold is cleaned off framing rather than just sprayed.</p>
<h3>5. Clean the air</h3>
<p>Air scrubbers with HEPA filters pull spores and dust out of the air while work goes on. If the ductwork carried the smell, it may need cleaning too.</p>
<h3>6. Deodorize what's left</h3>
<p>Once the source is gone, any lingering odor is treated. Depending on the job, crews may use thermal fogging, hydroxyl generators or, in an empty home, ozone. Stubborn odors on framing or concrete can be locked in with an odor-blocking sealer or primer before rebuilding.</p>
<h3>7. Confirm and rebuild</h3>
<p>Final moisture readings confirm everything is dry before new drywall, flooring or paint goes in. See <a href="/services/water-damage-repair/">water damage repair</a>.</p>

<h2>A note on ozone machines</h2>
<p>Ozone generators are sold as odor fixes, but they aren't a do-it-yourself tool. The <a href="https://www.epa.gov/indoor-air-quality-iaq/ozone-generators-are-sold-air-cleaners">EPA reports</a> that ozone at levels within public health standards doesn't remove many odor-causing chemicals, mold or bacteria. Ozone is a lung irritant, and high levels are only used in empty spaces under controlled conditions, so that no people or pets are exposed. Even then, it can't fix a smell from something that is still wet.</p>

<h2>DIY or professional?</h2>
<div class="table-scroll"><table>
<thead><tr><th>You can likely handle it</th><th>Call a professional</th></tr></thead>
<tbody>
<tr><td>A small, clean-water spill dried within a day</td><td>Water sat for more than 24 to 48 hours</td></tr>
<tr><td>A light damp smell that fades with airing</td><td>The smell is still there after days of drying, or keeps coming back</td></tr>
<tr><td>A damp rug or closet you can dry and wash</td><td>Carpet pad, drywall, subfloor or a crawl space got wet</td></tr>
<tr><td>No stains, swelling or visible mold</td><td>Stains, bubbling paint, swollen floors or mold spots</td></tr>
<tr><td>Clean water only</td><td>Sewage, floodwater or a rotten-egg smell</td></tr>
</tbody></table></div>

<h2>How long odor removal takes</h2>
<p>Drying usually takes three to five days for a clean-water leak, longer for floods, wet crawl spaces or dense materials. The smell often fades as readings drop. Tear-out and cleaning add a day or two. Deodorizing is the last step, and many treatments take hours, not days. If mold is involved, <a href="/blog/mold-after-water-damage/">mold cleanup</a> follows its own steps before the area is closed up.</p>

<h2>Insurance and odor removal</h2>
<p>When the water damage is covered, such as a burst pipe or an appliance that failed suddenly, the drying, cleaning and deodorizing needed to restore the home are usually part of the claim. A smell from a slow leak that went on for months may be denied as wear and tear. Many policies also cap mold coverage. Report the damage quickly, take photos and keep the crew's moisture readings. See <a href="/blog/does-homeowners-insurance-cover-water-damage/">does homeowners insurance cover water damage</a>.</p>
{{cta:Smell still there after the water's gone? Call DryRestorians for drying, cleaning and odor removal.}}

<p class="doc-line"><strong>Local note:</strong> In humid places like <a href="/locations/florida/">Florida</a>, <a href="/locations/louisiana/">Louisiana</a> and the Gulf Coast, wet materials start to smell faster and dry slower, so dehumidifiers matter more than open windows. In rainy <a href="/locations/washington/seattle/">Seattle</a> and <a href="/locations/oregon/portland/">Portland</a>, crawl spaces are a common source of musty smells. In the Midwest and Northeast, basements that flood in spring are the usual culprit, as in <a href="/locations/ohio/">Ohio</a>.</p>

{{faq}}

<h2>Related water damage services</h2>
{{related:mold-remediation,sewage-cleanup,water-mitigation}}

{{helpful_guides:mold-after-water-damage,signs-of-water-damage-in-walls,dehumidifier-for-water-damage}}

{{near_you}}

{{sources}}
"""

out = Path("/home/claude/waterdamageusa/src/pages/services/water-damage-odor-removal.html")
out.write_text("---\n" + json.dumps(FM, ensure_ascii=False) + "\n---\n" + BODY)
print("wrote", out)
