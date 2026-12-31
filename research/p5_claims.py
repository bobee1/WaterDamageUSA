"""Build 8 Part 2, page 5: Water damage insurance claims (#328). Writes the page source file."""
import json
from pathlib import Path

FM = {
    "seo": {
        "primary": "water damage insurance claim",
        "competitor": "insurance.com/home-and-renters-insurance/coverage/water-damage-coverage.html (SERVPRO claim tips ~1,600, Policygenius ~1,100)",
        "competitor_words": 2000,
        "terms": ["water damage insurance claim", "deductible", "adjuster", "sudden and accidental", "gradual",
                  "declarations page", "proof of loss", "temporary repairs", "mitigation", "documentation",
                  "moisture readings", "drying log", "estimate", "Xactimate", "actual cash value", "replacement cost",
                  "depreciation", "additional living expenses", "mortgage", "denied", "appraisal", "public adjuster",
                  "flood insurance", "mold"],
    },
    "path": "/services/water-damage-insurance-claims/",
    "type": "service",
    "parents": [["Services", "/services/"]],
    "title": "Water Damage Insurance Claim Help | DryRestorians",
    "description": "Water damage insurance claim help: what to do first, what to photograph, how adjusters and payments work, the records that support your claim, and denials.",
    "h1": "Water Damage Insurance Claim Help",
    "crumb": "Insurance claim help",
    "priority": "0.8",
    "reviewed": "December 31, 2026",
    "lead": "A water damage insurance claim goes smoother when the water is stopped fast and every step is documented. DryRestorians crews start drying right away and keep the photos, moisture readings and itemized records your adjuster asks for, so you're not rebuilding the story from memory weeks later.",
    "chips": ["Photos, moisture maps and drying logs", "Itemized estimates for your adjuster", "Homeowners, condo, renters and flood claims"],
    "service": {"name": "Water damage insurance claim help", "serviceType": "Water damage restoration with insurance claim documentation"},
    "about": [["Insurance claim", "https://en.wikipedia.org/wiki/Insurance_claim"]],
    "mentions": [["Home insurance", "https://en.wikipedia.org/wiki/Home_insurance"],
                 ["Claims adjuster", "https://en.wikipedia.org/wiki/Claims_adjuster"],
                 ["Water damage", "https://en.wikipedia.org/wiki/Water_damage"]],
    "hero": {"src": "/img/home-insurance-policy-form-and-pen-on-desk.webp", "src_small": "/img/home-insurance-policy-form-and-pen-on-desk-800.webp",
             "w": 1400, "h": 1050, "alt": "Home insurance policy form with a pen and a notebook on a desk"},
    "faq_title": "Water damage insurance claim questions",
    "faq": [
        {"q": "Should I start drying before the adjuster comes?",
         "a": "Yes. Policies expect you to take reasonable steps to prevent more damage, and waiting lets mold start. Take photos and video first, then start water removal and drying. Hold off on permanent repairs, like new drywall or flooring, until the adjuster has inspected or approved them."},
        {"q": "How long do I have to file a water damage claim?",
         "a": "Report it as soon as you can. Most policies require prompt notice, and some set specific deadlines for filing and for paperwork such as a proof of loss. Flood insurance through the NFIP requires a signed proof of loss within 60 days of the flood. Check your policy for its exact terms."},
        {"q": "Will filing a water damage claim raise my premium?",
         "a": "It can. Insurers may raise rates after a claim, especially if you have had others. If the damage is only a little more than your deductible, paying yourself may cost less over time. But if water is still spreading or you aren't sure of the cost, report it, since late notice can hurt a claim."},
        {"q": "What does the adjuster look for?",
         "a": "The adjuster checks what caused the water, whether that cause is covered, how far the damage reached and what it will cost to fix. Clear photos, the failed part, moisture readings and an itemized estimate help the adjuster confirm all of that."},
        {"q": "Why did I get a smaller check than expected?",
         "a": "Many policies pay actual cash value first, which is the cost to replace minus depreciation, and your deductible is subtracted. If your policy pays replacement cost, the held-back depreciation is often paid once the repairs are done and you send proof. The check may also list your mortgage company."},
        {"q": "Can the restoration company bill my insurance directly?",
         "a": "Often, yes, if you sign an authorization. You still owe your deductible and anything the policy doesn't cover. Read any form before you sign it, ask what it allows, and keep copies. Rules on these agreements vary by state."},
        {"q": "What can I do if my water damage claim is denied?",
         "a": "Ask the insurer to explain the denial in writing and point to the policy language. Send any missing documents, get your own repair estimate, and check whether your policy has an appraisal process for disputes over the amount. You can also contact your state insurance department or talk to a licensed public adjuster or attorney."},
    ],
    "sources": [
        ["Insurance Information Institute: How to file a homeowners claim", "https://iii.org/article/how-to-file-a-homeowners-claim"],
        ["Washington State Office of the Insurance Commissioner: Leaks, water damage, and mold", "https://www.insurance.wa.gov/insurance-resources/home-insurance/how-home-insurance-works/leaks-water-damage-and-mold"],
        ["Maine Bureau of Insurance: Homeowners and renters claims", "https://www11.maine.gov/pfr/insurance/node/62"],
        ["NAIC: What you need to know when filing a homeowners claim", "https://content.naic.org/article/what-you-need-know-when-filing-homeowners-claim"],
        ["FEMA: Filing a flood insurance claim", "https://www.fema.gov/blog/filing-flood-insurance-claim"],
    ],
}

BODY = """
<p class="quick"><strong>Quick answer:</strong> For a water damage insurance claim, stop the water, photograph everything before cleanup, start drying to prevent more damage, and report the loss to your insurer right away. Keep damaged items until the adjuster sees them, list what was damaged, and save every receipt. A restoration company's moisture readings, drying logs and itemized estimate help prove the cause and the cost. This page explains each step. It isn't legal advice, and your policy's wording decides what's covered. Call {{phone}} to start drying today.</p>

<h2>Is it likely to be covered?</h2>
<p>Homeowners policies are built for sudden events. The <a href="https://www.insurance.wa.gov/insurance-resources/home-insurance/how-home-insurance-works/leaks-water-damage-and-mold">Washington State Insurance Commissioner</a> explains that sudden and accidental leaks are usually covered, while gradual leaks that go on over time are usually treated as maintenance problems and excluded.</p>
<div class="table-scroll"><table>
<thead><tr><th>Often covered</th><th>Often denied</th><th>Needs other coverage</th></tr></thead>
<tbody>
<tr><td>A pipe that bursts or freezes in a heated home</td><td>A slow drip behind a wall for months</td><td>Flood from outside (flood insurance)</td></tr>
<tr><td>A washer hose or supply line that splits</td><td>Leaks you knew about but didn't fix</td><td>Sewer or drain backup (water backup endorsement)</td></tr>
<tr><td>A water heater that fails suddenly</td><td>Groundwater seeping through the foundation</td><td>Sump pump overflow (often the same endorsement)</td></tr>
<tr><td>Roof leak from storm damage</td><td>Worn-out roof leaking for a long time</td><td>Mold beyond your policy's mold limit</td></tr>
</tbody></table></div>
<p>For coverage by cause, read <a href="/blog/does-homeowners-insurance-cover-water-damage/">does homeowners insurance cover water damage</a>. Renters and condo owners have their own guides: <a href="/blog/does-renters-insurance-cover-water-damage/">renters insurance</a> and <a href="/blog/does-condo-insurance-cover-water-damage/">condo insurance</a>.</p>

<h2>How to file a water damage insurance claim, step by step</h2>
<ol class="steps">
<li><strong>Stop the water and stay safe.</strong> Close the valve or the main shutoff, and turn off power to wet areas from a dry spot.</li>
<li><strong>Photograph before cleanup.</strong> Take wide shots of each room and close-ups of the source, the water line on walls and damaged items. Video works too.</li>
<li><strong>Prevent more damage.</strong> The <a href="https://iii.org/article/how-to-file-a-homeowners-claim">Insurance Information Institute</a> advises taking reasonable steps to prevent further harm and keeping receipts. That includes water removal and drying, a roof tarp, or moving belongings.</li>
<li><strong>Report the claim promptly.</strong> Call your insurer or agent, or file online. Write down the claim number, the adjuster's name and every call.</li>
<li><strong>Read your declarations page.</strong> It lists your deductible, limits and any add-ons, such as water backup coverage or a mold limit.</li>
<li><strong>Keep what failed.</strong> Save the burst pipe section, the split hose or the leaking valve, plus a sample of soaked carpet if it's removed.</li>
<li><strong>List damaged belongings.</strong> Note the item, brand, age and cost, with receipts or order history if you have them.</li>
<li><strong>Meet the adjuster.</strong> Walk them through the damage and share your photos, list and the restoration records.</li>
<li><strong>Review the estimate and payments.</strong> Check that every damaged area and item is included before you sign off.</li>
</ol>
{{cta:Water damage and a claim to file? Call DryRestorians to start drying and documenting today.}}
<p>The <a href="https://www11.maine.gov/pfr/insurance/node/62">Maine Bureau of Insurance</a> notes that temporary repairs are generally covered, but permanent repairs made before the adjuster inspects can put the claim at risk. Drying is temporary work. Rebuilding is permanent, so wait for approval on that part.</p>

<h2>What we document for your claim</h2>
<p>Most of what an adjuster needs is created during mitigation. Our crews keep it from the first visit:</p>
<ul class="checklist">
<li>The cause, with photos of the source and the failed part</li>
<li>Photos of every affected room before, during and after work</li>
<li>A moisture map showing how far water spread into walls, floors and ceilings</li>
<li>Daily moisture readings and drying logs until materials reach the dry goal</li>
<li>The water category (clean, gray or black) and why</li>
<li>A list of what was removed, such as drywall, carpet pad or insulation, and why it couldn't be dried</li>
<li>An itemized estimate, often written in Xactimate, the estimating software many insurers use</li>
<li>Invoices for equipment, labor and materials</li>
</ul>
<p>These records answer the questions that slow claims down: what happened, when, how far it went and why each item was needed. See how the drying itself works in <a href="/services/water-mitigation/">water mitigation and structural drying</a>.</p>

<h2>Keep one claim file</h2>
<p>Claims can run for weeks, and papers get lost between the insurer, the restoration crew, the plumber and the contractor. Keep all of your documentation in one place, on paper or in a phone folder:</p>
<ul class="checklist">
<li>The claim number, policy number and adjuster's contact details</li>
<li>A call log with dates, names and what was said</li>
<li>Photos and video, sorted by room</li>
<li>Your list of damaged belongings with receipts</li>
<li>Plumber or roofer reports on the cause</li>
<li>Restoration estimates, drying logs and invoices</li>
<li>Hotel, meal and laundry receipts if you had to move out</li>
<li>Every letter and email from the insurer</li>
</ul>
<p>When the adjuster asks for something, you can send it the same day, which keeps the claim moving.</p>

<h2>Meeting the adjuster</h2>
<figure class="figure"><img src="/img/reviewing-insurance-paperwork-on-clipboard-800.webp" srcset="/img/reviewing-insurance-paperwork-on-clipboard-800.webp 800w, /img/reviewing-insurance-paperwork-on-clipboard.webp 1400w" sizes="(max-width: 900px) 100vw, 640px" width="800" height="600" loading="lazy" decoding="async" alt="Two people at a table going over a home insurance form on a clipboard, one pointing with a pen"><figcaption>Bring your photos, damage list and restoration records to the adjuster meeting, and ask for anything you don't understand in writing.</figcaption></figure>
<p>The adjuster works for the insurance company, or is hired by it, and their job is to confirm the cause and value the loss. Be there for the visit if you can, or have someone you trust there.</p>
<ul>
<li><strong>Show everything.</strong> Walk through each room, including closets, the ceiling below and the crawl space if water reached them.</li>
<li><strong>Share records.</strong> Give copies of photos, your list of damaged property, moisture readings and the restoration estimate.</li>
<li><strong>Ask questions.</strong> Ask what is and isn't covered, what the deductible is and what happens next.</li>
<li><strong>Take notes.</strong> Write down what the adjuster says and follow up by email so there's a record.</li>
<li><strong>Don't throw things out</strong> until the adjuster has seen them or said they can go.</li>
</ul>

<h2>How water damage claim payments work</h2>
<div class="table-scroll"><table>
<thead><tr><th>Term</th><th>What it means for your check</th></tr></thead>
<tbody>
<tr><td>Deductible</td><td>The part you pay. It's taken out of the claim payment.</td></tr>
<tr><td>Actual cash value (ACV)</td><td>Replacement cost minus depreciation for age and wear.</td></tr>
<tr><td>Replacement cost (RCV)</td><td>What it costs to repair or replace with new, similar items.</td></tr>
<tr><td>Recoverable depreciation</td><td>Money held back until repairs are done, on replacement cost policies.</td></tr>
<tr><td>Additional living expenses</td><td>Extra costs if you can't live at home during repairs, such as a hotel.</td></tr>
<tr><td>Sublimit</td><td>A smaller cap inside the policy for things like mold or water backup.</td></tr>
</tbody></table></div>
<p>Maine's insurance bureau explains that the first payment is usually actual cash value, and full replacement cost typically requires finished repairs or purchased items. If you have a mortgage, the check usually names your lender too, and large payments may go through escrow. For extra living costs, the <a href="https://iii.org/article/how-to-file-a-homeowners-claim">Insurance Information Institute</a> says to keep records and proof of every expense. Policies generally pay the difference above your normal costs.</p>

<h2>Why water damage claims get delayed or denied</h2>
<ul>
<li><strong>The damage looks gradual.</strong> Rot, stains and mold that took months to form point to a long-term leak.</li>
<li><strong>It was reported late.</strong> Waiting weeks lets damage grow and makes the cause harder to prove.</li>
<li><strong>More damage after the event.</strong> If nothing was done to dry the home, the added damage may not be paid.</li>
<li><strong>The cause isn't covered.</strong> Flood, groundwater and sewer backup need separate coverage.</li>
<li><strong>Mold went past the limit.</strong> Many policies offer only limited mold coverage, and only when it comes from a covered loss.</li>
<li><strong>Not enough proof.</strong> No photos, no failed part and no readings leave the adjuster guessing.</li>
<li><strong>Repairs started too soon.</strong> Replacing drywall or floors before the inspection can leave nothing to inspect.</li>
<li><strong>The home was vacant.</strong> Some policies limit water coverage when a home sits empty for a long time.</li>
</ul>

<h2>If you disagree with the decision</h2>
<ol class="steps">
<li><strong>Ask for the reason in writing,</strong> with the policy language the insurer is relying on.</li>
<li><strong>Send what was missing,</strong> such as more photos, the failed part, readings or a plumber's report on the cause.</li>
<li><strong>Get your own estimate</strong> if you think the amount is too low, and compare it line by line.</li>
<li><strong>Check for an appraisal clause.</strong> Many policies offer appraisal to settle disagreements about the amount of the loss.</li>
<li><strong>Get outside help</strong> if needed. A licensed public adjuster works for you, usually for a share of the payment. Your state insurance department takes complaints, and an attorney can advise on legal questions.</li>
</ol>

<h2>Flood insurance claims are different</h2>
<p>Floodwater from outside is covered by flood insurance, not homeowners insurance. <a href="https://www.fema.gov/blog/filing-flood-insurance-claim">FEMA's steps</a> are to notify your insurer, document the damage and file a proof of loss, a sworn statement of the amount you're claiming, within 60 days of the flood. Separate damaged property from undamaged, photograph flood lines and debris, and list items with dates and values. If a storm causes both wind and flood damage, you may have two claims with two adjusters, so keep the records for each one apart. See <a href="/services/flood-damage-restoration/">flood damage restoration</a>.</p>

<h2>Should you file at all?</h2>
<p>It's worth getting an estimate first when the damage looks small. If repairs cost only a little more than your deductible, paying yourself may make more sense, since a claim can raise your premium. But don't wait to report a leak that is still spreading or one you can't fully see. The <a href="https://content.naic.org/article/what-you-need-know-when-filing-homeowners-claim">NAIC suggests</a> checking your deductible first and keeping a list of all damaged property and photos either way. Our <a href="/blog/water-damage-restoration-cost/">water damage restoration cost guide</a> can help you size the job.</p>

<h2>Direct billing and paperwork you may be asked to sign</h2>
<p>Many restoration companies can bill your insurer directly. You'll usually sign a work authorization, and sometimes a form that lets the company deal with the insurer on the bill. You still owe your deductible and any work the policy doesn't cover. Read every form, ask what it allows, and keep copies. Rules on these agreements differ from state to state.</p>
{{cta:Need the records that make a claim easier? Call DryRestorians for drying, documentation and repairs.}}

<p class="doc-line"><strong>Local note:</strong> Many coastal policies in <a href="/locations/florida/">Florida</a>, <a href="/locations/louisiana/">Louisiana</a> and along the <a href="/locations/texas/">Texas</a> coast have a separate hurricane or windstorm deductible, often set as a percentage of the dwelling limit, so a storm claim can cost more out of pocket than a pipe leak. In flood-prone metros like <a href="/locations/texas/houston/">Houston</a>, check whether the water came from outside, since that is a flood insurance claim. Each state page lists the insurance department to contact if a claim stalls.</p>

{{faq}}

<h2>Related water damage services</h2>
{{related:water-mitigation,emergency-water-damage,contents-restoration}}

{{helpful_guides:does-homeowners-insurance-cover-water-damage,does-renters-insurance-cover-water-damage,water-damage-restoration-cost}}

{{near_you}}

{{sources}}
"""

out = Path("/home/claude/waterdamageusa/src/pages/services/water-damage-insurance-claims.html")
out.write_text("---\n" + json.dumps(FM, ensure_ascii=False) + "\n---\n" + BODY)
print("wrote", out)
