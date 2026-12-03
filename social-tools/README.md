# Rafena social renderer

Turns the posts in the Rafena Control app into JPEG images for publishing.

- `render.html` – the post designs (same as the app), with the Fredoka and Rubik fonts bundled in `fonts/` (SIL Open Font License).
- `render.py posts.json OUT_DIR` – writes `OUT_DIR/<post-id>-v<version>.jpg`.

Published images go in `social/YYYY-MM-DD/` and are served publicly from
`https://raw.githubusercontent.com/Matantens/rafena-email-assets/main/social/...`
so Facebook and Instagram can fetch them.
