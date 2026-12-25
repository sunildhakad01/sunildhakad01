### Sunil Dhakad

AI/ML engineer. I build intelligent systems — and the evidence that they work.

B.Tech, Artificial Intelligence & Data Science, MITS-DU Gwalior · Co-founder, MediVault Technologies

I care about the parts of AI work that don't show up in a demo: retrieval that is measured against a golden set, access
control that is enforced in the database, and evaluations that are allowed to fail.

---

#### Selected work

**[MediVault](https://github.com/sunildhakad01/MediVault-AI-Integrated-health)** — patient-controlled health records with a clinical AI assistant  
Express 5 · Next.js 15 · PostgreSQL 17 (row-level security) · Valkey · BullMQ · RAG  
Record-level consent, a hash-chained access audit, and AI-Vaidya: a retrieval service that only answers requests the API
signs, de-identifies text before any model provider, and is scored against a golden retrieval set. 112 test files, E2E, load and
soak tests. Validated on synthetic data; not production-ready, and the repo says so.

**[Seva Setu, agent-ready](https://github.com/sunildhakad01/sewasetu-assistant)** — AI assistants on a government pension portal, through MCP · [Live demo](https://35-224-187-195.sslip.io/)  
Python · Flask · MCP (streamable HTTP) · OAuth · PostgreSQL · Docker · Caddy  
Two MCP servers (citizen, block officer) that sign in through the portal's own OAuth and have no database access of their
own. A persona-driven eval suite passes 31/31 scenarios and 159/159 checks against the live deployment.

**[Image captioning](https://github.com/sunildhakad01/Automatic_image_captioning_project_CNN_LSTM)** — DenseNet201 encoder, BiLSTM decoder  
PyTorch · CUDA · Streamlit  
Trained on Flickr8k + Flickr30k (31,783 images); greedy and beam-search decoding; BLEU-1…4 evaluation.

**[SentiNel](https://github.com/sunildhakad01/SentiNel)** — fraud detection that adapts when fraud patterns change · [Live demo](https://sunildhakad01.github.io/SentiNel/)  
Python · XGBoost · River · FastAPI · React · Pyodide  
Online learning, drift detection on delayed labels, and retrained models that must beat the current one to replace it. After
sudden drift, PR-AUC is 0.434 against 0.093 for a frozen model. Payments and costs are simulated; with recurring drift it cost
7% more than the frozen model, and the repo says so.

**[EpiSense](https://github.com/sunildhakad01/EpiSense)** — monthly dengue forecasts for Kerala's 14 districts · [Live demo](https://sunildhakad01-episense-app-q7mhup.streamlit.app/)  
Python · XGBoost · pandas · Streamlit  
24% lower RMSE than a "same as last month" baseline over 336 walk-forward forecasts (2024–2025). The gain comes from 2024; in
2025 the baseline was slightly ahead, and the repo says so.

**[Dhakad Pro Trading](https://github.com/sunildhakad01/Dhakad-trading)** — options analytics for NSE/BSE  
Python · FastAPI · SQLite · Kotak NEO API  
Indicator, option-chain and breadth modules vote into one confluence signal; a walk-forward backtester reports
cost-adjusted, out-of-sample statistics only. Order placement is hard-disabled by default.

**[Somato3D](https://github.com/sunildhakad01/Somato3D)** — browser-based 3D anatomy atlas · [Live demo](https://sunildhakad01.github.io/Somato3D/)  
JavaScript · Three.js · WebGL 2 · Vite  
2,500+ named structures from the Z-Anatomy / BodyParts3D models, seven toggleable layers, cross-section slicing, and 876
exercises mapped to the muscles they recruit.

**[StockGyan](https://github.com/sunildhakad01/StockGyan--Stock-price-prediction-using-ML)** — stock dashboard, interface prototype · [Live demo](https://sunildhakad01.github.io/StockGyan--Stock-price-prediction-using-ML/)  
React · TypeScript · Tailwind CSS · Vite  
Interactive price charts and multi-horizon forecast panels. Prices and forecasts are currently simulated, not model output.

---

#### Working across

**AI & ML** — PyTorch, XGBoost, online learning, drift detection, time-series forecasting, model evaluation (BLEU, recall@k, MRR, held-out sensitivity)  
**Retrieval & agents** — RAG (hybrid retrieval, reranking, RAPTOR), embeddings, MCP servers, tool use, text-to-SQL guards  
**Backend** — Node.js/TypeScript (Express), Python (Flask, FastAPI), REST API design, auth, queues  
**Data** — PostgreSQL (RLS, migrations, triggers), SQL, Prisma, Valkey/Redis  
**Infrastructure** — Docker Compose, Caddy, GitHub Actions, Prometheus/Grafana, Playwright, k6

---

#### Research

- **AI-Based Fault Detection and Feature Selection for Reliable Operation of PV-Based Industrial Microgrids**  
  R. Rangawat, A. A. Ansari, **S. Dhakad**, N. Tolia · *IEEE SEFET 2026* · [doi:10.1109/SEFET69291.2026.11687182](https://doi.org/10.1109/SEFET69291.2026.11687182)
- **Resilient IoT V2G Architecture with Degradation-Aware Scheduling and Intermittent Connectivity Support**  
  A. A. Ansari, R. Rangawat, **S. Dhakad** · *IEEE RESEM 2026* · [doi:10.1109/RESEM70152.2026.11721690](https://doi.org/10.1109/RESEM70152.2026.11721690)

---

[Portfolio](https://sunildhakad01.github.io) · [Google Scholar](https://scholar.google.com/citations?user=pIGQTKoAAAAJ) · [ORCID](https://orcid.org/0009-0001-5793-9348) · [LinkedIn](https://www.linkedin.com/in/sunil-dhakad) · [sunildhak3394@gmail.com](mailto:sunildhak3394@gmail.com)
