# Instagram Scraper API

Scrape Instagram with a JSON API. This repo has working Python examples for DataGuru's Instagram scraper APIs: Instagram Comments, Instagram Post and Instagram Profile.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Instagram APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Instagram Comments](#instagram-comments) | Get the public comments on an Instagram post or reel. | $0.001 | [https://dataguru.cc/apis/instagram-comments/](https://dataguru.cc/apis/instagram-comments/) |
| [Instagram Post](#instagram-post) | Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement. | $0.0008 | [https://dataguru.cc/apis/instagram-post/](https://dataguru.cc/apis/instagram-post/) |
| [Instagram Profile](#instagram-profile) | Get a public Instagram profile: name, bio, link, follower and following counts and more. | $0.0008 | [https://dataguru.cc/apis/instagram-profile/](https://dataguru.cc/apis/instagram-profile/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/instagram-scraper-api.git
cd instagram-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py instagram-comments
```

## Examples

Every example covers all 3 Instagram APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O instagram.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Instagram Comments

Get the public comments on an Instagram post or reel.

- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/comments`
- Price: $0.001 per successful request ($1.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/instagram-comments/
- Documentation: https://dataguru.cc/documentation/instagram-comments/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `max_comments` | integer | no | Maximum number of comments to return (1-500). Default: `50`. |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

**Response fields:** `post`, `account`, `comments`, `comments_count`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "post": {
    "url": "https://example.com/...",
    "shortcode": "string",
    "caption": "string",
    "mediaId": "1234567890",
    "like_count": 0,
    "comment_count": 0,
    "media_type": 0,
    "taken_at": 0,
    "taken_at_iso": "string"
  },
  "account": {
    "username": "string",
    "userId": "1234567890",
    "profileUrl": "https://example.com/...",
    "profilePic": "string",
    "is_verified": false
  },
  "comments": [
    {
      "id": "1234567890",
      "text": "string",
      "created_at": 0,
      "created_at_iso": "string",
      "like_count": 0,
      "reply_count": 0,
      "parent_comment_id": "1234567890",
      "user": {
        "id": "1234567890",
        "username": "string",
        "full_name": "string",
        "profile_pic_url": "https://example.com/...",
        "is_verified": false
      }
    }
  ],
  "comments_count": 0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Instagram Post

Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement.

- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/post`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/instagram-post/
- Documentation: https://dataguru.cc/documentation/instagram-post/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

**Response fields:** `post`, `account`, `comments`, `comments_page_info`, `relatedPosts`, `alternateUrls`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "post": {
    "url": "https://example.com/...",
    "shortcode": "string",
    "image": "string",
    "title": "string",
    "caption": "string",
    "description": "string",
    "mediaId": "1234567890",
    "taken_at": 0,
    "taken_at_iso": "string",
    "like_count": 0,
    "comment_count": 0
  },
  "account": {
    "username": "string",
    "userId": "1234567890",
    "profileUrl": "https://example.com/...",
    "profilePic": "string"
  },
  "comments": [
    {
      "id": "1234567890",
      "text": "string",
      "created_at": 0,
      "created_at_iso": "string",
      "like_count": 0,
      "parent_comment_id": "1234567890",
      "user": {
        "id": "1234567890",
        "username": "string",
        "full_name": "string",
        "profile_pic_url": "https://example.com/...",
        "is_verified": false
      }
    }
  ],
  "comments_page_info": {
    "end_cursor": "string",
    "has_next_page": false,
    "has_previous_page": false,
    "start_cursor": "string"
  },
  "relatedPosts": [
    {
      "shortcode": "string",
      "mediaId": "1234567890",
      "media_type": 0,
      "url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "caption": "string",
      "like_count": 0,
      "comment_count": 0,
      "view_count": 0,
      "taken_at": 0,
      "taken_at_iso": "string",
      "owner": {
        "id": "1234567890",
        "username": "string",
        "is_verified": false,
        "profile_pic_url": "https://example.com/..."
      }
    }
  ],
  "alternateUrls": [
    {
      "lang": "string",
      "url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Instagram Profile

Get a public Instagram profile: name, bio, link, follower and following counts and more.

- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/profile`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/instagram-profile/
- Documentation: https://dataguru.cc/documentation/instagram-profile/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public profile URL, e.g. https://www.instagram.com/nasa/ |

**Response fields:** `username`, `profile_id`, `full_name`, `bio`, `followers_count`, `following_count`, `bio_links`, `profile_pic_url`, `profile_pic_url_hd`, `is_private`, `is_verified`, `is_business_account`, `is_professional_account`, `is_supervision_enabled`, `is_supervised_by_viewer`, `is_supervised_user`, `is_joined_recently`, `business_email`, `business_phone_number`, `business_category_name`, `overall_category_name`, `category_enum`, `category_name`, `pinned_channels_list_count`, `highlight_reel_count`, `video_timeline`, `related_profiles`, `owner_to_timeline_media`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.instagram.com/nasa/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "username": "string",
  "profile_id": "1234567890",
  "full_name": "string",
  "bio": "string",
  "followers_count": 0,
  "following_count": 0,
  "bio_links": [
    {
      "image_url": "https://example.com/...",
      "is_pinned": false,
      "link_id": "1234567890",
      "link_type": "string",
      "lynx_url": "https://example.com/...",
      "media_accent_color_hex": "string",
      "media_type": "string",
      "title": "string",
      "url": "https://example.com/...",
      "creation_source": "string"
    }
  ],
  "profile_pic_url": "https://example.com/...",
  "profile_pic_url_hd": "https://example.com/...",
  "is_private": false,
  "is_verified": false,
  "is_business_account": false,
  "is_professional_account": false,
  "is_supervision_enabled": false,
  "is_supervised_by_viewer": false,
  "is_supervised_user": false,
  "is_joined_recently": false,
  "business_email": "user@example.com",
  "business_phone_number": "string",
  "business_category_name": "string",
  "overall_category_name": "string",
  "category_enum": "string",
  "category_name": "string",
  "pinned_channels_list_count": 0,
  "highlight_reel_count": 0,
  "video_timeline": {
    "count": 0,
    "videos": [
      {}
    ]
  },
  "related_profiles": [
    {}
  ],
  "owner_to_timeline_media": {
    "count": 0,
    "media": [
      {
        "id": "1234567890",
        "shortcode": "string",
        "type": "string",
        "product_type": "string",
        "url": "https://example.com/...",
        "caption": "string",
        "hashtags": [
          "string"
        ],
        "dimensions": {
          "width": 0,
          "height": 0
        },
        "display_url": "https://example.com/...",
        "images": [
          {}
        ],
        "owner": {
          "id": "1234567890",
          "username": "string"
        },
        "is_video": false,
        "has_audio": false,
        "video_url": "https://example.com/...",
        "comment": "string",
        "likes": 0,
        "preview_likes": 0,
        "video_view_count": 0,
        "thumbnail": "string",
        "timestamp": 0,
        "timestamp_source": "string",
        "taken_at_iso": "string"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
