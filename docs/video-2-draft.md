# Video 2 — Technical overview

**Draft for student review, not a transcript. Maximum 10:00.**

Opening: “OpenAI Codex assisted with inspection, code, testing, and documentation. The analysis and final decision are mine; this is educational and not investment advice.” Review the statement before recording.

1. Show `README.md`; demonstrate setup in a clean environment and show the actual result. Do not describe a check as passed unless the recorded evidence supports it.
2. Show `data/portfolio-data-card.md`, `data/legacy-source-register.csv`, and `outputs/development-baseline.json`; explain date boundaries and unverified inputs.
3. Show `src/corporate_finance.py` functions `forecast` and `dcf`; explain FCFF, the bridge, and unresolved timing and dilution.
4. Trace `src/pipeline.py:calculate` into `src/integration.py:Valuation` and `assess`; explain the shared stress input and why unverified data blocks action.
5. Show `src/ai_analyst.py:challenge`, `src/ai_guardrails.py:validate`, and the explicit approval control in `app.py`; distinguish live and manual responses and explain that evidence matching does not verify truth.
6. Run `python -m pytest -q -p no:cacheprovider tests`; show the actual output and `tests/test_integration.py` contradiction and mismatch tests. Explain their synthetic nature.
7. Show the real `docs/validation-and-ai-use.md` and the actual state of the Locked Changed-Input Record. Do not fill or run it during an AI-assisted recording unless the AI-off pre-run commitment and run have already genuinely occurred. Explain remaining limitations.

Face on camera; upload a separate Unlisted or Public YouTube recording. Correct captions and save its actual transcript as `docs/transcript-video-2.txt`.
