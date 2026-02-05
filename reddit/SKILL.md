---
name: reddit
description: Search and retrieve content from Reddit. Get posts, comments, subreddit info, and user profiles via the public JSON API. Ideal for product research, feedback mining, and discovering user complaints.
version: 1.1.0
author: openclaw
triggers:
  - "reddit"
  - "subreddit"
  - "r/"
  - "reddit comments"
  - "user feedback"
  - "product complaints"
---

# Reddit Skill

Get posts, comments, subreddit info, and user profiles from Reddit via the public JSON API.

**Perfect for:**
- Mining user complaints and feature requests
- Product research and competitive analysis
- Finding real user feedback on any topic
- Discovering pain points in any niche

## Prerequisites

**No API key required!** Reddit's public JSON API works without authentication.

**Quick Check**:
```bash
cd <skill_directory>
python3 scripts/get_posts.py python --limit 3
```

## Commands

All commands run from the skill directory.

### 🔥 Get All Comments from a Post (NEW!)

The most powerful feature for product research - fetch all comments from any Reddit URL:

```bash
# From full URL
python3 scripts/get_comments.py "https://reddit.com/r/SaaS/comments/abc123/my_post_title/"

# From just post ID
python3 scripts/get_comments.py abc123

# Filter by minimum score (quality filter)
python3 scripts/get_comments.py abc123 --min-score 10

# Search within comments
python3 scripts/get_comments.py abc123 --search "frustrating"

# Export as JSON for analysis
python3 scripts/get_comments.py abc123 --format json > comments.json

# Export as CSV
python3 scripts/get_comments.py abc123 --format csv > comments.csv

# Limit comment depth (top-level only)
python3 scripts/get_comments.py abc123 --depth 0
```

### Subreddit Posts
```bash
python3 scripts/get_posts.py python --limit 20           # Hot posts (default)
python3 scripts/get_posts.py python --sort new --limit 20
python3 scripts/get_posts.py python --sort top --time week
python3 scripts/get_posts.py python --sort top --time all --limit 10
```

### Search Posts
```bash
python3 scripts/search_posts.py "AI agent" --limit 20
python3 scripts/search_posts.py "hate this app" --subreddit SaaS --limit 10
python3 scripts/search_posts.py "wish there was" --sort top --time year
```

### Subreddit Info
```bash
python3 scripts/get_subreddit.py python
python3 scripts/get_subreddit.py ClaudeAI
```

### Post & Comments (by ID)
```bash
python3 scripts/get_post.py abc123                       # Get post by ID
python3 scripts/get_post.py abc123 --comments 50         # With more comments
```

### User Profile
```bash
python3 scripts/get_user.py spez
python3 scripts/get_user.py spez --posts 10              # Include recent posts
```

## Product Research Workflow

### Find User Complaints
```bash
# Search for pain points
python3 scripts/search_posts.py "I hate" --subreddit SaaS --sort top
python3 scripts/search_posts.py "frustrated with" --subreddit productivity
python3 scripts/search_posts.py "wish there was" --subreddit startups

# Get detailed feedback from a popular complaint post
python3 scripts/get_comments.py POST_ID --min-score 5 --format json
```

### Competitive Analysis
```bash
# Find discussions about competitors
python3 scripts/search_posts.py "switched from Notion" --sort top --time year
python3 scripts/search_posts.py "alternative to Slack" --limit 20

# Deep dive into a comparison post
python3 scripts/get_comments.py POST_ID --search "prefer"
```

### Feature Request Mining
```bash
# Find feature requests
python3 scripts/search_posts.py "feature request" --subreddit ClaudeAI
python3 scripts/search_posts.py "would be nice if" --subreddit programming

# Extract actionable feedback
python3 scripts/get_comments.py POST_ID --format csv > feedback.csv
```

## Sort Options

| Sort | Description | Time Options |
|------|-------------|--------------|
| `hot` | Trending posts (default) | - |
| `new` | Latest posts | - |
| `top` | Highest voted | hour, day, week, month, year, all |
| `rising` | Gaining traction | - |
| `controversial` | Mixed votes | hour, day, week, month, year, all |

## Output Formats

- **text** (default): Human-readable markdown format
- **json**: Full structured data for programmatic use
- **csv**: Spreadsheet-compatible (comments only)

## API Info
- **Method**: Public JSON API (no auth needed)
- **Trick**: Append `.json` to any Reddit URL
- **Rate Limit**: ~100 requests/minute
- **Docs**: https://www.reddit.com/dev/api

## Tips

1. **High-value subreddits for product research:**
   - r/SaaS, r/startups, r/Entrepreneur
   - r/productivity, r/selfhosted
   - Product-specific subs (r/ClaudeAI, r/ChatGPT, etc.)

2. **Best search queries for finding pain points:**
   - "I hate", "frustrated with", "annoying"
   - "wish there was", "would be nice if"
   - "switched from", "alternative to"
   - "feature request", "missing feature"

3. **Quality filtering:**
   - Use `--min-score 10` to filter out noise
   - Use `--search` to find specific feedback
   - Top posts of all time often have the best discussions
