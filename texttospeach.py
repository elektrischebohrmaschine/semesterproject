#!/bin/usr/env python

import pyttsx3

def tts(text):
	tts = pyttsx3.init()
	print(text)
	tts.say("Hello world")
	tts.say(text)
	tts.runAndWait()

