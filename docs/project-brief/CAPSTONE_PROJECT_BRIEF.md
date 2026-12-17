# Capstone Project Brief: Predictive Logistics Control Tower

> **Purpose of this document:** align both team members at kickoff on *what* we build, *why* it matters, *how* it works, *who* does what, and *how* we finish in 20 days.
> **Status:** Draft v1.1 for kickoff review (updated: prediction moment decided, data scope added). Items marked **⚠️ GAP** need a team decision or information we do not have yet.

---

## 0. At a Glance

| Item | Detail |
|---|---|
| **Project** | Predictive Logistics Control Tower |
| **One-line pitch** | Flag e-commerce orders that are likely to arrive late, explain why, and rank them so an operations manager knows which ones to act on first. |
| **Course** | AI Product Management Capstone |
| **Team** | 2 members (Member A, Member B) — ⚠️ GAP: names and roles to confirm |
| **Duration** | 20 days — ⚠️ GAP: calendar days or working days? Start and presentation dates? |
| **Dataset** | Olist Brazilian E-Commerce (Kaggle), ~100k orders, 2016–2018, 9 linked CSV tables |
| **Baseline** | Rule-based risk scoring |
| **AI solution** | Classification model (XGBoost or Random Forest) + SHAP explanations |
| **Primary metrics** | Precision, Recall, F1-score (late-order class) |
| **Final output** | Working Streamlit demo + evaluation report + final presentation |

---

## 1. Project Overview

### 1.1 The Problem
- Online marketplaces promise customers a delivery date. When orders arrive **after** that date, customers leave bad reviews, contact support, and ask for refunds.
- In the Olist data, roughly **8% of delivered orders arrive late** (to be confirmed in our data analysis on Day 2).
- Operations teams usually find out **too late**: after the customer complains.
- Teams have limited time, so they cannot check every order. They need to know **which few orders deserve attention today**.

### 1.2 Target Users

| User | What they need | How our product helps |
|---|---|---|
| **Primary: Operations / Logistics Manager** | Know which orders are at risk and act early | Ranked "at-risk" list with reasons |
| **Secondary: Customer Service Lead** | Warn customers before they complain | List of orders to contact proactively |
| **Secondary: Seller Account Manager** | Spot sellers who often ship late | Seller-level risk patterns |

> ⚠️ **GAP:** We have no access to real Olist employees. User needs above are **assumptions**. We will validate them with 2–3 proxy users (classmates, mentors, or people with logistics experience). Who these people are is still open.

### 1.3 Proposed AI Solution
1. **Predict:** For each open order, estimate the probability it will be delivered after the promised date.
2. **Explain:** Show the top reasons for each prediction in plain language (e.g., "long distance + seller often ships late").
3. **Prioritize:** Rank orders by risk and value so the team handles the most important ones first.
4. **Compare:** Prove the AI model is better than simple business rules (our baseline).

### 1.4 Value

| For the business | For the user | For our capstone |
|---|---|---|
| Fewer late deliveries reaching customers unnoticed | One clear daily action list | Full AI PM cycle: problem → data → baseline → model → UX → evaluation → pitch |
| Fewer complaints and refunds (estimated, not measured) | Trust through explanations | A clear "rules vs AI" comparison |
| Better review scores (correlation visible in data) | Less time spent searching | A realistic, demonstrable MVP |

> ⚠️ **Honest limitation:** Our data is historical. We can show the model **would have caught** late orders. We **cannot prove** that interventions would have prevented them. Business value will be presented as an **estimate with stated assumptions**.

---

## 2. How It Works

### 2.1 User Journey

```mermaid
flowchart LR
    A["Manager opens Control Tower"] --> B["Sees KPI summary: open orders, at-risk count"]
    B --> C["Reviews ranked at-risk order list"]
    C --> D["Clicks an order"]
    D --> E["Reads risk score and top reasons"]
    E --> F{"Act on it?"}
    F -->|Yes| G["Chooses suggested action: contact customer, chase seller, escalate carrier"]
    F -->|No| H["Marks as reviewed"]
    G --> I["Moves to next order"]
    H --> I
```

> **Note:** In the MVP, "actions" are **recommendations shown on screen**. We will not send real emails or connect to real carriers.

### 2.2 AI Workflow

```mermaid
flowchart TD
    A["Olist CSV files"] --> B["Join and clean data"]
    B --> C["Define label: late = delivered after estimated date"]
    C --> D["Build features available at prediction time only"]
    D --> E["Time-based split: older orders train, newer orders test"]
    E --> F1["Baseline: rule-based risk score"]
    E --> F2["AI model: XGBoost or Random Forest"]
    F1 --> G["Compare Precision, Recall, F1"]
    F2 --> G
    G --> H["Choose alert threshold based on team capacity"]
    H --> I["SHAP: explain each prediction"]
    I --> J["Save scored orders"]
    J --> K["Streamlit Control Tower"]
```

### 2.3 Key Design Decision: *When* Do We Predict?

The prediction is only useful if it uses information we would really have at that moment. Using future information (data leakage) would give fake-good results.

| Option | Moment | Pros | Cons |
|---|---|---|---|
| **A. At order approval** | Order is paid and approved | Earliest warning, more time to act | Weaker signal, lower accuracy |
| **B. At carrier handoff** (recommended) | Seller hands parcel to carrier | Stronger signal (we know if seller shipped late) | Less time left to act |

> ✅ **DECISION MADE: Option B (at carrier handoff)** for the MVP. Option A stays as a future extension. All features must use only information available at the moment of carrier handoff (see Section 4.4).

---

## 3. MVP Features (MoSCoW)

### 3.1 Must-Have (required for the demo)

| # | Feature | Why it matters |
|---|---|---|
| M1 | Clean, joined dataset with "late" label | Foundation for everything |
| M2 | Rule-based baseline risk score | Required benchmark |
| M3 | ML model (XGBoost or Random Forest) with time-based evaluation | The core AI component |
| M4 | Baseline vs model comparison (Precision, Recall, F1) | Proves AI adds value |
| M5 | SHAP explanations: global (what drives lateness overall) + per order | Trust and transparency |
| M6 | Streamlit app: KPI summary + ranked at-risk order list | The product users see |
| M7 | Order detail view: risk score + top 3 reasons | Makes alerts actionable |
| M8 | Simulated "today" view: replay test-period orders as if open | Makes historical data feel like a live tool |

### 3.2 Should-Have (if Must-Haves are done by Day 14)

| # | Feature |
|---|---|
| S1 | Threshold slider: "How many orders can your team handle per day?" showing the trade-off between alerts and catches |
| S2 | Suggested action per order (simple rules based on top SHAP reason) |
| S3 | Filters by state, seller, product category |
| S4 | Priority score = risk × order value |
| S5 | Simple fairness check: model performance by region/state |

### 3.3 Future (out of scope for 20 days — mention in roadmap slide only)

| Feature | Why not now |
|---|---|
| Real-time data integration (APIs, live tracking) | No live data source available |
| Automated emails / SMS to customers | Needs real systems and consent; no measurable value in demo |
| Predicting *how many days* late (regression) | Second model doubles the work |
| Model monitoring, drift detection, auto-retraining | Needs production deployment over time |
| Carrier-level tracking events | Not in the Olist dataset |
| Route optimization | Different project (optimization, not prediction) |
| User login, roles, multi-tenant setup | Not needed to prove the concept |

### 3.4 Challenged Assumptions

| Assumption we might make | Reality | What we do instead |
|---|---|---|
| "The tool is real-time" | Data is static, from 2016–2018 | Simulate a "today" view from test data |
| "Interventions reduce late deliveries" | We have no data on interventions | Present value as estimate with clear assumptions |
| "Late delivery causes bad reviews" | The data only shows correlation | Say "linked to", not "causes" |
| "We will test with real ops managers" | No confirmed access (⚠️ GAP) | Test with 2–3 proxy users |
| "High accuracy = good model" | ~92% of orders are on time; predicting "never late" gives ~92% accuracy | Use Precision, Recall, F1 on the late class only |

---

## 4. Technology & Architecture

### 4.1 System Architecture

```mermaid
flowchart LR
    subgraph DATA["1. Data Layer"]
        A["Olist CSVs from Kaggle"] --> B["DuckDB: join and query"]
    end
    subgraph AI["2. AI Layer - Python"]
        B --> C["Feature pipeline: pandas"]
        C --> D["Rule-based baseline"]
        C --> E["XGBoost / Random Forest: scikit-learn"]
        E --> F["SHAP explainer"]
        D --> G["Evaluation: Precision, Recall, F1"]
        E --> G
    end
    subgraph OUT["3. Output Layer"]
        F --> H["Scored orders file: Parquet/CSV"]
        G --> I["Evaluation report"]
        H --> J["Streamlit Control Tower app"]
    end
    K["Manager / user"] --> J
```

**Design principle:** Everything runs **offline in batch**. The model scores orders once and saves results; the app only reads the saved file. This keeps the app fast and simple and avoids deployment risk.

### 4.2 Main Technologies

| Component | Technology | Role |
|---|---|---|
| Data storage and joins | **DuckDB** (or pandas) | Fast SQL over the CSV files, no server needed |
| Data processing | **Python, pandas** | Cleaning and feature building |
| Baseline | **Python rules** | Simple if/then risk score |
| AI model | **scikit-learn, XGBoost** | Predict late-delivery probability |
| Explainability | **SHAP** | Show why each order is flagged |
| User interface | **Streamlit** | Interactive dashboard demo |
| Collaboration | **GitHub** | Shared code, version control |
| Documentation | **Markdown / Notion / slides** | Brief, PRD, final presentation |

> ⚠️ **GAP:** Where will the demo run? Options: (a) local laptop during presentation, (b) Streamlit Community Cloud (free, public link). Decide by Day 10. Recommendation: build locally, deploy to Streamlit Cloud as a backup on Day 17.

### 4.3 AI Components (simple view)

| Component | What it does | Example |
|---|---|---|
| **Label** | Defines what "late" means | Delivered date > estimated delivery date |
| **Features** | Inputs the model learns from | Distance seller→customer, promised delivery days, seller's past late rate, product weight, freight cost, purchase month, seller handoff delay |
| **Baseline rules** | Simple business logic | Flag if seller shipped after deadline OR long-distance route OR seller's past late rate is high |
| **Model** | Learns patterns from history | XGBoost classifier → risk probability 0–1 |
| **Threshold** | Converts probability into an alert | Alert if risk > chosen cut-off |
| **SHAP** | Explains each prediction | "+18% risk: seller ships late often" |

### 4.4 Data Scope & Leakage Rules (Option B)

The Olist dataset has 9 CSV files. For prediction at carrier handoff, we need **5 core files + 1 helper**. Reviews and payments stay **out of the model**.

#### Which files we use

| File | Approx. rows | Verdict | What it gives us |
|---|---|---|---|
| `olist_orders_dataset` | 99,441 | ✅ **Required (core)** | Label + all timestamps: approval, carrier handoff, delivery, estimated delivery date |
| `olist_order_items_dataset` | 112,650 | ✅ **Required** | Seller and product per order, price, freight, and `shipping_limit_date` (seller's deadline to hand over to carrier) |
| `olist_sellers_dataset` | 3,095 | ✅ **Required** | Seller zip prefix, city, state (route start, seller track record) |
| `olist_customers_dataset` | 99,441 | ✅ **Required** | Customer zip prefix, city, state (route end) |
| `olist_products_dataset` | 32,951 | ✅ **Required** | Category, weight, length, height, width |
| `olist_geolocation_dataset` | large (many rows per zip) | 🟡 **Recommended** | Latitude/longitude per zip prefix to compute seller→customer distance |
| `product_category_name_translation` | 71 | 🟡 **Nice to have** | English category names for app and slides only |
| `olist_order_reviews_dataset` | 99,224 | ⛔ **Not a model input** | Written after delivery (leakage). Use **only for the business case** (late delivery vs review score) |
| `olist_order_payments_dataset` | 103,886 | ⚪ **Skip** | Payment type mostly affects approval time, already known at handoff. Low value for the time it costs |

#### How the tables connect

```mermaid
flowchart LR
    C["customers"] -->|customer_id| O["orders: label and timestamps"]
    O -->|order_id| I["order_items"]
    I -->|seller_id| S["sellers"]
    I -->|product_id| P["products"]
    C -.->|zip prefix| G["geolocation"]
    S -.->|zip prefix| G
    O -.->|order_id: business case only| R["reviews"]
```

#### Features to build

| Feature | Source tables | Why it matters |
|---|---|---|
| **Seller handoff delay** = carrier date − shipping limit date | orders + order_items | Seller shipped late: usually the strongest signal |
| **Remaining promised time** = estimated delivery − carrier date | orders | How much time the carrier has left |
| **Seller → customer distance** | geolocation + sellers + customers | Longer routes are late more often |
| **Same state vs different state; customer state** | sellers + customers | Remote regions carry higher risk |
| **Seller's past late rate** | orders + order_items | Repeat late sellers |
| **Total weight / volume, number of items, number of sellers** | products + order_items | Bulky and split orders are harder |
| **Freight value, order value** | order_items | Cost signal; also used for priority score in the app |
| **Purchase month / weekday** | orders | Seasonal peaks (e.g., Black Friday) |

#### Leakage and data-quality rules (agree before coding)

| # | Rule | Why |
|---|---|---|
| 1 | `order_delivered_customer_date` is used **only** to build the label | It is the future outcome |
| 2 | `order_status` is used **only** to filter (keep delivered orders), never as a feature | Final status reflects the outcome |
| 3 | Reviews are **never** a model input | Created after delivery |
| 4 | Seller past late rate uses **only orders delivered before** the current order's handoff | Otherwise the model sees the future |
| 5 | Late label compares **dates only** (estimated date has no time) | Same-day delivery must not count as late |
| 6 | **One row per order**: aggregate items (max seller delay, total weight, sum freight, number of sellers) | Some orders have several items and sellers |
| 7 | Keep delivered orders with carrier, delivery and estimate dates; drop impossible timestamps (e.g., carrier date before purchase) | Clean, trustworthy label |
| 8 | Geolocation: average to one point per zip prefix; fall back to state centre if missing | Table has many rows per zip |

> **Known data quirks:** some column names are misspelled in the source (`product_name_lenght`, `product_description_lenght`), so queries must use the exact names. The dataset is a sample of orders that received a review: note this **sampling bias** in the report's limitations.

> **Day 1–3 data scope:** load orders, order_items, sellers, customers, products, geolocation. Category translation for display. Reviews for the business case only. Skip payments.


---

## 5. 20-Day Roadmap

> Assumes **20 working days** in 4 phases of 5 days. ⚠️ GAP: confirm actual start date, presentation date, and any mid-point check-in with instructors.

### 5.1 Timeline

```mermaid
timeline
    title 20-Day Capstone Plan
    section Phase 1 - Discover and Plan
        Days 1-2 : Kickoff and decisions : Download data and explore
        Days 3-5 : Mini PRD and personas : Data cleaning and label : Baseline rules scored
    section Phase 2 - Build AI
        Days 6-8 : Feature engineering : Leakage review
        Days 9-10 : Model training : Baseline vs model comparison
    section Phase 3 - Product and Integration
        Days 11-13 : SHAP explanations : Threshold choice : App skeleton
        Days 14-15 : App connected to scored data : Feature freeze on Day 15
    section Phase 4 - Test and Present
        Days 16-17 : User testing with proxies : Fix and polish : Deploy backup
        Days 18-20 : Final report : Slides and demo script : Rehearsal and presentation
```

### 5.2 Phase Details and Checkpoints

| Phase | Days | Goals | Exit checkpoint (go / no-go) |
|---|---|---|---|
| **1. Discover & Plan** | 1–5 | Agree on scope, prediction moment, definitions; understand data; baseline working | ✅ Baseline F1 measured on test set; PRD signed off by both |
| **2. Build AI** | 6–10 | Features, model, fair comparison with baseline | ✅ Model beats baseline on F1 (or we understand why not) |
| **3. Product & Integration** | 11–15 | Explanations, threshold, working app | ✅ End-to-end demo works on one laptop; **feature freeze Day 15** |
| **4. Test & Present** | 16–20 | Validate with users, polish, document, present | ✅ Two full rehearsals under time limit |

**Buffer rule:** Days 16–17 also serve as a buffer. If Phase 3 slips, we cut Should-Have features, **not** testing or rehearsal.

---

## 6. Team Responsibilities

**Split logic:** Member A leads **Product & Evaluation**. Member B leads **Data, ML & App**. Each "lead" owns the outcome, but both contribute and review.

| Area | Member A: Product & Evaluation Lead | Member B: Data, ML & App Lead |
|---|---|---|
| **Problem & users** | ✅ Owner: personas, problem statement, PRD | Reviewer |
| **Data preparation** | Exploratory analysis, data quality notes | ✅ Owner: joins, cleaning, label, DuckDB setup |
| **Baseline** | ✅ Owner: design business rules | Implements rules in code |
| **Features** | Proposes business-driven features | ✅ Owner: feature pipeline, leakage checks |
| **Model** | Reviewer | ✅ Owner: training, tuning, model selection |
| **Evaluation** | ✅ Owner: metrics, threshold vs team capacity, fairness check | Produces metric outputs |
| **Explainability** | ✅ Owner: turns SHAP into plain-language reasons | ✅ Owner: SHAP implementation |
| **App (Streamlit)** | ✅ Owner: UX design, wireframes, wording | ✅ Owner: build and connect to data |
| **User testing** | ✅ Owner: test plan, run sessions, summarize | Joins sessions, fixes bugs |
| **Documentation** | ✅ Owner: final report, business case | ✅ Owner: README, technical section |
| **Presentation** | ✅ Owner: storyline, slides | ✅ Owner: live demo |

### Shared Responsibilities (both members)
- Day 1 kickoff decisions (see Section 9)
- Daily 15-minute stand-up (done / next / blocked)
- Code and document reviews (nothing merged without the other's check)
- Phase checkpoint reviews (Days 5, 10, 15)
- Final rehearsals (Days 19–20)

> ⚠️ **GAP:** Confirm each member's strengths (coding vs product/business). Swap A/B roles if needed. Workload should stay balanced.

---

## 7. Deliverables & Success Metrics

### 7.1 Final Deliverables

| # | Deliverable | Owner | Due |
|---|---|---|---|
| D1 | This project brief + mini PRD | A | Day 5 |
| D2 | Clean dataset + reproducible notebooks/scripts in GitHub | B | Day 10 |
| D3 | Evaluation report: baseline vs model, threshold choice, SHAP insights, fairness check | A | Day 18 |
| D4 | Working Streamlit Control Tower demo | B | Day 15 (freeze), Day 17 (polished) |
| D5 | User testing summary (2–3 proxy users) | A | Day 17 |
| D6 | Final presentation + demo script | Both | Day 19 |
| D7 | README with setup instructions | B | Day 18 |

> ⚠️ **GAP:** Confirm required deliverable formats from the course (report length, slide count, video recording, code submission).

### 7.2 KPIs (proposed targets — confirm at kickoff)

| # | KPI | How measured | Proposed target |
|---|---|---|---|
| 1 | **Model improvement over baseline** | F1-score on late orders, same test set | Model F1 higher than baseline F1 (target: clear, meaningful gain; exact value set after Day 5 baseline) |
| 2 | **Late orders caught at team capacity** | Recall when the team reviews only the top N orders per day | Higher than baseline at the same N |
| 3 | **Alert usefulness** | Precision of alerts: share of flagged orders that were really late | Higher than baseline at the same N |
| 4 | **User understanding** | Proxy users correctly explain why an order was flagged, using the app | ≥ 2 of 3 testers succeed without help |
| 5 | **On-time delivery of the project** | All Must-Haves working by feature freeze | 100% of M1–M8 by Day 15 |

> **Why not accuracy?** With ~92% on-time orders, a model that always says "on time" scores ~92% accuracy but catches zero late orders. We report Precision, Recall and F1 for the **late** class.

---

## 8. Risks & Mitigations

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | **Data leakage**: using information not available at prediction time → fake-good results | High | High | Fix prediction moment on Day 1; feature checklist reviewed by both on Day 8 |
| R2 | **Class imbalance** (~8% late): model ignores late orders | High | Medium | Use class weights; evaluate with F1/Recall, not accuracy; tune threshold |
| R3 | **Model barely beats baseline** | Medium | Medium | Still valid result: report honestly, explain why; focus on explainability and UX value |
| R4 | **Scope creep** (extra features, real-time, emails) | High | High | MoSCoW list is the contract; feature freeze Day 15; new ideas go to "Future" |
| R5 | **Messy joins** (multiple items/sellers per order, missing dates) | Medium | Medium | Define one row = one order on Day 3; drop undelivered/cancelled orders; document choices |
| R6 | **No real users to test with** | High | Medium | Recruit 2–3 proxy users by Day 10; use simple task-based tests |
| R7 | **One team member unavailable** (illness, workload) | Medium | High | Shared GitHub, daily stand-up, both able to run the demo |
| R8 | **Demo fails live** | Low | High | Pre-scored data (no live training); deployed backup link; recorded demo video |
| R9 | **Old data (2016–2018)** questions realism | Medium | Low | State it openly; position as proof of concept; explain how live data would plug in |

---

## 9. Open Gaps & Day-1 Decisions

### Decisions to make at kickoff

| # | Decision | Recommendation |
|---|---|---|
| 1 | Prediction moment (approval vs carrier handoff) | ✅ **Decided: carrier handoff (Option B)** |
| 2 | Definition of "late" | Delivered date > estimated delivery date (any delay) |
| 3 | Unit of prediction | One row per order (combine multi-item / multi-seller orders) |
| 4 | Model choice | Start with XGBoost; Random Forest as comparison if time allows |
| 5 | Team capacity assumption for "top N" | Pick a simple number (e.g., N per day) and state it as an assumption |
| 6 | Role allocation (A vs B) | Based on each member's strengths |

### Information we do not have yet (⚠️ GAPS)

- Team member names, strengths, and weekly availability
- Exact start date, presentation date, and whether 20 days = calendar or working days
- Course grading criteria and required deliverable formats
- Presentation length and whether a live demo is allowed
- Access to proxy users for testing
- Hosting decision for the demo (local vs Streamlit Cloud)
- Cost assumptions for business value (cost of a late order, cost of one intervention) — needed for the ROI slide; if unknown, we will use clearly labeled assumptions

---

## 10. Summary for the Kickoff

| Question | Answer |
|---|---|
| **What are we building?** | A control tower that predicts, explains, and ranks orders at risk of late delivery |
| **Why does it matter?** | Late deliveries hurt reviews and cost money; teams need to act early on the right orders |
| **How does it work?** | Historical data → rules baseline + ML model → SHAP explanations → ranked list in Streamlit |
| **What must we build?** | M1–M8: data, baseline, model, comparison, explanations, ranked list, order detail, simulated "today" view |
| **Who does what?** | A: product, evaluation, UX, story. B: data, ML, app. Both: decisions, reviews, demo |
| **How do we finish in 20 days?** | 4 phases, 3 checkpoints, feature freeze on Day 15, buffer kept for testing and rehearsal |
