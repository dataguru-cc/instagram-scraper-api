# Instagram Scraper API

Scrape Instagram with a JSON API. This repo has working Python examples for DataGuru's Instagram scraper APIs: Instagram Comments, Instagram Post and Instagram Profile.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0011 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Instagram APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Instagram Comments](#instagram-comments) | Get the public comments on an Instagram post or reel. | $0.0012 | [https://dataguru.cc/apis/instagram-comments/](https://dataguru.cc/apis/instagram-comments/) |
| [Instagram Post](#instagram-post) | Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement. | $0.0012 | [https://dataguru.cc/apis/instagram-post/](https://dataguru.cc/apis/instagram-post/) |
| [Instagram Profile](#instagram-profile) | Get a public Instagram profile: name, bio, link, follower and following counts and more. | $0.0011 | [https://dataguru.cc/apis/instagram-profile/](https://dataguru.cc/apis/instagram-profile/) |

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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
    "url": "https://www.instagram.com/p/DgqSvVqn29N/",
    "shortcode": "DgqSvVqn29N",
    "caption": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex, like never seen before.\n\nIn just nine hours, Roman was able to capture this billion-pixel image of the inside of our Milky Way galaxy.\n\nAlmost one million pixels from this image were adopted by you! You can now see which piece of Carina is…",
    "mediaId": "4047129633062088525",
    "like_count": 1399334,
    "comment_count": 6498,
    "media_type": 1,
    "taken_at": 1796675470,
    "taken_at_iso": "2026-12-07T20:31:10.000Z"
  },
  "account": {
    "username": "nasa",
    "userId": "528817151",
    "profileUrl": "https://www.instagram.com/nasa/",
    "profilePic": "https://scontent-lga3-3.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwEUWZzT&_nc_oc=Adqhvx2WHLi8unZvF2UAHF6XiWIk0eSo-4KgGIVx0ENYm40DUBZspARearWg87UHqPM&_nc_zt=24&_nc_ht=scontent-lga3-3.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUXmZMd3Rk7eqKQlYzDS5iBzcuqYCQsVm3ZktFeupH1zg&oe=6B271A69",
    "is_verified": true
  },
  "comments": [
    {
      "id": "18147982648719838",
      "text": "😮😮",
      "created_at": 1797339667,
      "created_at_iso": "2026-12-15T13:01:07.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "9782762529",
        "username": "marwanchamma123",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/v/t51.82787-19/903005773_18238063690322530_38109494679181930_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ig_cache_key=GE3G0jViEqcbbMtAAGoa7CxiZIcAbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=bQZtrjeiG2IQ7kNvwFVATE8&_nc_oc=AdrbMa_0-p0DZaBVOBBlYOpeXwuwY_nk0Hasos-Ev25Nd1SjrzRUOxLJwY0-nwBK5Gg&_nc_zt=24&_nc_ht=scontent-lga3-1.cdninstagram.com&_nc_gid=RttxEVRiAQe66Vo1kZCa6g&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQXBu4Sdt6earI9G5erWfP1ei0MNZXiXO7wb7taxz0-G3w&oe=6B26FEA3",
        "is_verified": false
      }
    },
    {
      "id": "18120400456955046",
      "text": "Somos poeira de estrela 😍",
      "created_at": 1797339403,
      "created_at_iso": "2026-12-15T12:56:43.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "395012501",
        "username": "enya.xavier",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.82787-19/686255627_18585662491004502_7675484240731084030_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=111&_nc_map=urlgen_bucketless&ig_cache_key=GAtu5yhWDrHCjwdCAP6U4h9AzIRqbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy44MjguQzMifQ%3D%3D&_nc_ohc=WpATGyyxEYYQ7kNvwFKSlUh&_nc_oc=Adp0KXPne_pvsPqePvt0Aq6Mmi8rqw9lGwwc6tj7IHHM22CvuGJhx5QZaimNPcvuKgg&_nc_zt=24&_nc_ht=scontent-lga3-2.cdninstagram.com&_nc_gid=RttxEVRiAQe66Vo1kZCa6g&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWueM28iX0GG6dvrJFoonTBq9uKvQw5usJzlXHmjMbf3g&oe=6B271AA0",
        "is_verified": false
      }
    },
    {
      "id": "17956722069345085",
      "text": "I need some wallpaper featuring that! 🌌✨",
      "created_at": 1797339374,
      "created_at_iso": "2026-12-15T12:56:14.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "15545790062",
        "username": "sylvkrt",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/v/t51.2885-19/140818170_223362689335367_8771369355640049686_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ig_cache_key=GPq2ZAhHAMGtJcsAABYQrMz0Kbp5bkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy42MTguQzMifQ%3D%3D&_nc_ohc=fiobA146BosQ7kNvwFjiHwK&_nc_oc=Adr3YRlfaN2r5M2c7KLgAPFUcWq-EXyJqW6-xigQ4jqKExlOuESafhq8_JhKmzPMbDA&_nc_zt=24&_nc_ht=scontent-lga3-3.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQXyzwdLefnFkOEAuE6EWc39RCIyv5VPpnsu2zLRF8_fZA&oe=6B26F685",
        "is_verified": false
      }
    }
  ],
  "comments_count": 11,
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
    "url": "https://www.instagram.com/p/Dg74rqNj37P/",
    "shortcode": "Dg74rqNj37P",
    "image": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=1&ig_cache_key=NDA1MjA4MTU4MDYxNjY3OTExOQ%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IkZFRUQueHBpZHIuMTQ0MC5zZHIucmVndWxhcl9waG90by5DMy5fMCJ9&_nc_ohc=AWsfij1OObwQ7kNvwGhKgJX&_nc_oc=Adr_yB5LGAfEnXx70qbIHf3exIkPdcTcM4JrT5qI3gj-qNcbvHnVSY4VWwPvhD6ECDw&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQlAhUKLDwVCBUCJQQAAAA&oh=00_AQV38moB9_rH8o-mCWfkGjwvGWeKCXiR-SsLmz655wrd6g&oe=6B26FAE8",
    "title": "NASA on Instagram: \"Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space\"",
    "caption": "Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space",
    "description": "273K likes, 1,037 comments - nasa on December 14, 2026: \"Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space\".",
    "mediaId": "4052081580616679119",
    "taken_at": 1797272101,
    "taken_at_iso": "2026-12-14T18:15:01.000Z",
    "like_count": 273087,
    "comment_count": 1037
  },
  "account": {
    "username": "nasa",
    "userId": "528817151",
    "profileUrl": "https://www.instagram.com/nasa/",
    "profilePic": "https://scontent-iad3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwFlBFPF&_nc_oc=AdoZtpc2-7AfKiYUsA8ltJDLJeuXOUcnyZdg28KolHQ8PkjipzsvYnet2obo7oFTCew&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWi0lk5h5aE3uTyLSdXU50ntWd-vpkCz6-Tjzb-q0H7_Q&oe=6B271A69"
  },
  "comments": [
    {
      "id": "17923122390470948",
      "text": "👏👏",
      "created_at": 1797340303,
      "created_at_iso": "2026-12-15T13:11:43.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "51879004634",
        "username": "hbsgalaxis",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/945418584_18083206466732635_2613716771019531441_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=106&_nc_map=urlgen_bucketless&ig_cache_key=GFjxWThbgtmZlD5AALGkGSCOyUUkbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=euTl0uW0sYMQ7kNvwF91YJ8&_nc_oc=AdqSjojmforJrLVAxlNdPaKaNgfQ8jVJBM_Xwva4oqL88PL3ZouA1AwTLgQhtjZqgpU&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQVbtvQwldoS-6JFEXnlWi3G3He39To-w-BbTn8IVQgYBA&oe=6B270E96",
        "is_verified": false
      }
    },
    {
      "id": "18150559180595876",
      "text": "A brain 3.2 light-years wide! Light itself would need more than three years just to cross from one side to the other. Slowest thinker in the galaxy 🧠✨",
      "created_at": 1797340269,
      "created_at_iso": "2026-12-15T13:11:09.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "72998325733",
        "username": "unconventionalwisdom.hq",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-19/930797731_17898002907437734_8247188471965816265_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=105&_nc_map=urlgen_bucketless&ig_cache_key=GKPYejemmnyJI5Y-AMkVOEM45nNybmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy44MDAuQzMifQ%3D%3D&_nc_ohc=LTBV59Qxh9MQ7kNvwFeQHW6&_nc_oc=AdpEcMKdLC3ixaFD67AEEOXuMZDzZZGJz9EF76l6z3JRkggwtCWPW5PumI-cN-SozNw&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWnKLnSbKVDXvG7Gx5ry_N72ED8hDa6UqBq3rhr6uiwoA&oe=6B270ED8",
        "is_verified": false
      }
    },
    {
      "id": "17898193011440072",
      "text": "Ce système fondé sur l'accumulation indécente et l'indifférence est pourri à la racine, car pendant qu'une poignée de milliardaires empile des fortunes record face à plus de huit milliards d'humains, des familles n'arrivent plus à finir le mois et des enfants paient le prix d'un mécanisme qui sacrifie le vivant, les aînés et la vérité sans frontières au profit des guerres et de l'opacité ; mais…",
      "created_at": 1797340095,
      "created_at_iso": "2026-12-15T13:08:15.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "47045365812",
        "username": "pablotreizeofff",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.2885-19/298019715_385011260390455_7400386298197788987_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=GINrwxE3-GhrKl4BADtJvxghdLNmbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy41ODMuQzMifQ%3D%3D&_nc_ohc=jjt49dxgXSgQ7kNvwHZ7clc&_nc_oc=AdqH8SmJIXzG1-mm_YMa6tDYv7Kx-MDqL4bjosPlTA5GGAQxpOD6DZHPKsdTZqCbupM&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQVHFOC_aSy3CmLeLRHiaeo5tLgwYAbsqtzZnEi4sLwNjA&oe=6B2726F1",
        "is_verified": false
      }
    }
  ],
  "comments_page_info": {
    "end_cursor": "{\"is_server_cursor_inverse\":true,\"server_cursor\":\"AQHTXiq5w5ZAy38le4xV6xQNFSfczD5rVz6CYc4u0eFnGcawCrUvter5WvnMrgCQTVkW4Z-qbzGRMaC7YIXB7PhfkA\"}",
    "has_next_page": true,
    "has_previous_page": false,
    "start_cursor": null
  },
  "relatedPosts": [],
  "alternateUrls": [
    {
      "lang": "x-default",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/"
    },
    {
      "lang": "en",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/?hl=en"
    },
    {
      "lang": "fr",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/?hl=fr"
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
- Price: $0.0011 per successful request ($1.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "is_business_account": null,
  "is_professional_account": null,
  "is_supervision_enabled": null,
  "is_supervised_by_viewer": null,
  "is_supervised_user": null,
  "is_joined_recently": null,
  "business_email": null,
  "business_phone_number": null,
  "business_category_name": null,
  "overall_category_name": null,
  "category_enum": null,
  "category_name": null,
  "pinned_channels_list_count": null,
  "highlight_reel_count": null,
  "username": "nasa",
  "profile_id": "528817151",
  "full_name": "NASA",
  "bio": "Making the seemingly impossible, possible. ✨",
  "followers_count": 104324819,
  "following_count": 92,
  "bio_links": [
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "17920263086752176",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nasa.gov%2F&e=AUBf76AxnM7A_9Gg1qVHLmA22lvlRaK41xVHBJSsxOn03xedi9AXaC5YfgcN-_PjIF2wx8y_dSO-X25GEzchF_MHKilfO4mNUcQjeBgOiIzNWELMHgZILra9nGb0ppHvUAWERGvl7UJhROyfPyitqA",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "NASA.gov Homepage",
      "url": "https://www.nasa.gov",
      "creation_source": "NONE"
    },
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "1034821412909488",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fscience.nasa.gov%2Ffeature%2Fartemis-ii-preliminary-lunar-science-report%2F&e=AUD3giQ6s21CzbK33t9cvepPTUyqEcvCGkoCkMrbIpTJ56oF7SQt-SwNmltC8u5vhqIaP8ybhWEyB-68d6o7jOl7yu35-HBaCqApKcMj-Z0o6XBUYw660oM-vb4b913HZnmxAJODlDusqgfTonI-bg",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "Artemis II Preliminary Lunar Science Report",
      "url": "https://science.nasa.gov/feature/artemis-ii-preliminary-lunar-science-report/",
      "creation_source": "NONE"
    },
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "1914502332860485",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nasa.gov%2Fmissions%2Fmoon-base%2Fnasa-provides-progress-update-on-moon-base-rovers%2F&e=AUA_I3XL9MvkXpZs5tFwnd-4x3VJIsmWwGUYtnApTYzm3VkGVJodrR5upjb_Me9Oj3YCowbEoN8KIfrs6rd223ciwlpOsGk5tUxxECQYazGW6tvaxJApN4-_R5bzJ0KYbYy8UmX10ZaYpPufLkMq-g",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "Moon Base Updates",
      "url": "https://www.nasa.gov/missions/moon-base/nasa-provides-progress-update-on-moon-base-rovers/",
      "creation_source": "NONE"
    }
  ],
  "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwG0boB3&_nc_oc=AdqGbuXto3OqEHaTOdREmvxvmKeviqF7k19myv90eIvwIH92p8-cChnflz24JHrKkXI&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUcoDNnXlSutE1feIOEJI_m6KFaYT4J7NtD1O0NAjU2TA&oe=6B271A69",
  "profile_pic_url_hd": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwG0boB3&_nc_oc=AdqGbuXto3OqEHaTOdREmvxvmKeviqF7k19myv90eIvwIH92p8-cChnflz24JHrKkXI&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUcoDNnXlSutE1feIOEJI_m6KFaYT4J7NtD1O0NAjU2TA&oe=6B271A69",
  "is_private": false,
  "is_verified": true,
  "video_timeline": {
    "count": null,
    "videos": []
  },
  "related_profiles": [],
  "owner_to_timeline_media": {
    "count": null,
    "media": [
      {
        "id": "4052081580616679119",
        "shortcode": "Dg74rqNj37P",
        "type": "Image",
        "product_type": "feed",
        "url": "https://www.instagram.com/p/Dg74rqNj37P/",
        "caption": "Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space",
        "hashtags": [
          "#NASA",
          "#Nebula",
          "#Brain",
          "#Space"
        ],
        "dimensions": {
          "width": null,
          "height": null
        },
        "display_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=1&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiRkVFRC5iZXN0X2ltYWdlX3VybGdlbi5DMyJ9&_nc_ohc=AWsfij1OObwQ7kNvwEaa8EM&_nc_oc=AdrekhRTahUEVk7VCHNhmQbPcv4OossFo319M4x-dQboqvnqo3QWyiRZCCwaySSWvEc&_nc_zt=23&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVAgAAAA&oh=00_AQVm7s0kEyjo2EIGzHC--GZyAabjKr2Uh5U0Se651n0sGg&oe=6B26FAE8",
        "images": [],
        "owner": {
          "id": "528817151",
          "username": "nasa"
        },
        "is_video": false,
        "has_audio": null,
        "video_url": null,
        "comment": null,
        "likes": null,
        "preview_likes": null,
        "video_view_count": null,
        "thumbnail": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=1&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiRkVFRC5iZXN0X2ltYWdlX3VybGdlbi5DMyJ9&_nc_ohc=AWsfij1OObwQ7kNvwEaa8EM&_nc_oc=AdrekhRTahUEVk7VCHNhmQbPcv4OossFo319M4x-dQboqvnqo3QWyiRZCCwaySSWvEc&_nc_zt=23&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVAgAAAA&oh=00_AQVm7s0kEyjo2EIGzHC--GZyAabjKr2Uh5U0Se651n0sGg&oe=6B26FAE8",
        "timestamp": 1797265788,
        "timestamp_source": "derived_from_id",
        "taken_at_iso": "2026-12-14T16:29:48.000Z"
      },
      {
        "id": "4050012015235429437",
        "shortcode": "Dg0iHhQK_Q9",
        "type": "Video",
        "product_type": "clips",
        "url": "https://www.instagram.com/p/Dg0iHhQK_Q9/",
        "caption": "In 2026, we sent four astronauts around the Moon, announced 25 missions to the Moon Base, flew our experimental X-59 plane over 40 times, and much, much more. #2026Recap #YearInReview #SpaceFacts",
        "hashtags": [
          "#2026Recap",
          "#YearInReview",
          "#SpaceFacts"
        ],
        "dimensions": {
          "width": null,
          "height": null
        },
        "display_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/951932484_18677801350049152_8710378086807678228_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiQ0xJUFMuYmVzdF9pbWFnZV91cmxnZW4uQzMifQ%3D%3D&_nc_ohc=7VN5pyxAsUgQ7kNvwGzGwbG&_nc_oc=Adpa3hcsc461O3nTrCGpZMU41yO9v9s9JItsXqdI9WiZy306XbNVJQhkiUdYrhIRdi4&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVBAAAAA&oh=00_AQUSjxL13MnszH8kmnGtBaxH5MZ-9gs-_9-DBD51myK-FQ&oe=6B271096",
        "images": [],
        "owner": {
          "id": "528817151",
          "username": "nasa"
        },
        "is_video": true,
        "has_audio": null,
        "video_url": null,
        "comment": null,
        "likes": null,
        "preview_likes": null,
        "video_view_count": null,
        "thumbnail": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/951932484_18677801350049152_8710378086807678228_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiQ0xJUFMuYmVzdF9pbWFnZV91cmxnZW4uQzMifQ%3D%3D&_nc_ohc=7VN5pyxAsUgQ7kNvwGzGwbG&_nc_oc=Adpa3hcsc461O3nTrCGpZMU41yO9v9s9JItsXqdI9WiZy306XbNVJQhkiUdYrhIRdi4&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVBAAAAA&oh=00_AQUSjxL13MnszH8kmnGtBaxH5MZ-9gs-_9-DBD51myK-FQ&oe=6B271096",
        "timestamp": 1797019076,
        "timestamp_source": "derived_from_id",
        "taken_at_iso": "2026-12-11T19:57:56.000Z"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
