# Evidence Desk · RAG portfolio demo

Ask a fictional cloud operations handbook about backup retention, incident response, or release safety. The app ranks handbook sections, returns a cited answer, and abstains when retrieval finds too little evidence.

## Run locally

Requires Python 3.10 or newer. No packages or API keys are needed in the default mode.

```sh
python3 app.py
```

Open **http://127.0.0.1:8000**. Choose a sample question to try a sourced answer or the out-of-scope example to see abstention.

```sh
curl -s http://127.0.0.1:8000/api/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"What is the backup retention?"}'
python3 -m unittest discover -s tests -v
```

## Retrieval-to-answer pipeline

1. Load Markdown sections from the bundled synthetic handbook and assign source IDs.
2. Rank sections with BM25 and reject queries with insufficient lexical coverage.
3. Return relevant evidence sentences and the corresponding source ID. Expand the source card to see the full passage.
4. Optionally use a local LLM to synthesize a response. The server checks that its citation IDs refer to retrieved sections and falls back to the extractive answer if the model is unavailable or returns invalid output.

The default is **extractive**, not LLM-generated. To enable generation, install and run [Ollama](https://docs.ollama.com/), pull a model of your choice, and launch the app with `OLLAMA_MODEL=<installed-model> python3 app.py` (replace the placeholder). The app uses the [local chat API](https://docs.ollama.com/api/chat) on port 11434. Valid citation IDs do not prove that a generated statement is supported; check the displayed evidence.

## Limitations and next steps

Lexical ranking is transparent but can miss paraphrases; the coverage rule is not a calibrated confidence score. This reference demo binds to localhost and is not meant for direct internet exposure. To scale it up, compare lexical and hybrid retrieval on a held-out question set. Measure recall at K, citation support, and abstention separately.
