

import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path
import mimetypes
import time

class UbuntuImageFetcher:
    def __init__(self):
        self.fetched_dir = "Fetched_Images"
        self.downloaded_hashes = set()
        self.session = requests.Session()
        # Set a respectful user agent
        self.session.headers.update({
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Respectful Community Tool)'
        })
    
    def create_directory(self):
        """Create the Fetched_Images directory with Ubuntu mindfulness."""
        os.makedirs(self.fetched_dir, exist_ok=True)
        print(f" Community space prepared: {self.fetched_dir}")
    
    def get_content_hash(self, content):
        """Generate hash for duplicate detection."""
        return hashlib.md5(content).hexdigest()
    
    def validate_image_content(self, response):
        """Check HTTP headers and validate image content."""
        # Check Content-Type header
        content_type = response.headers.get('content-type', '').lower()
        if not content_type.startswith('image/'):
            print(f"Warning: Content-Type is '{content_type}', not an image")
            return False
        
        # Check Content-Length if available
        content_length = response.headers.get('content-length')
        if content_length:
            size_mb = int(content_length) / (1024 * 1024)
            if size_mb > 50:  # Reasonable size limit
                print(f"Warning: File size ({size_mb:.1f} MB) is quite large")
                return input("Continue download? (y/n): ").lower().startswith('y')
        
        return True
    
    def get_filename_from_url(self, url, response):
        """Extract or generate appropriate filename."""
        # Try to get filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename, try Content-Disposition header
        if not filename or '.' not in filename:
            content_disp = response.headers.get('content-disposition', '')
            if 'filename=' in content_disp:
                filename = content_disp.split('filename=')[1].strip('"')
        
        # If still no filename, generate one based on content type
        if not filename or '.' not in filename:
            content_type = response.headers.get('content-type', 'image/jpeg')
            ext = mimetypes.guess_extension(content_type.split(';')[0]) or '.jpg'
            filename = f"ubuntu_fetched_{int(time.time())}{ext}"
        
        return filename
    
    def fetch_single_image(self, url):
        """Fetch a single image with Ubuntu principles in mind."""
        try:
            print(f"Connecting to: {url}")
            
            # Make respectful request with timeout
            response = self.session.get(url, timeout=10, stream=True)
            response.raise_for_status()
            
            # Validate content before downloading
            if not self.validate_image_content(response):
                print("Skipping non-image content")
                return False
            
            # Get the actual content
            content = response.content
            
            # Check for duplicates
            content_hash = self.get_content_hash(content)
            if content_hash in self.downloaded_hashes:
                print("Duplicate image detected - skipping to respect storage")
                return False
            
            # Get appropriate filename
            filename = self.get_filename_from_url(url, response)
            filepath = os.path.join(self.fetched_dir, filename)
            
            # Ensure unique filename if it already exists
            counter = 1
            original_filepath = filepath
            while os.path.exists(filepath):
                name, ext = os.path.splitext(original_filepath)
                filepath = f"{name}_{counter}{ext}"
                counter += 1
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Track this download
            self.downloaded_hashes.add(content_hash)
            
            print(f"Successfully fetched: {os.path.basename(filepath)}")
            print(f"Image saved to {filepath}")
            
            return True
            
        except requests.exceptions.Timeout:
            print("Connection timeout - the server may be busy")
        except requests.exceptions.ConnectionError:
            print("Connection failed - please check the URL and your internet")
        except requests.exceptions.HTTPError as e:
            print(f"HTTP error {e.response.status_code}: Server declined the request")
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
        except PermissionError:
            print("Permission denied - check folder write permissions")
        except Exception as e:
            print(f"Unexpected error: {e}")
        
        return False
    
    def fetch_multiple_images(self, urls):
        """Fetch multiple images with respectful delays."""
        successful_downloads = 0
        total_urls = len(urls)
        
        print(f"Starting to fetch {total_urls} images with Ubuntu mindfulness...")
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{total_urls}] Processing...")
            
            if self.fetch_single_image(url.strip()):
                successful_downloads += 1
            
            # Be respectful - add small delay between requests
            if i < total_urls:
                print(" Pausing respectfully...")
                time.sleep(1)
        
        print(f"\n Summary: {successful_downloads}/{total_urls} images successfully fetched")
        return successful_downloads
    
    def run(self):
        """Main program loop embodying Ubuntu principles."""
        print("Welcome to the Ubuntu Image Fetcher")
        print("A tool for mindfully collecting images from the web")
        print("Connecting communities through shared visual resources\n")
        
        # Create directory
        self.create_directory()
        
        while True:
            print("\n" + "="*50)
            print("Choose your approach:")
            print("1. Single image URL")
            print("2. Multiple image URLs (one per line, empty line to finish)")
            print("3. Exit")
            
            choice = input("Enter your choice (1/2/3): ").strip()
            
            if choice == '1':
                url = input("\nPlease enter the image URL: ").strip()
                if url:
                    success = self.fetch_single_image(url)
                    if success:
                        print("\nConnection strengthened. Community enriched.")
                else:
                    print("No URL provided.")
            
            elif choice == '2':
                print("\nEnter image URLs (one per line, empty line to finish):")
                urls = []
                while True:
                    url = input("URL: ").strip()
                    if not url:
                        break
                    urls.append(url)
                
                if urls:
                    successful = self.fetch_multiple_images(urls)
                    if successful > 0:
                        print("\nConnections strengthened. Community enriched.")
                else:
                    print("No URLs provided.")
            
            elif choice == '3':
                print("\nThank you for using Ubuntu Image Fetcher!")
                print("May your connections strengthen the global community.")
                break
            
            else:
                print("Please choose 1, 2, or 3.")

def main():
    """Entry point respecting Ubuntu philosophy."""
    fetcher = UbuntuImageFetcher()
    fetcher.run()

if __name__ == "__main__":
    main()