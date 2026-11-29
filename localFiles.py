#!/bin/user/env python

from pathlib import Path
import os
import subprocess

USB_DIR = Path("media/v/MICHAEL USB/")

def open_media(nfc_text):

    file_path = os.path.join(USB_PATH, nfc_text)

    if os.path.isfile(file_path):

        if file_path.lower().endswith((".jpg", ".jpeg", ".png")):
            subprocess.Popen(["feh", "-F", file_path])

        elif file_path.lower().endswith((".mp4", ".mkv")):
            subprocess.Popen(["mpv", "--fs", file_path])

        else:
            print("Unbekanntes Dateiformat")

    else:
        print("Datei nicht gefunden:", file_path)

def open_media(relative_path):

    file_path = USB_DIR / relative_path

    if file_path.is_file():
        print("File found: ", file_path)
	

    else:
        print("File not found!")
