"""
Task 4: Basic Web Scraper
Saiket Systems - Python Development Internship
Description: Scrape data from websites using Beautiful Soup and Requests.
Extract news headlines, links, and display in readable format.
"""

import requests
from bs4 import BeautifulSoup

def download_website(url):
    try:
        response = requests.get(url)
        return response.text
    
    except:
        print("Error: Unable to download the website")
        return None
    

def get_headlines(html):
    soup = BeautifulSoup(html, 'html.parser')
    headlines = soup.find_all(['h1', 'h2', 'h3'])

    headlines_list = []
    for headline in headlines:
        text = headline.get_text(strip = True)

        if text:
            headlines_list.append(text)

    return headlines_list


def get_links(html):
    soup = BeautifulSoup(html, 'html.parser')
    links = soup.find_all('a')

    link_list = []
    for link in links:
        url = link.get('href')
        text = link.get_text(strip = True)

        if url and text:
            link_list.append({
                'text': text,
                'url': url
            })

    return link_list


def display_headlines(headlines):
    print("="*60)
    print("HEADLINES FOUND")
    print("="*60)

    if not headlines:
        print("Headlines not found")
        return
    
    for i, headline in enumerate(headlines[:10], 1):
        print(f"\n{i}. {headline}")


def display_links(links):
    print("="*60)
    print("LINKS FOUND")
    print("="*60)

    if not links:
        print("Links not found!")
        return
    
    for i, link in enumerate(links[:10], 1):
        print(f"\n{i}. {link['text']}")
        print(f"     {link['url']}")


def main():
    print("="*60)
    print("SIMPLE WEB SCRAPER")
    print("="*60)

    website = input("Enter website URL: ").strip()

    if not website.startswith('http'):
        website = "https://" + website
    print(f"Downloading {website}")
    
    html = download_website(website)

    if html is None:
        return
    
    print("Downloaded successfully! ")

    print("Extracting Headlines")
    headlines = get_headlines(html)
    display_headlines(headlines)

    print("Extracting Links")
    links = get_links(html)
    display_links(links)

    print("="*60)
    print("SCRAPING COMPLETE")
    print("="*60)


if __name__ == "__main__":
    main()