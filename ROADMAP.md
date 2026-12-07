# 🗺️ Roadmap

The plan goes **bottom-up**: first the math and tools, then classic ML built from scratch, then deep learning, then modern AI (transformers and LLMs). Each phase ends with projects.

The week numbers are rough guides, not deadlines. Understanding matters more than speed.

---

## Phase 1: Foundations (≈ weeks 1–6)
*Goal: be fluent with the math and tools that every AI model is made of.*

| # | Lesson | Key idea |
|---|---|---|
| 01 | Vectors & NumPy | Everything in AI is a vector; the dot product measures similarity |
| 02 | Matrices | A matrix transforms vectors; `W @ x` is the core of a neural network |
| 03 | Derivatives & gradients | How a function changes, and how to "walk downhill" |
| 04 | Gradient descent | The algorithm behind almost all model training |
| 05 | Probability basics | Uncertainty, distributions, Bayes' rule |
| 06 | Statistics | Mean, variance, correlation, sampling |
| 07 | pandas & matplotlib | Loading, cleaning and visualizing real data |

🏗️ **Project 1:** Explore a real dataset end-to-end: clean it, visualize it, find 3 interesting insights.

## Phase 2: Classic Machine Learning (≈ weeks 7–14)
*Goal: understand what "learning from data" really means by building the algorithms yourself.*

- Linear regression from scratch (with gradient descent)
- Train / validation / test splits, overfitting, regularization
- Logistic regression & classification metrics (accuracy, precision, recall)
- k-Nearest Neighbors
- Decision trees & random forests
- k-Means clustering
- scikit-learn: doing it all in a few lines (now that you know what's inside)

🏗️ **Project 2:** House price predictor. 🏗️ **Project 3:** Spam / sentiment classifier.

## Phase 3: Deep Learning (≈ weeks 15–24)
*Goal: build a neural network from nothing, then use PyTorch like a pro.*

- A neuron, a layer, a network: forward pass by hand
- Backpropagation: build a tiny autograd engine from scratch
- PyTorch fundamentals: tensors, autograd, training loops
- Training tricks: initialization, normalization, dropout, optimizers (SGD, Adam)
- Convolutional neural networks (CNNs) for images

🏗️ **Project 4:** Handwritten digit recognizer. 🏗️ **Project 5:** Your own image classifier.

## Phase 4: Modern AI (≈ week 25+)
*Goal: understand how ChatGPT- and Claude-style models work, and build with them.*

- Tokenization & embeddings
- Sequence models → attention → the Transformer
- Build a tiny character-level GPT from scratch
- Using LLM APIs, prompting, and evaluation
- Retrieval (RAG) and AI agents

🏗️ **Project 6:** Tiny GPT that writes text in a style you choose. 🏗️ **Project 7:** A semantic search / Q&A app over your own notes.

## 🏆 Competition Track: BINUS ORCA Competitive Modelling Team
*Runs **in parallel** with the phases above, starting around Lesson 07 (pandas). Goal: turn theory into results on a leaderboard.*

Competitions reward a different set of skills than lectures do. This track builds them step by step:

| Stage | When | Focus |
|---|---|---|
| C1: The workflow | after Lesson 07 | Kaggle setup, notebooks, submitting to the *Titanic* getting-started competition, reading other people's notebooks |
| C2: Validation | Phase 2 start | Train/validation splits, **cross-validation**, avoiding data leakage. The #1 reason good-looking models fail on the private leaderboard |
| C3: Tabular power tools | mid Phase 2 | Feature engineering, **gradient boosting (XGBoost / LightGBM / CatBoost)**, handling missing values & categories, hyperparameter tuning |
| C4: Ensembling | end Phase 2 | Blending & stacking models, experiment tracking (keep a log of every run!) |
| C5: Deep learning comps | Phase 3 | Transfer learning with pretrained models for image & text tasks |
| C6: Modern tasks | Phase 4 | Fine-tuning transformers, LLM-based tasks |

**Habits that win competitions:**
- Build a simple **baseline first**, then improve one thing at a time
- Trust your **cross-validation score** more than the public leaderboard
- Log every experiment: what you changed and what score you got
- After every competition, read the top solutions and write up what you learned in `competitions/`

🏗️ **Projects:** Kaggle *Titanic* → *House Prices* → one live Kaggle competition per phase.

## 🔁 Ongoing, alongside everything
- **Git & GitHub habits:** small, frequent commits with clear messages
- **Algorithms & data structures:** these will come up in your degree and interviews anyway
- **AI ethics & safety:** bias, fairness, and how AI can go wrong
- **Reading:** one blog post or paper summary per week, written up in your own words

---

## 📅 How a study day works

**Short day (30–60 min):**
1. Read one section of the current lesson (15–25 min)
2. Do 1–2 exercises (15–30 min)
3. Write 3 lines in `LOG.md` and commit + push (5 min)

**Long day (2+ hours):**
- Finish a full lesson, or
- Work on the current project, or
- Do the "🚀 Stretch" challenges at the end of a lesson

**Golden rule:** a short day still counts. Committing 30 minutes of real work beats skipping a day waiting for a free afternoon.

## 📚 Great free resources to pair with this
- **3Blue1Brown** — *Essence of Linear Algebra* and *Neural Networks* (YouTube): the best visual intuition there is
- **StatQuest** (YouTube) — stats & ML concepts explained simply
- **Andrej Karpathy** — *Neural Networks: Zero to Hero* (YouTube): for Phases 3–4
- **Mathematics for Machine Learning** — Deisenroth, Faisal & Ong (free PDF)
- **fast.ai** — *Practical Deep Learning for Coders*
