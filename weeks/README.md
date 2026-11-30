# Weekly Facebook posts

Each week lives in weeks/<year>-w<NN>/ with:
- week.json: the spec (see 2026-w50/week.json as the model)
- posts.md and 1-*.png ... 5-*.png: built by `python3 tools/make_week.py weeks/<year>-w<NN>`

Nothing in this repo is posted by itself. Posts go public only after Rahul's yes in the StudyBuddy social channel.
Use a non-breaking space ( ) inside image_question or options to keep words together on the image.

week 2026-w50: the PNGs here are copies of images/2026-w50, the files actually scheduled (Wed and Thu used a smaller font than the builder picks now).

Pick each week's topics from weeks/TOPICS.md (HSRT first) and set a `topic` field on every post so the next week can see what was used. The builder ignores that field.
