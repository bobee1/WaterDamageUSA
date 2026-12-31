"""Build 8 Part 2, page 4: Special property types hub (#315). Writes the page source file."""
import json
from pathlib import Path

FM = {
    "seo": {
        "primary": "water damage in condos, apartments and mobile homes",
        "competitor": "mobilehomeliving.org/water-damage-restoration-for-mobile-homes (deepest; condo hub puroclean.com Howell ~1,500)",
        "competitor_words": 2300,
        "terms": ["condo", "apartment", "mobile home", "manufactured home", "townhouse", "co-op", "historic",
                  "master policy", "HO-6", "HOA", "landlord", "tenant", "property manager", "unit above",
                  "common element", "belly wrap", "particleboard", "subfloor", "skirting", "plaster",
                  "high-rise", "vacant", "insurance"],
    },
    "path": "/services/condo-apartment-mobile-home-water-damage/",
    "type": "service",
    "parents": [["Services", "/services/"]],
    "title": "Condo, Apartment & Mobile Home Water Damage | DryRestorians",
    "description": "Water damage in condos, apartments, mobile homes, townhouses and older homes: who to call, who pays, and how drying and repairs differ by property.",
    "h1": "Water Damage in Condos, Apartments and Mobile Homes",
    "crumb": "Condos, apartments & mobile homes",
    "priority": "0.8",
    "reviewed": "December 31, 2026",
    "lead": "Water damage in a condo can spread to the units below, in a rental it involves a landlord and a tenant, and in a mobile home it hides under the floor in the belly wrap. DryRestorians crews adjust the drying, the paperwork and the people they coordinate with to the kind of property you live in.",
    "chips": ["Condos, co-ops and townhouses", "Apartments and rentals", "Mobile, manufactured and older homes"],
    "service": {"name": "Water damage restoration for condos, apartments and mobile homes", "serviceType": "Water damage restoration for multi-unit, manufactured and older homes"},
    "about": [["Water damage", "https://en.wikipedia.org/wiki/Water_damage"]],
    "mentions": [["Condominium", "https://en.wikipedia.org/wiki/Condominium"],
                 ["Apartment", "https://en.wikipedia.org/wiki/Apartment"],
                 ["Manufactured housing", "https://en.wikipedia.org/wiki/Manufactured_housing"]],
    "hero": {"src": "/img/condo-apartment-building-with-balconies.webp", "src_small": "/img/condo-apartment-building-with-balconies-800.webp",
             "w": 1400, "h": 933, "alt": "Mid-rise condo and apartment building with glass balconies against a blue sky"},
    "faq_title": "Questions about water damage by property type",
    "faq": [
        {"q": "Who pays for water damage from the condo above me?",
         "a": "It depends on where the water came from, your association's rules and the type of master policy. Water from a common pipe or the roof is usually the association's to fix. Water from a neighbor's appliance or tub may fall on the neighbor's policy, the master policy or yours, depending on the bylaws and whether anyone was negligent. Your own HO-6 policy usually covers your belongings."},
        {"q": "What should a tenant do when an apartment has water damage?",
         "a": "Stop the water if you can, take photos, move your belongings, and tell the landlord or property manager right away, in writing if possible. The landlord handles repairs to the building. Your renters insurance, if you have it, covers your belongings and may pay for a place to stay."},
        {"q": "Why is water damage worse in a mobile home?",
         "a": "Many mobile and manufactured homes use particleboard or OSB subfloors that swell and weaken when wet. Water from a leak often runs down and collects in the plastic belly wrap under the floor, where it soaks the insulation and can't drain. Ducts also run under the floor and can sag or come loose."},
        {"q": "Can a mobile home be saved after a flood?",
         "a": "Often, if it is dried and repaired correctly. Submerged insulation, floor decking, electrical parts and appliances usually need to be replaced, and the home should be inspected before it is lived in again. Some states require licensed contractors for these repairs."},
        {"q": "Are water damage repairs different in older and historic homes?",
         "a": "Yes. Plaster walls, old wood floors and trim can often be saved if they are dried slowly instead of torn out. Drying too fast can crack plaster and wood, and older homes may contain lead paint or asbestos that must be tested before anything is cut out."},
        {"q": "How does a restoration company work with a condo association?",
         "a": "The crew stops the water, checks every unit and common area it reached, and shares moisture readings and photos with the association, the property manager and each owner's insurer. Clear records help settle who pays for what."},
        {"q": "Does a vacant or seasonal home need special care?",
         "a": "Yes. A leak in an empty home can run for days before anyone notices, and some policies limit coverage when a home is vacant for a long time. Shut off the water or have someone check the home regularly, and read the vacancy terms in your policy."},
    ],
    "sources": [
        ["Washington State Office of the Insurance Commissioner: Learn how condo insurance works", "https://www.insurance.wa.gov/insurance-resources/condo-insurance/learn-how-condo-insurance-works"],
        ["Minnesota Department of Labor and Industry: Manufactured home flood damage guidance", "https://www.dli.mn.gov/sites/default/files/pdf/manufactured-home-flood.pdf"],
        ["AccuServe: Drying mobile homes", "https://www.accuserve.com/blog/drying-mobile-homes"],
        ["State Historical Society of North Dakota: Saving your flood-damaged older and historic buildings", "https://www.history.nd.gov/hp/PDFinfo/Saving-Your-Flood-Damaged-Older-and-Historic-Buildings_ND-Jul11.pdf"],
    ],
}

BODY = """
<p class="quick"><strong>Quick answer:</strong> Water damage in condos, apartments and mobile homes needs the same fast extraction and drying as any home, but more people and different materials are involved. In condos and apartments, water spreads between units, and the association, landlord, neighbors and several insurers may share the cost. In mobile homes, water hides in the belly wrap under the floor and soaks particleboard. Older homes need slower drying to save plaster and wood. Call {{phone}} and tell us what kind of property it is.</p>

<h2>How the type of property changes the job</h2>
<div class="table-scroll"><table>
<thead><tr><th>Property</th><th>What's different</th><th>Who's usually involved</th></tr></thead>
<tbody>
<tr><td>Condo or co-op</td><td>Water moves into units below and common areas; shared pipes and walls</td><td>Owner, neighbors, association or board, property manager, master and HO-6 insurers</td></tr>
<tr><td>Apartment or rental</td><td>Tenant reports it; landlord controls repairs and access</td><td>Tenant, landlord or property manager, landlord's insurer, tenant's renters insurer</td></tr>
<tr><td>Townhouse</td><td>Shared walls; the HOA may cover the roof and exterior</td><td>Owner, attached neighbors, HOA</td></tr>
<tr><td>Mobile or manufactured home</td><td>Particleboard floors, belly wrap, ducts under the floor</td><td>Owner, park management if in a park, insurer</td></tr>
<tr><td>Older or historic home</td><td>Plaster, old wood, possible lead paint or asbestos</td><td>Owner, insurer, sometimes a preservation office or architect</td></tr>
<tr><td>High-rise</td><td>Water can travel many floors; elevators and shafts</td><td>Building engineer, management, many owners or tenants</td></tr>
<tr><td>Vacant or seasonal home</td><td>Leaks run unnoticed for days</td><td>Owner, caretaker, insurer</td></tr>
</tbody></table></div>
<p>RVs, campers and boats also get water damage, but they are repaired by RV and marine shops, not home restoration crews.</p>
{{cta:Water damage in a condo, apartment or mobile home? Call DryRestorians, 24/7.}}

<h2>Condos and co-ops</h2>
<p>In a condo building, water rarely stays in one unit. A failed washer hose on the fourth floor can drip into three units below and the hallway. That means the crew has to find every wet ceiling, wall and floor, often in homes that belong to different people.</p>
<p>The space between floors is the hard part. Water soaks into the subfloor of the unit above and the ceiling of the unit below, and it can sit in that cavity for days while both rooms look dry. Crews take moisture readings from both sides and may need to open the ceiling below so the cavity can dry. Without that step, mold and a musty smell often show up weeks later.</p>
<h3>When water comes from the unit above</h3>
<ol class="steps">
<li><strong>Tell the neighbor and the building.</strong> Knock on the door above, then call the property manager or building maintenance. Someone needs to stop the water at the source.</li>
<li><strong>Protect your unit.</strong> Put buckets under drips, move belongings and keep people out from under a sagging ceiling. See <a href="/services/ceiling-water-damage/">ceiling water damage repair</a>.</li>
<li><strong>Take photos.</strong> Photograph the ceiling, walls, floors and damaged items, with dates.</li>
<li><strong>Call your own insurer</strong> and get the association's master policy details from the manager.</li>
<li><strong>Start drying fast.</strong> Waiting for everyone to agree on who pays lets mold start. Mitigation can begin while the claim is sorted out.</li>
</ol>
<h3>Master policies and HO-6 policies</h3>
<p>Most condo owners are covered by two policies. The <a href="https://www.insurance.wa.gov/insurance-resources/condo-insurance/learn-how-condo-insurance-works">Washington State Insurance Commissioner explains</a> that the association's master policy covers certain losses to the community, while the owner's HO-6 policy covers the unit's interior, belongings and liability. How far each one reaches depends on the type of master policy.</p>
<div class="table-scroll"><table>
<thead><tr><th>Master policy type</th><th>What the association's policy covers</th><th>What owners usually cover</th></tr></thead>
<tbody>
<tr><td>All-in</td><td>The exterior and all interior finishes</td><td>Belongings, and often the master deductible</td></tr>
<tr><td>All-in, excluding improvements</td><td>The unit up to its original finishes</td><td>Upgrades the owner added, plus belongings</td></tr>
<tr><td>Bare walls (walls-out)</td><td>The structure, up to the drywall and subfloor</td><td>All interior finishes, plus belongings</td></tr>
</tbody></table></div>
<p>Common elements, like shared pipes, the roof and hallways, are usually the association's responsibility. Your bylaws decide the details. Owners may also be charged part of the master policy deductible or a special assessment, which loss assessment coverage on an HO-6 policy can help pay. Read <a href="/blog/does-condo-insurance-cover-water-damage/">does condo insurance cover water damage</a> for common scenarios.</p>

<h3>Co-ops</h3>
<p>In a co-op, you own shares in the corporation that owns the building, not the unit itself. The co-op's building policy works much like a condo master policy, and shareholders usually carry their own policy for belongings, improvements and liability. The proprietary lease and house rules decide who repairs what, so read them before work starts and send copies of photos and moisture readings to the managing agent.</p>

<h2>Apartments and rental homes</h2>
<p>In a rental, the landlord owns the building and controls repairs, and the tenant owns the belongings. Both have jobs to do.</p>
<p><strong>If you rent:</strong></p>
<ul class="checklist">
<li>Stop the water if you can safely reach the valve</li>
<li>Tell the landlord or property manager right away, and follow up in writing</li>
<li>Photograph the damage and your belongings</li>
<li>Move your things to a dry area and keep receipts for anything you buy</li>
<li>Call your renters insurer for your belongings and any hotel costs</li>
</ul>
<p><strong>If you own or manage the property:</strong></p>
<ul class="checklist">
<li>Stop the source and check the units next to and below it</li>
<li>Start extraction and drying the same day to limit mold and repair costs</li>
<li>Keep tenants informed about access times, noise from equipment and expected dry dates</li>
<li>Document moisture readings, photos and what was removed for your insurer</li>
<li>Check local rules on repairs and on rent or relocation when a unit can't be lived in</li>
</ul>
<p>Drying equipment runs day and night and needs power, so crews schedule visits around tenants. For more on who pays for what, read <a href="/blog/does-renters-insurance-cover-water-damage/">does renters insurance cover water damage</a>. Larger apartment complexes are handled like <a href="/services/commercial-water-damage/">commercial water damage</a> jobs, with one plan for many units.</p>

<h2>Mobile and manufactured homes</h2>
<figure class="figure"><img src="/img/mobile-home-with-skirting-and-wooden-steps-800.webp" srcset="/img/mobile-home-with-skirting-and-wooden-steps-800.webp 800w, /img/mobile-home-with-skirting-and-wooden-steps.webp 1400w" sizes="(max-width: 900px) 100vw, 640px" width="800" height="533" loading="lazy" decoding="async" alt="Single-wide mobile home with metal siding, dark skirting and wooden entry steps on a lawn"><figcaption>Behind the skirting, the belly wrap under the floor can hold water from a leak long after the floor looks dry.</figcaption></figure>
<p>Manufactured homes are built differently, so water behaves differently in them. Many have particleboard or OSB subfloors, which swell and lose strength when wet. Under the floor, insulation is held in place by a plastic sheet called the belly wrap or bottom board.</p>
<p>When a supply line leaks, the water runs down and often pools in that belly wrap. <a href="https://www.accuserve.com/blog/drying-mobile-homes">AccuServe's drying guide</a> notes that the belly has to be inspected and drained first, and that wet insulation must be dried or removed. Ducts also run under the floor. Flexible ducts can fill with water, sag and pull away from the floor vents, so they need checking too.</p>
<h3>How we dry a mobile home</h3>
<ol class="steps">
<li><strong>Stop the leak</strong> and shut off power to wet areas.</li>
<li><strong>Remove standing water</strong> from floors and carpet.</li>
<li><strong>Open and drain the belly</strong> where water collected, and pull out soaked insulation.</li>
<li><strong>Check the ducts</strong> under the floor and reconnect or replace damaged sections.</li>
<li><strong>Dry under the home</strong> by sending warm, dry air from dehumidifiers into the belly, with readings taken each day.</li>
<li><strong>Replace swollen subfloor</strong> sections, then reseal the belly wrap and skirting.</li>
</ol>
<h3>After a flood</h3>
<p>Floods are harder on manufactured homes than a pipe leak. The <a href="https://www.dli.mn.gov/sites/default/files/pdf/manufactured-home-flood.pdf">Minnesota Department of Labor and Industry</a> advises removing the belly board to inspect the floor, and replacing submerged belly insulation and floor decking. It also calls for replacing submerged electrical parts, the furnace and the water heater, and having a licensed electrician test every circuit. Its guide warns not to remove interior walls while replacing floor decking, since those walls help hold the home together. Check whether your state requires licensed contractors for these repairs, and keep the home's HUD label and data plate intact.</p>
<p>Also check the foundation. Floodwater can wash out soil under piers and loosen anchors and tie-downs.</p>

<h3>Preventing leaks in a mobile home</h3>
<ul>
<li><strong>Check the belly wrap</strong> once a year from the skirting access panel. Patch tears so insulation stays dry and animals stay out.</li>
<li><strong>Protect pipes under the home</strong> with heat tape and insulation in cold climates, and keep skirting intact so cold wind can't reach them.</li>
<li><strong>Put a pan under the water heater</strong> with a drain line, and replace old supply lines with braided steel.</li>
<li><strong>Look for soft spots</strong> near the tub, toilet, kitchen sink and washer. A soft floor usually means a slow leak has already soaked the particleboard.</li>
<li><strong>Keep gutters and grading working</strong> so rain drains away from the home instead of pooling under it.</li>
</ul>

<h2>Townhouses</h2>
<p>Townhouses share walls with the homes on each side, so a leak can cross into a neighbor's unit through the wall cavity. In many communities, the HOA covers the roof and exterior and each owner covers the inside. If a roof or exterior wall leak causes the damage, report it to the HOA quickly and start drying while the claim is reviewed. Burst pipes in shared walls are common in cold snaps; see <a href="/services/burst-pipe-water-damage/">burst pipe water damage</a>.</p>

<h2>High-rise buildings</h2>
<p>In a tower, one leak can travel down many floors through ceilings, pipe chases, electrical rooms and elevator shafts. The building engineer usually controls the water risers and can shut off a zone, so call building staff first. A broken sprinkler head is a common cause in high-rises; see <a href="/services/fire-sprinkler-water-damage/">fire sprinkler water damage</a>. Crews check every floor below the source, protect elevators and electrical rooms, and work with management on access to each unit, since water often shows up several floors down before anyone upstairs knows there is a leak.</p>

<h2>Older and historic homes</h2>
<p>Older homes are often built with materials worth saving: plaster on wood lath, old-growth wood floors and trim, and wood windows. Fast tear-out is not always the right call.</p>
<ul>
<li><strong>Dry slowly and evenly.</strong> High heat and very fast drying can crack plaster and split old wood.</li>
<li><strong>Let wood breathe.</strong> The <a href="https://www.history.nd.gov/hp/PDFinfo/Saving-Your-Flood-Damaged-Older-and-Historic-Buildings_ND-Jul11.pdf">North Dakota historic buildings guide</a> notes that rot from a one-time soaking is usually minor if wood can air dry, and that problems start when wet wood is sealed in.</li>
<li><strong>Save plaster when you can.</strong> Remove only plaster that is badly sagging or falling. Let the rest dry, then check it.</li>
<li><strong>Test before cutting.</strong> Homes built before 1978 may have lead paint, and older homes may have asbestos in plaster, flooring or pipe wrap. Test before materials are removed.</li>
<li><strong>Ask about local rules.</strong> Homes in historic districts may need approval before exterior changes.</li>
</ul>

<h2>Vacant, seasonal and second homes</h2>
<p>A leak in an empty home can run for days. By the time someone visits, water may have reached several rooms and mold may have started. Some policies limit coverage when a home sits empty for a long stretch. To lower the risk, shut off the main water valve when you leave, keep the heat on in winter, install leak sensors that send alerts, and have someone check the home regularly. See <a href="/blog/how-to-prevent-frozen-pipes/">how to prevent frozen pipes</a>.</p>

<h2>How we handle jobs with many people involved</h2>
<ul class="checklist">
<li>One point of contact for owners, tenants, managers and adjusters</li>
<li>A moisture map for each unit and common area the water reached</li>
<li>Photos and drying records each party's insurer can use</li>
<li>Work scheduled around residents, with access arranged through management</li>
<li><a href="/services/contents-restoration/">Contents pack-out</a> when belongings need to leave during repairs</li>
<li>Drying, then <a href="/services/water-damage-repair/">repairs</a> in the right order across units</li>
</ul>
{{cta:Leak spreading between units or under a mobile home? Call DryRestorians for fast drying.}}

<p class="doc-line"><strong>Local note:</strong> Condo towers in <a href="/locations/florida/miami/">Miami</a> and <a href="/locations/florida/fort-lauderdale/">Fort Lauderdale</a> often see leaks travel down several floors from one unit. Mobile and manufactured homes are common across the South, including <a href="/locations/louisiana/">Louisiana</a> and much of <a href="/locations/florida/">Florida</a>, where storms and high water reach under the floor. Historic homes in <a href="/locations/south-carolina/charleston/">Charleston</a> and <a href="/locations/louisiana/new-orleans/">New Orleans</a> need careful, slower drying to save plaster and old wood.</p>

{{faq}}

<h2>Related water damage services</h2>
{{related:ceiling-water-damage,water-mitigation,contents-restoration}}

{{helpful_guides:does-condo-insurance-cover-water-damage,does-renters-insurance-cover-water-damage,water-stain-on-ceiling}}

{{near_you}}

{{sources}}
"""

out = Path("/home/claude/waterdamageusa/src/pages/services/condo-apartment-mobile-home-water-damage.html")
out.write_text("---\n" + json.dumps(FM, ensure_ascii=False) + "\n---\n" + BODY)
print("wrote", out)
