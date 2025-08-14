import os
import requests
from dotenv import load_dotenv

load_dotenv()

def scrape_linkedin_profile(linkedin_url: str, mock: bool = False):
    """
    Scrape LinkedIn profile data from the given URL.
    
    Args:
        linkedin_url (str): The LinkedIn profile URL to scrape.
        mock (bool): If True, return mock data instead of scraping.
    
    """
    try:
        if mock:
            linkedin_url = "https://gist.githubusercontent.com/thebinij/5348abbac4dc250635e547619087b81c/raw/894a1a4c9d40c6f637e2a10f3a3cdfa821a2f902/satya-nadella-scrappin.json"
            response = requests.get(linkedin_url, timeout=10)

        else:
            api_endpoint = "https://api.scrapin.io/v1/enrichment/profile"
            params = {
                "apikey":  os.environ["SCRAPIN_API_KEY"],
                "linkedInUrl": linkedin_url

            }
            response = requests.get(api_endpoint, params=params, timeout=10)

        response.raise_for_status()
        raw_data = response.json()

        person_data = raw_data.get("person")
        if not person_data:
                print("No 'person' data found in response.")
                return {}

            # Clean and filter data
        cleaned_data = {
                k: v for k, v in person_data.items()
                if v not in ([], "", None) and k not in ["certifications"]
            }
        return cleaned_data

    except requests.RequestException as e:
        print(f"HTTP error occurred: {e}")
        raise Exception()
    except ValueError:
        print("Failed to parse JSON response.")
        raise Exception()
    except KeyError as e:
        print(f"Missing expected key: {e}")
        raise Exception()
    
    return {}
