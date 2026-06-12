# Social Post Generator Usage

Use this tool to turn rows from `templates/content_queue.csv` into platform-specific Markdown drafts.

## Setup

1. Edit `templates/brand_profile.md`.
2. Add one row per TikTok idea to `templates/content_queue.csv`.
3. Run the generator.

## Command

```powershell
python .\tools\generate_social_posts.py
```

Optional custom paths:

```powershell
python .\tools\generate_social_posts.py --queue .\templates\content_queue.csv --brand .\templates\brand_profile.md --output .\tmp\generated_posts
```

## Output

Drafts are written to:

```text
tmp/generated_posts/
```

Review each generated draft before posting or scheduling.
