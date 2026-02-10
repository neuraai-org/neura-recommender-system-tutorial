# Phase 1 — Problem framing + data schema

## Build plan
**Milestone 1: Product framing**  
**Acceptance criteria:**
- Clear objectives and trade-offs are documented.
- Surfaces and target behaviors are listed.
- Constraints and guardrails are explicit.

**Milestone 2: Feedback taxonomy**  
**Acceptance criteria:**
- Explicit and implicit signals defined.
- Positives/negatives and confidence rules stated.
- Biases and mitigation plan listed.

**Milestone 3: Schema draft**  
**Acceptance criteria:**
- Entity tables (users/items/context) defined.
- Event table defined with keys/time.
- Labels and feature provenance documented.

---

## 1) Concepts → intuition → math

### Why it matters
A recommender that optimizes the wrong objective will look “good” in offline metrics but underperform in business outcomes. Framing defines which signals are reliable, which are biased, and what the system is allowed to do.

### Objectives and trade-offs (examples)
- **CTR vs conversion:** click-heavy models can hurt revenue.
- **Short-term vs long-term value:** watch time can reduce retention.
- **Relevance vs diversity:** over-personalization reduces discovery.

### Formalizing the objective
Given a user $u$, item $i$, and context $c$, we model a score $s(u,i,c)$ and optimize a weighted utility:

$$
\max_{\theta} \; \mathbb{E}[w_1 \cdot \text{CTR} + w_2 \cdot \text{CVR} + w_3 \cdot \text{Retention} - w_4 \cdot \text{Risk}]
$$

**Production note:** treat weights as configuration with versioned changes and experiment logs.

---

## 2) Data and feedback signals

### Why it matters
Most real-world interactions are implicit and biased by exposure. You must define a feedback taxonomy and correct for position and selection bias.

### Event taxonomy
- **Impression:** item shown to user.
- **Click:** user engages with item.
- **Dwell:** time spent (continuous).
- **Add-to-cart / Purchase:** strong positive.
- **Skip / Dismiss:** soft negative.

### Confidence weighting (example)
- Purchase: 5.0
- Add-to-cart: 3.0
- Click: 1.0
- Impression w/ no click: 0.1 (weak negative)

### Biases to address
- Exposure/selection bias
- Position bias
- Popularity bias

**Production note:** store exposure events and slot position.

---

## 3) Data schema design

### Entities
**users**
- user_id (string)
- region (string)
- device (string)
- created_at (timestamp)

**items**
- item_id (string)
- category (string)
- creator_id (string)
- created_at (timestamp)

**context**
- context_id (string)
- surface (string)
- request_time (timestamp)
- device (string)

### Events
**events**
- event_id (string)
- user_id (string)
- item_id (string)
- context_id (string)
- event_type (string)
- position (int)
- event_time (timestamp)
- value (float)
- source (string)

### Labels (derived)
**labels**
- user_id, item_id, context_id
- label_time
- y_click, y_purchase, y_dwell
- weight

---

## 4) Implementation steps (Phase 1)
1) Implement a small synthetic dataset with the schema above.
2) Generate event logs with impressions and clicks.
3) Validate constraints (no missing keys, valid timestamps).

---

## 5) Evaluation criteria
- Schema completeness and consistency.
- Clear mapping from business goal → objective.
- Bias mitigation plan included.

---

## 6) Production checklist
- [ ] Objectives and guardrails are versioned.
- [ ] Event taxonomy documented and enforced.
- [ ] Exposure logging enabled.
- [ ] Data retention and privacy constraints defined.

---

## Phase 1 summary
You defined objectives, surfaces, feedback signals, and a production-ready schema draft.

### Pitfalls
- Over-optimizing CTR without guardrails.
- Ignoring position bias.
- Missing exposure logs.

### Interview-style questions
1) How would you detect selection bias in logs?
2) Why can CTR hurt retention?
3) What is the minimum logging needed for counterfactual evaluation?

### Next-step tasks
- Build data prep + baseline models (Phase 2).
- Add a temporal split and offline evaluation metrics.

