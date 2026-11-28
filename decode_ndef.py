#!/bin/usr/env python
	
from connecting_to_reader import setup
import ndef
from adafruit_pn532.i2c import PN532_I2C
from adafruit_pn532.adafruit_pn532 import MIFARE_CMD_AUTH_A

KEYS = [
    bytes([0xD3, 0xF7, 0xD3, 0xF7, 0xD3, 0xF7]),
    bytes([0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF]),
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
			ok = False
			for key in KEYS:
				if pn532.mifare_classic_authenticate_block(uid, block, MIFARE_CMD_AUTH_A, key):
					ok = True
					break	
			if not ok:
				print("could not authenticate block", block)
				break

		data = pn532.mifare_classic_read_block(block)
		if data is None:
			#print("could not read block", block)
			break	
		raw += data
	
#	print("raw memory:", raw)
	
	i = 0 
	while i < len(raw):
		t = raw[i]
		if t == 0x00:
			i += 1
			continue
		if t == 0xFE:
			break
		length = raw[i + 1]
		start = i + 2
		if length == 0xFF:
			length = (raw[i + 2] << 8) | raw[i + 3]	
			start = i + 4
		if t == 0x03:
			return bytes(raw[start:start + length])
		i = start + length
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
			print(record.iri)
			#return record.iri
		elif isinstance(record, ndef.SmartposterRecord):
			#print(record.title, resource.iri)
			return record.title or record.resource.iri
		else:
			print("other record type:", record.type)
	return None

