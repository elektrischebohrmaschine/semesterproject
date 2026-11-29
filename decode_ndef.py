#!/bin/usr/env python
	
from connecting_to_reader import setup
import ndef
from adafruit_pn532.i2c import PN532_I2C
from adafruit_pn532.adafruit_pn532 import MIFARE_CMD_AUTH_A
import webbrowser

KEYS = [
    bytes([0xD3, 0xF7, 0xD3, 0xF7, 0xD3, 0xF7])
]

def reading_uid(pn532):
	uid = None
	while uid is None:
		uid = pn532.read_passive_target(timeout=0.5)
	return uid

def reading_ndef_bytes(pn532, uid):
	raw = bytearray()

	for block in range(4, 64):
		if block % 4 == 3:
			continue
	
		if block % 4 == 0:
			auth = False
			for key in KEYS:
				if pn532.mifare_classic_authenticate_block(uid, block, MIFARE_CMD_AUTH_A, key):
					auth = True
					break	
			if not auth:
				print("could not authenticate block", block)
				break

		data = pn532.mifare_classic_read_block(block)
		if data is None:
			#print("could not read block", block)
			break	
		raw += data
	
#	print("raw memory:", raw)
		
	index = 0
	while index < len(raw):
        	type = raw[index]
	
        	if type == 0x00:
                	index += 1
	                continue	
	
        	if type == 0xFE:
                	break

	        length = raw[index + 1]
	        start = index + 2
	
	        if length == 0xFF:
	                length = (raw[index + 2] << 8) | raw[index + 3]
	                start = index + 4
	
	        if type == 0x03:
	                return bytes(raw[start:start + length])
	
        	index = start + length
	
	return None

def reading_records(pn532):
	uid = reading_uid(pn532)
	data = reading_ndef_bytes(pn532, uid)
	if not data:
		print("No NDEF message found")
		return
	for record in ndef.message_decoder(data):
		if isinstance(record, ndef.TextRecord):
			#print(record.text)
        		return record.text
		elif isinstance(record, ndef.UriRecord):
			webbrowser.open(record.iri)
			print(record.iri)
			#return record.iri
		elif isinstance(record, ndef.SmartposterRecord):
			#print(record.title, resource.iri)
			return record.title or record.resource.iri
		else:
			print("other record type:", record.type)
	return None

