import shodan
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variables
API_KEY = os.getenv('SHODAN_API_KEY')

if not API_KEY:
    print("Error: SHODAN_API_KEY environment variable not set.")
    print("Please create a .env file with your Shodan API key:")
    print("SHODAN_API_KEY=your_api_key_here")
    exit(1)


api = shodan.Shodan(API_KEY)

# Theoretical query for exposed vacation photo servers
query = 'http.title:"vacation photos" has_screenshot:true'

try:
    print("Searching Shodan...")
    results = api.search(query)
    print(f"Total matches found: {results['total']}")

    for result in results['matches']:
        if 'screenshot' in result:
            print(f"IP with screenshot: {result['ip_str']}, Port: {result['port']}")
            # Print HTTP title if available
            http_title = result.get('http', {}).get('title', 'N/A')
            print(f"Title: {http_title}")
            print("---")

except shodan.APIError as e:
    print(f"Shodan API Error: {e}")
except Exception as e:
    print(f"General Error: {e}")
