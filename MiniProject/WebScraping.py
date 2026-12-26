
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from datetime import datetime


def extract_website_data(url):

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No Title"

        # Remove unnecessary HTML elements
        for tag in soup([
            "script", "style", "noscript",
            "header", "footer", "nav", "iframe"
        ]):
            tag.decompose()

        # Extract clean text
        text = soup.get_text(separator="\n", strip=True)

        # Remove empty lines
        text = "\n".join(
            line.strip()
            for line in text.splitlines()
            if line.strip()
        )

        # Generate filename automatically
        domain = urlparse(url).netloc.replace(".", "_")
        filename = f"{domain}_data.txt"

        # Save extracted data
        with open(filename, "w", encoding="utf-8") as file:

            file.write(f"Website: {url}\n")
            file.write(f"Title: {title}\n")
            file.write(f"Extracted on: {datetime.now()}\n")
            file.write("=" * 60 + "\n\n")
            file.write(text)

        print("Data extracted successfully!")
        print(f"File saved: {filename}")

    except requests.exceptions.RequestException as error:
        print(f"Request error: {error}")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":

    url = input("Enter website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    extract_website_data(url)
