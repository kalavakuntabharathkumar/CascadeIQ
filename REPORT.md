# Experiment plan

Compare an LLM-only baseline against classifier-first cascading while holding the
Qwen model, prompt, decoding settings, and test set fixed. Tune the confidence
threshold on validation data only. Report macro-F1, per-intent recall, escalation
rate, estimated calls, latency, and cost. Use bootstrap confidence intervals on
the untouched test set. Ablate LoRA ranks 4, 8, and 16 and test typo perturbations.

The bundled keyword router and tiny synthetic fixture do not establish a 70% call
reduction or equivalent accuracy. Those claims require a real labelled dataset.
