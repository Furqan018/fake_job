import os

print("=== Checking Project Files ===")
files = os.listdir('.')
print("All files in directory:")
for file in files:
    print(f"  - {file}")

print("\n=== Looking for model files ===")
model_files = [f for f in files if 'fake_job' in f.lower() or 'feature' in f.lower()]
if model_files:
    print("Found these potential model files:")
    for file in model_files:
        print(f"  - {file}")
else:
    print("No model files found!")
    
print("\n=== Required files ===")
required = ['app.py', 'requirements.txt', 'utils.py']
for file in required:
    if file in files:
        print(f"✅ {file}")
    else:
        print(f"❌ {file} (missing)")