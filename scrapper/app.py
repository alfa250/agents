from smolagents import InferenceClientModel, CodeAgent
from smolagents.tools import tool
import httpx
import csv
from bs4 import BeautifulSoup
import os
token = os.getenv('hf_token')




@tool
def fetch_html(url: str) -> str:
    """Fetch the HTML content of a webpage.
    Args:
        url (str): The URL of the webpage to fetch.
    """
    response = httpx.get(url)
    response.raise_for_status()
    return response.text



@tool
def save_to_csv(data: list) -> None:
    """Save a list of dictionaries to a CSV file.
    Args:
        data (list): List containing the data to save.
        
    """
    try:
        if not data:
            return 'no data to save'
        headers = data[0].keys() 
        with open('reviews.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)
        return 'data saved to reviews.csv'
    except Exception as e:
        return f'error in saving csv : {str(e)}'
    

model = InferenceClientModel(token = token)
agent = CodeAgent(
       tools = [fetch_html, save_to_csv],
         model = model,
         add_base_tools = False,
)  


task = '''
Scrape reviews from the webpage at "https://example.com/reviews".
Extract the reviewer's name, rating, and comment for each review. Save the extracted data into a CSV file named "reviews.csv".
'''


if __name__ == "__main__":
    print('running web scrapper agent...')
    result = agent.run(task)
    print('agent results')
    print(result)










