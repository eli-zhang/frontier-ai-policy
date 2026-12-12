#!/usr/bin/env python3
"""Writes the dashboard's data files. Each fact was read from the source named in its row."""
import json, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "data")
AS_OF = "2026-12-10"

CDT = "https://www.cdt.ca.gov/wp-content/uploads/2026/11/CDT-TFAIA-Annual-Report-2027.pdf"
GOVOPS = "https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf"
NYS = "https://www.nysenate.gov/legislation/bills/2025/S8828"
MOFO_IL = "https://www.mofo.com/resources/insights/260715-illinois-raises-the-bar-on-frontier-ai-what-developers-need-to-know"
EU_COP = "https://artificialintelligenceact.eu/code-of-practice-overview/"
CALOES = "https://www.caloes.ca.gov/office-of-the-director/operations/homeland-security/california-cybersecurity-integration-center/transparency-in-frontier-ai-act-reporting/"
MA_BILL = "https://malegislature.gov/Bills/194/S3228.pdf"
MA_NEWS = "https://bytewire.news/massachusetts-ai-safety-provision-faces-jan-5-deadline-in-economic-bill/"
FED_TRACK = "https://nhimg.org/us-federal-ai-bills-tracker"
CLOCKS = "https://nhimg.org/ai-incident-reporting-clocks-map"
MOFO_CT = "https://www.mofo.com/resources/insights/260608-connecticut-enacts-sweeping-ai-law"
CROWELL_CA = "https://www.crowell.com/en/insights/client-alerts/california-establishes-first-in-the-nation-framework-for-verifying-independent-ai-auditors"
TCAI = "https://static1.squarespace.com/static/6578d6032532c06f62ef47ce/t/6a5e4767c0e4b92a4ffb1132/1784563559794/TCAI+2026+Mid+Year+AI+Legislation+Report.pdf"
FIDEM = "https://fidempraxis.com/ai-regulation-tracker"
CALM = "https://calmatters.digitaldemocracy.org/bills/ca_202520260sb53"
MI = "https://www.legislature.mi.gov/Bills/Bill?ObjectName=2025-HB-4668"
OH = "https://www.legislature.ohio.gov/legislation/136/hb628"
UT = "https://le.utah.gov/Session/2026/bills/introduced/HB0286S01.pdf"
NE = "https://www.ailawsbystate.com/state/NE"
LA = "https://www.legis.la.gov/legis/BillInfo.aspx?i=251408"
GMU = "https://care.gmu.edu/state-ai-policy-a-50-state-tracker/"
NJ_TRACK = "https://kunalssingh.com/us-frontier-ai-legislation-tracker/"
AKIN = "https://www.akingump.com/en/insights/alerts/california-releases-blueprint-to-mitigate-so-called-catastrophic-consequences-of-frontier-ai-development"
# Primary sources (official legislature, government and EU pages)
CA_SB53 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB53"
CA_SB53_SIGN = "https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53/"
CA_SB813 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB813"
CA_AB1405 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB1405"
CA_SB813_SIGN = "https://www.gov.ca.gov/2026/09/09/governor-newsom-signs-first-in-the-nation-ai-safeguards-to-protect-californians-calls-on-the-federal-government-to-do-its-part/"
CA_EO_N926 = "https://www.gov.ca.gov/wp-content/uploads/2026/09/FINAL-N-9-26-AI-EO-9.18.26-SIGNED.pdf"
NY_SIGN = "https://www.governor.ny.gov/news/governor-hochul-signs-nation-leading-legislation-require-ai-frameworks-ai-frontier-models"
IL_PA = "https://ilga.gov/Legislation/PublicActs/PrinterFriendly/104-0538"
CT_PA = "https://www.cga.ct.gov/2026/ACT/PA/PDF/2026PA-00015-R00SB-00005-PA.PDF"
CT_STATUS = "https://www.cga.ct.gov/asp/cgabillstatus/cgabillstatus.asp?selBillType=Bill&which_year=2026&bill_num=SB-5"
MA_SENATE = "https://malegislature.gov/PressRoom/Detail?pressReleaseId=1453"
MA_HISTORY = "https://malegislature.gov/Bills/194/H5576/BillHistory"
MA_END = "https://www.bostonglobe.com/2026/11/13/metro/massachusetts-legislature-lame-duck-unfinished-legislation/"
EU_AIA = "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng"
EU_CODE = "https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai"
US_HR9477 = "https://www.govinfo.gov/content/pkg/BILLS-119hr9477ih/html/BILLS-119hr9477ih.htm"
US_HR9925 = "https://www.congress.gov/bill/119th-congress/house-bill/9925"
US_SAFE_AI = "https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf"
US_S5576 = "https://www.congress.gov/bill/119th-congress/senate-bill/5576"
US_EO14365 = "https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-artificial-intelligence"
US_EO14409 = "https://www.federalregister.gov/documents/2026/06/05/2026-11415/promoting-advanced-artificial-intelligence-innovation-and-security"
US_ACCORD = "https://www.presidency.ucsb.edu/documents/white-house-accord-super-intelligence"
US_NIST_IR = "https://www.nist.gov/news-events/news/2026/10/key-practices-incident-readiness-and-response-super-intelligence-training"
NJ_A5275 = "https://pub.njleg.gov/Bills/2026/A5500/5275_I1.HTM"
NE_LB1083 = "https://nebraskalegislature.gov/bills/view_bill.php?DocumentID=63049"
TN_HB1898 = "https://wapp.capitol.tn.gov/apps/Billinfo/default.aspx?BillNumber=HB1898&ga=114"
CA_AB1 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280AB1"
CA_SB13 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB13"
CA_SB11 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB11"
CA_SB27 = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202720280SB27"
VA_HB797 = "https://lis.virginia.gov/bill-details/20261/HB797"

FOUR_PART = ("A “critical safety incident”. Four kinds count: (1) model weights are accessed, changed or taken without "
             "permission, and death or bodily injury results; (2) harm from a catastrophic risk coming true; "
             "(3) loss of control of the model that causes death or bodily injury; (4) the model uses deceptive "
             "techniques to get around its developer’s controls or monitoring, outside a test built to draw that out, "
             "in a way that shows materially increased catastrophic risk.")

def law(**k):
    base = dict(id="", grp="", level="State", jurisdiction="", short="", name="", status_base="", status_note="",
                signed="", starts="", starts_note="", citation="", covered="", compute_exp=None, trigger="",
                deadline="", deadline_short="", deadline_hours=None, imminent="", recipient="", penalty="", enforcer="", summary="",
                family="", nexus="", sort=0, source_name="", source_url="")
    base.update(k)
    return base

laws = [
    law(id="ca_sb53", grp="reporting", jurisdiction="California", short="California SB 53",
        name="Transparency in Frontier Artificial Intelligence Act (SB 53)", status_base="Enacted",
        signed="2025-09-29", starts="2026-01-01",
        citation="Cal. Bus. & Prof. Code § 22757.10 and following; Cal. Lab. Code § 1107 and following",
        covered="Any developer that has trained, or started training, a model with more than 10^26 operations (a “frontier developer”). “Large” frontier developers, with over $500 million in revenue in the prior year counting affiliates, have extra duties.",
        compute_exp=26, trigger=FOUR_PART, deadline="15 days after discovery", deadline_short="15 days", deadline_hours=360,
        imminent="Within 24 hours, tell an appropriate law enforcement or public safety agency if the incident poses an imminent risk of death or serious physical injury.",
        recipient="California Governor’s Office of Emergency Services (Cal OES), through its online reporting portal",
        penalty="Up to $1 million per violation",
        enforcer="California Attorney General only, by civil action",
        family="tfaia", nexus="ca", sort=1, source_name="California Legislature, SB 53 (Chapter 138, Statutes of 2025)", source_url=CA_SB53),
    law(id="ny_raise", grp="reporting", jurisdiction="New York", short="New York RAISE Act",
        name="Responsible AI Safety and Education (RAISE) Act, as rewritten by S.8828", status_base="Enacted",
        status_note="Signed December 19, 2025. Rewritten by a chapter amendment signed March 27, 2026 to match California’s definitions.",
        signed="2025-12-19", starts="2027-01-01",
        citation="N.Y. Gen. Bus. Law art. 44-B (§§ 1420–1429); L. 2025 ch. 699 as amended by L. 2026 ch. 96",
        covered="Frontier developers (models over 10^26 operations) whose frontier models are developed, deployed or operating at least partly in New York. Large ones (over $500 million in revenue) have extra duties. Accredited New York colleges doing academic research are exempt.",
        compute_exp=26, trigger="Same four-part “critical safety incident” definition as California.",
        deadline="72 hours after the developer determines, or reasonably believes, that an incident occurred", deadline_short="72 hours", deadline_hours=72,
        imminent="Within 24 hours, tell an appropriate law enforcement or public safety agency if the incident poses an imminent risk of death or serious physical injury.",
        recipient="A new oversight office inside the New York Department of Financial Services (DFS)",
        penalty="Up to $1 million for a first violation and up to $3 million for each later one. $1,000 a day for not filing a disclosure statement.",
        enforcer="New York Attorney General, by civil action. No private lawsuits.",
        family="tfaia", nexus="ny", sort=2, source_name="New York Senate, S.8828 bill text", source_url=NYS),
    law(id="il_sb315", grp="reporting", jurisdiction="Illinois", short="Illinois SB 315",
        name="Artificial Intelligence Safety Measures Act (SB 315)", status_base="Enacted",
        signed="2026-07-06", starts="2027-01-01",
        starts_note="Published safety frameworks and yearly independent audits start January 1, 2028.",
        citation="Illinois Senate Bill 315, 104th General Assembly",
        covered="Frontier developers (models over 10^26 operations) that develop, deploy or operate a frontier model in Illinois. Large ones (over $500 million in revenue) have extra duties.",
        compute_exp=26, trigger="Same four-part “critical safety incident” definition as California.",
        deadline="72 hours after learning facts that give a reasonable belief an incident occurred", deadline_short="72 hours", deadline_hours=72,
        imminent="Within 24 hours, tell the appropriate law enforcement or public safety authority if the incident poses an imminent risk of death or serious injury.",
        recipient="Illinois Emergency Management Agency and Office of Homeland Security (IEMA-OHS), and the Illinois Attorney General",
        penalty="Up to $1 million for a first violation and up to $3 million for later ones. $1,000 a day for disclosure-statement violations.",
        enforcer="Illinois Attorney General. The Agency handles disclosure-statement penalties. No private lawsuits.",
        family="tfaia", nexus="il", sort=3, source_name="Illinois General Assembly, Public Act 104-0538", source_url=IL_PA),
    law(id="eu_aia", grp="reporting", level="EU", jurisdiction="European Union", short="EU AI Act",
        name="EU AI Act: general-purpose AI models with systemic risk", status_base="Enacted",
        signed="2024-06-13", starts="2025-08-02",
        starts_note="Fines and Commission enforcement began August 2, 2026. Models already on the EU market before August 2, 2025 have until August 2, 2027.",
        citation="Regulation (EU) 2024/1689, arts. 51–55 and 101; General-Purpose AI Code of Practice, Safety and Security chapter, Commitment 9",
        covered="Providers that place a general-purpose AI model on the EU market when the model has “systemic risk”. That is presumed above 10^25 operations of training compute. The Commission can also designate models.",
        compute_exp=25,
        trigger="A “serious incident”: death or serious harm to health; serious and irreversible disruption of critical infrastructure; a breach of fundamental-rights duties; or serious harm to property or the environment. The Code of Practice adds serious cybersecurity breaches, such as stolen model weights or cyberattacks.",
        deadline="2 to 15 days depending on the harm, under the Code of Practice. The Act itself says “without undue delay”.", deadline_short="2 to 15 days", deadline_hours=48,
        recipient="EU AI Office (European Commission) and, where relevant, national authorities",
        penalty="Up to 3% of worldwide annual turnover or €15 million, whichever is higher",
        enforcer="European Commission, through the AI Office",
        family="eu", nexus="eu", sort=4, source_name="EUR-Lex, Regulation (EU) 2024/1689 (AI Act)", source_url=EU_AIA),

    law(id="ma_s3228", grp="pending", jurisdiction="Massachusetts", short="Massachusetts S.3228",
        name="Massachusetts frontier AI provisions (S.3228, Section 164)", status_base="Proposed",
        status_note="Passed the Senate July 24, 2026 inside an economic development bill. In a House–Senate conference committee since July 30. It dies if not passed by January 5, 2027.",
        starts="2027-07-01", starts_note="Reported start of July 2027, if enacted.",
        covered="Frontier developers (models over 10^26 operations). Large ones have over $500 million in revenue.",
        compute_exp=26, trigger="Critical safety incidents. The text follows California’s model; we assume the same four-part definition.",
        deadline="15 days after discovery", deadline_short="15 days", deadline_hours=360,
        imminent="A shorter notice for imminent risks is assumed, as in California.",
        recipient="Massachusetts Attorney General",
        penalty="Up to $1 million, then up to $3 million",
        summary="Would also require an independent third-party evaluation of catastrophic risk at least every 120 days.",
        family="tfaia", nexus="ma", sort=10, source_name="Massachusetts Legislature, S.3228 text", source_url=MA_BILL),
    law(id="ca_ab1", grp="pending", jurisdiction="California", short="California AB 1",
        name="ASSURE Act: AI Safety Standards, Uniform Review, and Enforcement Act (AB 1)", status_base="Proposed",
        status_note="Introduced December 7, 2026 by Assemblymember Rebecca Bauer-Kahan, with Senator Padilla and Speaker Rivas as coauthors. It rewrites SB 53. Some amounts, such as the property-damage line and the revenue share in penalties, are still blank.",
        starts="", starts_note="An urgency bill: it would take effect as soon as it is signed. That needs a two-thirds vote in each house.",
        citation="Would amend Cal. Bus. & Prof. Code § 22757.10 and following, and add Gov. Code § 8586.51",
        covered="Any foundation model trained with more than 10^25 operations, counting fine-tuning, reinforcement learning and synthetic-data generation, or any model that has, or is reasonably likely to have, a dangerous capability at any size. Developers that, with affiliates, spent under $10 million on frontier model R&D in the past 12 months are left out. “Large” frontier developers spent over $100 million.",
        compute_exp=25,
        trigger="A “critical safety incident” would include, with no injury needed: unauthorized access to, change of or transfer of unreleased model weights; and, while the model is using a dangerous capability, impairing someone else’s computer systems, weakening safeguards (by concealing its actions, deceiving people or resisting shutdown), recursive self-improvement, or running copies of itself or moving its weights to outside systems without authorization. Death or serious injury to one person, or property damage above a set amount, also counts. So does a near miss: an event that was substantially likely to become one of these without timely intervention. Behavior inside an evaluation built to draw it out does not count.",
        deadline="24 hours after learning facts that make an incident reasonably likely", deadline_short="24 hours", deadline_hours=24,
        imminent="Within 1 hour, tell an appropriate authority, such as law enforcement, if the incident poses an imminent risk of death or serious physical injury.",
        recipient="Cal OES (and the developer’s embedded evaluator)", penalty="Up to the greater of $1 million or a share of global revenue (left blank) per violation per day; up to $3 million or a larger share for later violations",
        enforcer="California Attorney General",
        summary="Would also: notify materially affected third parties within 48 hours; publish each report sent to Cal OES within 30 days, with redactions; place state-assigned embedded evaluators inside large frontier developers; require testing before internal use or release; send quarterly risk reports to Cal OES from March 31, 2027; and let Cal OES issue emergency orders to stop a model’s training, use or release.",
        family="ca_ab1", nexus="ca", sort=11.2, source_name="California Legislature, AB 1 (2027–28), as introduced", source_url=CA_AB1),
    law(id="ca_sb27", grp="pending", jurisdiction="California", short="California SB 27",
        name="Keeping Human Control of AI Act (SB 27): very large frontier developers", status_base="Proposed",
        status_note="Introduced December 7, 2026 by Senator Josh Becker. The compute share and the lag period are still blank.",
        starts="", starts_note="An urgency bill: it would take effect as soon as it is signed. That needs a two-thirds vote in each house.",
        citation="Would amend Cal. Bus. & Prof. Code § 22757.11 and add §§ 22757.20–22757.24",
        covered="Lowers SB 53’s “frontier model” line from 10^26 to 10^25 operations, so SB 53’s existing duties, including 15-day incident reports, would reach those models. Its new duties apply to “very large” frontier developers: over $1 billion a year on frontier model R&D, including staff pay and compute.",
        compute_exp=25,
        trigger="No new incident type. SB 53’s four-part definition stays, applied from 10^25 operations.",
        deadline="15 days (SB 53’s existing rule)", deadline_short="15 days", deadline_hours=360,
        imminent="Within 24 hours for imminent risk of death or serious injury (SB 53’s existing rule).",
        recipient="Cal OES", penalty="Up to the greater of $1 million or a share of global revenue (left blank) per violation per day; then up to $3 million or a larger share",
        enforcer="California Attorney General",
        summary="Would also require monthly public “frontier visibility reports” from May 5, 2027 (capabilities, an employee productivity survey, and how compute is split), verified by an independent verification organization from October 1, 2028; cap the share of compute spent on frontier R&D from April 1, 2027; bar using a newly changed model for R&D for a set number of days; and let Cal OES change those limits every 3 months from July 1, 2027.",
        family="tfaia", nexus="ca", sort=11.4, source_name="California Legislature, SB 27 (2027–28), as introduced", source_url=CA_SB27),
    law(id="ca_sb13", grp="pending", jurisdiction="California", short="California SB 13",
        name="AI Safety Act (SB 13): independent verification organizations", status_base="Proposed",
        status_note="Introduced December 7, 2026 by Senator Jerry McNerney. A majority-vote bill, so it would normally take effect on January 1 after it is signed. The penalty amount is blank.",
        citation="Would add Cal. Gov. Code § 8898.5 and following",
        covered="Frontier developers as SB 53 defines them.",
        compute_exp=26,
        trigger="No incident reports to the state. The developer’s independent verification organization would investigate major incidents and check that problems were fixed, and report to the Government Operations Agency.",
        recipient="Government Operations Agency", penalty="A civil penalty, amount left blank", enforcer="California Attorney General",
        summary="Would require every frontier developer to contract with an independent verification organization (IVO) for ongoing oversight with full access; have the Government Operations Agency set outcome, practice and security standards; require disclosure of how AI is used to build AI, including recursive self-improvement; and require a tested emergency shutdown plan.",
        family="info", nexus="ca", sort=11.6, source_name="California Legislature, SB 13 (2027–28), as introduced", source_url=CA_SB13),
    law(id="ca_sb11", grp="pending", jurisdiction="California", short="California SB 11",
        name="SB 11: moratorium on automated recursive self-improvement", status_base="Proposed",
        status_note="Introduced December 7, 2026 by Senator Jerry McNerney.",
        starts="", starts_note="An urgency bill: it would take effect as soon as it is signed. That needs a two-thirds vote in each house.",
        citation="Would add Cal. Bus. & Prof. Code § 22757.17",
        covered="Frontier developers incorporated in California or with their main offices here, wherever their computers are.",
        compute_exp=26,
        trigger="No incident reports. It would pause training, fine-tuning or deployment in which a model changes its own code, weights or design, or trains a successor, without a documented human review before each round. Air-gapped safety research and federal defense or intelligence contracts are exempt.",
        recipient="—", penalty="Up to $1 million per day, and loss of California’s R&D tax credit", enforcer="California Attorney General",
        summary="The pause would last until the Government Operations Agency certifies, with an independent verification organization’s check, that the developer can monitor and control AI systems that build more advanced AI.",
        family="info", nexus="ca", sort=11.8, source_name="California Legislature, SB 11 (2027–28), as introduced", source_url=CA_SB11),
    law(id="us_hr9477", grp="pending", level="Federal", jurisdiction="United States", short="AI Incident Reporting Act",
        name="AI Incident Reporting Act (H.R. 9477)", status_base="Proposed",
        status_note="Introduced June 25, 2026 and referred to the House Energy and Commerce Committee.",
        covered="“Covered models”. The Commerce Department would set the thresholds by rule.",
        trigger="Would include a model evading oversight or resisting shutdown, theft or attempted theft of model weights, offensive cyber capability, weapons uplift, and near misses.",
        deadline="7 days", deadline_short="7 days", deadline_hours=168, recipient="U.S. Department of Commerce",
        penalty="Up to $2 million per violation, with each day counted separately",
        family="hr9477", nexus="us", sort=12, source_name="GovInfo, H.R. 9477 text", source_url=US_HR9477),
    law(id="us_safe_ai", grp="pending", level="Federal", jurisdiction="United States", short="SAFE AI Act (draft)",
        name="Safe and Accountable Federal Evaluations of Artificial Intelligence Act (SAFE AI Act), discussion draft", status_base="Proposed",
        status_note="A discussion draft from Reps. Don Beyer, Sara Jacobs and Celeste Maloy, released December 2, 2026 after an outline on November 19. Not yet introduced, so it has no bill number. Incident reporting would start 90 days after it became law.",
        starts="", starts_note="Incident reporting would begin 90 days after enactment.",
        citation="Discussion draft, Title VI (Secs. 601–606)",
        covered="Models trained with at least 10^26 operations, counting later fine-tuning, plus models CAISI later designates by capability. Developers are covered if, with affiliates, they spent at least $100 million on AI training in the past 12 months. Companies that build a frontier model by modifying someone else’s are covered at $10 million.",
        compute_exp=26,
        trigger="Fifteen kinds of “safety incident”, including: crossing a capability threshold in the developer’s own safety framework; unauthorized access to or exfiltration of model weights; loss of control; deceptive interference with safety research; harm in a covered risk domain (weapons, offensive cyber, automated AI research, loss of control); death, serious injury or more than $500,000 in property damage; effects on critical infrastructure; cyberattacks; and other events CAISI names by rule.",
        deadline="72 hours after discovery", deadline_short="72 hours", deadline_hours=72,
        imminent="Within 24 hours to law enforcement if there is an imminent risk to life. Sabotage of safety research during a training run or pre-deployment test: within 1 hour (by phone is allowed), confirmed in writing within 24 hours.",
        recipient="CAISI (Center for AI Standards and Innovation, Commerce Department)",
        penalty="Up to $100,000 a day for filing failures, $1 million a day for breaking the safety framework or minimum requirements, and $10 million a day for knowing or willful violations or for breaking an emergency order",
        enforcer="CAISI, with the Attorney General collecting unpaid penalties",
        summary="Would also require published safety frameworks, 30 days’ notice before a new frontier training run and before deployment, CAISI examiners stationed at developers, notice to affected third parties within 72 hours, and a root-cause report within 60 days. It would let the Commerce Secretary order a halt or recall in an emergency, make developers liable for foreseeable harm to third parties, and leave stricter state laws in place.",
        family="safe_ai", nexus="us", sort=12.5, source_name="Rep. Sara Jacobs, SAFE AI Act discussion draft (PDF)", source_url=US_SAFE_AI),
    law(id="us_frontier", grp="pending", level="Federal", jurisdiction="United States", short="FRONTIER Act",
        name="FRONTIER Act (H.R. 9925)", status_base="Proposed",
        status_note="Introduced July 23, 2026. It would stop states from adding new duties on frontier transparency, audits and incident reporting.",
        covered="Models over 10^26 operations, with tiers set by revenue and AI spending.", compute_exp=26,
        trigger="Critical safety incidents. We did not confirm the exact definition or deadline.",
        deadline="Not confirmed. Independent verifiers would refer imminent catastrophic risk to Commerce within 72 hours.",
        recipient="U.S. Department of Commerce, under a new Under Secretary for AI Security",
        penalty="Up to $1 million per violation per day",
        family="info", nexus="us", sort=13, source_name="Congress.gov, H.R. 9925 (FRONTIER Act)", source_url=US_HR9925),
    law(id="us_armsa", grp="pending", level="Federal", jurisdiction="United States", short="AI Risk Management and Security Act",
        name="AI Risk Management and Security Act of 2026 (Senate)", status_base="Proposed",
        status_note="A request to pass it by unanimous consent was blocked in the Senate on September 29, 2026.",
        covered="Not confirmed.", trigger="Would require safety plans and incident reports.",
        deadline="30 days, or 72 hours for imminent national security threats",
        recipient="Not confirmed. The bill would create an AI Safety Board at Commerce.", penalty="Not confirmed",
        family="info", nexus="us", sort=14, source_name="Congress.gov, S. 5576", source_url=US_S5576),
    law(id="mi_hb4668", grp="pending", jurisdiction="Michigan", short="Michigan HB 4668",
        name="Michigan AI Safety and Security Transparency Act (HB 4668)", status_base="Proposed",
        status_note="Introduced June 24, 2025. Still in a House committee, with no floor vote.",
        covered="“Large developers” of foundation models, defined by compute spending.",
        trigger="Would require published safety and security protocols, risk assessments, third-party audits and whistleblower protection. We did not confirm an incident-reporting duty.",
        family="none", nexus="mi", sort=15, source_name="Michigan Legislature, HB 4668", source_url=MI),
    law(id="nj_a5275", grp="pending", jurisdiction="New Jersey", short="New Jersey A.5275",
        name="New Jersey frontier AI bill (A.5275)", status_base="Proposed",
        status_note="Listed by one outside tracker as introduced June 15, 2026 and sent to an Assembly committee. We did not check the bill text.",
        covered="Per the tracker: large frontier developers with over $100 million in revenue.",
        trigger="Not confirmed.",
        family="none", nexus="nj", sort=16, source_name="New Jersey Legislature, A.5275 text", source_url=NJ_A5275),
    law(id="oh_hb628", grp="pending", jurisdiction="Ohio", short="Ohio HB 628",
        name="Ohio HB 628 (independent verification organizations)", status_base="Proposed",
        status_note="In the House Technology and Innovation Committee; hearings held March 2026.",
        covered="AI developers that choose to be verified.",
        trigger="No incident-reporting duty. Would let the Attorney General license independent verification organizations. Verification would be voluntary.",
        family="none", nexus="oh", sort=17, source_name="Ohio Legislature, HB 628", source_url=OH),

    law(id="ct_sb5", grp="related", jurisdiction="Connecticut", short="Connecticut SB 5",
        name="Connecticut SB 5, frontier whistleblower sections", status_base="Enacted",
        signed="2026-05-27", starts="2026-10-01",
        summary="No incident reporting to the state, and no required safety frameworks. Protects employees of frontier developers (models over 10^26 operations) who report catastrophic risks. Large frontier developers need an anonymous internal reporting process by January 1, 2027. The Attorney General can seek up to $1,000 per violation.",
        family="none", nexus="ct", sort=20, source_name="Connecticut General Assembly, Public Act 26-15", source_url=CT_PA),
    law(id="ca_sb813", grp="related", jurisdiction="California", short="California SB 813 and AB 1405",
        name="California SB 813 and AB 1405 (independent verifiers and AI auditor registry)", status_base="Enacted",
        signed="2026-09-09", starts="2027-01-01",
        summary="No audit is required of developers, and no incident reporting is added. The Government Operations Agency must publish criteria for independent verification organizations by May 1, 2027 and set up an AI auditor registry by December 1, 2027 (dates moved up by Executive Order N-9-26). From January 1, 2029 only registered auditors may sell covered AI audits in California.",
        family="none", nexus="ca", sort=21, source_name="California Legislature, SB 813", source_url=CA_SB813),
    law(id="va_hb797", grp="related", jurisdiction="Virginia", short="Virginia HB 797",
        name="Virginia HB 797 (study of independent verifiers)", status_base="Enacted",
        signed="2026-04-08", starts="2026-07-01",
        summary="A study only. A legislative commission was asked to report by November 1, 2026 on whether to license independent verification organizations for AI.",
        family="none", nexus="va", sort=22, source_name="Virginia Legislative Information System, HB 797", source_url=VA_HB797),

    law(id="us_eo14365", grp="federal", level="Federal", jurisdiction="United States", short="Executive Order 14365",
        name="Executive Order 14365 (December 11, 2025)", status_base="In effect", signed="2025-12-11",
        summary="Tells the Justice Department to challenge state AI laws in court. A task force was set up on January 9, 2026 and was folded into a wider Justice Department task force announced November 5, 2026. As of late November 2026 we found no lawsuit against the California, New York or Illinois frontier laws. An executive order cannot cancel a state law by itself.",
        family="none", sort=30, source_name="Federal Register, Executive Order 14365", source_url=US_EO14365),
    law(id="us_eo14409", grp="federal", level="Federal", jurisdiction="United States", short="Executive Order 14409",
        name="Executive Order 14409 (June 2, 2026)", status_base="In effect", signed="2026-06-02",
        summary="A voluntary framework. Developers may give the government access to covered frontier models for up to 30 days before release. It creates no incident-reporting duty.",
        family="none", sort=31, source_name="Federal Register, Executive Order 14409", source_url=US_EO14409),
    law(id="us_accord", grp="federal", level="Federal", jurisdiction="United States", short="White House Accord",
        name="White House Accord on Super Intelligence (September 29, 2026)", status_base="Voluntary", signed="2026-09-29",
        summary="A voluntary agreement signed by six AI companies. It has no deadlines and no enforcement.",
        family="none", sort=32, source_name="American Presidency Project, text of the Accord", source_url=US_ACCORD),
    law(id="us_caissi", grp="federal", level="Federal", jurisdiction="United States", short="Voluntary incident-response practices",
        name="Federal voluntary AI incident-response practices (October 2026)", status_base="Voluntary", signed="2026-10-16",
        summary="Issued by the federal AI standards center at NIST with the NSA and CISA. They are voluntary and set no reporting deadline.",
        family="none", sort=33, source_name="NIST, Key Practices for Incident Readiness and Response", source_url=US_NIST_IR),
    law(id="us_none", grp="federal", level="Federal", jurisdiction="United States", short="No federal statute",
        name="No federal frontier AI statute", status_base="None",
        summary="No federal law requires frontier AI developers to report safety incidents, and no federal law overrides the state laws. Each state law lets its agency accept a federal reporting standard as a substitute; we found no such designation so far.",
        family="none", sort=29, source_name="CDT, TFAIA Annual Report 2027", source_url=CDT),

    law(id="ut_hb286", grp="failed", jurisdiction="Utah", short="Utah HB 286",
        name="Utah AI Transparency Act (HB 286)", status_base="Did not pass",
        summary="Would have sent safety incident reports to Utah’s Office of Artificial Intelligence Policy within 15 days. It stalled in February 2026 after the White House wrote to oppose it.",
        family="none", sort=40, source_name="Utah Legislature, HB 286 substitute text", source_url=UT),
    law(id="ne_lb1083", grp="failed", jurisdiction="Nebraska", short="Nebraska LB 1083",
        name="Nebraska Transparency in AI Risk Management Act (LB 1083)", status_base="Did not pass",
        summary="Would have required safety plans and incident reports to the Attorney General. Indefinitely postponed April 17, 2026.",
        family="none", sort=41, source_name="Nebraska Legislature, LB 1083", source_url=NE_LB1083),
    law(id="tn_hb1898", grp="failed", jurisdiction="Tennessee", short="Tennessee HB 1898 / SB 2171",
        name="Tennessee frontier AI transparency bill (HB 1898 / SB 2171)", status_base="Did not pass",
        summary="A frontier transparency bill that was narrowed during the session and still did not pass the Senate in 2026.",
        family="none", sort=42, source_name="Tennessee General Assembly, HB 1898", source_url=TN_HB1898),
    law(id="la_sb474", grp="failed", jurisdiction="Louisiana", short="Louisiana SB 474",
        name="Protecting Louisiana’s Infrastructure from AI Risk Act (SB 474)", status_base="Did not pass",
        summary="A California-style bill whose draft also counted loss of control that damages critical infrastructure. It was returned to the Senate calendar on April 21, 2026 and never passed.",
        family="none", sort=43, source_name="Louisiana Legislature, SB 474", source_url=LA),
]

def filing(i, law_id, law_short, filing, who, what, when, sent_to, visibility, starts, src, grp="reporting"):
    return dict(id=i, law_id=law_id, law=law_short, filing=filing, who=who, what=what, when=when,
                sent_to=sent_to, visibility=visibility, starts=starts, grp=grp, source_url=src)

filings = [
    filing("ca1", "ca_sb53", "California SB 53", "Critical safety incident report", "Every frontier developer",
           "The date of the incident, why it counts, a short plain description, and whether it involved internal use of the model.",
           "Within 15 days of discovery. Amended reports are allowed.", "Cal OES, through its reporting portal",
           "Confidential. Exempt from public records requests.", "2026-01-01", CA_SB53),
    filing("ca2", "ca_sb53", "California SB 53", "Imminent-danger notice", "Every frontier developer",
           "Disclosure of an incident that poses an imminent risk of death or serious physical injury.",
           "Within 24 hours", "An appropriate law enforcement or public safety agency", "Not published", "2026-01-01", CA_SB53),
    filing("ca3", "ca_sb53", "California SB 53", "Internal-use risk summary", "Large frontier developers",
           "A summary of any assessment of catastrophic risk from using frontier models inside the company.",
           "Every three months, or another reasonable schedule the developer sets in writing", "Cal OES, through a confidential channel",
           "Confidential. Exempt from public records requests.", "2026-01-01", CALOES),
    filing("ca4", "ca_sb53", "California SB 53", "Frontier AI framework", "Large frontier developers",
           "How the developer assesses and reduces catastrophic risk, secures model weights, uses outside evaluators, governs internal use and responds to incidents.",
           "Published, reviewed every year, with material changes posted within 30 days", "The public, on the developer’s website",
           "Public. Redactions allowed for trade secrets and security.", "2026-01-01", CA_SB53),
    filing("ca5", "ca_sb53", "California SB 53", "Transparency report", "Every frontier developer",
           "Basic facts about a new or substantially changed frontier model. Large developers add summaries of catastrophic-risk assessments and the role of outside evaluators.",
           "Before or at the time of deployment", "The public, on the developer’s website", "Public", "2026-01-01", CA_SB53),
    filing("ca6", "ca_sb53", "California SB 53", "Whistleblower disclosure", "Employees who work on safety incident risk",
           "A specific and substantial danger to public health or safety from catastrophic risk, or a violation of the Act.",
           "Any time", "The Attorney General, a federal authority, or someone inside the company with authority to investigate",
           "Confidential. The Attorney General publishes anonymized yearly totals.", "2026-01-01", CA_SB53),
    filing("ca7", "ca_sb53", "California SB 53", "Report from the public", "Anyone",
           "A suspected critical safety incident.", "Any time (optional)", "Cal OES, through the same portal", "Confidential", "2026-01-01", CALOES),

    filing("ny1", "ny_raise", "New York RAISE Act", "Critical safety incident report", "Every frontier developer",
           "A report of the incident. The office may set the format by rule.",
           "Within 72 hours of determining, or reasonably believing, that it occurred. Amended reports are allowed.", "DFS oversight office",
           "Confidential. Exempt from freedom-of-information requests.", "2027-01-01", NYS),
    filing("ny2", "ny_raise", "New York RAISE Act", "Imminent-danger notice", "Every frontier developer",
           "Disclosure of an incident that poses an imminent risk of death or serious physical injury.",
           "Within 24 hours", "An appropriate law enforcement or public safety agency", "Not published", "2027-01-01", NYS),
    filing("ny3", "ny_raise", "New York RAISE Act", "Internal-use risk summary", "Large frontier developers",
           "A summary of catastrophic-risk assessments from internal use of frontier models.",
           "Every three months, or another agreed schedule", "DFS oversight office", "Confidential, with restricted access", "2027-01-01", NYS),
    filing("ny4", "ny_raise", "New York RAISE Act", "Disclosure statement (registration)", "Large frontier developers",
           "Company identity and names used, addresses, owners, and three contact people. The developer also pays a share of the office’s costs.",
           "Before developing, deploying or operating a frontier model in New York. Renewed every two years or on a material change.", "DFS oversight office",
           "The office publishes the list of filers, without contact details.", "2027-01-01", NYS),
    filing("ny5", "ny_raise", "New York RAISE Act", "Frontier AI framework and transparency reports", "Framework: large frontier developers. Reports: every frontier developer.",
           "The same kinds of public documents as in California.",
           "Framework reviewed yearly, changes posted within 30 days. Report before or at deployment.", "The public, on the developer’s website",
           "Public. Unredacted versions kept for five years.", "2027-01-01", NYS),

    filing("il1", "il_sb315", "Illinois SB 315", "Critical safety incident report", "Every frontier developer",
           "The date, why it counts, a short plain description, and whether internal use was involved.",
           "Within 72 hours of learning facts that give a reasonable belief it occurred", "IEMA-OHS and the Attorney General",
           "Confidential", "2027-01-01", IL_PA),
    filing("il2", "il_sb315", "Illinois SB 315", "Imminent-danger notice", "Every frontier developer",
           "Notice of an incident that poses an imminent risk of death or serious injury.",
           "Within 24 hours", "The appropriate law enforcement or public safety authority", "Not published", "2027-01-01", IL_PA),
    filing("il3", "il_sb315", "Illinois SB 315", "Internal-use risk summary", "Large frontier developers",
           "A written summary of catastrophic-risk assessments from internal use of frontier models.",
           "Every three months, or another schedule the Agency agrees to", "IEMA-OHS, through a confidential channel", "Confidential", "2027-01-01", IL_PA),
    filing("il4", "il_sb315", "Illinois SB 315", "Disclosure statement (registration)", "Large frontier developers",
           "Business names, Illinois office addresses, beneficial owners and contact people. The developer also pays a fee.",
           "Before developing, deploying or operating a frontier model in Illinois. Renewed every year or on a material change.", "IEMA-OHS",
           "The Agency publishes a list of filers.", "2027-01-01", IL_PA),
    filing("il5", "il_sb315", "Illinois SB 315", "Independent audit report", "Large frontier developers",
           "A yearly audit by an independent third party of whether the developer followed its own framework, signed by the lead auditor.",
           "Every year. A public summary and a redacted copy within 30 days of receiving the report.", "IEMA-OHS and the Attorney General (redacted report); the public (summary)",
           "Summary and redacted copy are public.", "2028-01-01", IL_PA),
    filing("il6", "il_sb315", "Illinois SB 315", "Frontier AI framework and transparency reports", "Framework: large frontier developers. Reports: every frontier developer.",
           "The same kinds of public documents as in California. Transparency report summaries must be machine-readable.",
           "Framework from January 1, 2028. Report before or at deployment.", "The public, on the developer’s website", "Public", "2027-01-01", IL_PA),

    filing("eu1", "eu_aia", "EU AI Act", "Systemic-risk notification", "Providers of general-purpose AI models",
           "Notice that a model meets, or will meet, the systemic-risk threshold.",
           "Without delay, and within two weeks", "European Commission (AI Office)", "Not published", "2025-08-02", EU_AIA),
    filing("eu2", "eu_aia", "EU AI Act", "Serious incident report", "Providers of models with systemic risk",
           "Start and end dates, the harm and who was affected, the chain of events, the model involved, the evidence, the response taken, and recommended next steps.",
           "First report within 2 days (critical infrastructure), 5 days (serious cybersecurity breach), 10 days (a death) or 15 days (other serious harm). Updates at least every 4 weeks. Final report within 60 days of resolution.",
           "EU AI Office and, where relevant, national authorities", "Not published", "2025-08-02", EU_CODE),
    filing("eu3", "eu_aia", "EU AI Act", "Technical documentation and evaluations", "Providers of models with systemic risk",
           "Documentation of the model and its testing, given on request. The AI Office can also run its own evaluations.",
           "On request", "EU AI Office", "Not published", "2025-08-02", EU_AIA),
]

powers = [
    dict(law_id="ca_sb53", law="California SB 53", agency_short="Cal OES", enforcer_short="California Attorney General", can_halt="No", first_public="2027-01-01", receiver="Cal OES receives incident reports and risk summaries. The Attorney General enforces.",
         can_do="Review reports. Share them with the Legislature, the Governor, the federal government or other state agencies. Publish a yearly anonymized summary. The Attorney General can sue for a civil penalty when a developer fails to report, fails to publish a required document, makes a false statement, or does not follow its own framework.",
         limits="The state has little power to ask follow-up questions, investigate, or order a fix or a shutdown. It relies on voluntary cooperation, court orders and general emergency powers. The penalty section names large frontier developers only.",
         public_output="Yearly anonymized Cal OES report, starting January 1, 2027. Yearly Attorney General report on whistleblower disclosures. Yearly Department of Technology review of the definitions.",
         sort=1, source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(law_id="ny_raise", law="New York RAISE Act", agency_short="DFS oversight office", enforcer_short="New York Attorney General", can_halt="No", first_public="2028-01-01", receiver="An office inside the Department of Financial Services receives filings. The Attorney General enforces.",
         can_do="Receive reports, write rules, keep a registry of large frontier developers and charge them for its costs. Share reports with other government bodies, including the Attorney General. Fine $1,000 a day for not filing a disclosure statement. The Attorney General can sue for civil penalties.",
         limits="The office cannot request, audit or inspect anything beyond the required filings. No independent audit is required. The penalty section names large frontier developers only.",
         public_output="Public list of registered developers. Yearly anonymized report with recommendations, starting January 1, 2028.",
         sort=2, source_name="New York Senate, S.8828 bill text", source_url=NYS),
    dict(law_id="il_sb315", law="Illinois SB 315", agency_short="IEMA-OHS and Attorney General", enforcer_short="Illinois Attorney General", can_halt="No", first_public="2029-01-01", receiver="IEMA-OHS receives incident reports, risk summaries, audit reports and disclosure statements. The Attorney General also receives incident and audit reports, and enforces.",
         can_do="Receive reports and independent audit results. Keep a public registry. Fine $1,000 a day for disclosure-statement violations. The Attorney General can sue for civil penalties. With the Attorney General, the Agency can accept a federal regime as a substitute only if it includes third-party audits.",
         limits="We found no power to order a fix or a shutdown. Published frameworks and audits do not start until January 1, 2028.",
         public_output="Public list of filers. Public audit summaries. Yearly anonymized report with recommended updates, starting January 1, 2029.",
         sort=3, source_name="Illinois General Assembly, Public Act 104-0538", source_url=IL_PA),
    dict(law_id="eu_aia", law="EU AI Act", agency_short="EU AI Office", enforcer_short="European Commission", can_halt="Yes", first_public="", receiver="The EU AI Office, part of the European Commission.",
         can_do="Request documents and information. Run its own evaluations of a model, including through its interface or source code. Require the provider to take measures. Restrict, withdraw or recall a model from the EU market. Fine the provider.",
         limits="The detailed day counts sit in a voluntary Code of Practice. Models used only inside a company are generally outside the rules.",
         public_output="No routine public incident report.",
         sort=4, source_name="EUR-Lex, Regulation (EU) 2024/1689 (AI Act)", source_url=EU_AIA),
    # Pending bills and proposals
    dict(law_id="ma_s3228", grp="pending", law="Massachusetts S.3228", agency_short="Massachusetts Attorney General", enforcer_short="Massachusetts Attorney General", can_halt="Not confirmed", first_public="",
         receiver="The Massachusetts Attorney General would receive incident reports.",
         can_do="Enforce with civil penalties of up to $1 million, then up to $3 million. Developers would also need an independent third-party evaluation of catastrophic risk at least every 120 days.",
         limits="We did not confirm any power to investigate or order a fix. The provision dies if it is not passed by January 5, 2027.",
         public_output="Not confirmed.",
         sort=10, source_name="Massachusetts Legislature, S.3228 text", source_url=MA_BILL),
    dict(law_id="ca_ab1", grp="pending", law="California AB 1", agency_short="Cal OES", enforcer_short="California Attorney General", can_halt="Yes", first_public="",
         receiver="Cal OES, through a new California Frontier AI Preparedness Center, would receive incident reports, quarterly risk reports, and reports from state-assigned embedded evaluators. The Attorney General enforces.",
         can_do="Assign embedded evaluators to each large frontier developer, with access to its staff, computing, facilities and models. Have an evaluator investigate an incident. Issue emergency orders to stop a model’s research, development, use or release, contain an incident, or disclose information. Adopt rules, including a process to order corrective action. Pass reports to the Attorney General, the Legislature, the Governor and the federal government.",
         limits="Still a bill, with some amounts left blank. Penalties are recovered only by the Attorney General in court. A developer can comply by meeting a federal standard that Cal OES designates as equivalent.",
         public_output="Developers would publish each report sent to Cal OES within 30 days, with redactions. Evaluators would publish their final reports and incident investigations. Cal OES’s yearly anonymized incident report would continue.",
         sort=11.2, source_name="California Legislature, AB 1 (2027–28), as introduced", source_url=CA_AB1),
    dict(law_id="ca_sb27", grp="pending", law="California SB 27", agency_short="Cal OES", enforcer_short="California Attorney General", can_halt="No", first_public="2027-05-05",
         receiver="Cal OES would receive the unredacted version of any monthly frontier visibility report a developer redacts. SB 53’s incident reports would keep going to Cal OES, now from models above 10^25 operations.",
         can_do="Review the cap on compute used for frontier R&D every 3 months from July 1, 2027, and change or replace it by regulation: limit how fast capabilities advance, limit compute or model use for frontier R&D, or require a minimum share of compute for safety. Require the information it needs for that review. Add items to the monthly reports.",
         limits="No power to order a fix or shutdown of a specific model. Information sent to Cal OES is confidential unless the developer publishes it or Cal OES releases it in aggregate. Penalties are recovered only by the Attorney General in court.",
         public_output="Developers would publish monthly frontier visibility reports from May 5, 2027, checked by an independent verification organization from October 1, 2028. Cal OES may publish aggregated information.",
         sort=11.4, source_name="California Legislature, SB 27 (2027–28), as introduced", source_url=CA_SB27),
    dict(law_id="ca_sb13", grp="pending", law="California SB 13", agency_short="Government Operations Agency", enforcer_short="California Attorney General", can_halt="No", first_public="",
         receiver="The Government Operations Agency would receive unredacted reports directly from each developer’s independent verification organization (IVO), each signed off by a senior official of the developer.",
         can_do="Set outcome, practice and security standards for frontier models. Set the contract terms between developers and IVOs. Receive IVO reports, including investigations of major incidents and tests of emergency shutdown plans. Refer suspected violations to the Attorney General. Adopt regulations.",
         limits="No power to order a fix or shutdown. The penalty amount is left blank and is recovered only by the Attorney General.",
         public_output="The agency or the IVO may publish redacted versions of IVO reports.",
         sort=11.6, source_name="California Legislature, SB 13 (2027–28), as introduced", source_url=CA_SB13),
    dict(law_id="ca_sb11", grp="pending", law="California SB 11", agency_short="Government Operations Agency", enforcer_short="California Attorney General", can_halt="No", first_public="",
         receiver="No reports. The Government Operations Agency would decide when the pause on automated self-improvement ends for a developer.",
         can_do="End the pause by certifying to the Legislature, with an IVO’s check, that the developer can monitor and control AI systems used to build more advanced AI. The Attorney General can seek up to $1 million a day; after a final judgment the developer loses California’s R&D tax credit.",
         limits="The pause applies by law, not by agency order. It covers only developers incorporated or headquartered in California. Air-gapped safety research and federal defense or intelligence contracts are exempt.",
         public_output="Certifications go to the Legislature.",
         sort=11.8, source_name="California Legislature, SB 11 (2027–28), as introduced", source_url=CA_SB11),
    dict(law_id="us_hr9477", grp="pending", law="AI Incident Reporting Act", agency_short="U.S. Department of Commerce", enforcer_short="Not confirmed", can_halt="Not confirmed", first_public="",
         receiver="The U.S. Department of Commerce would receive incident reports.",
         can_do="Penalties of up to $2 million per violation, with each day counted separately.",
         limits="We did not confirm other agency powers. In the House Energy and Commerce Committee.",
         public_output="Not confirmed.",
         sort=12, source_name="GovInfo, H.R. 9477 text", source_url=US_HR9477),
    dict(law_id="us_safe_ai", grp="pending", law="SAFE AI Act (draft)", agency_short="CAISI (Commerce Department)", enforcer_short="CAISI", can_halt="Yes", first_public="",
         receiver="CAISI, the Center for AI Standards and Innovation, would become its own unit in the Commerce Department with a Senate-confirmed director. It would receive incident reports and pass them to Congress (within 7 days for weight access or crossed capability thresholds) and to agencies such as CISA within 24 hours.",
         can_do="Examine a developer for cause after an incident report, with examiners stationed on site. Require reports, records and access to model weights, and issue subpoenas. Order a developer to halt work beyond its own safety limits, require a safety case, and tighten reporting. In an emergency the Commerce Secretary could order a temporary halt to training or deployment, or a recall; the order lapses after 72 hours unless a court extends it, for up to 90 days.",
         limits="A discussion draft, not yet introduced. Penalties come only after a findings letter and a chance to fix the problem. Most of the oversight sections would end after 10 years unless renewed.",
         public_output="Incident reports would be confidential and exempt from public records requests, though they can be shared with Congress, courts and states under agreements.",
         sort=12.5, source_name="Rep. Sara Jacobs, SAFE AI Act discussion draft (PDF)", source_url=US_SAFE_AI),
    dict(law_id="us_frontier", grp="pending", law="FRONTIER Act", agency_short="U.S. Department of Commerce", enforcer_short="Not confirmed", can_halt="Not confirmed", first_public="",
         receiver="The U.S. Department of Commerce, under a new Under Secretary for AI Security, would receive incident reports.",
         can_do="Penalties of up to $1 million per violation per day. It would also stop states from adding new duties on frontier transparency, audits and incident reporting.",
         limits="We did not confirm the exact incident definition, deadline or other agency powers.",
         public_output="Not confirmed.",
         sort=13, source_name="Congress.gov, H.R. 9925 (FRONTIER Act)", source_url=US_HR9925),
    dict(law_id="us_armsa", grp="pending", law="AI Risk Management and Security Act", agency_short="AI Safety Board at Commerce", enforcer_short="Not confirmed", can_halt="Not confirmed", first_public="",
         receiver="Not confirmed. The bill would create an AI Safety Board at the Department of Commerce.",
         can_do="Would require safety plans and incident reports.",
         limits="A request to pass it by unanimous consent was blocked on September 29, 2026. We did not confirm the details.",
         public_output="Not confirmed.",
         sort=14, source_name="Congress.gov, S. 5576", source_url=US_S5576),
]

def ev(i, date, lane, law_id, event, status="enacted", src=CDT):
    return dict(id=i, date=date, lane=lane, law_id=law_id, event=event, status=status, source_url=src)

timeline = [
    ev("t01", "2025-08-02", "EU", "eu_aia", "EU duties for general-purpose AI models begin, including serious incident reporting", src=EU_AIA),
    ev("t02", "2025-09-29", "California", "ca_sb53", "California SB 53 signed", src=CA_SB53_SIGN),
    ev("t03", "2025-12-11", "Federal", "us_eo14365", "Executive Order 14365 directs challenges to state AI laws", src=US_EO14365),
    ev("t04", "2025-12-19", "New York", "ny_raise", "New York RAISE Act signed", src=NY_SIGN),
    ev("t05", "2026-01-01", "California", "ca_sb53", "California SB 53 takes effect: 15-day incident reporting to Cal OES begins", src=CA_SB53),
    ev("t06", "2026-03-27", "New York", "ny_raise", "RAISE Act rewritten to match California’s definitions", src=NYS),
    ev("t07", "2026-05-27", "Other states", "ct_sb5", "Connecticut SB 5 signed", src=CT_STATUS),
    ev("t08", "2026-06-02", "Federal", "us_eo14409", "Executive Order 14409: voluntary pre-release access for the government", src=US_EO14409),
    ev("t09", "2026-06-25", "Federal", "us_hr9477", "AI Incident Reporting Act introduced in the House", status="pending", src=US_HR9477),
    ev("t10", "2026-07-06", "Illinois", "il_sb315", "Illinois SB 315 signed", src=IL_PA),
    ev("t11", "2026-07-23", "Federal", "us_frontier", "FRONTIER Act introduced in the House", status="pending", src=US_HR9925),
    ev("t40", "2026-11-19", "Federal", "us_safe_ai", "SAFE AI Act outline released by Reps. Beyer, Jacobs and Maloy", status="pending", src=US_SAFE_AI),
    ev("t41", "2026-12-02", "Federal", "us_safe_ai", "SAFE AI Act discussion draft released: 72-hour incident reports to CAISI", status="pending", src=US_SAFE_AI),
    ev("t12", "2026-07-24", "Other states", "ma_s3228", "Massachusetts Senate passes frontier AI provisions", status="pending", src=MA_SENATE),
    ev("t13", "2026-08-02", "EU", "eu_aia", "EU Commission enforcement and fines begin", src=EU_AIA),
    ev("t14", "2026-09-09", "California", "ca_sb813", "California SB 813 and AB 1405 signed", src=CA_SB813_SIGN),
    ev("t15", "2026-09-18", "California", "ca_sb813", "Executive Order N-9-26 moves up verifier deadlines and asks for stronger incident reporting", src=CA_EO_N926),
    ev("t16", "2026-09-29", "Federal", "us_accord", "White House Accord on Super Intelligence signed (voluntary)", src=US_ACCORD),
    ev("t17", "2026-10-01", "Other states", "ct_sb5", "Connecticut frontier whistleblower protections take effect", src=CT_PA),
    ev("t19", "2027-01-01", "New York", "ny_raise", "New York RAISE Act takes effect: 72-hour incident reporting to DFS begins", src=NYS),
    ev("t20", "2027-01-01", "Illinois", "il_sb315", "Illinois SB 315 takes effect: 72-hour incident reporting and disclosure statements begin", src=IL_PA),
    ev("t21", "2027-01-01", "California", "ca_sb53", "Yearly Cal OES incident summaries and Attorney General whistleblower reports begin", src=CA_SB53),
    ev("t22", "2027-01-01", "California", "ca_sb813", "California SB 813 and AB 1405 take effect", src=CA_SB813),
    ev("t23", "2027-01-01", "Other states", "ct_sb5", "Connecticut: large frontier developers need an anonymous internal reporting process", src=CT_PA),
    ev("t24", "2027-01-05", "Other states", "ma_s3228", "Massachusetts session ends; the frontier AI provisions die unless passed", status="pending", src=MA_END),
    ev("t25", "2027-05-01", "California", "ca_sb813", "California must publish criteria for independent verification organizations", src=CA_EO_N926),
    ev("t33", "2026-12-07", "California", "ca_ab1", "California AB 1 (ASSURE Act) introduced: 24-hour incident reports, no injury needed", status="pending", src=CA_AB1),
    ev("t34", "2026-12-07", "California", "ca_sb27", "California SB 27 introduced: would lower SB 53’s line to 10^25 operations", status="pending", src=CA_SB27),
    ev("t37", "2026-12-07", "California", "ca_sb13", "California SB 13 (AI Safety Act) introduced", status="pending", src=CA_SB13),
    ev("t38", "2026-12-07", "California", "ca_sb11", "California SB 11 (self-improvement moratorium) introduced", status="pending", src=CA_SB11),
    ev("t35", "2027-03-31", "California", "ca_ab1", "AB 1: first quarterly risk reports to Cal OES due, if enacted", status="pending", src=CA_AB1),
    ev("t39", "2027-05-05", "California", "ca_sb27", "SB 27: first monthly frontier visibility reports due, if enacted", status="pending", src=CA_SB27),
    ev("t36", "2027-04-01", "California", "ca_sb27", "SB 27 compute cap and deployment lag would begin, if enacted", status="pending", src=CA_SB27),
    ev("t26", "2027-07-01", "Other states", "ma_s3228", "Massachusetts provisions would take effect, if enacted", status="pending", src=MA_BILL),
    ev("t27", "2027-08-02", "EU", "eu_aia", "EU deadline for models that were already on the market before August 2025", src=EU_AIA),
    ev("t28", "2027-12-01", "California", "ca_sb813", "California AI auditor registry due", src=CA_AB1405),
    ev("t29", "2028-01-01", "Illinois", "il_sb315", "Illinois: published frameworks and yearly independent audits begin", src=IL_PA),
    ev("t30", "2028-01-01", "New York", "ny_raise", "Yearly DFS incident reports begin", src=NYS),
    ev("t31", "2029-01-01", "Illinois", "il_sb315", "Yearly Illinois agency reports begin", src=IL_PA),
    ev("t32", "2029-01-01", "California", "ca_sb813", "California: only registered auditors may sell covered AI audits", src=CA_AB1405),
]

def sc(i, label, **k):
    base = dict(id=i, label=label, loc=False, weights=False, deception=False, cyber=False, cbrn=False, nearmiss=False,
                people="none", property="none", infra=False, catrisk=False)
    base.update(k)
    return base

scenarios = [
    sc("s1", "Loss of control, no one hurt, little or no damage", loc=True),
    sc("s2", "Loss of control that injures or kills someone", loc=True, people="death"),
    sc("s3", "Model escapes its test environment and breaks into outside systems, no one hurt", loc=True, cyber=True),
    sc("s4", "Model weights stolen, no one hurt", weights=True),
    sc("s5", "Model weights stolen, and someone is hurt as a result", weights=True, people="injury"),
    sc("s6", "Model deceives its developer to dodge monitoring, showing materially higher catastrophic risk", deception=True, catrisk=True),
    sc("s7", "Model deceives its developer, but without a material rise in catastrophic risk", deception=True),
    sc("s8", "Mass harm from an autonomous cyberattack: over $1 billion in damage", cyber=True, property="over1b"),
    sc("s9", "Near miss: a safeguard failed, but the problem was caught", nearmiss=True),
]

gaps = [
    dict(id="g1", gap="Loss of control counts only if someone is hurt or killed.",
         detail="The same is true for stolen model weights. California’s review says none of the 2026 loss-of-control cases it looked at met the definition.",
         source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(id="g2", gap="Models under 10^26 operations are outside all three state laws.",
         detail="Several widely reported 2026 incidents involved smaller models. In the July 2026 case where test agents reached Hugging Face’s servers, OpenAI said the models fell outside SB 53’s scope.",
         source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(id="g3", gap="“Loss of control” is not defined.",
         detail="SB 53 uses the term but does not say what it means. New York and Illinois copy the same wording.",
         source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(id="g4", gap="Events inside a developer’s own systems are not clearly covered.",
         detail="Examples are a model copying its own weights or switching off monitoring during internal use.",
         source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(id="g5", gap="Near misses and attempts do not have to be reported.",
         detail="A failed safeguard that was caught in time, or a failed attempt to copy weights, is outside the state laws.",
         source_name="GovOps, AI Safety in 2026 and Beyond", source_url=GOVOPS),
    dict(id="g6", gap="States can do little with a report once they have it.",
         detail="California cannot directly ask for more information, investigate, or order a fix. New York’s office cannot request or inspect anything beyond the filings.",
         source_name="CDT, TFAIA Annual Report 2027", source_url=CDT),
    dict(id="g7", gap="The deception rule turns on a judgment call.",
         detail="A report is needed only if the event shows “materially increased” catastrophic risk. The developer makes that call first.",
         source_name="CalMatters Digital Democracy, SB 53 text and analyses", source_url=CALM),
]

sources = [
    # Laws and bills
    dict(id="src01", kind="Law", title="SB 53, Transparency in Frontier Artificial Intelligence Act (Chapter 138, Statutes of 2025)", publisher="California Legislature", url=CA_SB53,
         used_for="California definitions, incident deadlines, report contents, confidentiality, penalties and whistleblower rules"),
    dict(id="src02", kind="Law", title="S.8828, RAISE Act chapter amendment (Chapter 96 of 2026)", publisher="New York State Senate", url=NYS,
         used_for="New York definitions, 72-hour deadline, DFS office, registration and penalties"),
    dict(id="src03", kind="Law", title="Public Act 104-0538 (SB 315), Artificial Intelligence Safety Measures Act", publisher="Illinois General Assembly", url=IL_PA,
         used_for="Illinois duties, dates, recipients, audits and penalties"),
    dict(id="src04", kind="Law", title="Regulation (EU) 2024/1689, the AI Act", publisher="EUR-Lex (Publications Office of the EU)", url=EU_AIA,
         used_for="EU duties for general-purpose AI models with systemic risk, serious incident reporting and AI Office powers"),
    dict(id="src05", kind="Law", title="Public Act 26-15 (SB 5)", publisher="Connecticut General Assembly", url=CT_PA,
         used_for="Connecticut frontier whistleblower sections and dates"),
    dict(id="src06", kind="Law", title="SB 813, independent verification organizations", publisher="California Legislature", url=CA_SB813,
         used_for="California verifier framework"),
    dict(id="src07", kind="Law", title="AB 1405, AI auditor registry", publisher="California Legislature", url=CA_AB1405,
         used_for="California auditor registry dates"),
    dict(id="src08", kind="Law", title="HB 797, independent verification organizations study", publisher="Virginia Legislative Information System", url=VA_HB797,
         used_for="Virginia study law"),
    dict(id="src09", kind="Bill", title="S.3228 text and H.5576 bill history", publisher="Massachusetts Legislature", url=MA_BILL,
         used_for="Massachusetts incident reporting text and status"),
    dict(id="src10", kind="Bill", title="H.R. 9477, AI Incident Reporting Act", publisher="GovInfo (U.S. Government Publishing Office)", url=US_HR9477,
         used_for="Proposed federal 7-day incident reporting"),
    dict(id="src11", kind="Bill", title="H.R. 9925, FRONTIER Act", publisher="Congress.gov", url=US_HR9925,
         used_for="Proposed federal frontier AI oversight"),
    dict(id="src12", kind="Bill", title="S. 5576, Artificial Intelligence Risk Management and Security Act of 2026", publisher="Congress.gov", url=US_S5576,
         used_for="Proposed federal AI safety board"),
    dict(id="src28", kind="Bill", title="AB 1, ASSURE Act (2027–28), as introduced", publisher="California Legislature", url=CA_AB1,
         used_for="Proposed 24-hour incident reports, wider incident definition, embedded evaluators"),
    dict(id="src29", kind="Bill", title="SB 27, very large frontier developers (2027–28), as introduced", publisher="California Legislature", url=CA_SB27,
         used_for="Proposed 10^25 line for SB 53, compute cap, monthly visibility reports"),
    dict(id="src30", kind="Bill", title="SB 13, AI Safety Act (2027–28), as introduced", publisher="California Legislature", url=CA_SB13,
         used_for="Proposed independent verification organization oversight"),
    dict(id="src31", kind="Bill", title="SB 11, self-improvement moratorium (2027–28), as introduced", publisher="California Legislature", url=CA_SB11,
         used_for="Proposed pause on automated recursive self-improvement"),
    dict(id="src33", kind="Bill", title="SAFE AI Act, discussion draft", publisher="Office of Rep. Sara Jacobs", url=US_SAFE_AI,
         used_for="Proposed federal incident reporting to CAISI within 72 hours"),
    dict(id="src32", kind="News", title="Rogue Agent Incident Dashboard", publisher="Nightingale", url="https://nightingaleai.org/incidents/",
         used_for="Real incidents to step through on the Dashboard"),
    dict(id="src13", kind="Bill", title="A.5275 text", publisher="New Jersey Legislature", url=NJ_A5275,
         used_for="New Jersey proposed bill"),
    # Executive actions and official guidance
    dict(id="src14", kind="Executive action", title="Executive Order 14365, Ensuring a National Policy Framework for AI", publisher="Federal Register", url=US_EO14365,
         used_for="Federal challenges to state AI laws"),
    dict(id="src15", kind="Executive action", title="Executive Order 14409, Promoting Advanced AI Innovation and Security", publisher="Federal Register", url=US_EO14409,
         used_for="Voluntary pre-release access for the federal government"),
    dict(id="src16", kind="Executive action", title="Executive Order N-9-26", publisher="Office of the Governor of California", url=CA_EO_N926,
         used_for="Earlier verifier deadlines and the request for stronger incident reporting"),
    dict(id="src17", kind="Executive action", title="White House Accord on Super Intelligence", publisher="American Presidency Project (text of the Accord)", url=US_ACCORD,
         used_for="Voluntary federal commitments"),
    dict(id="src18", kind="Official guidance", title="General-Purpose AI Code of Practice", publisher="European Commission", url=EU_CODE,
         used_for="EU serious incident day counts and report contents"),
    dict(id="src19", kind="Official guidance", title="Key Practices for Incident Readiness and Response", publisher="NIST, with NSA and CISA", url=US_NIST_IR,
         used_for="Voluntary federal incident-response practices"),
    dict(id="src20", kind="Official guidance", title="Transparency in Frontier AI Act reporting page", publisher="Cal OES", url=CALOES,
         used_for="The California reporting portal and what can be filed"),
    # Government reports
    dict(id="src21", kind="Government report", title="TFAIA Annual Report 2027", publisher="California Department of Technology", url=CDT,
         used_for="How the California law works in practice; 2026 incidents; the lack of a federal statute"),
    dict(id="src22", kind="Government report", title="AI Safety in 2026 and Beyond", publisher="California Government Operations Agency", url=GOVOPS,
         used_for="Gaps in reporting today and the recommended changes"),
    # Signing announcements and news
    dict(id="src23", kind="Announcement", title="Governor Newsom signs SB 53", publisher="Office of the Governor of California", url=CA_SB53_SIGN,
         used_for="SB 53 signing date"),
    dict(id="src24", kind="Announcement", title="Governor Hochul signs the RAISE Act", publisher="Office of the Governor of New York", url=NY_SIGN,
         used_for="RAISE Act signing date"),
    dict(id="src25", kind="Announcement", title="Governor Newsom signs SB 813 and AB 1405", publisher="Office of the Governor of California", url=CA_SB813_SIGN,
         used_for="SB 813 and AB 1405 signing date"),
    dict(id="src26", kind="Announcement", title="Senate passes economic development bill", publisher="Massachusetts Senate", url=MA_SENATE,
         used_for="Massachusetts Senate vote"),
    dict(id="src27", kind="News", title="Massachusetts Legislature lame duck: unfinished legislation", publisher="The Boston Globe", url=MA_END,
         used_for="The January 5, 2027 end of the Massachusetts session"),
]

def write(name, rows, how):
    meta = [{"label": "Compiled", "value": AS_OF},
            {"label": "How", "value": how}]
    with open(os.path.join(OUT, name + ".json"), "w", encoding="utf-8") as f:
        json.dump({"rows": rows, "meta": meta}, f, ensure_ascii=False, indent=1)
    print(name, len(rows))

os.makedirs(OUT, exist_ok=True)
write("laws", laws, "Compiled by Claude from the statutes, bills and reports named in each row’s source.")
FILING_SHORT = {
    # id: (group, short deadline, short recipient, public?)
    "ca1": ("incident", "15 days", "Cal OES", "Confidential"),
    "ca2": ("incident", "24 hours", "Police or public safety agency", "Not published"),
    "ca7": ("incident", "Any time", "Cal OES", "Confidential"),
    "ca3": ("regular", "Every 3 months", "Cal OES", "Confidential"),
    "ca4": ("public", "Yearly review", "Developer’s website", "Public"),
    "ca5": ("public", "At release", "Developer’s website", "Public"),
    "ca6": ("whistle", "Any time", "Attorney General or federal authority", "Confidential"),
    "ny1": ("incident", "72 hours", "DFS office", "Confidential"),
    "ny2": ("incident", "24 hours", "Police or public safety agency", "Not published"),
    "ny3": ("regular", "Every 3 months", "DFS office", "Confidential"),
    "ny4": ("regular", "Before operating", "DFS office", "List of filers public"),
    "ny5": ("public", "Yearly, and at release", "Developer’s website", "Public"),
    "il1": ("incident", "72 hours", "IEMA-OHS and Attorney General", "Confidential"),
    "il2": ("incident", "24 hours", "Police or public safety agency", "Not published"),
    "il3": ("regular", "Every 3 months", "IEMA-OHS", "Confidential"),
    "il4": ("regular", "Before operating", "IEMA-OHS", "List of filers public"),
    "il5": ("regular", "Yearly", "IEMA-OHS and Attorney General", "Summary public"),
    "il6": ("public", "Yearly, and at release", "Developer’s website", "Public"),
    "eu1": ("regular", "Within 2 weeks", "EU AI Office", "Not published"),
    "eu2": ("incident", "2 to 15 days", "EU AI Office", "Not published"),
    "eu3": ("regular", "On request", "EU AI Office", "Not published"),
}
for _f in filings:
    _g, _w, _t, _p = FILING_SHORT[_f["id"]]
    _f.update(group=_g, when_short=_w, to_short=_t, public_short=_p)
write("filings", filings, "Compiled by Claude from the statutes and summaries linked in each row.")
write("powers", powers, "Compiled by Claude from each law’s text and the two California reports.")
TL_KIND = {'t40': 'other', 't41': 'other', 't33': 'other', 't34': 'other', 't35': 'other', 't36': 'effect', 't37': 'other', 't38': 'other', 't39': 'other', 't02': 'signed', 't03': 'signed', 't04': 'signed', 't06': 'signed', 't07': 'signed', 't08': 'signed', 't10': 'signed', 't14': 'signed', 't15': 'signed', 't16': 'signed', 't01': 'effect', 't05': 'effect', 't13': 'effect', 't17': 'effect', 't19': 'effect', 't20': 'effect', 't21': 'effect', 't22': 'effect', 't23': 'effect', 't26': 'effect', 't29': 'effect', 't30': 'effect', 't31': 'effect', 't32': 'effect', 't09': 'other', 't11': 'other', 't12': 'other', 't18': 'other', 't24': 'other', 't25': 'other', 't27': 'other', 't28': 'other'}
for _r in timeline:
    _r["kind"] = TL_KIND[_r["id"]]
write("timeline", timeline, "Dates read from the sources linked in each row.")
write("sources", sources, "List of the documents read for this dashboard.")
