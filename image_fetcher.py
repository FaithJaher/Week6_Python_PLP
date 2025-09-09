import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content):
    """
    Extracts filename from the URL, or generates one if not available.
    Uses a hash of the content to avoid duplicate filenames.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If URL has no filename
        filename = "downloaded_image.jpg"
    
    # Ensure uniqueness by appending hash
    filehash = hashlib.md5(content).hexdigest()[:8]
    name, ext = os.path.splitext(filename)
    if not ext:  # default extension
        ext = ".jpg"
    filename = f"{name}_{filehash}{ext}"
    
    return filename


def fetch_image(url):
    try:
        # Fetch the image
        headers = {"User-Agent": "UbuntuFetcher/1.0"}  # Respectful request
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check content type
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"✗ The URL does not point to an image: {url}")
            return

        # Get safe filename
        filename = get_filename_from_url(url, response.content)

        # Save file
        filepath = os.path.join("Fetched_Images", filename)
        if os.path.exists(filepath):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Get one or multiple URLs from user
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
