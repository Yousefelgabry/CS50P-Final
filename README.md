# Data set downloader
#### Video Demo:  https://youtu.be/gevRw-XzqjU
#### Description:
Dataset Downloader is a Python application that I built to make downloading datasets from Kaggle and Hugging Face easier. Instead of visiting each platform and manually managing download locations, users can simply choose a platform, paste a dataset URL, and download the dataset to their preferred folder.

I chose this idea because downloading datasets is something I often need when working on data-related projects. I wanted to build a tool that could make this process simpler while giving me the opportunity to practice the Python concepts I learned in CS50P.

The application supports two platforms. It uses kagglehub to download datasets from Kaggle and huggingface_hub to download datasets from Hugging Face. Users can select which platform they want to use from the main menu and provide the dataset link.

I also added URL validation using regular expressions. This helps prevent users from entering incorrectly formatted links before attempting a download.

Another feature I worked on was allowing users to choose their own download directory. I used Tkinter to open a folder-selection window, making it easier to select a location without typing the full path. The selected directory is saved in a config.json file, so users don't have to choose it again every time they run the program.

The application also records successful downloads in a file called app.log. I used Python's logging module to keep track of download activities and their timestamps. I included error handling to deal with invalid inputs and configuration problems.

The main file, Final_project.py, contains the application's functions, menu, URL validation, download operations, directory selection, and configuration handling. The config.json file stores the selected download directory, while app.log keeps a record of successful download activities.

I decided to use a command-line interface instead of building a complete graphical interface because I wanted to keep the application simple and focus more on its functionality. However, I still used Tkinter for folder selection because I thought it would make choosing a download location easier. I also chose JSON for configuration storage because it is simple to work with in Python and doesn't require an external database.

The project uses kagglehub, huggingface_hub, and pyfiglet, along with Python modules such as tkinter, re, json, logging, datetime, pathlib, and sys.

Building this project helped me understand how to combine different Python libraries and concepts in one application. It also gave me experience working with external packages, handling user input, saving data, and dealing with errors.
