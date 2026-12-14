# Secondary Research: Recall Pilot

*AIPM capstone, module 04 (AI User Research). Version 1.0, 2026-12-11.*
*Desk research only: no practice was visited and no MFA was interviewed for this document.*

## How to Read This Document

| Label | Meaning |
|---|---|
| **[E]** | Verified in the linked source (the source says this). |
| **[E-weak]** | Found in a secondary, vendor or practitioner source, or only in a summary; plausible but not checked against an official text. |
| **[X]** | External fact still to be checked against the official or current version. |
| **[I]** | Our inference from the sources. |
| **Gap** | We searched and found nothing reliable. |

New evidence IDs continue the project ledger (`scoping/evidence-ledger.md`, E1–E19) from **E20**.
The ledger itself is not changed by this document.

Search date for all sources: 2026-12-10 to 2026-12-11. Software help pages change often; T2med's help
was at version 26.12 when read.

---

## 1. Daily Work of MFAs in German Practices

| ID | Finding | Label | Source |
|---|---|---|---|
| E20 | About 475,000 Medizinische Fachangestellte work in Germany. | [E] | [Bertelsmann Stiftung, MFA report (preface)](https://www.bertelsmann-stiftung.de/fileadmin/files/Projekte/Gesundheit/MFA_Bericht_Final_260623.pdf) |
| E21 | MFA work mixes front-desk and organisational tasks (appointments, phone, insurance checks, prescriptions, billing preparation) with clinical tasks (blood draws, ECG, wound care). | [E-weak] | Career and recruiting pages, e.g. [medi-karriere: Verwaltungsarbeiten MFA](https://medi-karriere.de/magazin/verwaltungsarbeiten-mfa) |
| E22 | The MFA professional association (vmf) reports an acute shortage of skilled staff, naming rising workload, irregular hours and low pay. It cites a Hochschule Fresenius online survey of more than 1,200 MFAs (Dec 2023–Jan 2024), in which 70 % did not feel sufficiently valued. | [E] | [vmf position paper, 2024-07-23](https://vmf-online.de/downloaddateien/2024-07-23-positionspapier-mfa-d) |
| E23 | A Düsseldorf mixed-methods study links poor practice organisation to MFAs' worry about making errors. | [E] | [Vu-Eickmann, dissertation, Univ. Düsseldorf](https://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-54341/Vu-Eickmann,%20Patricia_Dissertation_finale%20Fassung%20f%C3%BCr%20Bibliothek.pdf) |
| — | How much of an MFA's week goes to recall, or to any single admin task. | **Gap** | No time-use study found. |

**What this means for Recall Pilot [I]:** the workload pressure is well documented in general, so "no time"
is plausible. But no source shows that recall in particular is what gets dropped. E5 ("MFAs lack time to
find due patients") stays an assumption. The error-worry finding (E23) supports the design choice that an
MFA reviews every send: a tool that might contact the wrong patient would add to that worry.

## 2. Gesundheits-Check-up and DMP Follow-ups

### Check-up (Gesundheitsuntersuchung)

| ID | Finding | Label | Source |
|---|---|---|---|
| E24 | Insured adults aged 18–34 are entitled to one check-up; from 35, every three years. | [E] | [G-BA: Gesundheitsuntersuchungen](https://www.g-ba.de/themen/methodenbewertung/erwachsene/gesundheitsuntersuchungen/); [gesund.bund.de](https://gesund.bund.de/gesundheits-check-up-fuer-erwachsene) |
| E25 | The three-year rhythm from 35 replaced the earlier two-year rhythm after a 2018 G-BA decision. From 35, urine, blood sugar and cholesterol are added, and a one-time hepatitis B/C screening. | [E] | [Ärzteblatt: Änderungen beim Check-up 35](https://www.aerzteblatt.de/themen/praevention/aenderungen-beim-check-up-35-beschlossen-24c4204d-fa0f-4938-ae36-14bc730c086d) |
| E26 | Uptake: about one in four eligible Techniker Krankenkasse members used the Check-up 35 in the previous year (2018 report). | [E-weak] | [Ärzteblatt (dpa), 2018](https://www.aerzteblatt.de/news/jeder-vierte-berechtigte-nutzt-check-up-35-3b68bf88-0c91-4996-83d1-47470a458b8a) — one insurer, old, not national. |
| — | Current national uptake rate. | **Gap** | Likely in the WIdO *Früherkennungsmonitor* or the Zi trend report; [WIdO Früherkennungsmonitor 2024](https://mx.wido.de/fileadmin/Dateien/Dokumente/Forschung_Projekte/Ambulante_Versorgung/wido_amb_frueherkennungsmonitor_2024.pdf) not yet read. |

**Effect on the project ledger [I]:** E3 (check-up interval, [X]) is now confirmed for the rule itself.
E10 (check-ups done elsewhere are invisible) still holds. Because 18–34-year-olds have only **one**
check-up, a "never had one here" record is especially unreliable for them.

### DMP (Disease Management Programmes)

| ID | Finding | Label | Source |
|---|---|---|---|
| E27 | At enrolment the doctor sets the documentation interval, quarterly or half-yearly; the patient is called back accordingly. | [E-weak] | [IWW PPA: DMP in der Hausarztpraxis – Recall, Folgedokumentation](https://www.iww.de/ppa/praxisorganisation/abrechnungsorganisation-dmp-in-der-hausarztpraxis-recall-folgedokumentation-abrechnung-f99730) (2016); [AOK Bayern Praxismanual DMP (Nov 2025)](https://www.aok.de/gp/fileadmin/user_upload/Arzt_Praxis/DMP/06_Internistisch_BY/by_praxismanual_dmp_internistische_diagnosen_Nov2025.pdf) |
| E28 | For DMP breast cancer, since 1 Oct 2024 the interval options are "half-yearly or more often" and "yearly", chosen by the doctor and changeable at each documentation. | [E] | [KBV Praxisnachricht, 2024-09-26](https://www.kbv.de/praxis/tools-und-services/praxisnachrichten/2024/09-26/Neuerungen%20beim%20Disease-Management-Programm%20Brustkrebs) |
| E29 | **The health insurer already reminds DMP patients.** AOK-Curaplan sends a "reminder for regular examination" to DMP participants with no documentation 5 months (quarterly interval) or 7 months (half-yearly interval) after the last appointment. Each patient gets the same reminder at most once a year. | [E] | [AOK Niedersachsen: Übersicht zu den Versichertenremindern (PDF)](https://www.aok.de/gp/fileadmin/user_upload/Arzt_Praxis/Publikationen/Niedersachsen/nds_UEbersicht_zu_den_Versichertenremindern.pdf) |
| — | Binding interval rules per programme. | [X] | Annexes of the [G-BA DMP-A-RL (consolidated, in force 2025-10-01)](https://www.g-ba.de/downloads/62-492-3921/DMP-A-RL_2025-04-17_iK-2025-10-01.pdf); not read in full. |
| — | Whether AOK Bayern (the practice is in Bavaria) and other insurers send the same reminders. | **Gap** | The PDF is from AOK Niedersachsen. |

**What this means [I]:** DMP follow-ups already have **three** safety nets: the interval set at enrolment,
software lists of expected documentation (see §4), and insurer reminders (E29). A missed DMP
documentation also costs the practice directly, and two missed documentations in a row can end
enrolment (see E33). This strongly supports E9 ("DMP is the recall type most likely already handled").

## 3. How Patient Recall Works in German Practices (general)

| ID | Finding | Label | Source |
|---|---|---|---|
| E30 | Practice literature separates **recall** (proactively inviting patients to preventive or follow-up care) from **appointment reminders** (confirming already booked appointments). | [E-weak] | [Medizinio: Recall-System Arztpraxis](https://medizinio.de/blog/recall-system-arztpraxis) (vendor-comparison blog) |
| E31 | Channels named in practice literature: letter/postcard, phone, e-mail, SMS. One source notes younger patients tend to prefer e-mail and that SMS is a good alternative. | [E-weak] | [Ärzteblatt: Recall-Systeme in der Arztpraxis](https://www.aerzteblatt.de/archiv/recall-systeme-in-der-arztpraxis-vielfaeltige-einsatzbereiche); [Springer MMW Fortschritte der Medizin](https://link.springer.com/content/pdf/10.1007/s15004-020-8102-8.pdf) |
| E32 | A practice-management source argues recall pays because each statutory preventive examination earns fees outside the practice budget. | [X] | [IWW ZP: Patientenkommunikation – Recall-System](https://www.iww.de/zp/praxismanagement/patientenkommunikation-so-wird-das-recall-system-erfolgreich-f164190); check the current billing rules with the KV before using this claim. |

### Consent and law (for the data protection officer, not for us to decide)

| Finding | Label | Source |
|---|---|---|
| Several practice and legal-trade sources say recall by phone, e-mail or SMS needs the patient's consent (they cite § 7(2) UWG), plus GDPR information duties (Art. 13/14) and security (Art. 32). An external sending service needs a data-processing agreement (AVV). | [E-weak] | [ZWP: Recall und Datenschutz (2026-03-03)](https://www.zwp-online.info/zwpnews/wirtschaft-und-recht/recht/recall-und-datenschutz-terminerinnerungen-rechts-sicher-gestalten); [Medizinio](https://medizinio.de/blog/recall-system-arztpraxis) |
| An older source (2010) argues that consent to treatment implicitly covers reminders and that written consent is not required. | [E-weak], outdated | [IWW BBP, 2010](https://www.iww.de/bbp/archiv/recht-recall-systeme-in-der-arztpraxis-sind-grundsaetzlich-zulaessig-f28686) |
| Patients who ended treatment and refused further contact must not be recalled; a withdrawal of consent should be recorded in the patient file. | [E-weak] | [ZWP, 2021](https://www.zwp-online.info/zwpnews/wirtschaft-und-recht/recht/datenschutzrechtliche-aspekte-beim-versand-von-recallkarten); [Ärzteblatt](https://www.aerzteblatt.de/archiv/recall-systeme-in-der-arztpraxis-vielfaeltige-einsatzbereiche) |

**These sources contradict each other and none is a legal opinion.** E6 stays **[X]: data protection
officer**. The team does not interpret the law.

## 4. Existing Recall Functionality in T2med

This is the most important part of the research. All findings come from T2med's official online help
(version 26.12). We did not have access to a running T2med system.

| ID | Finding | Label | Source |
|---|---|---|---|
| E33 | **T2med has a "Recalls" feature.** Recalls are reminder dates set up for patients. The practice first creates recall types, which are then assigned to patients; T2med reminds at the stored interval. | [E] | [hilfe.t2med.de/recalls](https://hilfe.t2med.de/recalls/) |
| E34 | A recall type has a unique name, a colour, a start date (today's date **or the date of birth**), an interval calculated from the start date or from the last recall, a reminder window, and an optional letter template. T2med ships example types (prefixed "T2"). | [E] | [Recalltypen verwalten](https://hilfe.t2med.de/recalls/recalltypen-verwalten) |
| E35 | Recalls are **assigned per patient, by hand** (bell icon or Ctrl+R), and only if the patient's "notification allowed" field is "yes". The help describes no automatic assignment by age or other criteria. | [E] | [Recalltermine setzen](https://hilfe.t2med.de/recalls/recalltermine-setzen) |
| E36 | **There is a list of all due recalls across all patients** ("Recalls verwalten"). It opens showing only due recalls, filters out deceased patients, can show not-yet-due recalls, and can print the linked letter. After printing, the status becomes "reminded". Statuses: appointment received, done, reminded, automatic; the MFA can set them by hand (e.g. after a phone call). | [E] | [Liste aller Recalls aller Patienten](https://hilfe.t2med.de/recalls/liste-aller-recalls-aller-patienten) |
| E37 | The recall list can be printed or exported as PDF or CSV. | [E] | [Drucken und exportieren der Recall-Liste](https://hilfe.t2med.de/recalls/drucken-und-exportieren-der-recall-liste) |
| E38 | **Channels:** letter templates per recall type are supported. "Notification by e-mail is not yet finished" (T2med's wording). The link between a recall and the appointment calendar is also "not yet finished". No SMS sending was found on any T2med help page checked. | [E] (letter, e-mail status); **Gap** (SMS: not found ≠ does not exist) | [Recalltypen verwalten](https://hilfe.t2med.de/recalls/recalltypen-verwalten); pages checked for SMS: recalls, messenger, letters |
| E39 | **Consent is a field in T2med.** Per patient: "notification allowed" = not set / yes / no, plus a preferred channel (phone, e-mail, fax, letter). A global setting can treat consent as given for all patients, with individual patients blocked. A printable consent form is provided. | [E] | [Einverständnis des Patienten](https://hilfe.t2med.de/recalls/einverstaendnis-des-patienten) |
| E40 | Due recalls appear in the **patient header** when the record is opened, with an entry in the patient file. | [E] | [Anzeige im Patientenkopf](https://hilfe.t2med.de/recalls/anzeige-im-patientenkopf) |
| E41 | Separately, T2med **"Check-ups"** run a combined search when a patient record is opened or closed and show a message, e.g. that a preventive examination is due. Examples ship with the software. | [E] | [hilfe.t2med.de/check-up](https://hilfe.t2med.de/check-up) |
| E42 | A comparison site lists T2med with "Recall und Wiedereinbestellung: ja — Check-Up & kombinierte Suche" and eDMP for 8 indications. | [E-weak] | [medimeets: T2med](https://medimeets.de/pvs/t2med) (third party, manufacturer data) |
| E43 | T2med's eDMP module has a **DMP overview** with a filter for "expected documentations" (zu erwartende Dokumentationen). For DMP breast cancer the help notes that two missing documentations in a row end enrolment. No DMP patient-reminder function is described. | [E] | [eDMP Datenerfassung und Export](https://hilfe.t2med.de/edmp-datenerfassung-und-export/) |

### What T2med already covers, and what it doesn't [I]

| Job in our product hypothesis | T2med today (per its help) | Gap? |
|---|---|---|
| Know who is due | Check-up messages flag due items **when a record is opened** (E41). Recalls flag due items for patients who **have a recall assigned** (E35, E40). | **Partly.** Patients who rarely visit and were never assigned a recall are not flagged. Whether a combined search can list *all* patients due for a check-up across the practice is **unverified** (E42 hints at it). |
| See a weekly list | Cross-patient list of due recalls, filters, export (E36, E37). | **No gap for assigned recalls.** |
| Review and exclude | Statuses; deceased filtered; edit or delete entries (E36). | **Partly.** No duplicate, moving-away or invalid-contact check is described. |
| Respect consent | Consent field + preferred channel; recalls can't be set without consent (E39). | **No gap.** |
| Send a reminder | Letter, with status set to "reminded" (E36, E38). | **Gap for digital channels:** e-mail "not yet finished"; SMS not found. |
| Track status | Statuses (E36). | **No gap.** |
| DMP follow-ups | DMP overview of expected documentations (E43) + insurer reminders (E29). | **Little or no gap.** |

**Bottom line [I]:** T2med already supports most of the Recall Pilot journey for patients whose recall is
**set up and assigned**. The real gaps are narrower than our hypothesis assumed:
(1) getting **all** eligible patients onto the list in the first place, without assigning recalls one by one;
(2) **review checks** (duplicates, notes such as "moving", invalid numbers);
(3) a **digital channel** (SMS or e-mail).
Whether the practice has configured or uses the Recalls feature at all is unknown. That is now the
single most important question (Q3 / test T1).

## 5. Recall in Competing Software

| Product | Finding | Label | Source |
|---|---|---|---|
| **tomedo** | "Früherkennungsstatistik" lists due examinations from a chosen date; an "Aktionen" button can send serial letters, e-mails or **SMS** to all or selected patients; a recall list lets the practice decide per patient and per examination whether a reminder is sent, with a send history. | [E-weak] (read through a summary of a very long page) | [tomedo: Früherkennungsstatistik und Recall-Liste](https://support.tomedo.de/handbuch/tomedo/vorsorge/frueherkennungsuntersuchungen/frueherkennungsstatistik/) |
| **tomedo** | A DMP recall list of expected DMP documentations, excluding deceased patients, printable with address and phone number. | [E-weak] | [tomedo: DMP-Recall](https://support.tomedo.de/handbuch/tomedo/abrechnung/dmp-dokumentation/dmp-recall/) |
| **medatixx** | An SMS module (ixx.sms) that stores every sent SMS in the patient record. | [E-weak], older article | [Ärzte Zeitung: medatixx integriert SMS-Service](https://www.aerztezeitung.de/Wirtschaft/medatixx-integriert-SMS-Service-in-Praxis-EDV-290407.html) |
| **Doctolib (practice side)** | Recall by SMS or e-mail with a link to online booking; individual or standardised recall; patient consent required. Materials are mainly aimed at dental practices. | [E-weak] (vendor material) | [Doctolib brochure: How to recall](https://media.doctolib.com/image/upload/mkg/file/brochure_how_to_recall.pdf); [ZWP 2021](https://www.zwp-online.info/zwpnews/dental-news/branchenmeldungen/digitales-recall-management-service-fur-patienten-und-entlastung-fur-das-team) |
| **Doctolib (patient side)** | Since July 2025, patients can opt in to health reminders in the Doctolib app for preventive examinations, screenings and vaccinations, based on G-BA guidelines and considering age and sex. | [E-weak] (vendor press release) | [ZWP, 2025-07-02](https://www.zwp-online.info/zwpnews/dental-news/branchenmeldungen/doctolib-fuhrt-digitale-gesundheitserinnerungen-ein) |
| CGM (ALBIS, MEDISTAR, TURBOMED), medatixx x.isynet | No official recall documentation found. A vendor blog claims calendar connections; not verified. | **Gap** | [Medizinio](https://medizinio.de/blog/recall-system-arztpraxis) |

**What this means [I]:** recall lists with digital sending are an **established feature category** in German
practice software, not a new idea. A competitor (tomedo) appears to offer criteria-based lists with SMS.
Recall Pilot's novelty can't be "recall exists". At most it is the **review step** (catching the wrong
patients) and a **weekly routine** design. Doctolib's patient-side reminders may also reach the same
patients without the practice doing anything, but only those who use the app and opt in.

## 6. Common Problems and Frustrations in Recall

What the sources actually support:

| Problem | Support | Label |
|---|---|---|
| Staff shortage and workload in practices | E22 | [E] |
| Unclear legal basis for digital reminders; sources disagree | §3 | [E-weak] |
| Recall depends on correct setup (types, intervals, consent fields) | E34, E35, E39: a feature that must be configured and assigned per patient | [I] |
| Missing DMP documentation has direct consequences (payment, enrolment) | E43; IWW (E27) | [E] / [E-weak] |
| Check-up uptake is far below 100 % | E26 (one insurer, 2018) | [E-weak] |

What the sources **do not** show (gaps that need real research):

- that MFAs in GP practices find recall frustrating, or skip it;
- how long a manual recall run takes;
- how many patients have valid consent and contact data;
- whether reminders increase check-up bookings in German GP practices.

## 7. Existing Solutions, Workarounds and Opportunities

| Option | Exists? | Fit for Praxis Dr. Balan [I] |
|---|---|---|
| T2med Check-up messages at the counter | Yes (E41) | Catches patients who visit anyway. Misses rare visitors. |
| T2med Recalls + recall list + letters | Yes (E33–E40) | Works if types are set up and assigned. Letters cost postage and MFA time. |
| T2med export (CSV) + external SMS service | Possible (E37) | A workaround; needs an AVV and DPO approval; a data-protection risk if done ad hoc. |
| Insurer DMP reminders | Yes (E29, AOK; others unknown) | Covers missed DMP documentation without the practice. |
| Doctolib practice recall / patient app reminders | Yes (vendor) | Only if the practice uses Doctolib; patient-side only for app users. |
| Switching software | Possible | Out of scope and disproportionate. |

**Opportunities that remain open [I]:**

1. **Configuration and routine (no build):** set up a check-up recall type based on date of birth, and a
   weekly 15-minute routine with the existing recall list. This is opportunity O1 in the discovery portfolio.
2. **Bulk eligibility:** if T2med can't list all patients due for a check-up in one search, that is the core gap.
3. **Review checks:** duplicates, notes and invalid numbers, before anything is sent.
4. **Digital channel:** only after the DPO agrees, and only through an approved provider.

## 8. Sources Not Used, and Why

- Vendor comparison blogs (Medizinio, hackceleration) are used only for definitions, never for facts about a product.
- The Doctolib benefit claims (more bookings, less work) are marketing and are not used as evidence.
- No statistic from an unidentified primary source is reported.

## 9. Open Checks

| Check | Why | Owner (proposed) |
|---|---|---|
| Can a T2med combined search list **all** patients due for a check-up (age + last check-up billing code)? | Decides whether gap (1) exists at all. | Project owner (IT), in the practice's own T2med |
| Has the practice set up Recalls, Check-ups and the consent field? How many patients have "notification allowed = yes"? | Decides whether the problem is setup and routine, not software. | Project owner + one MFA |
| Does AOK Bayern (and do other insurers) send DMP reminders? | Decides whether DMP stays in scope. | Ask the practice; AOK Bayern DMP pages |
| Current national check-up uptake (WIdO / Zi) | Sizing; not decisive for one practice. | Team, desk research |
| Consent requirement for SMS/e-mail recall | Legal | Practice data protection officer |
