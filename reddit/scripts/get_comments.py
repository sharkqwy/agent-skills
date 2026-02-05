#!/usr/bin/env python3
"""
Fetch all comments from a Reddit post URL or ID.
Ideal for mining user complaints and product feedback.

Usage:
  python3 scripts/get_comments.py "https://reddit.com/r/python/comments/abc123/..."
  python3 scripts/get_comments.py abc123
  python3 scripts/get_comments.py abc123 --depth all --format json
"""
import argparse
import json
import re
import sys
from reddit_api import api_get, get_user_agent
import urllib.request


def extract_post_id(url_or_id: str) -> str:
    """Extract post ID from URL or return as-is if already an ID"""
    # Already a short ID
    if re.match(r'^[a-z0-9]+$', url_or_id, re.I) and len(url_or_id) < 10:
        return url_or_id
    
    # Extract from URL patterns:
    # /comments/POST_ID/...
    # /r/subreddit/comments/POST_ID/...
    match = re.search(r'/comments/([a-z0-9]+)', url_or_id, re.I)
    if match:
        return match.group(1)
    
    # Old short URL: redd.it/POST_ID
    match = re.search(r'redd\.it/([a-z0-9]+)', url_or_id, re.I)
    if match:
        return match.group(1)
    
    return url_or_id


def flatten_comments(comments: list, depth: int = 0, max_depth: int = -1) -> list:
    """Recursively flatten nested comment tree"""
    flat = []
    for c in comments:
        if c.get("kind") != "t1":
            continue
        data = c.get("data", {})
        
        comment = {
            "id": data.get("id"),
            "author": data.get("author"),
            "body": data.get("body", ""),
            "score": data.get("score", 0),
            "created_utc": data.get("created_utc"),
            "depth": depth,
            "permalink": f"https://reddit.com{data.get('permalink', '')}",
            "is_op": data.get("is_submitter", False),
        }
        flat.append(comment)
        
        # Recurse into replies
        replies = data.get("replies")
        if replies and isinstance(replies, dict):
            children = replies.get("data", {}).get("children", [])
            if max_depth == -1 or depth < max_depth:
                flat.extend(flatten_comments(children, depth + 1, max_depth))
    
    return flat


def fetch_all_comments(post_id: str) -> tuple:
    """Fetch post and all comments"""
    # Reddit returns [post_listing, comments_listing]
    # Use limit=500 and depth=10 for maximum extraction
    data = api_get(f"comments/{post_id}", {"limit": 500, "depth": 10})
    
    if not isinstance(data, list) or len(data) < 2:
        return None, []
    
    # Extract post
    post_listing = data[0].get("data", {}).get("children", [])
    post = None
    if post_listing:
        p = post_listing[0].get("data", {})
        post = {
            "id": p.get("id"),
            "title": p.get("title"),
            "subreddit": p.get("subreddit"),
            "author": p.get("author"),
            "selftext": p.get("selftext", ""),
            "score": p.get("score"),
            "num_comments": p.get("num_comments"),
            "url": p.get("url"),
            "permalink": f"https://reddit.com{p.get('permalink', '')}",
            "created_utc": p.get("created_utc"),
        }
    
    # Extract and flatten comments
    comments_listing = data[1].get("data", {}).get("children", [])
    comments = flatten_comments(comments_listing)
    
    return post, comments


def print_human(post: dict, comments: list, show_body: bool = True):
    """Print in human-readable format"""
    if post:
        print(f"# {post['title']}")
        print(f"r/{post['subreddit']} • u/{post['author']} • {post['score']} points • {post['num_comments']} comments")
        print(f"{post['permalink']}")
        if post.get('selftext'):
            print(f"\n{post['selftext'][:500]}{'...' if len(post.get('selftext', '')) > 500 else ''}")
        print(f"\n{'='*60}\n")
    
    print(f"## Comments ({len(comments)} fetched)\n")
    for c in comments:
        indent = "  " * c['depth']
        author = f"[OP] u/{c['author']}" if c['is_op'] else f"u/{c['author']}"
        print(f"{indent}**{author}** ({c['score']} pts)")
        if show_body:
            body = c['body'].replace('\n', f'\n{indent}> ')
            print(f"{indent}> {body[:400]}{'...' if len(c['body']) > 400 else ''}")
        print()


def main():
    parser = argparse.ArgumentParser(
        description="Fetch Reddit comments for product research & feedback mining"
    )
    parser.add_argument("url", help="Reddit post URL or post ID")
    parser.add_argument("--depth", "-d", default="all", 
                       help="Max comment depth (number or 'all')")
    parser.add_argument("--format", "-f", choices=["text", "json", "csv"], 
                       default="text", help="Output format")
    parser.add_argument("--min-score", "-s", type=int, default=None,
                       help="Filter comments with score >= N")
    parser.add_argument("--search", type=str, default=None,
                       help="Filter comments containing text (case-insensitive)")
    parser.add_argument("--no-body", action="store_true",
                       help="Hide comment body in text output")
    args = parser.parse_args()
    
    post_id = extract_post_id(args.url)
    max_depth = -1 if args.depth == "all" else int(args.depth)
    
    post, comments = fetch_all_comments(post_id)
    
    if not post:
        print(f"error: Could not fetch post {post_id}", file=sys.stderr)
        sys.exit(1)
    
    # Reprocess with depth limit if specified
    if max_depth >= 0:
        comments = [c for c in comments if c['depth'] <= max_depth]
    
    # Apply filters
    if args.min_score is not None:
        comments = [c for c in comments if c['score'] >= args.min_score]
    
    if args.search:
        search_lower = args.search.lower()
        comments = [c for c in comments if search_lower in c['body'].lower()]
    
    # Output
    if args.format == "json":
        output = {"post": post, "comments": comments}
        print(json.dumps(output, indent=2))
    elif args.format == "csv":
        import csv
        import io
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=["id", "author", "score", "depth", "body"])
        writer.writeheader()
        for c in comments:
            writer.writerow({
                "id": c["id"],
                "author": c["author"],
                "score": c["score"],
                "depth": c["depth"],
                "body": c["body"][:500].replace('\n', ' ')
            })
        print(output.getvalue())
    else:
        print_human(post, comments, show_body=not args.no_body)


if __name__ == "__main__":
    main()
