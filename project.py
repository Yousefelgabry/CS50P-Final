import kagglehub
from huggingface_hub import snapshot_download
import tkinter as tk
from tkinter import filedialog
import pyfiglet
import re
import sys
from pathlib import Path
import json
import datetime
import logging
import os

def ask_user_for_option():
    while True:
        try:
            user_options = ["MAIN"]
            options ="H = hugging face     K = kaggle     Q = exit     C = change download directory"
            print(options + "\ntype 'main' at anytime to go back to main menu")
            for char in options:
                if char.isupper():
                    user_options += char
                else:
                    continue
            user_input = input("\nChoose an option: ").strip()
            user_input = user_input.upper()
            if user_input in user_options:
                return user_input
            else: raise ValueError
        except ValueError:
            print("invalid input")

def clear_term():
    os.system('cls' if os.name == 'nt' else 'clear')
def get_path():
    CONFIG_FILE = Path(__file__).parent / "config.json"
    root = tk.Tk()
    root.withdraw()
    path = filedialog.askdirectory(title="Select Download Folder")

    with open(CONFIG_FILE, "w") as file:
        json.dump({"directory": path}, file)
    print(f"Downloading path is {path}\n")
    return path


def validate(link, pattern):
    if re.fullmatch(pattern, link):
        return True
    else: return False


def download_from_kaggle(download_path):
    try:
        kagglehub.login()
    except ValueError:
        pass
    while True:
        try:
            link_full = input("dataset link: ").strip()   #https://www.kaggle.com/datasets/boruikang/santa-2026-leaderboard-and-baseline-intel
            if validate(link_full, r"https?://(?:www\.)?kaggle\.com/datasets/[a-zA-Z0-9_-]+/[a-zA-Z0-9_-]+"):
                link = re.sub("https://www.kaggle.com/datasets/","",link_full)        #boruikang/santa-2026-leaderboard-and-baseline-intel                     
                author_name, dataset_name = link.split("/")
                path = kagglehub.dataset_download(link, output_dir=download_path +"/" + dataset_name, force_download=False)
                logging.info(f"downloaded {link} | to {download_path}/ {dataset_name}")
                print("Downloaded to: ", path)
                clear_term()
                break
            elif link_full == "main":
                break
            else: raise ValueError
        except ValueError:
            print("Wrong link make sure the link format is    https://www.kaggle.com/datasets/author/datasetName")
        except FileExistsError:
            print("File Exists")

def current_time():
    time = datetime.datetime.now
    return time

def download_from_huggingface(download_path):
    while True:
        try:
            link = input("Data link: ").strip() #https://huggingface.co/datasets/agangal/baseball-12-nocaptions
            if validate(link, r"https?://(?:www\.)?huggingface\.co/datasets/[a-zA-Z0-9_-]+/[a-zA-Z0-9_-]+"):
                repository = re.sub("https://huggingface.co/datasets/","",link)    #agangal/baseball-12-nocaptions 
                author_name, dataset_name = repository.split("/")
                path = snapshot_download(repo_id=repository,repo_type="dataset",local_dir=download_path+"/" +dataset_name)
                logging.info(f"downloaded {repository} | to {download_path}/ {dataset_name}")
                print("\nDownloaded to: ", path,"\n")
                clear_term()
                break
            elif link == "main":
                break
            else: raise ValueError
        except ValueError:
            print("Wrong link make sure the link format is    https://huggingface.co/datasets/authorName/datasetName")


def shutdown():
    print(return_formated("Good By !"))
    sys.exit()

def return_formated(x):
    text = pyfiglet.Figlet(font='slant')
    return text.renderText(x)

def main():
    print(return_formated("Welcome"))
    CONFIG_FILE = Path(__file__).parent / "config.json"
    logging.basicConfig(filename=Path(__file__).parent / "app.log",level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")
    while True:
        try:
            with open(CONFIG_FILE, "r") as file:
                download_path = json.load(file)["directory"]
                print(f"Downloading path is {download_path}\n")
        except (FileNotFoundError, json.JSONDecodeError, KeyError):
            download_path = get_path()
        while True:
            user_answer = ask_user_for_option()
            match user_answer:
                case ("H"):
                    download_from_huggingface(download_path)
                case("K"):
                    download_from_kaggle(download_path)
                case("Q"): 
                    shutdown()
                case("MAIN"): 
                    print("\nyou are already in the main menu\n")
                case("C"):
                    get_path()


if __name__ == "__main__":
    main()