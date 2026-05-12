import urllib.request
import os

folder = "evidence_vault"
if not os.path.exists(folder):
    os.makedirs(folder)

# Reliable Pexels direct links
test_images = {
    "server_room.jpg": "https://images.pexels.com/photos/2881229/pexels-photo-2881229.jpeg?auto=compress&cs=tinysrgb&w=800",
    "security_camera.jpg": "https://images.pexels.com/photos/430205/pexels-photo-430205.jpeg?auto=compress&cs=tinysrgb&w=800",
    "person_walking.jpg": "https://images.pexels.com/photos/1553783/pexels-photo-1553783.jpeg?auto=compress&cs=tinysrgb&w=800",
    "masked_person.jpg": "https://images.pexels.com/photos/3951628/pexels-photo-3951628.jpeg?auto=compress&cs=tinysrgb&w=800"
}

# Add a standard Browser Header to prevent 400/403 errors
opener = urllib.request.build_opener()
opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')]
urllib.request.install_opener(opener)

print("--- Starting Forensic Data Ingestion ---")
for filename, url in test_images.items():
    path = os.path.join(folder, filename)
    try:
        urllib.request.urlretrieve(url, path)
        print(f"✅ Downloaded: {filename}")
    except Exception as e:
        print(f"❌ Error downloading {filename}: {e}")

print("\n--- Folder check: ", os.listdir(folder))