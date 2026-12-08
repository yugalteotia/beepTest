Broke: plain pytest failed with ModuleNotFoundError (fixed with pythonpath in pytest.ini); 3 tests failed on case-sensitive city/dedupe and min_years taking the last number.
Changed (jobfeed/feed.py): case-insensitive city alias and dedupe; min_years takes the first number; added search() sorted newest first by posted_on.
Added app.py: GET /jobs (Flask), run locally with python app.py; pytest.ini; requirements.txt.
Judgment call: posts with a 1-year minimum count as fresher, per the existing docstring.
Limitation: dedupe matches company+title+city and does not compare URLs.
Deployed on Vercel: https://beep-test-lemon.vercel.app/
Frontend: single page at / (index.html) with city filter and search, served by the same Flask app.
