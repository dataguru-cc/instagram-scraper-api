"""Instagram scraper API: DataGuru Python SDK example.

Runs DataGuru's Instagram APIs and prints the JSON they return:
  - Instagram Comments: $0.0012 per successful request ($1.20 per 1,000)
  - Instagram Post: $0.0012 per successful request ($1.20 per 1,000)
  - Instagram Profile: $0.0011 per successful request ($1.10 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py instagram-comments
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def instagram_comments(dg):
    """Instagram Comments: Get the public comments on an Instagram post or reel."""
    return dg.call(
        "instagram-comments",
        post_url="https://www.instagram.com/p/Dfc1mYxFevS/",
    )


def instagram_post(dg):
    """Instagram Post: Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement."""
    return dg.call(
        "instagram-post",
        post_url="https://www.instagram.com/p/Dfc1mYxFevS/",
    )


def instagram_profile(dg):
    """Instagram Profile: Get a public Instagram profile: name, bio, link, follower and following counts and more."""
    return dg.call(
        "instagram-profile",
        profile_url="https://www.instagram.com/nasa/",
    )


EXAMPLES = {
    "instagram-comments": instagram_comments,
    "instagram-post": instagram_post,
    "instagram-profile": instagram_profile,
}
DEFAULT = ['instagram-comments', 'instagram-post', 'instagram-profile']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
