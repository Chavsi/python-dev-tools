import os

# Set the correct project path
project_root = r"C:\project_root"

# Use a set to avoid duplicates
detected_python_files = set()

# Scan the project folder for Python files only
for root, _, files in os.walk(project_root):
    # Skip the virtual environment and system folders
    if "env" in root or "__pycache__" in root:
        continue  

    for file in files:
        if file.endswith(".py"):
            file_path = os.path.relpath(os.path.join(root, file), project_root).replace("\\", "/")  # Normalize path
            detected_python_files.add(file_path)  # Use a set to ensure uniqueness

# Convert set to sorted list
detected_python_files = sorted(detected_python_files)

# File output path
output_file = os.path.join(project_root, "all_python_files.txt")

# Save to file
with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"🔹 Total Python Files Found (Unique): {len(detected_python_files)}\n\n")
    f.write("\n".join(detected_python_files))

# Print summary
print("\n✅ File list saved to:", output_file)
print("\n🔹 Total Python Files Found (Unique):", len(detected_python_files))
print("\n🔹 Sample Python Files (first 20):")
print("\n".join(detected_python_files[:20]))

