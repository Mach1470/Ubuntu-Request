import os
import requests
import urllib.parse

def download_image():
    """
    Prompts the user for a URL, downloads the image from it, and saves it
    to a 'Fetched_Images' directory.
    """
    # 1. Prompt the user for the image URL.
    image_url = input("Please enter the URL of the image you want to download: ").strip()
    if not image_url:
        print("Error: No URL provided. Exiting.")
        return

    # 2. Define the directory and create it if it doesn't exist.
    download_dir = "Fetched_Images"
    os.makedirs(download_dir, exist_ok=True)
    print(f"Directory '{download_dir}' created or already exists.")

    try:
        # 3. Send a GET request to the URL.
        #    'stream=True' is used to efficiently handle large files.
        response = requests.get(image_url, stream=True)
        
        # 4. Check for HTTP errors (e.g., 404 Not Found, 500 Server Error).
        response.raise_for_status()

        # 5. Extract the filename from the URL.
        #    urllib.parse.urlparse breaks down the URL, and os.path.basename
        #    gets the last part of the path, which is usually the filename.
        url_path = urllib.parse.urlparse(image_url).path
        filename = os.path.basename(url_path)
        
        # If the URL path doesn't have a filename, generate a default one.
        if not filename:
            filename = "downloaded_image.jpg"
            print(f"No filename found in URL. Using default: '{filename}'")

        file_path = os.path.join(download_dir, filename)

        # 6. Save the image in binary mode.
        with open(file_path, 'wb') as file:
            # Write the content in chunks to avoid memory issues.
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"Success! Image downloaded and saved as '{file_path}'.")

    except requests.exceptions.RequestException as e:
        # Catch network-related errors and HTTP errors.
        print(f"Error downloading the image: {e}")
    except Exception as e:
        # Catch any other unexpected errors.
        print(f"An unexpected error occurred: {e}")

# The entry point of the script.
if __name__ == "__main__":
    download_image()