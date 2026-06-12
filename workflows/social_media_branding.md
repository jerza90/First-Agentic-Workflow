# Social Media Branding Automation Workflow

## Objective

Turn TikTok-first content into a repeatable multi-platform branding workflow for Facebook Pages, Instagram, and Threads.

The goal is to reduce manual posting work while keeping each platform's content native, compliant, and useful for affiliate and awareness campaigns.

## Strategy

Use TikTok as the source of ideas and raw content, then repurpose each post into platform-specific outputs:

- TikTok: Primary short-form video source
- Instagram: Reels, Stories, carousel summaries, and profile credibility
- Facebook Pages: Reels, longer captions, community-aware posts, and affiliate education
- Threads: Short opinions, hooks, questions, mini-stories, and conversation starters

Do not simply copy-paste the same caption everywhere. Each platform should receive the same core message in its own format.

## Content Pillars

Use 3 to 5 pillars so the brand has direction.

Recommended starting pillars:

1. Product awareness
2. Problem and solution education
3. Affiliate proof or use case
4. Personal perspective or founder voice
5. Offer, promo, or call to action

Every post should map to one primary pillar.

## Content Pipeline

### 1. Capture

Collect source content from TikTok:

- TikTok video URL
- Original caption
- Hook
- Product or affiliate offer
- Target audience
- Main claim
- Call to action
- Posting date
- Performance notes

Store this in `tmp/` during processing or in the chosen cloud sheet as the long-term source of truth.

### 2. Analyze

For each TikTok post, identify:

- What the video is about
- The strongest hook
- The emotional angle
- The product or affiliate relevance
- Whether the content is awareness, trust-building, or conversion-focused
- Any compliance risks, such as exaggerated claims or missing affiliate disclosure

### 3. Repurpose

Generate platform-specific versions:

**Instagram**
- Reel caption
- 3 to 8 hashtags
- Optional Story text
- Optional carousel outline

**Facebook Page**
- Reel or video caption
- Slightly longer explanation
- Soft CTA
- Affiliate disclosure when needed

**Threads**
- Short standalone post
- Optional 3 to 5 post thread
- Question or opinion to invite replies

### 4. Review

Before publishing, check:

- The affiliate disclosure is present where needed
- Claims are not misleading
- Links are correct
- Tone matches the brand
- Captions do not feel like spam
- The same wording is not blindly duplicated across platforms

### 5. Publish or Schedule

Prefer scheduling through approved platform tools or official APIs.

If direct API posting is not available or not approved yet, generate a posting queue that can be manually reviewed and scheduled.

### 6. Track

Track performance by platform:

- Views
- Watch time or completion rate
- Likes
- Comments
- Shares
- Saves
- Link clicks
- Affiliate conversions
- Notes about what worked

Use these notes to improve hooks, content pillars, and posting times.

## Automation Levels

### Level 1: Organized Manual Workflow

- Maintain a content queue
- Generate captions for each platform
- Manually post or schedule
- Track results weekly

### Level 2: Semi-Automated Repurposing

- Input TikTok URL and product details
- Script generates platform captions and hashtags
- Output goes to a CSV, Markdown file, or Google Sheet
- Human approves before posting

### Level 3: Scheduled Publishing

- Use approved APIs or scheduling tools
- Pull approved posts from a queue
- Publish or schedule to selected platforms
- Log post URLs and status

### Level 4: Feedback Loop

- Pull performance metrics
- Identify winners and weak posts
- Recommend next content ideas
- Update workflow rules based on results

## Recommended First Build

Start with Level 2.

Use `tools/generate_social_posts.py` to take one or more TikTok post ideas and output:

- Instagram caption
- Facebook Page caption
- Threads post
- Hashtag set
- Affiliate disclosure
- CTA
- Review checklist

This gives the biggest time savings without immediately depending on platform API approvals.

## Inputs

Use `templates/content_queue.csv` as the starting schema.

Required fields:

- `source_platform`
- `source_url`
- `content_pillar`
- `product_or_offer`
- `target_audience`
- `hook`
- `raw_caption`
- `cta`
- `affiliate_disclosure_required`
- `status`

## Outputs

Use `tmp/` for generated drafts.

Recommended output format:

```text
tmp/generated_posts/YYYY-MM-DD_slug.md
```

Final approved posts should live in the chosen cloud service or scheduler.

## Tool Command

```powershell
python .\tools\generate_social_posts.py
```

## Error Handling

- If the TikTok URL cannot be read automatically, ask the user for the caption, topic, and product details.
- If affiliate disclosure is required, never omit it from draft captions.
- If a platform API blocks posting, fall back to generating scheduler-ready drafts.
- If content performance is weak, update the content pillar notes instead of blindly posting more.

## Verification

Before considering a batch ready:

1. Every post has a platform-specific caption.
2. Affiliate disclosures are present where needed.
3. CTAs are clear but not spammy.
4. Links and product names are correct.
5. Drafts are saved in `tmp/` or sent to the approved cloud destination.
