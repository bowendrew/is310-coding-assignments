# GETting Culture Across APIs: Japanese Sports Cars

## Project Overview

For this assignment, I explored how different APIs organize and represent information about Japanese sports cars, specifically the Toyota Supra. I used the Wikipedia MediaWiki Action API to search for information about the Toyota Supra and the National Highway Traffic Safety Administration (NHTSA) Vehicle API to retrieve information about Toyota vehicle models. I then connected the results from both APIs using the vehicle's make and model and saved the selected information in a JSON file.

## Comparing the APIs

Both APIs allowed me to retrieve information without an API key, but they organize their data differently. Wikipedia returns information about articles, including things like titles, page IDs, and word counts, while NHTSA returns more structured information about vehicle manufacturers and models. Both APIs support JSON responses, which improved ability to use the data in Python. Wikipedia is maintained through a community-editing model, while NHTSA is operated by the U.S. government. These differences influence what information each API includes and how they are structured. The Wikipedia information provided historical and cultural context about Japanese sports cars, while NHTSA focuses on vehicle identification and information relevant to the U.S. market. As a result, Japanese domestic-market vehicles or specific vehicle generations may not be represented in the same way across both APIs.

## Files

- `getting_culture.py` — Python script that requests data from both APIs, connects the Toyota Supra records, and saves the results.
- `toyota_supra_wikipedia_nhtsa.json` — Selected Toyota Supra information from both APIs.

## APIs Used

- Wikipedia MediaWiki Action API: https://www.mediawiki.org/wiki/API:Main_page
- NHTSA Vehicle API: https://vpic.nhtsa.dot.gov/api/