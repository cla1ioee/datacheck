"""Instagram engagement rate, using the formula documented at
https://datacheck.ir/blog/instagram-engagement-rate

rate = (average likes + average comments) / followers * 100

Pinned posts are skipped because they are usually old, high-performing posts.
"""
from statistics import mean


def engagement_rate(followers, posts):
    """posts: list of dicts with 'likes', 'comments' and optional 'pinned'."""
    if followers <= 0:
        raise ValueError("followers must be greater than zero")
    counted = [p for p in posts if not p.get("pinned")]
    if not counted:
        raise ValueError("no unpinned posts to measure")
    likes = mean(p["likes"] for p in counted)
    comments = mean(p["comments"] for p in counted)
    return {
        "posts_counted": len(counted),
        "avg_likes": round(likes, 1),
        "avg_comments": round(comments, 1),
        "engagement_rate": round((likes + comments) / followers * 100, 2),
    }


if __name__ == "__main__":
    # Made-up numbers, for illustration only.
    sample = [
        {"likes": 9000, "comments": 700, "pinned": True},
        {"likes": 1200, "comments": 40},
        {"likes": 950, "comments": 35},
        {"likes": 1450, "comments": 60},
    ]
    print(engagement_rate(50_000, sample))
