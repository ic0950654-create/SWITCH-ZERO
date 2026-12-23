# USB Shutdown State Model (Host-only)

## Purpose
A small conceptual simulator for discussing USB availability during a generic device shutdown. It does **not** communicate with a Nintendo Switch, inspect firmware, emulate Tegra hardware, send USB packets, or test a vulnerability.

## What it models
- OS running
- shutdown requested
- services stopping
- USB transport quiescing
- powered off

It keeps three separate questions distinct:
1. Is a physical/link-level transport modeled as available?
2. Is an application-level command handler still modeled as available?
3. Does accepted data authorize execution?

The model intentionally never turns arbitrary received bytes into executable code. Boot authorization is represented as a separate signed-image trust decision.

## Run
```sh
python simulate.py
python -m unittest -v
```

## Interpretation limits
The transition order and availability flags are illustrative assumptions, not measurements of Switch V2 / Mariko or HOS 23.6.0. A passing test only verifies this toy model's logic. It is not evidence of a real USB entry point, exploit, jailbreak, or Android boot path.
