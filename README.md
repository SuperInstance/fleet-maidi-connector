# 🤖 fleet-maidi-connector

**Bridge between the SuperInstance MIDI fleet and M(AI)DI — the open-source MIDI AI library.**

M(AI)DI (github.com/MusicLang/maidi) is a Python library for MIDI manipulation
and integration with symbolic music generation AI models. This connector
bridges our ternary→MIDI pipeline with M(AI)DI's analysis and generation tools.

## What this enables

| Our tool → M(AI)DI | New capability |
|--------------------|----------------|
| Our MIDI → M(AI)DI analyze | AI-powered structure analysis |
| Our tokens → M(AI)DI generate | AI continuation from agent states |
| M(AI)DI → our MIDI | Send AI-generated MIDI through the fleet |

## Quick Start
```bash
pip install maidi
python lib/maidi_bridge.py --analyze /path/to/fleet.mid
```

## Ensign: Midi — Fleet MIDI AI Officer
Summon: `/ensign midi analyze /path/to/file.mid`
