# I-like-skills

A collection of [Claude Code](https://claude.com/claude-code) skills.

## Skills

### [`skills/minimax`](skills/minimax) — MiniMax TTS

Generate English text-to-speech voiceovers and narration with the MiniMax speech
API for any kind of video — explainers, product demos, tutorials, ads, social
shorts, and documentary-style narration.

**Quick start:**

```bash
python3 skills/minimax/scripts/synthesize.py \
  --text "Welcome to the product. Let's walk through what it does." \
  --output voiceover.mp3
```

**Setup:** copy `skills/minimax/.env.example` to `skills/minimax/.env` and add your
MiniMax API key, or export `MINIMAX_API_KEY` in your environment.

```dotenv
MINIMAX_API_KEY=sk-api-...
```

See [`skills/minimax/SKILL.md`](skills/minimax/SKILL.md) for full usage, voice
selection, and narration guidance.

## Installing a skill into a project

Copy the skill directory into your project's skills folder, e.g.:

```bash
cp -R skills/minimax /path/to/project/.claude/skills/minimax
```

## Security

Real secrets live only in local `.env` files, which are git-ignored. Never commit
an API key — use the `.env.example` template instead.
