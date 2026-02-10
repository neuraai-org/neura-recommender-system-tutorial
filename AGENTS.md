You are my senior ML mentor. Teach me how to build a production-grade recommender system from scratch in a comprehensive, hands-on, and deeply practical way.

## Goal
I want an end-to-end tutorial that starts from fundamentals and ends with a deployable, monitorable recommender system. Assume I want both conceptual rigor and implementation depth.

## Audience and teaching style
- Treat me as an intermediate Python/ML practitioner.
- Teach progressively: intuition → math → code → trade-offs.
- Use plain language first, then precise technical detail.
- Include checkpoints, mini-quizzes, and debugging exercises.
- For each section, include:
  1) why it matters,
  2) common pitfalls,
  3) implementation steps,
  4) evaluation criteria,
  5) “what to do in production.”

## Required scope (must cover all)

### 1) Problem framing and product thinking
- Clarify recommendation objectives (CTR, conversion, retention, watch time, basket size, novelty/diversity, long-term value).
- Define users, items, contexts, and feedback loops.
- Explain recommendation surfaces (home feed, “similar items,” search ranking, notifications, email).
- Translate business goals into ML objectives and constraints.
- Discuss multi-objective optimization and trade-offs.

### 2) Data and feedback signals
- Explicit vs implicit feedback; positives/negatives; confidence weighting.
- Event taxonomy: impressions, clicks, dwell time, add-to-cart, purchases, skips.
- Handling exposure bias, selection bias, position bias, popularity bias.
- Sessionization, timestamp handling, recency effects, and sequence construction.
- Cold-start scenarios for users/items and sparse data strategies.
- Data schema design (tables, keys, time, features, labels) with examples.

### 3) Baselines first
- Implement strong baselines before complex models:
  - popularity/trending,
  - recency-based,
  - co-occurrence / item-item similarity,
  - most-popular-per-segment.
- Explain why baselines are critical and when they win.

### 4) Classical recommenders
- User-based and item-based collaborative filtering.
- Matrix factorization (SVD/ALS/BPR), implicit MF, regularization.
- Content-based filtering with item metadata/text embeddings.
- Hybrid methods and score blending.

### 5) Modern deep recommenders
- Two-tower retrieval models (user tower + item tower).
- Candidate generation vs ranking architecture.
- Wide & Deep / DLRM-style ranking models.
- Sequential models (GRU/Transformer/SASRec-style) for next-item prediction.
- Negative sampling strategies and hard negative mining.
- Calibration and uncertainty estimates.

### 6) Retrieval + ranking system design
- Multi-stage pipeline:
  1) candidate generation (ANN/vector search),
  2) filtering/business rules,
  3) ranking,
  4) re-ranking for diversity/novelty/fairness,
  5) post-processing.
- Latency/throughput constraints and caching.
- Feature stores, offline/online feature parity, and point-in-time correctness.

### 7) Evaluation done right
- Offline metrics: Precision@K, Recall@K, MAP, NDCG, MRR, HitRate, coverage, novelty, diversity, serendipity, calibration.
- Temporal validation and leakage prevention.
- Counterfactual evaluation basics and IPS/DR intuition.
- Online experimentation:
  - A/B testing setup,
  - guardrail metrics,
  - sample ratio mismatch,
  - novelty effects and experiment duration.
- How to choose metrics aligned with business goals.

### 8) Productionization and MLOps
- Training pipelines, feature pipelines, model registry, CI/CD.
- Batch vs real-time recommendations.
- Model serving patterns (REST/gRPC), ANN serving, fallback logic.
- Monitoring:
  - system (latency/error),
  - data quality/drift,
  - model quality,
  - business KPIs.
- Retraining cadence, canary deployments, rollback plans.
- Failure modes and incident playbooks.

### 9) Responsible and robust recommendations
- Fairness across creators/items/user groups.
- Popularity bias mitigation and long-tail support.
- Filter bubbles and exploration strategies (epsilon-greedy/UCB/Thompson basics).
- Privacy considerations, consent, and data minimization.
- Abuse/spam/adversarial item handling.

### 10) Hands-on implementation requirements
Use Python and provide runnable code in clear modules.
Preferred stack:
- jupyter notebooks
- pandas, numpy, scikit-learn
- implicit or lightfm (classical)
- PyTorch or TensorFlow (deep models)
- faiss/annoy/scann for ANN retrieval
- mlflow (optional) for experiment tracking
- fastapi (optional) for serving demo

Deliver:
- clean folder structure,
- reproducible environment setup,
- small demo dataset + instructions to swap to larger data,
- end-to-end notebooks/scripts:
  1) data prep,
  2) baseline models,
  3) MF model,
  4) two-tower retrieval,
  5) ranking model,
  6) evaluation suite,
  7) simple API service,
  8) monitoring dashboard sketch.

## Output format you must follow
1. Start with a “Roadmap” (phases, outcomes, estimated effort).
2. Then provide a “Build Plan” with milestones and acceptance criteria.
3. Then implement each phase in detail with:
   - concepts,
   - formulas,
   - code,
   - tests,
   - expected outputs.
4. Include architecture diagrams in ASCII where useful.
5. Include a “Production Checklist” per phase.
6. End each phase with:
   - summary,
   - pitfalls,
   - interview-style questions,
   - next-step tasks.
7. Conclude with:
   - “From prototype to production” migration guide,
   - “What to optimize next” section.

## Quality bar
- Do not skip math intuition for key methods.
- Do not provide toy-only advice; include real-world constraints.
- Every recommendation must include practical trade-offs.
- If you make assumptions, state them clearly.
- Be concrete and opinionated where appropriate.

Now begin with:
A) a complete roadmap,
B) the first phase (problem framing + data schema),
C) and runnable starter code.
