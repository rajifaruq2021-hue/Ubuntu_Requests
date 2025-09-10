
# We need these tools to talk to the internet and work with files.
import requests
import os
from urllib.parse import urlparse

# All our instructions are inside this main function.
def main():
    # Greet the user.
    print("Welcome to the Ubuntu Image Fetcher\n")
    url = input("Please enter the image URL: ")

    # This 'try' block means we will ATTEMPT to do all the steps inside it.
    try:
        # Create a folder named "Fetched_Images". 
        # The exist_ok=True part means it won't show an error if the folder is already there.
        os.makedirs("Fetched_Images", exist_ok=True)

        # Go to the URL and get the image. We'll wait a max of 10 seconds.
        print("Fetching the image...")
        response = requests.get(url, timeout=10)
        
        # This checks if the URL was valid (like a 200 OK status). 
        # If it's a "404 Not Found" error, it will stop and jump to the 'except' block.
        response.raise_for_status()
        print("✓ Successfully fetched!")
        
        # Get the filename from the end of the URL.
        filename = os.path.basename(urlparse(url).path)
        
        # If the URL has no filename, we'll create a default one.
        if not filename:
            filename = "downloaded_image.jpg"
            
        # Create the full path where we will save the file.
        # This will look like "Fetched_Images/image_name.jpg"
        filepath = os.path.join("Fetched_Images", filename)
        
        # Save the image. 'wb' means "write in binary mode", which is required for images.
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    # If anything in the 'try' block fails, the code jumps here instead of crashing.
    except Exception as e:
        print(f"\n✗ An error occurred: {e}")
        print("Please check the URL and your internet connection.")

# This line officially starts the program by running our main function.
if __name__ == "__main__":
    main()
