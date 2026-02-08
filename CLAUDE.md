# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Status

This is a newly initialized project (study-05) that currently only contains environment configuration. No codebase has been developed yet.

## Environment Configuration

### API Keys and Services

The project is configured to use:
- **OpenRouter API**: For LLM services (key: `OPENROUTER_API_KEY`)
- **Text Model**: `upstage/solar-pro-3:free` (alternative: `z-ai/glm-4.5-air:free`)
- **Image Model**: `openrouter/auto` (alternatives: `qwen/qwen2.5-vl-3b-instruct:free`, `google/gemma-3-12b-it:free`)
- **Mock Mode**: Set to `false` (uses real API calls)

### Environment Variables

Located in `.env` file:
```
OPENROUTER_API_KEY=<api-key>
MOCK_MODE=false
TEXT_MODEL=upstage/solar-pro-3:free
IMAGE_MODEL=openrouter/auto
```

## Project Context

This is part of a series of study projects (`honggong-vibe-coding`):
- `study-01` through `study-04`: Previous completed projects
- `study-04`: FridgeChef - AI-powered recipe recommendation service using FastAPI + React
- `study-05`: Current project (to be developed)

## Development Guidelines

### When Building This Project

1. **Check sibling projects**: Review `study-04` and earlier projects for architectural patterns and conventions used in this study series
2. **API Configuration**: The OpenRouter API is already configured for both text and multimodal (image) capabilities
3. **Free Tier Models**: Project is configured to use free-tier models to minimize costs
4. **Korean Language**: Based on previous projects, this study series appears to be Korean-language focused

### Security Notes

- `.env` file contains sensitive API keys and should never be committed to git
- Create `.env.example` file for documentation purposes (without actual keys)
- Add `.env` to `.gitignore` if version control is initialized
