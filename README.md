# SightRead website

https://sufystudios.github.io/SightRead-Website/ : one page each for SightRead Guitar, Flute and Voice, and a small front page. GitHub Pages publishes from `main`.

- `build.py` holds all the words and writes the HTML. Change it, run `python3 build.py`, then commit. Do not edit the HTML by hand.
- When an app is in both stores, set it to `True` in `RELEASED` in `build.py`. Its store buttons then appear. Guitar's App Store number has to be filled in first.
- `site.js` is the small page of music you can play. `site.css` is the look.
- Help and privacy pages are in the `sufystudios.github.io` repository (`sightread/`, `sightread-flute/`, `sightread-voice/`).

Credits: guitar notes from Meta Nylon Guitar (CC0). Flute notes from VSCO 2 Community Edition by Versilian Studios (CC0) and the University of Iowa Musical Instrument Samples. Music font: Bravura by Steinberg (SIL Open Font License, `fonts/Bravura-OFL.txt`).
