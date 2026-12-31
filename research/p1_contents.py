"""Build 8 Part 2, page 1: Contents restoration & pack-out (#265). Writes the page source file."""
import json
from pathlib import Path

FM = {
    "seo": {
        "primary": "contents restoration",
        "competitor": "servpro.com/services/cleaning-services/specialized-cleaning/packout-and-contents-restoration",
        "competitor_words": 850,
        "terms": ["contents restoration", "pack-out", "inventory", "salvageable", "climate-controlled", "furniture",
                  "textiles", "electronics", "documents", "photos", "freeze", "deodoriz", "pack-back", "adjuster",
                  "personal property coverage", "replacement cost"],
    },
    "path": "/services/contents-restoration/",
    "type": "service",
    "parents": [["Services", "/services/"]],
    "title": "Contents Restoration & Pack-Out Services | DryRestorians",
    "description": "Contents restoration after water damage: pack-out, inventory, cleaning and drying of furniture, clothes, electronics, papers and photos, then storage.",
    "h1": "Contents Restoration & Pack-Out After Water Damage",
    "crumb": "Contents restoration",
    "priority": "0.8",
    "reviewed": "December 31, 2026",
    "lead": "Water damages more than walls and floors. Contents restoration saves the things inside: furniture, clothes, electronics, papers and photos. DryRestorians crews list every item, pack out what needs to leave, clean and dry what can be saved and bring it back when the house is ready.",
    "chips": ["Room-by-room photo inventory", "Off-site cleaning and storage", "Records your adjuster can use"],
    "service": {"name": "Contents restoration and pack-out", "serviceType": "Contents restoration and pack-out after water damage"},
    "about": [["Water damage", "https://en.wikipedia.org/wiki/Water_damage"]],
    "mentions": [["Personal property", "https://en.wikipedia.org/wiki/Personal_property"],
                 ["Freeze-drying", "https://en.wikipedia.org/wiki/Freeze-drying"],
                 ["Mold", "https://en.wikipedia.org/wiki/Mold"]],
    "hero": {"src": "/img/wrapping-dishes-in-moving-box.webp", "src_small": "/img/wrapping-dishes-in-moving-box-800.webp",
             "w": 1400, "h": 933, "alt": "Person placing bubble-wrapped plates into a cardboard box to protect them during a move"},
    "faq_title": "Contents restoration questions",
    "faq": [
        {"q": "What is contents restoration?",
         "a": "Contents restoration is the cleaning, drying, deodorizing and repair of the things inside a home or business after water, fire or mold damage. It covers furniture, clothes, rugs, electronics, papers, photos and keepsakes. Items are restored on site or packed out to a facility, then returned when repairs are done."},
        {"q": "What is a pack-out?",
         "a": "A pack-out is when a restoration crew photographs, lists, wraps and boxes your belongings and moves them out of the house. Damaged items go to a cleaning facility. Undamaged items are stored so they stay safe during drying and repairs. Everything is tracked on an inventory and brought back in a pack-back."},
        {"q": "Do I need a pack-out after water damage?",
         "a": "Not always. If only one room is wet and the items are dry, moving them to another room may be enough. A pack-out makes sense when many rooms are affected, floors or walls must be removed, the water was dirty, or the home will be under repair for weeks."},
        {"q": "Does insurance pay for contents restoration and pack-out?",
         "a": "When the water damage itself is covered, many homeowners and renters policies pay to clean, store and restore belongings under personal property coverage, because restoring an item often costs less than replacing it. Limits and terms vary, so ask your adjuster before work starts and keep every inventory and invoice."},
        {"q": "How long does contents restoration take?",
         "a": "A small job can be done in a few days. A full pack-out often lasts as long as the repairs, which can be several weeks. Items are cleaned soon after they arrive at the facility, then stored until the house is ready."},
        {"q": "Can water-damaged electronics be saved?",
         "a": "Sometimes, if they stay unplugged and are not turned on while wet. A technician cleans and tests them. Electronics soaked in floodwater or sewage are often a loss, and anything with a battery that was submerged should be checked before use."},
        {"q": "Should I throw out water-damaged items myself?",
         "a": "Not before they are documented. Photograph everything and keep damaged items until your adjuster says they can go. Throwing things away early can make them hard to claim. Food and items soaked in sewage are the exception: photograph them, then follow your adjuster's advice."},
    ],
    "sources": [
        ["County of San Mateo Department of Emergency Management: Personal property and pack-outs", "https://www.smcgov.org/dem/personal-property"],
        ["FEMA: After the flood, advice for salvaging damaged family treasures", "https://www.fema.gov/fact-sheet/after-flood-advice-salvaging-damaged-family-treasures"],
        ["EPA: Mold remediation guide, Table 1 (responding to water damage within 24 to 48 hours)", "https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4"],
        ["EPA: Flooded home cleanup (text version)", "https://epa.gov/emergencies-iaq/text-version-flooded-home"],
        ["NAIC: What you need to know when filing a homeowners claim", "https://content.naic.org/article/what-you-need-know-when-filing-homeowners-claim"],
    ],
}

BODY = """
<p class="quick"><strong>Quick answer:</strong> Contents restoration saves the belongings inside a water-damaged home: furniture, clothes, rugs, electronics, papers and photos. The crew photographs and lists every item, cleans and dries what can be saved, and documents what can't. When rooms need major drying or repairs, items are packed out to a <a href="https://www.smcgov.org/dem/personal-property">cleaning and storage facility</a> and returned when the work is done. Call {{phone}} to start.</p>

<h2>What contents restoration covers</h2>
<p>The building is only part of a water damage loss. Belongings soak up water too, and they can grow mold or pick up odors while the structure dries. Contents work runs alongside <a href="/services/water-mitigation/">water mitigation</a>, so the things you own are protected while the walls and floors are dried and repaired.</p>
<div class="table-scroll"><table>
<thead><tr><th>Item type</th><th>Common methods</th><th>Chance of saving it</th></tr></thead>
<tbody>
<tr><td>Solid wood furniture</td><td>Wipe down, slow drying, cleaning, finish touch-up</td><td>Good if dried soon after a clean-water leak</td></tr>
<tr><td>Upholstered furniture and mattresses</td><td>Extraction, drying, cleaning, deodorizing</td><td>Fair after clean water, poor after floodwater or sewage</td></tr>
<tr><td>Clothes, linens and curtains</td><td>Laundering, wet cleaning or dry cleaning, deodorizing</td><td>Good for most fabrics, even after dirty water</td></tr>
<tr><td>Rugs</td><td>Water removal, washing, drying flat</td><td>Good after clean water, depends on the rug after dirty water</td></tr>
<tr><td>Electronics and small appliances</td><td>Kept unplugged, cleaned and tested by a technician</td><td>Varies, low after floodwater</td></tr>
<tr><td>Papers, books and documents</td><td>Freezing, then freeze-drying</td><td>Good if frozen within 48 hours</td></tr>
<tr><td>Photos and artwork</td><td>Gentle rinsing, air drying, conservator help</td><td>Varies with age and damage</td></tr>
<tr><td>Dishes, glass and hard plastics</td><td>Washing and sanitizing</td><td>Very good</td></tr>
</tbody></table></div>
<p>The type of water matters as much as the item. Clean water from a <a href="/services/burst-pipe-water-damage/">burst pipe</a> or a <a href="/services/appliance-leak-water-damage/">leaking appliance</a> leaves more choices. Floodwater and <a href="/services/sewage-cleanup/">sewage</a> carry germs and dirt into porous items, so soft goods that can't be laundered are often a loss.</p>

<h2>What to do with your belongings first</h2>
<ol class="steps">
<li><strong>Stay safe.</strong> Keep out of standing water near outlets. Don't plug in or turn on anything that got wet.</li>
<li><strong>Take photos.</strong> Photograph each wet room and the damaged items <a href="https://epa.gov/emergencies-iaq/text-version-flooded-home">before you start cleanup</a>, then call your insurance company.</li>
<li><strong>Move dry items away.</strong> Carry dry belongings to a dry room or upstairs, off the floor.</li>
<li><strong>Lift furniture.</strong> Put foil or wood blocks under furniture legs so they don't soak up water or stain the carpet.</li>
<li><strong>Separate wet things.</strong> Empty wet drawers, take photos out of albums and frames, and set damp items in open boxes, not sealed bags, as <a href="https://www.fema.gov/fact-sheet/after-flood-advice-salvaging-damaged-family-treasures">FEMA advises</a>.</li>
<li><strong>Don't throw things out yet.</strong> Keep damaged items until they are listed and your adjuster agrees they can go.</li>
<li><strong>Call for help.</strong> Call {{phone}}. Belongings start to grow mold within 24 to 48 hours, so the sooner they're sorted, the more can be saved.</li>
</ol>
{{cta:Belongings soaked or in the way of drying? Call DryRestorians for pack-out and contents restoration, 24/7.}}

<h2>Pack-out or clean in place?</h2>
<p>Not every job needs everything boxed up. The crew chooses based on how many rooms are wet and what the repairs involve.</p>
<div class="table-scroll"><table>
<thead><tr><th>Clean in place</th><th>Pack-out</th></tr></thead>
<tbody>
<tr><td>One or two rooms affected</td><td>Several rooms or a whole floor affected</td></tr>
<tr><td>Clean water caught early</td><td>Floodwater, sewage or mold involved</td></tr>
<tr><td>Items can move to a dry room</td><td>Floors, drywall or cabinets will be torn out</td></tr>
<tr><td>Repairs take a few days</td><td>Repairs take weeks</td></tr>
<tr><td>Family stays in the home</td><td>Family moves out during repairs</td></tr>
</tbody></table></div>
<p>A pack-out also protects dry belongings. Furniture left in a room where drywall is cut out and dehumidifiers run for days can get dusty, scratched or damp. Moving it out keeps it safe and lets the drying crew work faster.</p>

<h2>How a pack-out works</h2>
<h3>1. Photos and inventory</h3>
<figure class="figure"><img src="/img/labeling-packed-moving-boxes-800.webp" srcset="/img/labeling-packed-moving-boxes-800.webp 800w, /img/labeling-packed-moving-boxes.webp 1400w" sizes="(max-width: 900px) 100vw, 640px" width="800" height="533" loading="lazy" decoding="async" alt="Man kneeling to write a label on a taped cardboard box with more boxes stacked behind him"><figcaption>Every box gets a number that matches the inventory, so each item can be found, tracked and returned.</figcaption></figure>
<p>Before anything moves, the crew photographs each room with everything in place. Then they build a room-by-room inventory. As the <a href="https://www.smcgov.org/dem/personal-property">County of San Mateo explains</a>, a pack-out inventory lists each item's brand, description and condition, and links every box to a reference number on a master list. Look inside closets, drawers and cabinets too. A rushed list misses items and can cost you money on the claim.</p>
<h3>2. Sorting salvageable from non-salvageable</h3>
<p>Items are sorted into what can likely be restored and what likely can't. Items that look like a total loss are photographed and listed, then held until your adjuster approves disposal.</p>
<h3>3. Packing and moving</h3>
<p>Fragile items are wrapped and boxed by room. Furniture is padded and wrapped. Wet and dry items are kept apart so dry things don't pick up moisture or odor. Everything is loaded and moved to the facility.</p>
<h3>4. Cleaning, drying and deodorizing</h3>
<p>At the facility, each item gets the method that suits it. Hard goods are washed and sanitized. Textiles are laundered or cleaned. Furniture is dried and cleaned. Odor treatment removes the musty smell that water damage leaves behind.</p>
<h3>5. Storage</h3>
<p>Restored items are stored in a secure, often climate-controlled space until the house is ready. You can usually ask for something you need, like work files or a child's favorite toy, while it's in storage.</p>
<h3>6. Pack-back</h3>
<p>When <a href="/services/water-damage-repair/">repairs</a> are finished, items come back and are placed in the right rooms. You check them against the inventory and note anything missing or still damaged.</p>

<h2>Item-by-item: what can be saved</h2>
<h3>Furniture</h3>
<p>Solid wood often survives a clean-water leak if it is dried slowly. Fast heat can crack or warp it. Veneer and particleboard swell and peel when soaked and are often a loss. The <a href="https://www.epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4">EPA notes</a> that upholstered furniture may be hard to dry within 48 hours, and suggests a furniture restoration specialist for valuable pieces. Upholstery soaked by floodwater or sewage is usually replaced.</p>
<h3>Clothes, linens and textiles</h3>
<p>Most washable fabrics clean up well, even after dirty water. Delicate fabrics, leather and wool need special care. Wet textiles should be cleaned quickly. Left in a pile, they can mildew in a day or two.</p>
<h3>Electronics</h3>
<p>Keep wet electronics unplugged and switched off. Power running through a wet circuit board can ruin it, and it can be a shock or fire risk. A technician cleans and tests TVs, computers and small appliances. Large appliances are checked by an appliance technician.</p>
<h3>Papers, books and documents</h3>
<p>Wet paper molds fast. If papers can't be dried within 48 hours, freeze them. Freezing stops mold and buys time. Valuable books and documents can then be freeze-dried, which turns the ice straight into vapor and keeps pages from sticking. The EPA lists freezing or freeze-drying for valuable papers and books.</p>
<h3>Photos, art and keepsakes</h3>
<p><a href="https://www.fema.gov/fact-sheet/after-flood-advice-salvaging-damaged-family-treasures">FEMA's advice</a> for photos is to rinse them gently in clean water and air dry them on a paper towel or plastic screen, or hang them by a corner, without letting the image touch anything. Keep keepsakes away from hair dryers, irons and direct sun, which can do lasting damage. For a badly damaged heirloom, ask for a referral to a professional conservator.</p>

<h2>Contents claims and your adjuster</h2>
<p>Belongings are claimed under the personal property part of a homeowners or renters policy, often called Coverage C. Good records make that claim easier.</p>
<ul class="checklist">
<li>Photos and video of each room and the damaged items</li>
<li><a href="https://content.naic.org/article/what-you-need-know-when-filing-homeowners-claim">A list of all damaged property</a> to give your adjuster</li>
<li>The pack-out inventory with box numbers and item condition</li>
<li>Receipts, bank records or online order history that show what items cost</li>
<li>Invoices for cleaning, storage and moving</li>
</ul>
<p>Some policies pay replacement cost, which is the price of a new item. Others pay actual cash value, which takes off for age and wear. Restoring an item often costs less than replacing it, which is one reason insurers often approve contents cleaning. Ask your adjuster what is covered before items are cleaned or thrown out. Read more in <a href="/blog/does-homeowners-insurance-cover-water-damage/">does homeowners insurance cover water damage</a> and <a href="/blog/does-renters-insurance-cover-water-damage/">does renters insurance cover water damage</a>.</p>
{{cta:Need help listing, packing and saving your belongings? Call DryRestorians.}}

<h2>Contents restoration for businesses</h2>
<p>Offices, stores and rentals have contents too: desks, files, computers, stock and equipment. A commercial pack-out moves them out so drying and repairs can go on, then brings them back in order. Damaged business records can be frozen and freeze-dried like home papers. See <a href="/services/commercial-water-damage/">commercial water damage restoration</a>.</p>

<p class="doc-line"><strong>Local note:</strong> After large floods in places like <a href="/locations/texas/houston/">Houston</a>, <a href="/locations/louisiana/">Louisiana</a> and <a href="/locations/florida/">Florida</a>, storage space and crews fill up fast. Starting the inventory and pack-out early gives your belongings the best chance. In dry climates such as <a href="/locations/arizona/">Arizona</a>, items still need careful drying, since fast drying can crack wood furniture.</p>

{{faq}}

<h2>Related water damage services</h2>
{{related:water-mitigation,flood-damage-restoration,mold-remediation}}

{{helpful_guides:water-damage-restoration-process,does-homeowners-insurance-cover-water-damage,mold-after-water-damage}}

{{near_you}}

{{sources}}
"""

out = Path("/home/claude/waterdamageusa/src/pages/services/contents-restoration.html")
out.write_text("---\n" + json.dumps(FM, ensure_ascii=False) + "\n---\n" + BODY)
print("wrote", out)
