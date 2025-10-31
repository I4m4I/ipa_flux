import json
import os

def generate_all_combinations_json(dataset_dir, output_file):
    """
    Generate a JSON file from the dataset directory.
    Each entry in the JSON contains:
      - "image": Path to an image in a folder.
      - "con-image": Path to another image in the same folder.
      - "prompt": The text content of the file corresponding to "image".

    This generates all possible combinations of images (including repeats) within each subfolder.

    Args:
        dataset_dir (str): Path to the dataset directory containing subfolders.
        output_file (str): Path to save the generated JSON file.
    """
    json_data = []
    total = 0
    # Iterate through all subfolders in the dataset directory
    for subfolder in os.listdir(dataset_dir):
        subfolder_path = os.path.join(dataset_dir, subfolder)
        if not os.path.isdir(subfolder_path):
            continue

        # Collect all image and text file pairs in the current subfolder
        images = []
        txt_files = {}

        for file in os.listdir(subfolder_path):
            if file.endswith(".jpg"):
                images.append(file)
            elif file.endswith(".txt"):
                txt_files[file.replace(".txt", "")] = os.path.join(subfolder_path, file)

        # Ensure there are images to process
        if len(images) < 1:
            continue

        # Generate all combinations of "image" and "con-image"
        for image_file in images:
            for con_image_file in images:
                # Get the prompt from the corresponding text file
                image_key = image_file.replace(".jpg", "")
                prompt_path = txt_files.get(image_key)

                if not prompt_path:
                    continue

                with open(prompt_path, "r", encoding="utf-8") as f:
                    prompt = f.read().strip()

                # Add the entry to the JSON data
                json_data.append({
                    "image": os.path.join(dataset_dir, subfolder, image_file),
                    "con-image": os.path.join(dataset_dir, subfolder, con_image_file),
                    "prompt": prompt
                })
                total = total+1

    # Save the JSON data to the output file
    with open(output_file, "w") as f:
        json.dump(json_data, f, indent=4)
    print(total)
    print(f"JSON file successfully created at {output_file}")

# Example usage
dataset_dir = "data/final_dataset_withtext"  # Replace with the path to your dataset
destination_file = "data/output_all.json"
generate_all_combinations_json(dataset_dir, destination_file)
