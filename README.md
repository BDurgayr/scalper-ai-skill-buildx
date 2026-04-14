# Scalper A.I. Skill | OKX Build X Hackathon

An autonomous High-Frequency agent skill built for Onchain OS (Skills Arena).

## Overview
While traditional AI agents focus on slow, methodical DCA or long-term portfolio management, the **Scalper A.I. Skill** is designed for speed. By identifying extreme short-term volatility through fast indicator momentum (RSI/MACD) and tight trailing stops, this skill allows an AI agent to extract profit from market noise within milliseconds.

## 🚀 Features
- **Tick-level decision making:** Calculates signals on raw tick data rather than slow candle closes.
- **Tight Latency Tolerance:** Ensures the agent only acts if execution occurs within milliseconds.
- **Aggressive Trailing Stops:** Locks in micro-profits safely and consistently.

## 🔒 Enterprise Obfuscation
> [!NOTE]
> This repository contains a Proof-of-Concept blueprint. The exact tick tolerances, proprietary risk thresholds, and sub-millisecond execution engine logic used in our live system have been replaced with generic variables to protect commercial IP.

## 🛠️ Usage
Any agent (e.g. OpenClaw) utilizing Onchain OS can integrate `ScalperStrategy` into its decision matrix to rapidly scalp liquidity on X Layer DEXs.
