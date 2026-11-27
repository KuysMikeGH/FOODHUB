# MICHAEL O. BUYAIN

A simple Streamlit personal profile page for Michael O. Buyain. Users can edit
their name, age, Gmail address, skills, and hobbies. It also shows favorite
foods and music, with a Spotify search link, and includes a first-impression
rating and comments form. The song section includes a playable preview and a
direct Apple Music link. A minimalist dark theme, profile stickers, subtle
animations, hobby image cards, and separate tabs keep the page engaging and
easy to browse. The included `piksur.jpeg` image is displayed as the profile
photo whenever the app runs.

The hobby-card images are from Wikimedia Commons and are dedicated to the
public domain under CC0: [drawing](https://commons.wikimedia.org/wiki/File:Pencil_Drawing_of_Strange_Girl.png),
[painting](https://commons.wikimedia.org/wiki/Special:Redirect/page/171025606),
and [Sudoku](https://commons.wikimedia.org/wiki/File:Puzzle_Books_in_Store.jpg).

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Profile changes are kept in the current Streamlit session and are not persisted
to a database.
