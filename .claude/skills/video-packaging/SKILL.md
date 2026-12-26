---
name: video-packaging
description: Write YouTube titles, descriptions, chapters, hashtags and tags for a movie clips video, and check them against YouTube's limits. Use when the user has a video or idea and needs a title, description, SEO, metadata, chapters or tags, or wants an existing title improved.
---

# Video packaging

Read `channel-profile.md` at the repo root first. You need to know what is actually in the video. If the user hasn't said, ask.

## Titles

Write 8 options across different approaches (question, claim, number, detail, contrast), then name your top 2 and say why.

- Limit is 100 characters. Aim for under 60, because longer titles get cut off on many screens.
- Put the movie name or the surprising part near the front.
- The video must deliver what the title promises.
- At most one word in capitals. Skip "You won't believe" phrasing.
- Don't imply an official upload. Avoid "Official Clip" and "Full Movie".

## Description

1. Two lines that make sense alone, since the rest is folded. Include the movie title and year.
2. A short paragraph on what the video argues or shows.
3. Chapters, if the video is long enough.
4. Sources for facts used.
5. Links and sign-off from the profile.
6. Up to 3 hashtags.

Don't add "No copyright infringement intended" or a pasted fair use notice as protection. They give none.

## Chapters

YouTube needs the first at 0:00, at least 3 in order, and each at least 10 seconds long. Use only timestamps the user supplies. Otherwise leave `TIME` placeholders.

## Tags

Tags matter little beyond common misspellings. Give 5 to 10: movie, year, director, leads, theme. Never use tags for things not in the video.

## Check it

Save the result in this shape, then run the checker and fix every ERROR:

```
TITLE: The title
TAGS: tag one, tag two
DESCRIPTION:
Everything after this line is the description.
```

```bash
python3 .claude/skills/video-packaging/scripts/check_metadata.py path/to/file.txt
```

Give the user the title, description and tags in separate code blocks so each can be copied.
