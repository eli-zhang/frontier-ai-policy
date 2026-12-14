#!/usr/bin/env python3
"""Writes the dashboard's data files. Each fact was read from the source named in its row."""
import json, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "data")
AS_OF = "2026-12-14"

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
    base = dict(id="", grp="", level="State", jurisdiction="", short="", name="", status_base="", status_note="", introduced="", signed_label="", facts=(), measures=(),
                signed="", starts="", starts_note="", citation="", covered="", compute_exp=None, trigger="",
                deadline="", deadline_short="", deadline_hours=None, imminent="", recipient="", penalty="", enforcer="", summary="",
                family="", nexus="", sort=0, source_name="", source_url="")
    base.update(k)
    # facts: short (label, value) pairs shown under the title on the Laws page: when a bill was introduced,
    # where it stands, whether it is an urgency bill. An enacted law's dates are shown from its own fields
    # instead: introduced (text), signed (with signed_label, "Signed" unless set) and starts.
    base["facts"] = [list(f) for f in base["facts"]]
    # measures: what the law or bill does, as (heading, summary, [details]) groups. Every group has a
    # one-sentence summary; details are optional. Bills that amend SB 53 list theirs under AMENDS instead.
    base["measures"] = [dict(title=t, summary=sm, items=list(items)) for t, sm, items in base["measures"]]
    assert all(g["summary"] for g in base["measures"]), base["id"]
    return base

laws = [
    law(id="ca_sb53", grp="reporting", jurisdiction="California", short="California SB 53",
        name="Transparency in Frontier Artificial Intelligence Act (SB 53)", status_base="Enacted",
        signed="2025-09-29", starts="2026-01-01",
        introduced="January 7, 2025, by Senator Scott Wiener",
        # The law's measures, in the same shape as a bill's new measures: (heading, one-sentence summary, [details]).
        measures=[
            ("Covered models and developers",
             "The law covers developers of AI models trained with more than 10^26 operations, with extra duties for those with over $500 million in yearly revenue.", [
                "A frontier model is a foundation model trained with more than 10^26 integer or floating-point operations, counting fine-tuning, reinforcement learning and other material modifications.",
                "A frontier developer is anyone who has trained, or started training, a frontier model.",
                "A large frontier developer is one that, with its affiliates, had more than $500 million in gross revenue in the previous calendar year.",
                "A catastrophic risk is a foreseeable and material risk that a frontier model will materially contribute to the death or serious injury of more than 50 people, or to more than $1 billion in damage, in a single incident.",
                "The risk must come from a model giving expert-level help with a chemical, biological, radiological or nuclear weapon, carrying out a cyberattack or a serious crime without meaningful human oversight, or evading the control of its developer or user.",
            ]),
            ("Critical safety incident reports",
             "A frontier developer must report a critical safety incident to Cal OES within 15 days of discovering it.", [
                "An incident counts when model weights are accessed, changed or taken without permission, or control of a model is lost, and death or bodily injury results.",
                "An incident also counts when a catastrophic risk comes true, or when a model deceives its developer to get around controls or monitoring in a way that shows materially increased catastrophic risk. Deception inside a test built to draw it out does not count.",
                "If an incident poses an imminent risk of death or serious physical injury, the developer must tell an appropriate authority, such as a law enforcement or public safety agency, within 24 hours.",
                "Members of the public can also report incidents to Cal OES, and incident reports are exempt from public records requests.",
                "A developer may instead follow a federal incident-reporting standard that Cal OES has designated as equivalent or stricter, after declaring that choice to Cal OES.",
            ]),
            ("Frontier AI frameworks",
             "A large developer must write, follow and publish a framework describing how it manages catastrophic risk.", [
                "The framework must cover ten topics, including capability thresholds, mitigations, third-party assessments, securing unreleased model weights, responding to incidents, internal governance and risk from internal use of models.",
                "The developer must review the framework at least once a year and publish any material change, with its reasons, within 30 days.",
            ]),
            ("Transparency reports",
             "A frontier developer must publish a transparency report when it deploys a new or substantially modified frontier model.", [
                "Each report gives the model’s release date, supported languages, output types, intended uses and restrictions on use, with a way to contact the developer.",
                "A large developer must also summarize its catastrophic-risk assessments, their results, the role of third-party evaluators and the other steps it took under its framework.",
                "Published frameworks and reports may be redacted to protect trade secrets, cybersecurity, public safety or national security. The developer must describe each redaction and keep the unredacted version for five years.",
            ]),
            ("Internal-use risk summaries",
             "A large developer must send Cal OES summaries of its assessments of catastrophic risk from internal use of its models.", [
                "Summaries are due every three months, or on another reasonable schedule that the developer gives Cal OES in writing.",
                "Cal OES must limit access to staff with a specific need to know, and the summaries are exempt from public records requests.",
            ]),
            ("False or misleading statements",
             "A frontier developer may not make a materially false or misleading statement about catastrophic risk from its models or how it manages that risk.", [
                "A large developer also may not misstate how it implements or complies with its framework.",
                "A statement made in good faith that was reasonable under the circumstances is exempt.",
            ]),
            ("Whistleblower protections",
             "A frontier developer may not prevent or punish reports of serious danger or violations by employees who work on incident risk.", [
                "Protection covers employees responsible for assessing, managing or addressing the risk of critical safety incidents.",
                "They may report to the Attorney General, a federal authority, a manager, or a colleague with authority to investigate or fix the issue, when they reasonably believe the developer poses a specific and substantial danger from catastrophic risk or has broken this law.",
                "A developer must give these employees clear notice of their rights.",
                "A large developer must offer an anonymous internal reporting process, with monthly updates to the person who reported and quarterly summaries to its officers and directors.",
                "An employee who sues successfully can recover attorney’s fees, and a court can order temporary relief while a case is pending.",
            ]),
            ("Penalties and enforcement",
             "The Attorney General can seek a civil penalty of up to $1 million per violation from a large developer.", [
                "A penalty applies when a large developer fails to publish or send a required document, makes a prohibited false statement, fails to report an incident or does not follow its own framework.",
                "Only the Attorney General can bring the action, and the amount depends on how severe the violation is.",
            ]),
            ("Yearly state reports",
             "From January 1, 2027, three state bodies must report each year on incidents, whistleblower reports and the law’s definitions.", [
                "Cal OES reports anonymized, aggregated information on the incidents it has reviewed to the Legislature and the Governor.",
                "The Attorney General does the same for whistleblower reports.",
                "The Department of Technology recommends to the Legislature whether to update the definitions of frontier model, frontier developer and large frontier developer.",
            ]),
            ("CalCompute",
             "A state consortium must design CalCompute, a public cloud computing cluster for safe, ethical and equitable AI research.", [
                "The 14-member consortium sits in the Government Operations Agency and must send its framework to the Legislature by January 1, 2027, after which it dissolves.",
                "The consortium must try to place CalCompute within the University of California.",
                "This part of the law takes effect only if the Legislature funds it.",
            ]),
        ],
        citation="Cal. Bus. & Prof. Code § 22757.10 and following; Cal. Lab. Code § 1107 and following",
        covered="Any developer that has trained, or started training, a model with more than 10^26 operations (a “frontier developer”). “Large” frontier developers, with over $500 million in revenue in the prior year counting affiliates, have extra duties.",
        compute_exp=26, trigger=FOUR_PART, deadline="15 days after discovery", deadline_short="15 days", deadline_hours=360,
        imminent="Within 24 hours, tell an appropriate law enforcement or public safety agency if the incident poses an imminent risk of death or serious physical injury.",
        recipient="California Governor’s Office of Emergency Services (Cal OES), through its online reporting portal",
        penalty="Up to $1 million per violation",
        enforcer="California Attorney General only, by civil action",
        family="tfaia", nexus="ca", sort=1, source_name="California Legislature, SB 53 (Chapter 138, Statutes of 2025)", source_url=CA_SB53),
    law(id="ny_raise", grp="reporting", jurisdiction="New York", short="New York RAISE Act",
        facts=[("Amended", "March 27, 2026, by a chapter amendment that matched its definitions to California’s")],
        measures=[
            ("Covered models and developers",
             "The law covers frontier developers whose models are developed, deployed or operating at least partly in New York, with extra duties for large developers.", [
                "A frontier model is one trained with more than 10^26 operations.",
                "A large frontier developer has more than $500 million in revenue.",
                "Accredited New York colleges doing academic research are exempt.",
             ]),
            ("Critical safety incident reports",
             "A frontier developer must report a critical safety incident to the state’s oversight office within 72 hours.", [
                "The 72 hours run from when the developer determines, or reasonably believes, that an incident occurred.",
                "The definition of an incident is the same four-part one as in California SB 53.",
                "Reports go to a new oversight office inside the New York Department of Financial Services (DFS), which may set their format by rule. Amended reports are allowed.",
                "If an incident poses an imminent risk of death or serious physical injury, the developer must tell an appropriate law enforcement or public safety agency within 24 hours.",
             ]),
            ("Disclosure statements",
             "A large developer must file a disclosure statement with the oversight office before developing, deploying or operating a frontier model in New York.", [
                "The statement gives the company’s identity and the names it uses, its addresses, its owners and three contact people.",
                "It is renewed every two years, or when something material changes.",
                "The developer also pays a share of the office’s costs, and the list of filers is public.",
             ]),
            ("Frameworks and transparency reports",
             "Developers must publish the same kinds of documents as in California: a safety framework and a transparency report for each model.", [
                "A large developer must publish a framework, review it every year and post changes within 30 days.",
                "Every frontier developer must publish a transparency report before or when it deploys a model.",
             ]),
            ("Internal-use risk summaries",
             "A large developer must send the oversight office summaries of its catastrophic-risk assessments from internal use of its models.", [
                "Summaries are due every three months, or on another agreed schedule.",
             ]),
            ("Penalties and enforcement",
             "The Attorney General can seek up to $1 million for a first violation and up to $3 million for each later one.", [
                "Not filing a disclosure statement costs $1,000 a day.",
                "Only the Attorney General can sue. There are no private lawsuits.",
             ]),
        ],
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
        measures=[
            ("Covered models and developers",
             "The law covers frontier developers that develop, deploy or operate a frontier model in Illinois, with extra duties for large developers.", [
                "A frontier model is one trained with more than 10^26 operations.",
                "A large frontier developer has more than $500 million in revenue.",
             ]),
            ("Critical safety incident reports",
             "A frontier developer must report a critical safety incident to the state within 72 hours.", [
                "The 72 hours run from when the developer learns facts that give a reasonable belief an incident occurred.",
                "The definition of an incident is the same four-part one as in California SB 53.",
                "Reports go to the Illinois Emergency Management Agency and Office of Homeland Security (IEMA-OHS) and to the Attorney General.",
                "A report gives the date, why the event counts, a short plain description and whether internal use was involved.",
                "If an incident poses an imminent risk of death or serious injury, the developer must tell the appropriate law enforcement or public safety authority within 24 hours.",
             ]),
            ("Disclosure statements",
             "A large developer must file a disclosure statement with IEMA-OHS before developing, deploying or operating a frontier model in Illinois.", [
                "The statement gives business names, Illinois office addresses, beneficial owners and contact people.",
                "It is renewed every year, or when something material changes, and the developer pays a fee.",
                "The list of filers is public.",
             ]),
            ("Independent audits",
             "Every year, a large developer must have an independent third party audit whether it followed its own framework.", [
                "The lead auditor signs the audit.",
                "The developer must publish a summary and a redacted copy within 30 days of receiving the report.",
                "Audits start on January 1, 2028.",
             ]),
            ("Frameworks and transparency reports",
             "Developers must publish the same kinds of documents as in California: a safety framework and a transparency report for each model.", [
                "A large developer must publish a framework from January 1, 2028.",
                "Every frontier developer must publish a transparency report before or when it deploys a model, with summaries that are machine-readable.",
             ]),
            ("Internal-use risk summaries",
             "A large developer must send IEMA-OHS written summaries of its catastrophic-risk assessments from internal use of its models.", [
                "Summaries are due every three months, or on another schedule the agency agrees to.",
             ]),
            ("Penalties and enforcement",
             "The Attorney General can seek up to $1 million for a first violation and up to $3 million for later ones.", [
                "Disclosure-statement violations cost $1,000 a day, and IEMA-OHS handles those penalties.",
                "There are no private lawsuits.",
             ]),
        ],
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
    law(id="eu_aia", grp="reporting", level="EU", signed_label="Adopted", jurisdiction="European Union", short="EU AI Act",
        measures=[
            ("Covered models and providers",
             "The Act covers providers that place a general-purpose AI model with systemic risk on the EU market.", [
                "Systemic risk is presumed when a model was trained with more than 10^25 operations.",
                "The European Commission can also designate models.",
                "A provider must notify the EU AI Office without delay, and within two weeks, when a model meets or will meet the threshold.",
                "Models already on the EU market before August 2, 2025 have until August 2, 2027.",
             ]),
            ("Serious incident reports",
             "A provider must report a serious incident to the EU AI Office without undue delay, which the Code of Practice sets at 2 to 15 days.", [
                "A serious incident is a death or serious harm to health, a serious and irreversible disruption of critical infrastructure, a breach of fundamental-rights duties, or serious harm to property or the environment.",
                "The Code of Practice adds serious cybersecurity breaches, such as stolen model weights or cyberattacks.",
                "The first report is due within 2 days for critical infrastructure, 5 days for a serious cybersecurity breach, 10 days for a death and 15 days for other serious harm.",
                "Updates follow at least every 4 weeks, and a final report within 60 days of resolution.",
                "A report covers the start and end dates, the harm and who was affected, the chain of events, the model involved, the evidence, the response taken and recommended next steps.",
                "Reports also go to national authorities where relevant.",
             ]),
            ("Documentation and evaluations",
             "A provider must give the EU AI Office documentation of a model and its testing on request.", [
                "The AI Office can also run its own evaluations.",
             ]),
            ("Penalties and enforcement",
             "The European Commission, through the AI Office, can fine a provider up to 3% of worldwide annual turnover or €15 million, whichever is higher.", [
                "Fines and Commission enforcement began on August 2, 2026.",
             ]),
        ],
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
        facts=[("Passed Senate", "July 24, 2026, inside an economic development bill"),
               ("Status", "In a House–Senate conference committee since July 30, 2026. It dies if not passed by January 5, 2027."),
               ("Would start", "July 2027, as reported")],
        measures=[
            ("Covered models and developers",
             "The bill covers frontier developers, with extra duties for large developers.", [
                "A frontier model is one trained with more than 10^26 operations.",
                "A large frontier developer has more than $500 million in revenue.",
             ]),
            ("Critical safety incident reports",
             "A frontier developer must report a critical safety incident to the Massachusetts Attorney General within 15 days of discovering it.", [
                "The text follows California’s model, so we assume the same four-part definition of an incident.",
                "We also assume a shorter notice for imminent risks, as in California.",
             ]),
            ("Independent evaluations",
             "The bill requires an independent third-party evaluation of catastrophic risk at least every 120 days.", []),
            ("Penalties and enforcement",
             "Penalties run up to $1 million, then up to $3 million.", []),
        ],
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
        status_note="Introduced December 7, 2026. Some amounts, such as the property-damage line and the revenue share in penalties, are still blank.",
        facts=[("Introduced", "December 7, 2026, by Assemblymember Rebecca Bauer-Kahan"),
               ("Notes", "This is an urgency bill that takes effect as soon as it is signed. It needs a two-thirds vote in each house to pass.")],
        citation="Would amend Cal. Bus. & Prof. Code § 22757.10 and following, and add Gov. Code § 8586.51",
        covered="Any foundation model trained with more than 10^25 operations, counting fine-tuning, reinforcement learning and synthetic-data generation, or any model that has, or is reasonably likely to have, a dangerous capability at any size. Developers that, with affiliates, spent under $10 million on frontier model R&D in the past 12 months are left out. “Large” frontier developers spent over $100 million.",
        compute_exp=25,
        trigger="A “critical safety incident” would include, with no injury needed: unauthorized access to, change of or transfer of unreleased model weights; and, while the model is using a dangerous capability, impairing someone else’s computer systems, weakening safeguards (by concealing its actions, deceiving people or resisting shutdown), recursive self-improvement, or running copies of itself or moving its weights to outside systems without authorization. Death or serious injury to one person, or property damage above a set amount, also counts. So does a near miss: an event that was substantially likely to become one of these without timely intervention. For weakening safeguards, self-improvement and self-copying, behavior inside an evaluation built to draw it out does not count.",
        deadline="24 hours after learning facts that give a reasonable belief an incident has happened", deadline_short="24 hours", deadline_hours=24,
        imminent="Within 1 hour, tell an appropriate authority, such as law enforcement, if the incident poses an imminent risk of death or serious physical injury.",
        recipient="Cal OES (and the developer’s embedded evaluator)", penalty="Up to the greater of $1 million or a share of global revenue (left blank) per violation per day, for any frontier developer; for later violations, up to the greater of $3 million or a share of revenue (also blank) per day",
        enforcer="California Attorney General",
        summary="Would also: notify materially affected third parties within 48 hours; publish each report sent to Cal OES within 30 days, with redactions; place state-assigned embedded evaluators inside large frontier developers; require testing before internal use or release; send quarterly risk reports to Cal OES from March 31, 2027; let Cal OES issue emergency orders to stop a model’s training, use or release; and have Cal OES set up a California Frontier AI Preparedness Center by January 1, 2028.",
        family="ca_ab1", nexus="ca", sort=11.2, source_name="California Legislature, AB 1 (2027–28), as introduced", source_url=CA_AB1),
    law(id="ca_sb27", grp="pending", jurisdiction="California", short="California SB 27",
        name="Keeping Human Control of AI Act (SB 27): very large frontier developers", status_base="Proposed",
        status_note="Introduced December 7, 2026. The compute share, the waiting period and the revenue share in penalties are still blank.",
        facts=[("Introduced", "December 7, 2026, by Senator Josh Becker"),
               ("Notes", "This is an urgency bill that takes effect as soon as it is signed. It needs a two-thirds vote in each house to pass."),
               ("Name", "“Keeping Human Control of AI Act” is its sponsors’ name. The bill text does not use it.")],
        citation="Would amend Cal. Bus. & Prof. Code § 22757.11 and add §§ 22757.20–22757.24",
        covered="Lowers SB 53’s “frontier model” line from 10^26 to 10^25 operations, so SB 53’s existing duties, including 15-day incident reports, would reach those models. Its new duties apply to “very large” frontier developers: over $1 billion a year on frontier model R&D, including staff pay and compute.",
        compute_exp=25,
        trigger="No new incident type. SB 53’s four-part definition stays, applied from 10^25 operations.",
        deadline="15 days (SB 53’s existing rule)", deadline_short="15 days", deadline_hours=360,
        imminent="Within 24 hours for imminent risk of death or serious injury (SB 53’s existing rule).",
        recipient="Cal OES", penalty="Up to the greater of $1 million or a share of global revenue (left blank) per violation per day; after a court judgment, up to the greater of $3 million or a share of revenue (also blank)",
        enforcer="California Attorney General",
        summary="Would also require monthly public “frontier visibility reports” from May 5, 2027 (capabilities, an employee productivity survey, and how compute is split), verified by an independent verification organization from October 1, 2028; cap the share of compute spent on frontier R&D from April 1, 2027; bar using a newly changed model for R&D for a set number of days; and let Cal OES change those limits every 3 months from July 1, 2027.",
        family="tfaia", nexus="ca", sort=11.4, source_name="California Legislature, SB 27 (2027–28), as introduced", source_url=CA_SB27),
    law(id="ca_sb13", grp="pending", jurisdiction="California", short="California SB 13",
        name="AI Safety Act (SB 13): independent verification organizations", status_base="Proposed",
        status_note="Introduced December 7, 2026. The penalty amount is blank.",
        facts=[("Introduced", "December 7, 2026, by Senator Jerry McNerney"),
               ("Notes", "This is not an urgency bill. It needs a majority vote and would normally take effect on January 1 after it is signed.")],
        citation="Would add Cal. Gov. Code § 8898.5 and following",
        covered="Frontier developers as SB 53 defines them.",
        compute_exp=26,
        trigger="No incident reports to the state. The developer’s independent verification organization would investigate major incidents and check that problems were fixed, and report to the Government Operations Agency.",
        recipient="Government Operations Agency", penalty="A civil penalty, amount left blank", enforcer="California Attorney General",
        summary="Would require every frontier developer to contract with an independent verification organization (IVO) for ongoing oversight with full access; have the Government Operations Agency set outcome, practice and security standards; require disclosure of how AI is used to build AI, including recursive self-improvement; and require a tested emergency shutdown plan.",
        family="info", nexus="ca", sort=11.6, source_name="California Legislature, SB 13 (2027–28), as introduced", source_url=CA_SB13),
    law(id="ca_sb11", grp="pending", jurisdiction="California", short="California SB 11",
        name="SB 11: moratorium on automated recursive self-improvement", status_base="Proposed",
        status_note="Introduced December 7, 2026.",
        facts=[("Introduced", "December 7, 2026, by Senator Jerry McNerney"),
               ("Notes", "This is an urgency bill that takes effect as soon as it is signed. It needs a two-thirds vote in each house to pass.")],
        citation="Would add Cal. Bus. & Prof. Code § 22757.17",
        covered="Frontier developers incorporated in California or with their main offices here, wherever their computers are.",
        compute_exp=26,
        trigger="No incident reports. It would pause training, fine-tuning or deployment in which a model changes its own code, weights or design, or trains a successor, without documented human review and explicit sign-off before each round. Air-gapped safety research and federal defense or intelligence contracts are exempt.",
        recipient="—", penalty="Up to $1 million per day, and loss of California’s R&D tax credit", enforcer="California Attorney General",
        summary="The pause would last until the Government Operations Agency certifies, with an independent verification organization’s check, that the developer can monitor and control AI systems that build more advanced AI.",
        family="info", nexus="ca", sort=11.8, source_name="California Legislature, SB 11 (2027–28), as introduced", source_url=CA_SB11),
    law(id="us_hr9477", grp="pending", level="Federal", jurisdiction="United States", short="AI Incident Reporting Act",
        facts=[("Introduced", "June 25, 2026"),
               ("Status", "Referred to the House Energy and Commerce Committee")],
        measures=[
            ("Covered models",
             "The bill covers “covered models”, with thresholds that the Commerce Department would set by rule.", []),
            ("Incident reports",
             "A developer must report an incident to the US Department of Commerce within 7 days.", [
                "Incidents include a model evading oversight or resisting shutdown, theft or attempted theft of model weights, offensive cyber capability, weapons uplift and near misses.",
             ]),
            ("Penalties and enforcement",
             "Penalties run up to $2 million per violation, with each day counted separately.", []),
        ],
        name="AI Incident Reporting Act (H.R. 9477)", status_base="Proposed",
        status_note="Introduced June 25, 2026 and referred to the House Energy and Commerce Committee.",
        covered="“Covered models”. The Commerce Department would set the thresholds by rule.",
        trigger="Would include a model evading oversight or resisting shutdown, theft or attempted theft of model weights, offensive cyber capability, weapons uplift, and near misses.",
        deadline="7 days", deadline_short="7 days", deadline_hours=168, recipient="U.S. Department of Commerce",
        penalty="Up to $2 million per violation, with each day counted separately",
        family="hr9477", nexus="us", sort=12, source_name="GovInfo, H.R. 9477 text", source_url=US_HR9477),
    law(id="us_safe_ai", grp="pending", level="Federal", jurisdiction="United States", short="SAFE AI Act (draft)",
        facts=[("Draft released", "December 2, 2026, by Representatives Don Beyer, Sara Jacobs and Celeste Maloy"),
               ("Status", "A discussion draft. It has not been introduced, so it has no bill number.")],
        measures=[
            ("Covered models and developers",
             "The draft covers models trained with at least 10^26 operations and developers that spent at least $100 million on AI training in the past 12 months.", [
                "Training compute counts later fine-tuning, and spending counts a developer’s affiliates.",
                "CAISI, the Center for AI Standards and Innovation in the Commerce Department, can later designate other models by capability.",
                "A company that builds a frontier model by modifying someone else’s is covered from $10 million.",
             ]),
            ("Safety incident reports",
             "A developer must report a safety incident to CAISI within 72 hours of discovering it.", [
                "Fifteen kinds of incident count, including crossing a capability threshold in the developer’s own safety framework, unauthorized access to or exfiltration of model weights, loss of control and deceptive interference with safety research.",
                "They also include harm in a covered risk domain (weapons, offensive cyber, automated AI research, loss of control), death, serious injury or more than $500,000 in property damage, effects on critical infrastructure, cyberattacks and other events CAISI names by rule.",
                "An imminent risk to life must be reported to law enforcement within 24 hours.",
                "Sabotage of safety research during a training run or pre-deployment test must be reported within 1 hour, by phone if need be, and confirmed in writing within 24 hours.",
                "A root-cause report is due within 60 days.",
                "Incident reporting would begin 90 days after the bill became law.",
             ]),
            ("Safety frameworks and advance notice",
             "A developer must publish a safety framework and give 30 days’ notice before a new frontier training run and before deployment.", []),
            ("Embedded examiners",
             "CAISI would station examiners at developers.", []),
            ("Notice to affected third parties",
             "A developer must notify affected third parties within 72 hours.", []),
            ("Emergency orders",
             "The Commerce Secretary may order a halt or recall in an emergency.", []),
            ("Liability and state law",
             "Developers would be liable for foreseeable harm to third parties, and stricter state laws would stay in place.", []),
            ("Penalties and enforcement",
             "CAISI can impose penalties of up to $10 million a day for the most serious violations.", [
                "Filing failures cost up to $100,000 a day.",
                "Breaking the safety framework or the minimum requirements costs up to $1 million a day.",
                "Knowing or willful violations, and breaking an emergency order, cost up to $10 million a day.",
                "The Attorney General collects unpaid penalties.",
             ]),
        ],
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
        facts=[("Introduced", "July 23, 2026")],
        measures=[
            ("Covered models and developers",
             "The bill covers models trained with more than 10^26 operations, with tiers set by revenue and AI spending.", []),
            ("Critical safety incident reports",
             "Developers would report critical safety incidents to the US Department of Commerce, under a new Under Secretary for AI Security.", [
                "We did not confirm the exact definition of an incident or the deadline.",
                "Independent verifiers would refer imminent catastrophic risk to Commerce within 72 hours.",
             ]),
            ("Preemption of state rules",
             "The bill would stop states from adding new duties on frontier transparency, audits and incident reporting.", []),
            ("Penalties and enforcement",
             "Penalties run up to $1 million per violation per day.", []),
        ],
        name="FRONTIER Act (H.R. 9925)", status_base="Proposed",
        status_note="Introduced July 23, 2026. It would stop states from adding new duties on frontier transparency, audits and incident reporting.",
        covered="Models over 10^26 operations, with tiers set by revenue and AI spending.", compute_exp=26,
        trigger="Critical safety incidents. We did not confirm the exact definition or deadline.",
        deadline="Not confirmed. Independent verifiers would refer imminent catastrophic risk to Commerce within 72 hours.",
        recipient="U.S. Department of Commerce, under a new Under Secretary for AI Security",
        penalty="Up to $1 million per violation per day",
        family="info", nexus="us", sort=13, source_name="Congress.gov, H.R. 9925 (FRONTIER Act)", source_url=US_HR9925),
    law(id="us_armsa", grp="pending", level="Federal", jurisdiction="United States", short="AI Risk Management and Security Act",
        facts=[("Introduced", "September 2026, by Senators Warner, Schatz and Kim, as S. 5576"),
               ("Status", "A request to pass it by unanimous consent was blocked in the Senate on September 29, 2026.")],
        measures=[
            ("Safety plans and incident reports",
             "The bill requires safety plans and incident reports, due within 30 days, or within 72 hours for an imminent national security threat.", []),
            ("AI Safety Board",
             "The bill would create an AI Safety Board at the Commerce Department.", []),
            ("Not confirmed",
             "We did not confirm who the bill covers, who would receive reports or what the penalties are.", []),
        ],
        name="AI Risk Management and Security Act of 2026 (Senate)", status_base="Proposed",
        status_note="Introduced in September 2026 by Senators Warner, Schatz and Kim as S. 5576. A request to pass it by unanimous consent was blocked in the Senate on September 29, 2026.",
        covered="Not confirmed.", trigger="Would require safety plans and incident reports.",
        deadline="30 days, or 72 hours for imminent national security threats",
        recipient="Not confirmed. The bill would create an AI Safety Board at Commerce.", penalty="Not confirmed",
        family="info", nexus="us", sort=14, source_name="Congress.gov, S. 5576", source_url=US_S5576),
    law(id="mi_hb4668", grp="pending", jurisdiction="Michigan", short="Michigan HB 4668",
        facts=[("Introduced", "June 24, 2025"),
               ("Status", "In a House committee, with no floor vote")],
        measures=[
            ("Covered developers",
             "The bill covers “large developers” of foundation models, defined by how much they spend on computing power.", []),
            ("Safety protocols, audits and whistleblower protection",
             "The bill requires published safety and security protocols, risk assessments, third-party audits and whistleblower protection.", []),
            ("Not confirmed",
             "We did not confirm whether the bill requires incident reports.", []),
        ],
        name="Michigan AI Safety and Security Transparency Act (HB 4668)", status_base="Proposed",
        status_note="Introduced June 24, 2025. Still in a House committee, with no floor vote.",
        covered="“Large developers” of foundation models, defined by compute spending.",
        trigger="Would require published safety and security protocols, risk assessments, third-party audits and whistleblower protection. We did not confirm an incident-reporting duty.",
        family="none", nexus="mi", sort=15, source_name="Michigan Legislature, HB 4668", source_url=MI),
    law(id="nj_a5275", grp="pending", jurisdiction="New Jersey", short="New Jersey A.5275",
        facts=[("Introduced", "June 15, 2026, by Assemblyman Andrew Macurdy"),
               ("Status", "Sent to an Assembly committee, according to one outside tracker"),
               ("Would start", "Six months after it is enacted. Most of it would expire five years later.")],
        measures=[
            ("Covered models and developers",
             "The bill covers large frontier developers with users in New Jersey: those with more than $100 million in yearly revenue that train models with more than 10^26 operations.", [
                "A frontier model is a foundation model trained with more than 10^26 integer or floating-point operations, counting fine-tuning, reinforcement learning and other material modifications.",
                "A large frontier developer is one that, with its affiliates, had more than $100 million in gross revenue in the previous calendar year.",
                "Catastrophic harm is the death or serious injury of 25 or more people, or $1 billion in property damage, from a single incident involving a frontier model.",
                "The harm must come from a model giving expert-level help with an illegal firearm, a lethal autonomous weapon, a chemical, biological, radiological or nuclear weapon or an explosive device, committing murder, assault or theft without meaningful human oversight, or evading the control of its developer or user.",
             ]),
            ("Risk management protocols",
             "A large developer must write and follow protocols to assess and reduce the risk of its frontier models contributing to catastrophic harm.", [
                "The protocols cover the development, storage, use and deployment of a frontier model.",
                "The developer must review them every year and update them as appropriate.",
             ]),
            ("Risk management disclosure",
             "Every year, a large developer must send the Attorney General a written explanation of those protocols.", [
                "The Attorney General must require the disclosure to map the developer’s actions to the suggested actions in the latest NIST AI Risk Management Framework, or to a use-case profile based on it.",
                "For each suggested action, the developer must say whether it is relevant, whether it was adopted, how it was implemented or why it was not, and who is responsible for it.",
                "The developer must mark the sections that a generative AI system wrote, edited or contributed to.",
                "The Attorney General may switch to other standards if the NIST framework is out of date and no longer being updated.",
             ]),
            ("New model risk disclosure",
             "A large developer must send the Attorney General a risk disclosure before or when it deploys a new or substantially modified frontier model.", [
                "The disclosure gives the developer’s assessments of catastrophic risk from the model, in enough detail for a third party to replicate them exactly.",
                "It also gives the results, the extent to which third-party evaluators were involved, and the other steps taken under the Attorney General’s rules.",
             ]),
            ("Publication of disclosures",
             "The Attorney General must publish every disclosure on the Department of Law and Public Safety’s website.", [
                "Redactions are allowed to protect trade secrets, cybersecurity, public safety, employees’ privacy or national security, or to comply with other law.",
             ]),
            ("Audits",
             "The Attorney General may audit a large developer for compliance, or hire a private firm to do it.", [
                "The Attorney General acts in consultation with the New Jersey Office of Homeland Security and Preparedness, here and in writing the rules.",
             ]),
            ("No incident reports",
             "The bill does not require incident reports. It defines a critical safety incident, in the same four parts as California SB 53, but attaches no reporting duty to it.", []),
            ("Penalties and enforcement",
             "The Attorney General can collect a civil penalty of $100,000 for each violation.", [
                "A penalty applies when a large developer fails to submit a required disclosure, or makes a materially false or misleading statement in one.",
                "A statement about catastrophic risk that is found to be reasonable and made in good faith is exempt.",
             ]),
            ("Expiry and review",
             "Most of the bill would expire five years after it takes effect.", [
                "At least one year before then, the Attorney General must send the Legislature recommended revisions to the bill’s definitions and other provisions.",
             ]),
        ],
        name="New Jersey A.5275: risk disclosures to the Attorney General", status_base="Proposed",
        status_note="Introduced June 15, 2026 by Assemblyman Andrew Macurdy. It requires no incident reports.",
        starts_note="Would take effect six months after it is enacted, and most of it would expire five years later.",
        citation="Assembly Bill 5275, 222nd Legislature, as introduced",
        covered="Large frontier developers that have users in New Jersey. A frontier developer has trained a model with more than 10^26 operations; a large one had more than $100 million in gross revenue in the previous year, counting affiliates.",
        compute_exp=26,
        trigger="No incident reports. The bill defines a “critical safety incident” in the same four parts as California but attaches no reporting duty to it. It would require risk protocols, a yearly risk management disclosure and a new model risk disclosure for each new or substantially modified frontier model.",
        recipient="New Jersey Attorney General", penalty="$100,000 per violation", enforcer="New Jersey Attorney General",
        family="none", nexus="nj", sort=16, source_name="New Jersey Legislature, A.5275 as introduced", source_url=NJ_A5275),
    law(id="oh_hb628", grp="pending", jurisdiction="Ohio", short="Ohio HB 628",
        facts=[("Introduced", "December 11, 2025"),
               ("Status", "In the House Technology and Innovation Committee. Hearings were held in March 2026.")],
        measures=[
            ("Voluntary verification",
             "The bill lets the Attorney General license independent verification organizations, and AI developers could choose to be verified.", [
                "Verification is voluntary.",
                "The bill has no incident-reporting duty.",
             ]),
        ],
        name="Ohio HB 628 (independent verification organizations)", status_base="Proposed",
        status_note="Introduced December 11, 2025. In the House Technology and Innovation Committee; hearings held March 2026.",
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
         can_do="Assign embedded evaluators to each large frontier developer, with access to its staff, computing, facilities and models. Have an evaluator investigate an incident. Issue emergency orders to stop a model’s research, development, use or release, contain an incident, or disclose information. Write binding regulations, which can include a process for ordering a developer to fix problems. Send anything it receives to the Attorney General. Set up and lead the California Frontier AI Preparedness Center by January 1, 2028.",
         limits="Still a bill, with some amounts left blank. Penalties are recovered only by the Attorney General in court.",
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
    ev("t42", "2028-01-01", "California", "ca_ab1", "AB 1: deadline for Cal OES to set up the California Frontier AI Preparedness Center, if enacted", status="pending", src=CA_AB1),
    ev("t39", "2027-05-05", "California", "ca_sb27", "SB 27: first monthly frontier visibility reports due, if enacted", status="pending", src=CA_SB27),
    ev("t36", "2027-04-01", "California", "ca_sb27", "SB 27 compute cap and waiting period for newly changed models would begin, if enacted", status="pending", src=CA_SB27),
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
         used_for="Real incidents to step through in the Incident Explorer"),
    dict(id="src13", kind="Bill", title="A.5275, as introduced", publisher="New Jersey Legislature", url=NJ_A5275,
         used_for="New Jersey proposed bill: covered developers, required disclosures, penalties"),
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
# When each proposed bill was put forward: (date, label shown beside it). The Laws page sorts by this.
PROPOSED = {
    "ca_ab1": ("2026-12-07", "Introduced"), "ca_sb27": ("2026-12-07", "Introduced"),
    "ca_sb13": ("2026-12-07", "Introduced"), "ca_sb11": ("2026-12-07", "Introduced"),
    "us_safe_ai": ("2026-12-02", "Draft released"),
    "us_armsa": ("2026-09-29", "Introduced"),
    "ma_s3228": ("2026-07-24", "Passed Senate"),
    "us_frontier": ("2026-07-23", "Introduced"),
    "us_hr9477": ("2026-06-25", "Introduced"),
    "nj_a5275": ("2026-06-15", "Introduced"),
    "oh_hb628": ("2025-12-11", "Introduced"),
    "mi_hb4668": ("2025-06-24", "Introduced"),
}
for _l in laws:
    _l["proposed"], _l["proposed_label"] = PROPOSED.get(_l["id"], ("", ""))
    assert _l["grp"] != "pending" or _l["proposed"], _l["id"]
# Bills that amend or build on an earlier law. On the Laws page these replace the usual
# coverage, reporting and enforcement sections, so everything a reader needs must be here:
#   base     the law being changed
#   intro    one line on how the bill relates to it
#   changes  (topic, what the law says now, what the bill would say[, note]), or a dict with sub-parts
#   adds     new measures the bill introduces: a flat list (grouped by ADD_GROUPS below), or a list of
#            (group heading, [items]) or (group heading, summary, [items]) tuples. A group with a
#            summary shows the summary, with its items behind a “Details” toggle
#   keeps    what stays the same
AMENDS = {
    "ca_ab1": dict(base="ca_sb53", intro="Rewrites SB 53 and renames it the ASSURE Act.", changes=[
        ("Models covered", "Trained with more than 10^26 operations, counting fine-tuning and reinforcement learning",
         "Trained with more than 10^25 operations, now also counting synthetic-data generation, or any model that has, or is reasonably likely to have, a dangerous capability, whatever its size"),
        ("Developers covered", "Anyone who trains such a model. “Large” means over $500 million in yearly revenue",
         "Developers spending under $10 million a year on frontier models are left out. “Large” means over $100 million a year spent on frontier model R&D"),
        dict(topic="What counts as an incident", summary=dict(now="Four kinds, most needing death, injury or catastrophic harm", would="Seven kinds, most needing no injury at all, plus near misses. Cal OES could add more"), sub=[
            ("Model weights accessed, changed or taken without permission",
             "Counts only if death or bodily injury results", "Counts with no injury needed, for unreleased weights"),
            ("Loss of control of a model",
             "Counts only if it causes death or bodily injury",
             "Counts with no injury needed: resisting shutdown, or running copies of itself or moving its weights to outside systems"),
            ("Deceiving the developer or weakening safeguards",
             "Counts only if it shows materially increased catastrophic risk",
             "Counts whenever it materially weakens safeguards, including by concealing actions or deceiving people"),
            ("Harm to people or property",
             "Counts when a catastrophic risk comes true: more than 50 people killed or seriously hurt, or over $1 billion in damage",
             "Counts from one death or serious injury, or property damage above an amount that is still blank"),
            ("Damage to other people’s computer systems", "Not listed", "Counts, with no injury needed"),
            ("Recursive self-improvement", "Not listed", "Counts"),
            ("A near miss", "Not listed", "Counts. A near miss is an event where one of the incidents above was substantially likely to happen, and only timely action or luck prevented it"),
            ("Other kinds of incidents", "Incident types are fixed in the law and cannot be changed", "Cal OES could add other kinds of comparable risk by regulation"),
         ], note="In both versions, deception does not count inside an evaluation built to draw it out. AB 1 applies the same exception to loss of control and self-improvement."),
        ("Deadline to report", "15 days after discovery",
         "24 hours after learning facts that give a reasonable belief an incident has happened"),
        ("Imminent risk to life", "Tell an appropriate authority within 24 hours", "Within 1 hour"),
        ("Who must report", "Frontier developers", "Frontier developers and their embedded evaluators. A developer must also tell its evaluator"),
        ("Risk reporting to Cal OES", "Summaries of risk from internal use of models, every three months",
         "Full unredacted risk reports every three months from March 31, 2027, published within 30 days with redactions"),
        ("Safety framework", "Reviewed once a year", "Reviewed every quarter, with more required topics"),
        ("Transparency reports", "Every frontier developer, when it deploys a new model", "Large developers only, with more required content"),
        ("Penalties", "Up to $1 million per violation, for large developers only",
         "Up to the greater of $1 million or a share of global revenue (still blank) per violation per day, for any frontier developer. For later violations, up to the greater of $3 million or a share of revenue (also blank) per day"),
        ("Whistleblower protection", "Employees who work on the risk of critical safety incidents",
         "All employees, former employees, contractors, advisors, board members and officers. Disclosures to Cal OES, the Legislature and evaluators are also protected"),
    ], adds=[
        # Each group is named after the measure it describes and opens with a one-sentence summary; its
        # items are the details a reader can expand. Every sentence is in the present tense and names
        # who must or may do what.
        ("Embedded third-party evaluators",
         "Independent evaluators assigned by Cal OES assess each large developer’s frontier models before use or release and report to the state.", [
            "Cal OES assigns one or more independent evaluators to each large developer. The developer must pay them and give them timely access to the information, staff, computing resources, facilities and models they need.",
            "An evaluator must assess each frontier model before the developer uses or releases it. The developer may not go ahead until the evaluator has reported to Cal OES.",
            "Evaluators also report to Cal OES on the developer’s compliance every year and on catastrophic risk at least every 90 days, starting by April 1, 2027. Their final reports are published, with redactions.",
            "A developer may not interfere with an evaluator’s findings or reports, and only Cal OES can remove or replace an evaluator.",
        ]),
        ("Model suspension procedure",
         "A developer may use or release a frontier model only while its catastrophic risk is negligible, and must be able to suspend it promptly.", [
            "Before using or releasing a frontier model, a developer must assess it for catastrophic risk and add safeguards until the chance of that risk materializing is negligible. If the developer later finds that the chance is not negligible, it must promptly suspend use and release.",
            "Every frontier developer must also have a documented protocol that lets it promptly suspend work on its frontier models and contain a critical safety incident.",
        ]),
        ("Safety investment ratio",
         "A large developer must publish each year the share of its AI research and development spending that goes to evaluating or mitigating catastrophic risk.", [
            "The first figure is due by February 1, 2028, and each figure covers the previous calendar year.",
            "An evaluator must verify the figure before it is published.",
        ]),
        ("Emergency and corrective orders",
         "Cal OES may order a developer to stop work on a model, contain an incident or take corrective action.", [
            "Cal OES may issue an emergency order when immediate action is needed to make a critical safety incident less likely or less severe.",
            "An emergency order can require a developer to stop work on a model, contain an incident, disclose information or give an evaluator access.",
            "By regulation, Cal OES may also create a process for ordering a developer to take corrective action.",
        ]),
        ("Continuous human oversight",
         "A developer must keep each frontier model under continuous human oversight and store a record of its actions for five years.", [
            "A developer must keep each frontier model under active and continuous human oversight, although a person need not approve every action or output.",
            "A developer must record the actions its frontier models take, in enough detail to reconstruct the full sequence, and keep the records for at least five years.",
        ]),
        ("Notices to Cal OES and affected third parties",
         "Developers must give Cal OES advance notice of their frontier models, and must notify affected third parties within 48 hours of an incident.", [
            "A developer must tell Cal OES who it is before it first uses or releases a frontier model. A large developer must also give Cal OES 30 days’ notice before it first starts training a model that is likely to qualify as a frontier model.",
            "Within 48 hours of discovering a critical safety incident, a developer must notify every third party the incident has materially affected.",
        ]),
        ("California Frontier AI Preparedness Center",
         "Cal OES must set up a center by January 1, 2028, to administer the ASSURE Act and track catastrophic risk.", [
            "The center collects, assesses and publishes information on catastrophic risk, and writes a statewide strategy for reducing it.",
            "The center runs a frontier AI response team to detect and respond to catastrophic risk.",
            "The Governor may appoint up to 10 frontier AI safety officers to the center, on Cal OES’s recommendation.",
        ]),
    ],
    keeps="Reports would still go to Cal OES, and the Attorney General would still be the only enforcer."),
    "ca_sb27": dict(base="ca_sb53", intro="Adds new sections to SB 53, lowers its model threshold and adds a tougher penalty section.", changes=[
        ("Models covered", "Trained with more than 10^26 operations", "Trained with more than 10^25 operations, so SB 53’s duties, including incident reports, reach more models"),
        ("Penalties", "Up to $1 million per violation, for large developers only",
         "Up to the greater of $1 million or a share of global revenue (still blank) per violation per day, for any frontier developer, plus court orders. After a court judgment, up to the greater of $3 million or a share of revenue (also blank)"),
    ], adds=[
        ("Very large frontier developers",
         "The bill creates a new tier: frontier developers that spent more than $1 billion on frontier model work in the past 12 months.", [
            "Spending counts research, development, evaluation and security, including staff pay, equity and computing costs, across a developer and its affiliates.",
         ]),
        ("Frontier visibility reports",
         "A very large developer must publish a report every month on its top model’s capabilities, its researchers’ use of AI and how it uses its computing power.", [
            "The first report is due by May 5, 2027, and one is due on the fifth day of each month after that.",
            "Each report assesses the developer’s most capable frontier model, released or not, for capabilities relevant to catastrophic or security risk.",
            "It gives the results of a voluntary, anonymous survey asking research staff how far frontier models raised or lowered their productivity.",
            "It shows total computing power and the shares used for serving customers, safety and security, research and development, and other work.",
            "A material change must be published in a supplement within 10 days.",
            "Reports may be redacted to protect trade secrets, cybersecurity, public safety or national security, but the unredacted version goes to Cal OES.",
         ]),
        ("Independent verification",
         "From October 1, 2028, a report counts only if an independent verification organization has verified it.", [
            "The report must name the verifier and say which parts it verified.",
            "The bill also states an intent to have embedded evaluators verify the reports and the limits below.",
         ]),
        ("Computing cap on research and development",
         "From April 1, 2027, a very large developer may use only a set share of its computing power for frontier research and development. The share is still blank.", [
            "Cal OES must review the cap every three months from July 1, 2027.",
            "By regulation, Cal OES may change the cap, or replace or add to it with other measures needed to keep capabilities from advancing faster than risks can be managed.",
         ]),
        ("Waiting period for changed models",
         "For a set number of days after a model’s weights last changed, a very large developer may not use the model for its own research and development. The number is still blank.", [
            "In that period the model may only be trained, evaluated, served to customers or run for safety and security.",
            "The developer also may not use what the model produces in that period to materially improve model architectures or training.",
            "The rule starts on April 1, 2027.",
         ]),
    ], keeps="SB 53’s incident definition, its 15-day reporting deadline and its 24-hour rule for imminent risk stay the same. Reports would still go to Cal OES, and the Attorney General would still enforce."),
    "ca_sb11": dict(base="ca_sb53", intro="Adds one section to SB 53’s chapter.", changes=[], adds=[
        ("Pause on automated self-improvement",
         "A California-based frontier developer must pause training, fine-tuning or commercial deployment in which a model modifies itself or trains a successor without human sign-off.", [
            "The pause covers an automated process in which a frontier model repeatedly modifies its own source code, weights or architecture, or trains a successor model.",
            "It applies unless a person evaluates and explicitly authorizes each training round, with documentation.",
            "It covers developers incorporated or headquartered in California, wherever their computing infrastructure is.",
         ]),
        ("Exemptions",
         "Contained safety research and federal defense or intelligence work are exempt.", [
            "Air-gapped safety, alignment or interpretability research is exempt if the model’s weights and outputs are not commercially deployed or connected to outside networks.",
            "Work under an active contract with the US Department of War or a US intelligence agency is exempt.",
         ]),
        ("Ending the pause",
         "The pause lasts until the Government Operations Agency certifies that the developer can monitor and control AI systems that build more advanced AI.", [
            "The certification goes to the Legislature in writing and rests on verification by an independent verification organization.",
         ]),
        ("Penalties and enforcement",
         "The Attorney General can seek up to $1 million for each day of noncompliance.", [
            "After a final judgment, the developer loses California’s research and development tax credit for that year and for as long as the violation continues.",
            "The Franchise Tax Board also takes back credits claimed for years in which a violation occurred.",
         ]),
    ], keeps="Nothing already in SB 53 is changed, and the bill requires no incident reports."),
    "ca_sb13": dict(base="ca_sb53", intro="A separate new chapter that applies to frontier developers as SB 53 defines them.", changes=[], adds=[
        ("Independent verification organizations",
         "Every frontier developer must contract with an independent verification organization (IVO) and submit to its ongoing oversight.", [
            "The developer must give the IVO access to its data, models, systems, employees, training environments and records, including physical access when needed.",
            "The IVO reviews the developer’s AI systems through development, internal testing, internal use and public release.",
            "Its regular evaluations cover safety and risk, model development, misuse, incident response and emergency plans.",
            "The developer may not reduce the IVO’s access, interfere with it or retaliate against it.",
         ]),
        ("Reports to the Government Operations Agency",
         "The IVO sends each evaluation straight to the Government Operations Agency as an unredacted report.", [
            "The developer may not edit, redact or delay a report.",
            "A senior official of the developer must review each report and certify that the IVO had the required access and complete, accurate information.",
            "The agency keeps unredacted reports confidential. A redacted public version may be published.",
         ]),
        ("State safety standards",
         "The Government Operations Agency must set outcome, practice and security standards for frontier models.", [
            "Outcome standards set acceptable risk levels that a developer must show it has met.",
            "Practice standards require specific safety measures where they are needed to meet an outcome standard.",
            "Security standards protect model weights, source code, credentials and training infrastructure from theft or unauthorized access.",
         ]),
        ("Recursive self-improvement disclosures",
         "A developer must disclose to its IVO and the agency how it uses AI to design, train, test and improve other AI systems.", [
            "It must report how much of its AI development is done by automated systems, and set measurable thresholds for that automation.",
            "The IVO reviews training environments, runs extra evaluations when a system reaches a significant level of automation in its own development, and checks that the developer can monitor, control and stop such systems.",
            "If a developer cannot show adequate safeguards, the IVO must promptly notify the agency, which may refer the matter to the Attorney General.",
         ]),
        ("Risk containment protocols",
         "A developer must keep a protocol that lets it shut down and contain its frontier models in an emergency, even if its normal controls fail.", [
            "The IVO tests the protocol on an ongoing basis and reports the results to the agency.",
         ]),
        ("Penalties and enforcement",
         "The Attorney General can seek a civil penalty for a violation. The amount is still blank.", [
            "The agency may refer suspected violations to the Attorney General.",
         ]),
    ], keeps="Nothing already in SB 53 is changed, and developers send no incident reports to the state under this bill."),
}
# A change is (topic, now, would[, note]), or a dict with "sub": a list of (label, now, would) for a
# rule that is clearer broken into parts.
def _change(c):
    if isinstance(c, dict):
        return dict(topic=c["topic"], now=c.get("summary", {}).get("now", ""), would=c.get("summary", {}).get("would", ""), note=c.get("note", ""),
                    sub=[dict(label=x[0], now=x[1], would=x[2]) for x in c["sub"]])
    return dict(topic=c[0], now=c[1], would=c[2], note=(c[3] if len(c) > 3 else ""), sub=[])
# The new measures, grouped for reading: (heading, indexes into that bill's "adds" list).
ADD_GROUPS = {}
# A bill whose "adds" is already a list of group tuples is flattened here, and its groups kept.
for _id, _a in AMENDS.items():
    if _a["adds"] and isinstance(_a["adds"][0], tuple):
        assert _id not in ADD_GROUPS, _id
        _a["add_groups"] = [dict(title=g[0], summary=(g[1] if len(g) == 3 else ""), items=list(g[-1])) for g in _a["adds"]]
        _a["adds"] = [x for g in _a["add_groups"] for x in g["items"]]
        assert all(g["items"] for g in _a["add_groups"]) and len(set(_a["adds"])) == len(_a["adds"]), _id
for _id, _groups in ADD_GROUPS.items():
    _n = len(AMENDS[_id]["adds"])
    assert sorted(i for _, ix in _groups for i in ix) == list(range(_n)), _id
    AMENDS[_id]["add_groups"] = [dict(title=t, summary="", items=[AMENDS[_id]["adds"][i] for i in ix]) for t, ix in _groups]
for _l in laws:
    _a = AMENDS.get(_l["id"])
    _l["amends"] = dict(base=_a["base"], intro=_a["intro"], keeps=_a["keeps"], adds=_a["adds"],
                        add_groups=_a.get("add_groups", []),
                        changes=[_change(c) for c in _a["changes"]]) if _a else None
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

# The Agency powers page lists agencies, each with what it does under each law.
# Every law entry uses the same groups. The page merges them across an agency’s laws and tags each
# item with the laws it comes from, so the same duty under two laws should use the same words.
#   summary  one line for the table
#   receives what is sent to it
#   can      what it can do
#   limits   what it cannot do, or conditions on its powers
#   public   what the public sees
#   notes    anything else worth knowing
#   penalty  True to show the law's penalties under this agency
def L(law_id, summary, receives=(), can=(), limits=(), public=(), note=(), penalty=False):
    notes = [note] if isinstance(note, str) and note else list(note or [])
    return dict(law_id=law_id, summary=summary, receives=list(receives), can=list(can), limits=list(limits),
                public=list(public), notes=notes, penalty=penalty)
def ag(id, name, short, place, about, laws_, sort):
    return dict(id=id, name=name, short=short, place=place, about=about, sort=sort, laws=laws_)
agencies = [
    ag("cal-oes", "California Governor’s Office of Emergency Services", "Cal OES", "California",
       "California’s emergency management agency. It runs the reporting system for frontier AI incidents.", [
        L("ca_sb53", "Receives incident reports and risk summaries, and publishes a yearly report",
          receives=["Critical safety incident reports",
                    "Summaries of catastrophic-risk assessments from large developers’ internal use of models, every three months",
                    "Incident reports from members of the public"],
          can=["Run the reporting system used by developers and the public",
               "Review the reports",
               "Share them with the Legislature, the Governor, the federal government or other state agencies",
               "Publish a yearly anonymized report on incidents, starting January 1, 2027"],
          limits=["Little power to ask follow-up questions, investigate, or order a fix or a shutdown",
                  "Relies on voluntary cooperation, court orders and general emergency powers"],
          public=["A yearly anonymized summary of the reports, starting January 1, 2027"]),
        L("ca_ab1", "Would set up the Frontier AI Preparedness Center, receive more reports, assign embedded evaluators and issue emergency orders",
          receives=["Critical safety incident reports within 24 hours instead of 15 days, and from embedded evaluators as well as developers",
                    "Notice from each frontier developer before it first uses or releases a frontier model",
                    "Notice from a large developer 30 days before it first trains a likely frontier model",
                    "Unredacted risk reports from large developers every three months, from March 31, 2027",
                    "Embedded evaluators’ reports: a yearly compliance report, an evaluation of each model before use or release, and a risk assessment every 90 days",
                    "Embedded evaluators’ prompt notice of violations and of incidents that have happened or are imminent",
                    "Embedded evaluators’ incident investigation reports",
                    "Whistleblower disclosures from developers’ staff, contractors and board members"],
          can=["Set up and lead the California Frontier AI Preparedness Center by January 1, 2028, to run the Act and to collect and publish information on catastrophic risk",
               "Recommend up to 10 frontier AI safety officers for the Governor to appoint",
               "Write a statewide strategy for assessing and reducing catastrophic risk",
               "Set up a frontier AI response team to detect and respond to catastrophic risk",
               "Recommend that the Governor declare a state of emergency over catastrophic risk, when it believes one is needed",
               "Assign embedded evaluators to each large frontier developer, with access to its staff, computing, facilities and models, and remove or replace them",
               "Require an evaluator to investigate a critical safety incident",
               "Issue emergency orders to stop a model’s research, development, use or release, contain an incident, disclose information, or give an evaluator access",
               "Write binding regulations to carry out the law, including adding new incident types and dangerous capabilities",
               "Set up a process for ordering a developer to fix problems; it would not be available until Cal OES writes the regulations for it",
               "Send anything it receives to the Attorney General"],
          limits=["Cannot collect penalties itself; only the Attorney General can, in court"],
          public=["Its yearly anonymized incident report would continue",
                  "Developers would publish each report sent to Cal OES within 30 days, with redactions",
                  "Evaluators would publish their final reports and incident investigations"]),
        L("ca_sb27", "Would receive unredacted monthly reports, and review a new cap on the compute the largest developers use for frontier R&D",
          receives=["The unredacted version of any monthly frontier visibility report that a developer redacts. Developers publish these reports on their own websites; each covers the top model’s capabilities, a staff survey on how AI affects research productivity, and how computing power is split between serving customers, safety, research and development, and other uses",
                    "Critical safety incident reports from more models: those above 10^25 operations"],
          can=["Review a new compute cap every 3 months, from July 1, 2027. From April 1, 2027, the bill would cap the share of computing power that the largest developers (those spending over $1 billion a year on frontier models) can use for research and development of frontier models. The share is still blank in the bill",
               "Change, replace or add to that cap by regulation: limit how fast capabilities advance, limit compute or model use for frontier R&D, or require a minimum share of compute for safety",
               "Require developers to provide any additional information that is “reasonably necessary” to conduct reviews",
               "Add new items to monthly reporting requirements, and change the categories developers use to break down their compute use",
               "Share what it receives with the Governor, the Attorney General, the federal government or another state agency, if they keep it confidential",
               "Publish what it receives in aggregate, without naming any developer"],
          limits=["No power to order a fix or shutdown of a specific model",
                  "Must keep what it receives confidential, unless the developer publishes it or Cal OES releases it in aggregate",
                  "Cannot collect penalties itself; only the Attorney General can, in court"],
          public=["Cal OES may publish aggregated information",
                  "Developers would publish monthly frontier visibility reports from May 5, 2027"]),
       ], 1),
    ag("ca-ag", "California Attorney General", "California Attorney General", "California",
       "California’s chief law officer. Brings civil cases to collect penalties.", [
        L("ca_sb53", "Sues for penalties, as the only enforcer",
          receives=["Whistleblower disclosures from developers’ employees"],
          can=["Sue for a civil penalty when a large developer fails to report, fails to publish a required document, makes a false statement, or does not follow its own framework",
               "Share incident and whistleblower reports with the Legislature, the Governor, the federal government or other state agencies",
               "Publish a yearly anonymized report on whistleblower disclosures, starting January 1, 2027"],
          limits=["The penalty section names large frontier developers only"],
          public=["A yearly report on whistleblower disclosures"],
          note="It is the only enforcer of SB 53.", penalty=True),
        L("ca_ab1", "Would sue any frontier developer for penalties, charged per day",
          receives=["Reports passed on by Cal OES"],
          can=["Recover penalties in court",
               "Recover penalties from any frontier developer, not only large ones, for any breach of the Act"],
          note="It would be the only body able to recover penalties.", penalty=True),
        L("ca_sb27", "Would sue for penalties and court orders",
          receives=["Reports passed on by Cal OES"],
          can=["Recover penalties in court",
               "Ask a court to order a developer to comply"],
          note="It would be the only body able to recover penalties.", penalty=True),
        L("ca_sb13", "Would sue for penalties",
          receives=["Suspected violations referred by the Government Operations Agency"],
          can=["Recover penalties in court"],
          limits=["The penalty amount is left blank in the bill"], penalty=True),
        L("ca_sb11", "Would sue developers that break the pause",
          can=["Sue a developer that breaks the pause on automated self-improvement",
               "Notify the Franchise Tax Board after a final judgment, which ends the developer’s R&D tax credit"], penalty=True),
       ], 2),
    ag("ca-govops", "California Government Operations Agency", "Government Operations Agency", "California",
       "The state agency that oversees California’s technology and operations departments. Under existing law it designates independent verification organizations and is setting up a registry of AI auditors.", [
        L("ca_ab1", "Would be consulted when Cal OES assigns embedded evaluators",
          can=["Advise Cal OES on which embedded evaluators to assign to each large developer"],
          note="From December 1, 2027, embedded evaluators would have to be AI auditors registered with the agency."),
        L("ca_sb13", "Would set standards and receive verification reports",
          receives=["Unredacted evaluation reports sent directly by each developer’s independent verification organization, covering safety, misuse, major incidents and emergency shutdown tests",
                    "A signed statement from a senior official of the developer with each report",
                    "Each developer’s disclosure of how it uses AI to build AI, including recursive self-improvement, and how much of its development is automated",
                    "Prompt notice from a verification organization when a developer cannot show adequate safeguards for recursive self-improvement"],
          can=["Set outcome, practice and security standards for frontier models",
               "Set the contract terms between developers and verification organizations",
               "Refer suspected violations to the Attorney General",
               "Write binding regulations",
               "Publish redacted versions of the reports"],
          limits=["No power to order a fix or shutdown", "Cannot collect penalties itself; only the Attorney General can"],
          public=["The agency or the verification organization may publish redacted versions of the reports"]),
        L("ca_sb11", "Would decide when a developer’s pause can end",
          can=["End the pause for a developer by certifying to the Legislature that the developer can monitor and control AI systems used to build more advanced AI",
               "The certification needs a check by an independent verification organization"],
          limits=["Cannot impose the pause; it applies by law, not by agency order",
                  "The pause covers only developers incorporated or headquartered in California"],
          public=["Its certifications go to the Legislature"],
          note="No reports go to the agency under this bill."),
       ], 3),
    ag("ny-dfs", "New York Department of Financial Services, frontier AI oversight office", "DFS oversight office", "New York",
       "A new office inside New York’s financial regulator, set up by the RAISE Act.", [
        L("ny_raise", "Receives incident reports, writes rules and keeps a registry of developers",
          receives=["Incident reports", "Quarterly risk summaries", "The disclosure statement each developer files before operating"],
          can=["Write rules",
               "Keep a registry of large frontier developers and charge them for its costs",
               "Share reports with other government bodies, including the Attorney General",
               "Fine $1,000 a day for not filing a disclosure statement"],
          limits=["Cannot request, audit or inspect anything beyond the required filings",
                  "Cannot order a fix or a shutdown",
                  "No independent audit of developers is required"],
          public=["A public list of registered developers", "A yearly anonymized report with recommendations, starting January 1, 2028"]),
       ], 4),
    ag("ny-ag", "New York Attorney General", "New York Attorney General", "New York",
       "New York’s chief law officer.", [
        L("ny_raise", "Sues for penalties",
          receives=["Reports shared by the DFS oversight office"],
          can=["Sue for civil penalties"],
          limits=["The penalty section names large frontier developers only"],
          note="There are no private lawsuits under the Act.", penalty=True),
       ], 5),
    ag("il-iema", "Illinois Emergency Management Agency and Office of Homeland Security", "IEMA-OHS", "Illinois",
       "Illinois’s emergency management and homeland security agency.", [
        L("il_sb315", "Receives incident, risk and audit reports, and keeps a public registry",
          receives=["Incident reports", "Risk summaries", "Independent audit reports", "Disclosure statements"],
          can=["Keep a public registry of filers",
               "Fine $1,000 a day for disclosure-statement violations",
               "With the Attorney General, accept a federal regime as a substitute, but only if it includes third-party audits"],
          limits=["We found no power to order a fix or a shutdown",
                  "Other penalties are for the Attorney General to seek"],
          public=["A public list of filers", "Public audit summaries", "A yearly anonymized report with recommended updates, starting January 1, 2029"],
          note="Published frameworks and audits do not start until January 1, 2028."),
       ], 6),
    ag("il-ag", "Illinois Attorney General", "Illinois Attorney General", "Illinois",
       "Illinois’s chief law officer.", [
        L("il_sb315", "Receives incident and audit reports, and sues for penalties",
          receives=["Incident reports", "Audit reports"],
          can=["Sue for civil penalties",
               "With IEMA-OHS, accept a federal regime as a substitute, but only if it includes third-party audits"],
          limits=["We found no power to order a fix or a shutdown"],
          note="There are no private lawsuits under the Act.", penalty=True),
       ], 7),
    ag("eu-ai-office", "EU AI Office (European Commission)", "EU AI Office", "European Union",
       "The part of the European Commission that oversees general-purpose AI models.", [
        L("eu_aia", "Receives serious incident reports, and can evaluate, restrict and fine",
          receives=["Serious incident reports"],
          can=["Request documents and information",
               "Run its own evaluations of a model, including through its interface or source code",
               "Require the provider to take measures",
               "Restrict, withdraw or recall a model from the EU market",
               "Fine the provider"],
          limits=["The detailed day counts for reporting sit in a voluntary Code of Practice",
                  "Models used only inside a company are generally outside the rules"],
          public=["No routine public incident report"],
          note="National authorities also receive reports where relevant.", penalty=True),
       ], 8),
    ag("ma-ag", "Massachusetts Attorney General", "Massachusetts Attorney General", "Massachusetts",
       "Massachusetts’s chief law officer.", [
        L("ma_s3228", "Would receive incident reports and enforce with penalties",
          receives=["Incident reports"],
          can=["Enforce with civil penalties"],
          limits=["We did not confirm any power to investigate or order a fix"],
          public=["Not confirmed"],
          note="The provision dies if it is not passed by January 5, 2027.", penalty=True),
       ], 9),
    ag("us-commerce", "U.S. Department of Commerce", "Department of Commerce", "United States",
       "The federal department that two proposed bills would make the home for AI incident reports.", [
        L("us_hr9477", "Would receive incident reports",
          receives=["Incident reports"],
          limits=["We did not confirm other agency powers, or who would enforce the penalties"],
          public=["Not confirmed"], penalty=True),
        L("us_frontier", "Would receive incident reports, under a new Under Secretary",
          receives=["Incident reports"],
          limits=["We did not confirm the exact incident definition, the deadline or other agency powers"],
          public=["Not confirmed"],
          note=["Reports would go to a new Under Secretary for AI Security.",
                "The bill would also stop states from adding new duties on frontier transparency, audits and incident reporting."], penalty=True),
       ], 10),
    ag("us-caisi", "Center for AI Standards and Innovation (CAISI)", "CAISI", "United States",
       "A Commerce Department center for AI testing. The SAFE AI Act draft would make it a separate unit with a Senate-confirmed director.", [
        L("us_safe_ai", "Would receive incident reports within 72 hours, examine developers and set penalties",
          receives=["Incident reports, within 72 hours"],
          can=["Pass reports to Congress, within 7 days for weight access or crossed capability thresholds",
               "Pass reports to agencies such as CISA within 24 hours",
               "Examine a developer for cause after an incident report, with examiners stationed on site",
               "Require reports, records and access to model weights, and issue subpoenas",
               "Order a developer to halt work beyond its own safety limits, require a safety case, and tighten reporting",
               "Set penalties"],
          limits=["Penalties come only after a findings letter and a chance to fix the problem",
                  "Unpaid penalties are collected by the Attorney General, not CAISI",
                  "An emergency halt or recall is ordered by the Commerce Secretary, not CAISI; it lapses after 72 hours unless a court extends it, for up to 90 days",
                  "Most of the oversight sections would end after 10 years unless renewed"],
          public=["Incident reports would be confidential and exempt from public records requests",
                  "They could be shared with Congress, courts and states under agreements"],
          note="This is a discussion draft, not yet introduced.", penalty=True),
       ], 11),
    ag("us-ai-safety-board", "AI Safety Board (Department of Commerce)", "AI Safety Board", "United States",
       "A board the AI Risk Management and Security Act would create at Commerce.", [
        L("us_armsa", "Role not confirmed",
          limits=["We did not confirm whether reports would go to the board, or its powers"],
          note=["The bill would create the board and require safety plans and incident reports.",
                "A request to pass it by unanimous consent was blocked on September 29, 2026."]),
       ], 12),
]
_law_ids = {l["id"] for l in laws}
for _a in agencies:
    for _l in _a["laws"]:
        assert _l["law_id"] in _law_ids, _l["law_id"]
write("agencies", agencies, "Compiled by Claude from each law’s text; grouped by agency.")
TL_KIND = {'t42': 'other', 't40': 'other', 't41': 'other', 't33': 'other', 't34': 'other', 't35': 'other', 't36': 'effect', 't37': 'other', 't38': 'other', 't39': 'other', 't02': 'signed', 't03': 'signed', 't04': 'signed', 't06': 'signed', 't07': 'signed', 't08': 'signed', 't10': 'signed', 't14': 'signed', 't15': 'signed', 't16': 'signed', 't01': 'effect', 't05': 'effect', 't13': 'effect', 't17': 'effect', 't19': 'effect', 't20': 'effect', 't21': 'effect', 't22': 'effect', 't23': 'effect', 't26': 'effect', 't29': 'effect', 't30': 'effect', 't31': 'effect', 't32': 'effect', 't09': 'other', 't11': 'other', 't12': 'other', 't18': 'other', 't24': 'other', 't25': 'other', 't27': 'other', 't28': 'other'}
for _r in timeline:
    _r["kind"] = TL_KIND[_r["id"]]
write("timeline", timeline, "Dates read from the sources linked in each row.")
write("sources", sources, "List of the documents read for this site.")
