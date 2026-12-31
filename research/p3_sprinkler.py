"""Build 8 Part 2, page 3: Fire sprinkler water damage (#299). Writes the page source file."""
import json
from pathlib import Path

FM = {
    "seo": {
        "primary": "fire sprinkler water damage",
        "competitor": "servpro.com/resources/fire-damage/fire-sprinkler-risk-malfunction-accident-water-damage",
        "competitor_words": 1200,
        "terms": ["fire sprinkler water damage", "sprinkler head", "accidental discharge", "control valve", "riser",
                  "wet pipe", "dry pipe", "pre-action", "deluge", "Category 2", "rust", "gallons per minute",
                  "fire department", "sprinkler contractor", "ceiling", "drywall", "extraction", "dehumidifier",
                  "freez", "inspection", "insurance"],
    },
    "path": "/services/fire-sprinkler-water-damage/",
    "type": "service",
    "parents": [["Services", "/services/"]],
    "title": "Fire Sprinkler Water Damage Cleanup, 24/7 | DryRestorians",
    "description": "Fire sprinkler water damage cleanup after an accidental discharge or a fire: what to do first, why sprinkler water is dirty, drying, repairs, insurance.",
    "h1": "Fire Sprinkler Water Damage Cleanup",
    "crumb": "Fire sprinkler water damage",
    "priority": "0.8",
    "reviewed": "December 31, 2026",
    "lead": "A fire sprinkler head can pour out more than 10 gallons a minute until someone closes the valve, and the water that has sat in those pipes for years is often dark and smelly. DryRestorians crews extract it, clean what it touched and dry homes, condos and commercial buildings fast.",
    "chips": ["Accidental discharges and fires", "Homes, condos and commercial buildings", "Category 2 cleaning and drying"],
    "service": {"name": "Fire sprinkler water damage cleanup", "serviceType": "Water damage restoration after fire sprinkler discharge"},
    "about": [["Water damage", "https://en.wikipedia.org/wiki/Water_damage"]],
    "mentions": [["Fire sprinkler system", "https://en.wikipedia.org/wiki/Fire_sprinkler_system"],
                 ["Fire sprinkler", "https://en.wikipedia.org/wiki/Fire_sprinkler"],
                 ["Mold", "https://en.wikipedia.org/wiki/Mold"]],
    "hero": {"src": "/img/fire-sprinkler-riser-control-valve-gauges.webp", "src_small": "/img/fire-sprinkler-riser-control-valve-gauges-800.webp",
             "w": 1400, "h": 1050, "alt": "Fire sprinkler riser on a building wall with pressure gauges, an orange control valve wheel and a fire department connection"},
    "faq_title": "Fire sprinkler water damage questions",
    "faq": [
        {"q": "What should I do if a fire sprinkler goes off with no fire?",
         "a": "Get people away from the water and electrical hazards, then call the fire department or your monitoring company, since the system may already have sent an alarm. A building manager or sprinkler contractor closes the control valve. Turn off power to wet areas if you can do it safely, take photos and call for water removal."},
        {"q": "How much water does a fire sprinkler release?",
         "a": "A home sprinkler head typically flows about 10 to 26 gallons per minute, and commercial heads often flow more. It keeps flowing until the control valve is closed, so a discharge in an empty building can do a lot of damage in an hour."},
        {"q": "Does every sprinkler go off at once?",
         "a": "No. In the most common wet pipe systems, each head opens on its own when heat at that head reaches its set temperature, so usually only the head nearest a fire opens. Deluge systems are the exception: every head is open and water flows from all of them."},
        {"q": "Why is sprinkler water black and smelly?",
         "a": "Water in sprinkler pipes can sit for years without moving. It picks up rust, scale, sediment, pipe oils and bacteria, so it often comes out dark and smells bad. Restoration crews treat it as Category 2 (gray) water, and it can stain and contaminate porous materials."},
        {"q": "Who is responsible for sprinkler water damage in a condo or apartment?",
         "a": "It depends on what caused the discharge and on the building's rules. The association or landlord's policy usually covers the building, and your own condo or renters policy covers your belongings and the parts of the unit you own. If someone broke a head, their liability coverage may be involved."},
        {"q": "Does insurance cover fire sprinkler water damage?",
         "a": "Usually, for sudden discharges. Homeowners policies generally cover sudden and accidental water damage, and many commercial property policies cover both firefighting water and an accidental discharge. Commercial policies may require you to keep the system in service and report outages. Report the loss quickly and document everything."},
        {"q": "How long does it take to dry after a sprinkler discharge?",
         "a": "A small discharge caught quickly often dries in three to five days. Large discharges that run for hours, soak several floors or reach insulation and wall cavities take longer, plus time for tear-out and repairs."},
    ],
    "sources": [
        ["Frederick County, MD Division of Fire & Rescue Services: Sprinkler myths and facts", "https://frederickcountymd.gov/2350/Sprinkler-Myths-Facts"],
        ["Kansas State Fire Marshal: Home sprinklers", "https://firemarshal.ks.gov/234/Home-Sprinklers"],
        ["University of Michigan EHS: Flood damage remediation guideline (water categories)", "https://ehs.umich.edu/wp-content/uploads/2016/08/guidfdr.pdf"],
        ["Adjusters International: Automatic sprinkler system malfunctions", "https://www.adjustersinternational.com/pubs/insights-for-your-industry/AutoSprinklerSys/"],
        ["EPA: Mold remediation guide, Table 1 (responding to water damage within 24 to 48 hours)", "https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4"],
    ],
}

BODY = """
<p class="quick"><strong>Quick answer:</strong> Fire sprinkler water damage happens when a sprinkler head opens during a fire or by accident, and water flows until the control valve is closed. A home sprinkler flows about <a href="https://frederickcountymd.gov/2350/Sprinkler-Myths-Facts">10 to 26 gallons per minute</a>. Sprinkler water is often dirty from sitting in the pipes, so cleanup means extraction, cleaning, removing soaked materials and drying within 24 to 48 hours. Call {{phone}}.</p>

<h2>What to do first</h2>
<ol class="steps">
<li><strong>If there is a fire, get out and call 911.</strong> Don't try to stop the sprinklers. The fire department decides when it's safe to shut them off.</li>
<li><strong>If there is no fire, move people away.</strong> Keep everyone clear of the spray, wet floors, sagging ceilings and wet outlets.</li>
<li><strong>Call for help to close the valve.</strong> Most systems are monitored, so the fire department may already be on the way. A building manager, maintenance staff or sprinkler contractor closes the control valve. In larger buildings it is usually on the sprinkler riser, the main pipe with gauges and a valve wheel shown above. In a home, the valve is often near where the water main enters.</li>
<li><strong>Cut the power if it's safe.</strong> Switch off breakers for wet areas from a dry spot. Never step into standing water while the power is on.</li>
<li><strong>Take photos.</strong> Photograph the broken or open head, the wet rooms and damaged belongings before cleanup.</li>
<li><strong>Move what you can.</strong> Carry electronics, papers and small furniture out of the wet area.</li>
<li><strong>Call for water removal.</strong> Call {{phone}}. The sooner extraction starts, the less soaks into floors and walls below.</li>
</ol>
{{cta:Sprinkler head went off? Call DryRestorians for emergency water removal and drying, 24/7.}}
<p>A system that is shut off can't protect the building in a fire. A licensed sprinkler contractor should replace the head and put the system back in service as soon as possible. Some commercial policies also expect you to report the outage. See <a href="#insurance">insurance</a> below.</p>

<h2>How sprinkler systems cause water damage</h2>
<p>Each sprinkler head has a glass bulb or a metal link that holds back water under pressure. When the bulb breaks or the link melts, the head opens. The <a href="https://firemarshal.ks.gov/234/Home-Sprinklers">Kansas State Fire Marshal</a> notes that in a fire, usually only the sprinkler closest to the fire opens. <a href="https://frederickcountymd.gov/2350/Sprinkler-Myths-Facts">Frederick County Fire &amp; Rescue</a> adds that fire hoses use more than ten times as much water per minute. But in an accidental discharge with no one around, or on an upper floor, a single head can still soak several rooms and the floors below.</p>
<div class="table-scroll"><table>
<thead><tr><th>System type</th><th>How it works</th><th>What it means for water damage</th></tr></thead>
<tbody>
<tr><td>Wet pipe</td><td>Pipes are always full of water; each head opens on its own</td><td>Most common. Water flows the moment a head opens</td></tr>
<tr><td>Dry pipe</td><td>Pipes hold air; water enters when a head opens</td><td>Used in unheated spaces. Trapped water can freeze and crack fittings</td></tr>
<tr><td>Pre-action</td><td>A detector must trigger before water enters the pipes</td><td>Used where water damage would be costly, such as data or records rooms</td></tr>
<tr><td>Deluge</td><td>All heads are open; a valve releases water to all of them</td><td>Used for high-hazard areas. Water flows from every head at once</td></tr>
</tbody></table></div>

<h2>Common causes of accidental discharge</h2>
<p>Accidental discharges are rare, but when they happen, they are usually caused by physical damage or conditions around the head. <a href="https://frederickcountymd.gov/2350/Sprinkler-Myths-Facts">Frederick County Fire &amp; Rescue</a> notes that burned toast and cigarette smoke won't set off a sprinkler, and that accidents usually come from damage to the head or items hung from it.</p>
<ul>
<li><strong>Hits and bumps.</strong> A ladder, a box, a broom handle, a ball or a forklift strikes the head and breaks the bulb.</li>
<li><strong>Things hung from heads.</strong> Hangers, decorations or cables put weight on the head.</li>
<li><strong>Too much heat.</strong> Heads near skylights, attic spaces, heaters or ovens can reach their set temperature with no fire.</li>
<li><strong>Freezing.</strong> Water in pipes in unheated attics, garages, loading docks or dry systems that weren't fully drained can freeze and split a fitting.</li>
<li><strong>Corrosion.</strong> Old steel pipes rust from the inside, leading to pinhole leaks or failed fittings.</li>
<li><strong>Defects and bad installs.</strong> Faulty or recalled heads, damaged CPVC pipe or loose fittings can leak or burst.</li>
<li><strong>Painting or covering heads.</strong> Paint and tape can stop a head from working right and lead to damage when it's removed or replaced.</li>
</ul>

<h2>Why sprinkler water is dirty</h2>
<figure class="figure"><img src="/img/red-fire-sprinkler-alarm-bell-on-wall-800.webp" srcset="/img/red-fire-sprinkler-alarm-bell-on-wall-800.webp 800w, /img/red-fire-sprinkler-alarm-bell-on-wall.webp 1400w" sizes="(max-width: 900px) 100vw, 640px" width="800" height="600" loading="lazy" decoding="async" alt="Red sprinkler alarm bell mounted on a blue painted wall"><figcaption>The sprinkler alarm bell rings when water flows through the system, a sign a head is open somewhere in the building.</figcaption></figure>
<p>Water in sprinkler pipes can sit still for years. It picks up rust, scale, sediment and pipe oils, and bacteria can grow in it. When a head opens, the first water out is often black or brown and smells like rotten eggs or metal. It can stain ceilings, carpet and fabrics.</p>
<p>Restorers sort water damage into three categories. The <a href="https://ehs.umich.edu/wp-content/uploads/2016/08/guidfdr.pdf">University of Michigan's flood damage guideline</a> lists fire protection water as Category 2, or gray water, which has enough contamination to need careful cleaning. Category 2 water can become Category 3 if it sits for days or mixes with other contaminants. That's why sprinkler damage gets more cleaning than a clean-water pipe leak.</p>

<h2>How we clean up fire sprinkler water damage</h2>
<h3>1. Emergency response</h3>
<p>The crew checks that the system is shut off and the power is safe, then starts removing water. If the system is still flowing, they work with the building manager or sprinkler contractor to close the valve.</p>
<h3>2. Water extraction</h3>
<p>Truck-mounted and portable extractors pull water from carpet, hard floors and elevator pits. In multi-story buildings, the crew checks every floor below the open head. See <a href="/services/water-extraction/">water removal and extraction</a>.</p>
<h3>3. Moisture mapping</h3>
<p>Moisture meters and thermal cameras show how far water spread into walls, ceilings and floors, including units or suites below.</p>
<h3>4. Removing soaked materials</h3>
<p>Wet ceiling tiles, insulation, carpet pad and drywall that wicked up dirty water are removed. The <a href="https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4">EPA's water damage table</a> lists ceiling tiles and wet insulation as materials to discard and replace. For ceilings, see <a href="/services/ceiling-water-damage/">ceiling water damage repair</a>.</p>
<h3>5. Cleaning and treatment</h3>
<p>Surfaces the water touched are cleaned and treated with an antimicrobial, since sprinkler water is not clean water.</p>
<h3>6. Structural drying</h3>
<p>Dehumidifiers and air movers dry framing, subfloors and concrete to a set goal, with daily readings. See <a href="/services/water-mitigation/">water mitigation</a>.</p>
<h3>7. Contents and odor</h3>
<p>Furniture, files and stock are moved, cleaned and dried. Lingering smells from stagnant sprinkler water are treated after drying. See <a href="/services/contents-restoration/">contents restoration</a> and <a href="/services/water-damage-odor-removal/">water damage odor removal</a>.</p>
<h3>8. Repairs</h3>
<p>Drywall, ceilings, flooring and paint are rebuilt once everything is dry. See <a href="/services/water-damage-repair/">water damage repair</a>.</p>

<h2>Sprinklers in homes, condos and commercial buildings</h2>
<p><strong>Homes.</strong> Home systems usually feed off the house water supply. A discharge often soaks one room and the ceiling below it. Find your sprinkler shutoff now, before you need it.</p>
<p><strong>Condos and apartments.</strong> Water from one unit often runs into the units below and the hallways. The building's policy and each owner's policy may both be involved. See <a href="/blog/does-condo-insurance-cover-water-damage/">does condo insurance cover water damage</a>.</p>
<p><strong>Offices, stores and warehouses.</strong> Commercial heads can flow faster and run longer when no one is there to notice. Stock, records and equipment are at risk, and every day closed costs money. See <a href="/services/commercial-water-damage/">commercial water damage restoration</a>.</p>

<h2 id="insurance">Insurance for sprinkler water damage</h2>
<p>Homeowners policies generally cover sudden and accidental water damage, which includes most sprinkler discharges. <a href="https://www.adjustersinternational.com/pubs/insights-for-your-industry/AutoSprinklerSys/">Adjusters International notes</a> that many commercial property policies cover both water from firefighting and an accidental discharge. Some commercial policies add a protective safeguards rule that can limit coverage if the system was out of service and the insurer wasn't told.</p>
<ul class="checklist">
<li>Report the loss to your insurer or agent right away</li>
<li>Photograph the open or broken head and every wet area</li>
<li>Keep the broken head and any parts the contractor removes</li>
<li>List damaged property and keep receipts for repairs and cleanup</li>
<li>Don't throw away damaged items until the adjuster has seen them</li>
<li>If someone else broke the head, such as a contractor or mover, note who and when</li>
</ul>

<h2>Preventing sprinkler water damage</h2>
<ul>
<li><strong>Never hang anything from a sprinkler head</strong> or its pipes.</li>
<li><strong>Don't paint, tape or cover heads.</strong> Painted heads must be replaced, not cleaned.</li>
<li><strong>Keep the space heated.</strong> Pipes in attics, garages and loading docks need heat in cold weather, and dry systems must be drained properly.</li>
<li><strong>Protect heads in risky spots.</strong> Head guards help in gyms, warehouses and storage rooms.</li>
<li><strong>Tell workers where the heads are.</strong> Movers, painters and cable installers should know before they bring in ladders.</li>
<li><strong>Have the system inspected.</strong> Regular inspection and testing finds corrosion, leaks and recalled heads.</li>
<li><strong>Know where the valve is.</strong> Post its location and who can close it.</li>
</ul>
{{cta:Sprinkler discharge soaked a home, unit or business? Call DryRestorians for cleanup and drying.}}

<p class="doc-line"><strong>Local note:</strong> In cold-winter cities like <a href="/locations/minnesota/minneapolis/">Minneapolis</a>, <a href="/locations/illinois/chicago/">Chicago</a> and <a href="/locations/new-york/buffalo/">Buffalo</a>, frozen sprinkler lines in garages, attics and loading docks are a common cause of winter discharges. High-rise buildings in places like <a href="/locations/new-york/new-york/">New York City</a> can see water travel down many floors from one open head. In <a href="/locations/california/">California</a>, where new homes are built with fire sprinklers, a home discharge is a real risk for many owners, so it pays to know where the shutoff is.</p>

{{faq}}

<h2>Related water damage services</h2>
{{related:water-extraction,ceiling-water-damage,commercial-water-damage}}

{{helpful_guides:does-condo-insurance-cover-water-damage,water-stain-on-ceiling,how-to-prevent-frozen-pipes}}

{{near_you}}

{{sources}}
"""

out = Path("/home/claude/waterdamageusa/src/pages/services/fire-sprinkler-water-damage.html")
out.write_text("---\n" + json.dumps(FM, ensure_ascii=False) + "\n---\n" + BODY)
print("wrote", out)
