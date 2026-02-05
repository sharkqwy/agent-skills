# Agent Skills

Curated skills for AI agents - compatible with Claude Code, Cursor, Copilot, and OpenClaw.

## Available Skills

| Skill | Description | Install |
|-------|-------------|---------|
| [reddit](./reddit/) | Reddit API for posts, comments, product research | `npx skills add kai/agent-skills@reddit` |

## Installation

```bash
# Install all skills
npx skills add kai/agent-skills

# Install specific skill
npx skills add kai/agent-skills@reddit
```

## Manual Installation

```bash
# Claude Code
cp -r reddit ~/.claude/skills/

# OpenClaw
cp -r reddit ~/.openclaw/skills/
```

## Reddit Skill Highlights

- **No API key required** - Uses Reddit's public JSON API
- **Comment mining** - Extract all comments from any post URL
- **Quality filtering** - Filter by score, search within comments
- **Export formats** - JSON, CSV for analysis
- **Product research** - Find user complaints, feature requests, pain points

```bash
# Get comments from any Reddit URL
python3 scripts/get_comments.py "https://reddit.com/r/SaaS/comments/..." --min-score 5

# Search for pain points
python3 scripts/search_posts.py "frustrated with" --subreddit productivity
```
