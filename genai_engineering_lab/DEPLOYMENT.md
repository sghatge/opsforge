# Deployment guide

## Streamlit Community Cloud

1. Sign in to Streamlit Community Cloud with the GitHub account that can access this repository.
2. Choose **Create app** and select repository `sghatge/opsforge`.
3. Select branch `genai-engineering-lab`.
4. Set **Main file path** to `genai_engineering_lab/app.py`.
5. Deploy. The dependency file is `genai_engineering_lab/requirements.txt`, in the same directory as the app.
6. No API secrets are required for the current baseline. Do not add private keys or production data.

If the branch is merged into `main`, select `main` instead. Streamlit hosting requires the account owner to authorize and complete the app creation; this repository change alone does not create a hosted app.

## Local Streamlit

```bash
cd genai_engineering_lab
python -m pip install -r requirements.txt
streamlit run app.py
```

## Optional FastAPI service

From the repository root:

```bash
python -m pip install -r genai_engineering_lab/requirements.txt
uvicorn api:app --app-dir genai_engineering_lab --host 127.0.0.1 --port 8000
```

The API is intended for local development. The in-memory index resets on restart. Do not expose it publicly without authentication, authorization, rate limiting, tenant isolation, request-size limits, durable storage, secret management and production observability.

## Release checklist

- [ ] PR reviewed and merged into the intended default branch.
- [ ] GitHub Actions tests pass.
- [ ] Streamlit app deploys and all seven workspaces load.
- [ ] Sample knowledge file retrieves expected passages.
- [ ] Prompt-injection and unauthorized-tool tests behave as expected.
- [ ] No confidential or personal data is present in the demo.
- [ ] Public portfolio description accurately states limitations.
