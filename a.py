import requests
from PIL  import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config  import HF_API_KEY
def generate_image_from_text(prompt):
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs": prompt}
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        image_data = response.content
        image = Image.open(BytesIO(response.content))
        return image
    else:
       raise Exception(f"Error: {response.status_code}, {response.text}")
def daylight_effect(image):
  image = ImageEnhance.Brightness(image).enhance(1.3)
  image = ImageEnhance.Contrast(image).enhance(1.1)
  image.filter(ImageFilter.GaussianBlur(radius=1))
  return image
def night_mood_effect(image):
   image = ImageEnhance.Brightness(image).enhance(0.7)
   image = ImageEnhance.Contrast(image).enhance(0.9)
   image.filter(ImageFilter.GaussianBlur(radius=2))
   return image
def main():
  print("Welcome to the ai stylist project!")
  prompt = input("Enter a prompt to generate an image:\n").strip()
  try:
    print("Generating image...\n")
    image = generate_image_from_text(prompt)
    print("Applying daylight edition...")
    daylight_img = daylight_effect(image)
    daylight_img.show()
    daylight_img.save(f"{prompt.replace('', '_'")}_daylight.png")
    print("Daylight edition saved. \n)

    print("applying night edition...")
    night_img = night_mood_effect(image)
    night_img.show()
    night_img.save(f"{prompt.replace('', '_'")}_night.png")
    print("Night edition saved. \n)
    except Exception as e:
    print(f"An error occurred: {e}")
if __name__ == "__main__":
     main()