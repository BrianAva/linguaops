# LinguaOps — Natural-Language Operators for Streamlit

An anonymized, multipage Streamlit toolkit that wires **Gemini** into practical, production-friendly utilities:

- **Schema Generator**: Create JSON-LD for `Article`, `VideoObject`, and `FAQ`.
- **Internal Link Suggestions**: Suggest anchors and URLs from a set of candidate pages.
- **SPL Helper**: Turn natural-language requests into **Splunk SPL**.

> No company-specific names, domains, or datasets are included. Safe to publish on GitHub.

## Quickstart

```bash
pip install -r requirements.txt
streamlit run app.py
```

Set your API key with one of the following:
- Add a `.streamlit/secrets.toml` with `GEMINI_API_KEY = "..."` (see sample in `.streamlit/secrets.toml.example`)
- Or set an environment variable: `export GEMINI_API_KEY=...`

## Notes

- Uses **google-generativeai**. Change the model in `lib/llm.py` if desired.
- All model prompts demand **strict JSON** outputs and the UI validates/repairs when possible.
- Keep corpora small and targeted to reduce token usage/cost.
