# AIPM Capstone Requirements

During the final **four weeks** of the AI Project Management Bootcamp, you will
work full time in a team to develop an original AI or data product. The
capstone brings together product discovery, user understanding, feasibility,
scoping, prioritisation, prototyping, data thinking, iteration, and stakeholder
communication.

Your product must include at least **one meaningful data-powered feature**. The
goal is depth, evidence, and a coherent product decision, not a large collection
of shallow features.

## From Discovery Week to the Capstone

Discovery Week gives your team the starting evidence and decisions for the
capstone. Reuse the artifacts when they remain valid, but do not treat them as
fixed requirements. New research, data constraints, technical evidence, or
stakeholder feedback may require you to revise the opportunity, scope,
prototype, or roadmap.

```mermaid
flowchart LR
    subgraph Discovery["<b>Discovery Week</b>"]
        Problem[Problem and users]
        Evidence[Research and evidence]
        Direction[Product direction]
        Problem --> Evidence --> Direction
    end
    subgraph Build["<b>Capstone Development</b>"]
        Feasibility[Data, model and<br/>safety feasibility]
        Baseline[Baseline data feature]
        Improvement[Evaluated improvement]
        Feasibility --> Baseline --> Improvement
    end
    subgraph Decide["<b>Product Decision</b>"]
        Demo[Demoable product]
        Recommendation[Recommendation and<br/>next steps]
        Demo --> Recommendation
    end
    Direction --> Feasibility
    Improvement --> Demo
```

## Capstone at a Glance

Your team must:

- identify and frame a user or business problem;
- analyse lightweight user research that is provided or gathered;
- assess data, model, ethical, and safety feasibility;
- scope and prioritise a coherent product;
- build one deep data-powered feature through two iterations;
- create a minimal interface that demonstrates the feature;
- document the work in a GitHub repository; and
- present the product in a 12-15 minute final presentation.

## Required Deliverables

### 1. Problem Definition and Value Proposition

Write a concise document covering:

- target users and their core problem;
- the context and impact of the problem; and
- a clear value proposition.

One page is sufficient when the reasoning is specific and supported.

### 2. Feasibility Analysis

Prepare a concise assessment of:

- **data feasibility:** availability, access, quality, representativeness, and
  important gaps;
- **model feasibility:** whether ML or an LLM is appropriate, whether a usable
  signal exists, and what baseline can test it; and
- **ethical and safety feasibility:** risks such as bias, privacy, harmful
  errors, hallucinations, misuse, or lack of human oversight.

Keep the main analysis to one or two pages. Link to supporting evidence where
needed.

### 3. Product Scope and Roadmap

Create a lightweight planning package containing:

- two or three measurable goals;
- three to five evidence-backed opportunities;
- three to five initiatives mapped to a Now-Next-Later roadmap; and
- explicit assumptions, constraints, exclusions, and dependencies.

The roadmap should communicate confidence and sequencing rather than create
false precision.

### 4. One Data-Powered Feature

Develop one meaningful feature using real data from a small dataset, API, or
another credible source. Show two iterations:

1. a **baseline**, such as a simple model, rule-based approach, lookup, or
   minimal RAG pipeline; and
2. an **improved version** based on evaluation, better logic, improved data, or
   another justified refinement.

Use the same evaluation cases where possible so the effect of the improvement
can be explained honestly.

### 5. Minimal Data Backend

Build only the data infrastructure needed to support the feature. Depending on
the product, this might be:

- a cleaned CSV file or SQL table;
- an embedding store;
- a simple lookup or retrieval pipeline; or
- a reproducible preprocessing script.

The backend should be understandable, reproducible, and sufficient for the
demonstration. It does not need to imitate a production platform.

### 6. Demoable Interface

Create a simple interface that lets someone experience the central feature.
Appropriate formats include:

- Streamlit;
- a simple web interface;
- an interactive Figma prototype; or
- a notebook-based interface simulation.

Visual polish is secondary to a clear end-to-end journey and honest labelling
of simulated behaviour.

### 7. GitHub Repository

Keep the project evidence and implementation together. The repository must
include:

- the prototype or interface;
- data preparation scripts;
- relevant notebooks;
- a README with setup and usage instructions; and
- the final presentation slides.

Do not commit credentials, personal data, generated caches, or data that the
team is not authorised to share.

### 8. Final Presentation

Prepare a 12-15 minute presentation covering:

- the problem and target users;
- discovery and feasibility evidence;
- the selected scope and roadmap;
- a demonstration of the data-powered feature;
- the baseline, improvement, and evaluation results;
- important limitations and risks; and
- the recommendation, learning, and next steps.

## Capstone Workflow

Use the following sequence as a decision process rather than a rigid handoff:

1. **Define the project.** Clarify stakeholder needs, the user problem, context,
   value, and success criteria.
2. **Reverse-scope the product.** Work backwards from desired outcome to user
   behaviour, product behaviour, data or AI need, and data requirements.
3. **Investigate users.** Analyse supplied research or conduct focused research
   to refine the problem and expose weak assumptions.
4. **Assess feasibility.** Evaluate data, model, operational, ethical, and safety
   constraints before committing to implementation.
5. **Discover the data.** Find, inspect, and prepare the dataset or API needed by
   the core feature.
6. **Build the minimal backend.** Create the smallest reliable storage or
   processing path needed for the prototype.
7. **Develop the data feature.** Build the baseline, evaluate it, improve it, and
   integrate the selected version into the interface.
8. **Complete the prototype.** Demonstrate the intended user experience,
   important failure states, and the limits of the implementation.
9. **Make and communicate the decision.** Present the evidence, demonstration,
   roadmap, risks, and recommendation.

Learning should move in both directions. A failed baseline may change the
feasibility assessment, and a user test may change the feature or data
requirements.

## Team Roles and Weekly PM Rotation

Rotate the PM role every week so that team members practise structuring work,
prioritising decisions, surfacing risks, and communicating with stakeholders.

The PM for the week is responsible for:

- keeping the project board in Trello, Notion, Jira, Miro, or another agreed
  tool up to date;
- preparing and delivering a concise status update;
- facilitating team alignment and decision-making;
- identifying risks early and proposing mitigation;
- representing the current plan and its rationale clearly; and
- recording follow-ups, owners, and unresolved questions.

The PM coordinates the work but does not make every decision or perform every
task alone.

## Weekly PM Check-In

Each weekly check-in should take approximately five to seven minutes and use
the current project board as its source.

### 1. Status: What We Did

Explain:

- what was completed;
- what is in progress;
- what the team learned; and
- whether priorities or scope changed.

### 2. Risks and Blockers: What Is in the Way

Identify important concerns such as:

- data access or quality problems;
- technical uncertainty;
- ambiguous requirements or missing decisions;
- dependencies, conflicts, or capacity constraints; and
- ethical, privacy, or safety risks.

State what is needed to unblock each material issue and who owns the next step.
Do not wait for the scheduled check-in to ask for help when a blocker appears.

### 3. Plan: What Comes Next

Present:

- what the team intends to deliver next;
- why those tasks matter;
- important dependencies and sequencing;
- assumptions on which the plan relies; and
- risks that remain unresolved.

## Midpoint Stakeholder Presentation

After the second week, deliver a mandatory 12-15 minute stakeholder-style
presentation. It should represent approximately half of the eventual final
presentation: the final version will deepen the evidence, add the evaluated
feature, and refine the recommendation.

The midpoint presentation should answer:

1. What is the product objective?
2. What problem are you solving, and for whom?
3. What has discovery, feasibility analysis, and scoping established so far?
4. What data is available, how will it be used, and what limitations exist?
5. What is the planned core data-powered feature and its baseline?
6. What early prototype, interaction flow, or technical experiment can you
   show?
7. What does the current Now-Next-Later roadmap communicate?
8. What are the immediate priorities, dependencies, risks, and requests for
   help?

An early mock-up, Figma wireframe, Streamlit screen, interaction flow, or simple
baseline is sufficient. The purpose is to show evidence of progress and expose
decisions that need stakeholder input, not to pretend that the product is
finished.

## Optional Deliverables

Optional work is not required for completion. Select it only when it strengthens
the core product or addresses an observed limitation:

- an additional data-powered feature;
- an A/B test plan;
- deployment through Streamlit Community Cloud or an API;
- an additional UX testing session;
- competitive analysis;
- a model-evaluation dashboard;
- a monitoring concept;
- an expanded product requirements document;
- cost or business-case estimates;
- architecture diagrams;
- more advanced modelling;
- a backlog or story map;
- a persona definition; or
- a user journey map.

Quality and evidence for the core feature take priority over the number of
deliverables.

## Completion and Certificates

- All required deliverables must be completed to receive the **AIPM
  Certificate**.
- A team missing required components may receive a certificate of attendance
  instead.
