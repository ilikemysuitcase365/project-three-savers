import os
import requests
from config import HF_API_KEY
def main():
    """Prompts the user for an images folder"""
    folder_path = input("Enter the path to your images folder (press Enter for images):").strip()
    if not folder_path:
        folder_path = "images"
    if not os.path.isdir(folder_path):
        print(f"Folder '{folder_path}' does not exist. exiting...")
        return
    MODEL_ID = "nlpconnect/vit-gpt2-image-captioning"
    API_URL = f"https://api-inferance.huggingface.co/models/{MODEL_ID}"
    hederd = {"Autorization": f"Bearer {HF_API_KEY}"}
    image_files = [f for f in os.listdir(folder_path) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    if not image_files:
        print(f"No valid image file found in {folder_path}. Exiting...")
        return
    captions = []
    for img_name in image_files:
        img_path = os.path.join(folder_path, img_name)
        print(f"\nProcessing: {img.path}")
        try:
            with open(img_path, "rb") as img_file:
                image_bytes = img_file.read()
        except Exception as e:
            print(f"Could not load image '{img_name}'. Error: {e}")
            continue
        try:
            response = requests.post(API_URL, headers=headers, data=image_bytes)
            result = response.json()
        except  requests.exceptions.RequestException as req_e:
                print(f"Network error while processing '{img_name}': {req_e}")
                continue
        if isinstance(result, dict) and "error" in result:
            print(f"[Api_error] {result['error']} for '{img_name}'")
            continue
        caption = result[0].get("generated_text", "No caption found")
        print(f"Caption: {caption}")
        captions.append((img_name, caption))
        if captions:
            summary_file = os.path.join(folder_path, "captions_summary.txt")
            with open(summary_file, "w", encoding="utf-8") as sf:
                for img_name, caption in captions:
                    sf.write(f"{img_name}: {caption}\n")
            print(f"\nAll captions aved to {summary_file}")
        else:
            print("\nNo captions were generated")
if __name__ == "__main__":
    main()