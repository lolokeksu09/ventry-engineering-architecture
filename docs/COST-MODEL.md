# Resource and cost model

Do not infer API credits from a ChatGPT subscription. Record actual approved provider pricing, token use, worker compute hours, storage, network and CI minutes in private operations records. Budget per project/task and enforce hard time/resource limits before execution.

Estimate task cost = model input/output charges + worker compute + attributable storage/network/CI. Define idle budgets for permanent services; scale heavy workers down after completion. If a budget or required model provider is missing, mark the task blocked rather than silently switching providers. Never expose API keys or billing details in this public repository.
