# Lesson 13: End-to-End Image Classification Project
# Helper script to download sample images for testing the API.

import os
import requests

def download_image(url, save_path):
    """Downloads an image from a URL and saves it."""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Downloaded {os.path.basename(save_path)}")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")

def main():
    """Main function to download sample images."""
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)

    image_urls = {
        "cat.jpg": "https://www.purina.co.uk/sites/default/files/2022-06/British-Shorthair.jpg",
        "airplane.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/A-10_Thunderbolt_II_in_flight_-_080904-F-3108G-013.jpg/1200px-A-10_Thunderbolt_II_in_flight_-_080904-F-3108G-013.jpg",
        "dog.jpg": "https://hips.hearstapps.com/hmg-prod/images/dog-puppy-on-garden-royalty-free-image-1586966191.jpg",
    }

    for filename, url in image_urls.items():
        save_path = os.path.join(data_dir, filename)
        if not os.path.exists(save_path):
            download_image(url, save_path)
        else:
            print(f"{filename} already exists.")

if __name__ == "__main__":
    main()
