# CascadeIQ — Cost-Aware Banking Query Router

A junior-level banking intent-routing demo. The API and evaluation run with a transparent
keyword baseline; an optional DistilBERT + LoRA training workflow is included for a
labelled dataset. The default router does not call an LLM. Qwen escalation is represented
as a route decision and can be connected to a hosted/local inference client.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
uvicorn cascadeiq.api:app --reload
```
POST `{"query":"I need to reset my debit card PIN"}` to `/route`.

## Train
Prepare CSV columns `text,intent`, then install optional ML packages and run:
`python -m cascadeiq.train --data data/banking_intents.csv --output artifacts/intent-model --rank 8`

## Evaluate
Run `python -m cascadeiq.evaluate`. The included examples are synthetic and do not
substantiate a 70% LLM-call reduction or unchanged accuracy. Tune thresholds on a
validation split and report final results only on an untouched test set.
