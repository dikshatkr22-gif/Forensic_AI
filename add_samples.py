import urllib.request
import os

# Create folder if missing
folder = "evidence_vault"
if not os.path.exists(folder):
    os.makedirs(folder)

# Professional stock images that simulate forensic scenarios
sample_data = {
    "intruder_test.jpg": "https://images.unsplash.com/photo-1543269865-cbf427effbad?q=80&w=1000",
    "server_facility.jpg": "https://images.unsplash.com/photo-1558494949-ef010cbdcc48?q=80&w=1000",
    "office_breach.jpg": "https://images.unsplash.com/photo-1497366216548-37526070297c?q=80&w=1000"
}

print("--- Starting Evidence Ingestion ---")
for filename, url in sample_data.items():
    path = os.path.join(folder, filename)
    try:
        urllib.request.urlretrieve(url, path)
        print(f"✅ Success: Added {filename} to vault.")
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")

print("--- Ingestion Complete. Run 'python main.py' to start. ---")