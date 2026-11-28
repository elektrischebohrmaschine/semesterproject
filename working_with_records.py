#!/bin/usr/env python

import ndef
import tts from texttospeach

def switching_actions(ndeftype):
	match ndeftype:
		case record.text:
			tts(record.text)
			ndef.UriRecord
			ndef.SmartposterRecord
