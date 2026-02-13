Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import hashlib
import os
import json
... 
... HASH_DB = "file_hashes.json"
... 
... def calculate_hash(file_path):
...     sha256 = hashlib.sha256()
...     with open(file_path, "rb") as f:
...         while chunk := f.read(4096):
...             sha256.update(chunk)
...     return sha256.hexdigest()
... 
... def create_baseline(folder):
...     hashes = {}
...     for file in os.listdir(folder):
...         path = os.path.join(folder, file)
...         if os.path.isfile(path):
...             hashes[file] = calculate_hash(path)
... 
...     with open(HASH_DB, "w") as db:
...         json.dump(hashes, db, indent=4)
... 
...     print("✅ Baseline created successfully")
... 
... def monitor_changes(folder):
...     with open(HASH_DB, "r") as db:
...         old_hashes = json.load(db)
... 
...     for file in os.listdir(folder):
...         path = os.path.join(folder, file)
...         if os.path.isfile(path):
...             current_hash = calculate_hash(path)
... 
...             if file not in old_hashes:
...                 print(f"⚠️ New file detected: {file}")
... 
...             elif old_hashes[file] != current_hash:
...                 print(f"🚨 File modified: {file}")
... 
...     print("🔍 Integrity check completed")
... 
