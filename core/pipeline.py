"""
core/pipeline.py
DexB4AI Processing Pipeline
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class PipelineContext:
    """
    Shared context passed between all engines.
    """

    wallet_events: List[Dict[str, Any]] = field(default_factory=list)
    alerts: List[Any] = field(default_factory=list)
    tokens: List[Any] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def add_alert(self, alert):
        self.alerts.append(alert)

    def add_token(self, token):
        self.tokens.append(token)

    def add_wallet_event(self, event):
        self.wallet_events.append(event)

    def set(self, key, value):
        self.metadata[key] = value

    def get(self, key, default=None):
        return self.metadata.get(key, default)


if __name__ == "__main__":

    ctx = PipelineContext()

    ctx.set("project", "DexB4AI")
    ctx.add_wallet_event({"wallet": "TEST"})
    ctx.add_token("TOKEN")
    ctx.add_alert("ALERT")

    print(ctx.metadata)
    print(ctx.wallet_events)
    print(ctx.tokens)
    print(ctx.alerts)
