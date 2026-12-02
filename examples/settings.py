"""
settings.py

Configuration definitions for Xeryon CANopen CiA-402 example scripts.

Includes interface settings, default parameters, bitrates, control modes, and
protocol constants for use across all example implementations.

© 2025 Xeryon – All rights reserved.
For demonstration purposes only. See README for disclaimer.
"""

from common.parameters import EncoderRes, CANBitrate

# -----------------------------------------------------------------------------
# Configuration
#
# TODO: Select the correct resolution
#  ENC_RES = EncoderRes.ENC_RES_1MU
#
# TODO: Please set the following CAN configuration values
#  Windows example:
#     CAN_INTERFACE = "slcan"
#     CAN_CHANNEL = "COM3"
#  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
#  Linux example:
#     SLCAN
#         CAN_INTERFACE = "slcan"
#         CAN_CHANNEL = "/dev/ttyACM0"
#     Socketcan
#         CAN_INTERFACE = "socketcan"
#         CAN_CHANNEL = "can0"
#
# -----------------------------------------------------------------------------
# Encoder resolution
#  - EncoderRes.ENC_RES_10MU
#  - EncoderRes.ENC_RES_1MU
#  - EncoderRes.ENC_RES_250NAN
#  - EncoderRes.ENC_RES_100NAN
ENC_RES = EncoderRes.ENC_RES_1MU

# Default Node ID is 32
NODE_ID = 32

# Interface (str): Interface type (e.g., "slcan", "socketcan").
CAN_INTERFACE = "slcan"

# Channel (str): CAN channel (e.g., "COM3", "/dev/ttyACM0", "can0").
CAN_CHANNEL = "COM3"

# Default bitrate is 125kbps
CAN_BITRATE = CANBitrate.BITRATE_125K

# Filename of the EDS file
EDS_PATH = "../eds/xeryon_xla_5_eds.eds"

# -----------------------------------------------------------------------------
# Firmware check
#  At start-up the examples read the firmware ID (0x5004) of the device and stop
#  when it is not a firmware version this branch supports (SUPPORTED_FIRMWARE in
#  common/parameters.py), or when ENC_RES does not match the encoder resolution of
#  the firmware (0x5060 sub 7). Set to False to skip both checks at your own risk.
# -----------------------------------------------------------------------------
CHECK_FIRMWARE_VERSION = True

# -----------------------------------------------------------------------------
# Default timeouts
# -----------------------------------------------------------------------------
DEFAULT_SDO_TIMEOUT = 7.0      # seconds
DEFAULT_BOOTUP_TIMEOUT = 3.0   # seconds
DEFAULT_TIMEOUT = 15.0         # seconds
DEFAULT_HOMING_TIMEOUT = 40.0  # seconds (search to the end stop, reverse and back to the index)

# -----------------------------------------------------------------------------
# Conversion factors
# -----------------------------------------------------------------------------
INC_PER_MM = float(ENC_RES.value)
MM_PER_INC = 1.0 / float(INC_PER_MM)
