#!/bin/usr/env python

from decode_ndef import *
from connecting_to_reader import setup
from texttospeach import tts
from openurl import openweb


def main():
	pn532= setup()
	print("HELLO USER!\n")
	while(1):
		inhalt = reading_records(pn532)
		tts(inhalt)


main()
