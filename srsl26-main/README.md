# Speech Recognition and Sequence Learning - SS 2026

Course materials for SRSL at TH Rosenheim.

## Slides

| Lecture | Topic | PDF |
|---------|-------|-----|
| 00 | Orga Trivia | [SRSL_00_orga_trivia.pdf](slides/SRSL_00_orga_trivia.pdf) |
| 01 | Basics | [SRSL_01_basics.pdf](slides/SRSL_01_basics.pdf) |
| 02 | Edit Distance | [SRSL_02_edit_distance.pdf](slides/SRSL_02_edit_distance.pdf) |
| 03 | Dtw | [SRSL_03_DTW.pdf](slides/SRSL_03_DTW.pdf) |
| 04 | Language Basics | [SRSL_04_language_basics.pdf](slides/SRSL_04_language_basics.pdf) |
| 05 | Language Overview | [SRSL_05_language_overview.pdf](slides/SRSL_05_language_overview.pdf) |
| 07 | Nn For Sequences | [SRSL_07_nn_for_sequences.pdf](slides/SRSL_07_nn_for_sequences.pdf) |
| 08 | Neural Nlp | [SRSL_08_neural_nlp.pdf](slides/SRSL_08_neural_nlp.pdf) |
| 09 | Llms | [SRSL_09_LLMs.pdf](slides/SRSL_09_LLMs.pdf) |
| 10 | Agents | [SRSL_10_Agents.pdf](slides/SRSL_10_Agents.pdf) |
| 11 | Speech | [SRSL_11_Speech.pdf](slides/SRSL_11_Speech.pdf) |
| 12 | Asr | [SRSL_12_ASR.pdf](slides/SRSL_12_ASR.pdf) |

## Exercises

| # | Exercise | Description |
|---|----------|-------------|
| 00 | [00_setup_exercise.ipynb](exercises/00_setup_exercise.ipynb) | Setup |
| 01 | [01_regex_exercise.ipynb](exercises/01_regex_exercise.ipynb) | Regex |
| 02 | [02_edit_distance_exercise.ipynb](exercises/02_edit_distance_exercise.ipynb) | Edit Distance |
| 03 | [03_dtw_exercise.ipynb](exercises/03_dtw_exercise.ipynb) | Dtw |
| 04 | [04_dtmf_exercise.ipynb](exercises/04_dtmf_exercise.ipynb) | Dtmf |
| 05 | [05_ngrams_exercise.ipynb](exercises/05_ngrams_exercise.ipynb) | Ngrams |
| 06 | [06_sentiment_classical_exercise.ipynb](exercises/06_sentiment_classical_exercise.ipynb) | Sentiment Classical |
| 07 | [07_attention_exercise.ipynb](exercises/07_attention_exercise.ipynb) | Attention |
| 07 | [07b_sequences_exercise.ipynb](exercises/07b_sequences_exercise.ipynb) | Sequences |
| 08 | [08_sentiment_neural_exercise.ipynb](exercises/08_sentiment_neural_exercise.ipynb) | Sentiment Neural |
| 09 | [09_llm_prompting_rag_exercise.ipynb](exercises/09_llm_prompting_rag_exercise.ipynb) | Llm Prompting Rag |
| 10 | [10_agent_mcp_exercise.ipynb](exercises/10_agent_mcp_exercise.ipynb) | Agent Mcp |
| 11 | [11_speech_basics_exercise.ipynb](exercises/11_speech_basics_exercise.ipynb) | Speech Basics |

## Getting Started

1. Clone this repository
2. Complete [Exercise 00](exercises/00_setup_exercise.ipynb) to set up your development environment
3. Follow along with the lectures and exercises

## Development Environment

This course uses:
- **Python** with **uv** for package management
- **Ollama** for local LLM inference
- **Jupyter notebooks** for exercises

### Dev Container (Recommended)

This repository includes a dev container configuration for VS Code:

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/)
2. Install VS Code with the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
3. Open this folder in VS Code
4. Click "Reopen in Container" when prompted
5. (if this doenst work) Alternatively use **CTRL+P** or **CMD+P** and then call the command *DevContainers: Rebuildl and Reopen in Container*

The dev container includes all dependencies pre-installed.

See the setup exercise for detailed installation instructions.

---

*SRSL TH Rosenheim - Summer Term 2026*
