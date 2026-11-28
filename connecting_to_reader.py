#!/usr/bin/env python

import board
import busio
from adafruit_pn532.i2c import PN532_I2C


def setup():
	i2c = busio.I2C(board.SCL, board.SDA)
	pn532 = PN532_I2C(i2c, debug=False)
	pn532.SAM_configuration()
	print("waiting for tag")
	return pn532
