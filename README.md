# MICHAEL O. BUYAIN

A simple Streamlit personal profile page for Michael O. Buyain. Users can edit
their name, age, Gmail address, skills, and hobbies. It also shows favorite
foods and music, with a Spotify player for “Risk It All” by Bruno Mars, and
includes a first-impression rating and comments form. A minimalist dark theme,
profile stickers, subtle animations, and image-backed hobby, food, and game
cards keep the page engaging and easy to browse. The included
`piksur.jpeg` image is displayed as the profile photo whenever the app runs.
The career-goal banner below the profile header combines cropped photos of
gears by donjd2 (CC BY 2.0) and a code terminal by ∁ormullion (CC0 1.0).
[Gears photo source](https://www.flickr.com/photos/28156071@N00/5114278452);
[code photo source](https://www.flickr.com/photos/153311384@N03/40245495764).

The hobby-card images are from Wikimedia Commons and are dedicated to the
public domain under CC0: [drawing](https://commons.wikimedia.org/wiki/File:Pencil_Drawing_of_Strange_Girl.png),
[painting](https://commons.wikimedia.org/wiki/Special:Redirect/page/171025606),
and [Sudoku](https://commons.wikimedia.org/wiki/File:Puzzle_Books_in_Store.jpg).

The favorite-food card images are from Wikimedia Commons: [Carbonara Buldak
with egg by Theycallmeshane (CC BY-SA 4.0)](https://commons.wikimedia.org/wiki/File:The_carbonara_buldak_and_egg.jpg),
[chicken adobo by Ian Lopez (CC BY-SA 4.0)](https://commons.wikimedia.org/wiki/File:Chicken_adobo_meal_20231025.jpg),
and [Japanese corn dog by Ocdp (CC0)](https://commons.wikimedia.org/wiki/File:Corn_dog_001.jpg).

The game-card backgrounds use screenshots supplied by the profile owner for use
in this app.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Profile changes are kept in the current Streamlit session and are not persisted
to a database.
