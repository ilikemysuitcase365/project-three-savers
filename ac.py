import requests
import colorama import Fore, Style, init
from config import HF_API_KEY
init(autoreset=True)
DEFAULT_MODEL = "google/pegsus-xsum"
def build_api_url(model_name):
  return f"API_URL = f"https://api-inference.huggingface.co/models/{model_name}"
def query(payload, model_name=DEFAULT_MODEL):
  api_url = build_api_url(model_name)
  headers = {"Authorization": f"Bearer {HF_API_KEY}"}
  response = requests.post(api_url, headers=headers, json=payload)
  return response.json()
def summarize_text(text, model_name=DEFAULT_MODEL):
  payload = {"inputs": text, "parameters": {"min_length": min_length, "max_length": max_length}
    print(Fore.BLUE + f"\nSummarizing the following text: {model_name}")
    result = query(payload, model_name=model_name)
    if isinstance(result, list) and result and "summary_text" in result[0]:
        return result[0]["summary_text"]
    else:
        print(Fore.RED + "Error: Unable to summarize the text.")
        return None
if __name__ == "__main__":
  print(Fore.GREEN + Style.BRIGHT "hi whats your name?")
  user_name = input("Your name: ").strip()
  if not user_name:
      user_name = "user"
  print(Fore.GREEN + Style.BRIGHT f"Hello, {user_name}! Let's summarize some text.")
  print(Fore.YELLOW + "Enter the text you want to summarize ")
  user_text = input("> ").strip()
  if not user_text:
       print(Fore.RED + "Error: No text provided.")
  else:
        model_choice = input("Model name (leave blan for default)").strip()
        if not model_choice:
            model_choice = DEFAULT_MODEL
        print(Fore.YELLOW + "\nChoose your summarization Style:")
        print("1. Short")
        print("2. Medium")
        style_choice = input("Enter the number of your choice: ").strip()
        if style_choice == "2":
          min_length = 80
          max_length = 200
          print(Fore.YELLOW + "Summarizing text with medium length...")
        else:
          min_length = 50
          max_length = 150
          print(Fore.YELLOW + "Summarizing text with short length...")
          summary = summarize_text(user_text, min_length, max_length model_name=model_choice)
          if summary:
             print(Fore.GREEN + Style.BRIGHT f"ai summarizer output for {user_name:")
             print(Fore.CYAN + summary)
          else:
           print(Fore.RED + "Error: Unable to summarize the text.")