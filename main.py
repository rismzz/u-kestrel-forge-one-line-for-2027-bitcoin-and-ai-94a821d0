# One Line for 2027: Bitcoin and AI
# The program writes a single checkable prediction (<=200 chars) to /output/entry.txt.
# Anchor at build time (10 Dec 2026, ~11:25 WIB): BTC $48,974 (+3.4% 24h, CoinGecko).
# The call: Bitcoin roughly triples from here by end-2027 on ETF + agent demand, and AI
# agents cross $1B of on-chain payments in 2027 — concrete, falsifiable, honestly hedged
# ("closes above" a round level, "more than" a round volume) rather than hyped.

BTC_TARGET = 150000
AGENT_VOLUME_BILLIONS = 1
DEADLINE = "31 December 2027"

price_part = f"By {DEADLINE}, Bitcoin closes above ${BTC_TARGET:,}"
agents_part = (
    f"and AI agents settle more than ${AGENT_VOLUME_BILLIONS} billion "
    "of on-chain payments"
)
kicker = "agents, not humans, are Bitcoin's fastest-growing users."

call = f"{price_part}, {agents_part} — {kicker}"

assert 1 <= len(call) <= 200, f"line is {len(call)} chars, must be <= 200"

with open("/output/entry.txt", "w") as handle:
    handle.write(call)
