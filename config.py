"""
Scalper A.I. Skill - Configuration Template
This is a standard generic template. Proprietary tick values and latency settings are obfuscated for security.
"""

# Exchange Configuration
TESTNET = True
MAX_MARGIN_USD = 50.0  # Safe default

# High-Frequency AI Parameters
SCALP_TAKE_PROFIT_PCT = 0.5  # Standard scalp target
TRAIL_STOP_CALLBACK_PCT = 0.15 # Tighter callback for scalping
STOP_LOSS_PCT = 2.0

# Indicators
RSI_PERIOD = 14
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70

# Dynamic Strategy Tuning
ENABLE_HFT_MODE = True
LATENCY_TOLERANCE_MS = 150 # Target execution latency
