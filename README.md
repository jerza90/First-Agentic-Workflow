# First Agentic Workflow

This project uses the WAT framework:

- **Workflows** define what should happen and how to handle edge cases.
- **Agents** coordinate the work, choose the right workflow, and call tools in sequence.
- **Tools** perform deterministic execution through scripts.

Start with [documentation.md](documentation.md) for the operating principles.

## Project Layout

```text
workflows/   Markdown SOPs for repeatable work
tools/       Deterministic scripts used by workflows
templates/   Reusable content schemas and draft formats
analyses/    Saved content analysis notes
tmp/         Disposable intermediate files
.env         Local secrets, never committed
```

## Operating Rules

1. Check `tools/` before creating a new script.
2. When a failure happens, fix the tool, verify the fix, and update the relevant workflow.
3. Keep final deliverables in the appropriate cloud service when needed.
4. Treat everything in `tmp/` as disposable.

## Current Workflow

- [Social Media Branding Automation](workflows/social_media_branding.md)
- [Video Analysis](workflows/video_analysis.md)

## First Automation

Generate platform-specific drafts from the content queue:

```powershell
python .\tools\generate_social_posts.py
```

See [tools/social_posts_usage.md](tools/social_posts_usage.md) for details.
