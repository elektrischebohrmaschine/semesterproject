#!/bin/usr/env python

import pyttsx3

engine = pyttsx3.init()

engine.setProperty('rate', 150)
engine.setProperty('volume', 3.0)


def tts(text):
	print(text)
	engine.say(text)
	engine.runAndWait()

