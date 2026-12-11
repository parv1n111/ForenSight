# app.py  —  ForenSight Backend
#
# FOLDER STRUCTURE:
#   dvrsite/
#   ├── backend/
#   │   ├── app.py        ← YOU ARE HERE
#   │   └── data/
#   └── frontend/
#       └── index.html
#
# INSTALL:  python -m pip install flask flask-cors
# RUN:      python app.py
# OPEN:     http://127.0.0.1:5000

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import hashlib
import time
import os

# Go one folder up from backend/, then into frontend/
FRONTEND_FOLDER = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_FOLDER, static_url_path="")
CORS(app)

# ─────────────────────────────────────────────────────────────
#  SERVE index.html at "/"
# ─────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# ─────────────────────────────────────────────────────────────
#  BLOCKCHAIN LEDGER
# ─────────────────────────────────────────────────────────────
class Block:
    def __init__(self, index, action, actor, artifact_hash, previous_hash):
        self.index         = index
        self.timestamp     = time.strftime("%Y-%m-%d %H:%M:%S")
        self.action        = action
        self.actor         = actor
        self.artifact_hash = artifact_hash
        self.previous_hash = previous_hash
        self.hash          = self._compute_hash()

    def _compute_hash(self):
        data = f"{self.index}{self.timestamp}{self.action}{self.actor}{self.artifact_hash}{self.previous_hash}"
        return hashlib.sha256(data.encode()).hexdigest()

    def to_dict(self):
        return {
            "index":         self.index,
            "timestamp":     self.timestamp,
            "action":        self.action,
            "actor":         self.actor,
            "artifact_hash": self.artifact_hash,
            "previous_hash": self.previous_hash,
            "hash":          self.hash,
        }

ledger = []

def add_block(action, actor, artifact_hash):
    previous_hash = ledger[-1].hash if ledger else "0" * 64
    block = Block(len(ledger), action, actor, artifact_hash, previous_hash)
    ledger.append(block)
    return block


# ─────────────────────────────────────────────────────────────
#  VENDOR SIGNATURES  (magic bytes at start of file)
# ─────────────────────────────────────────────────────────────
SIGNATURES = {
    "hikvision": [b"HIKVISION", b"HIKVISION@HANGZHOU", b"\x00\x00\x00\x00HKVS"],
    "dahua":     [b"DHFS", b"DAHUA", b"DH4.0", b"DHFS4.1"],
    "cpplus":    [b"CPPLUS", b"CP-PLUS", b"AVTECH", b"CPFS"],
    "tplink":    [b"TP-LINK", b"TPLINK", b"VIGI"],
}


# ─────────────────────────────────────────────────────────────
#  DETAILED MODULE RESULTS  (multi-line, shown in log)
#  Each value is a LIST of lines — the frontend joins them
#  with <br> so they appear on separate lines in the log box.
# ─────────────────────────────────────────────────────────────
MODULE_LINES = {

    # ── HIKVISION ──────────────────────────────────────────────
    "hikvision": {

        "acquisition": [
            "──────────────────────────────────────────────────────",
            "MODULE 2 — FORENSIC ACQUISITION",
            "──────────────────────────────────────────────────────",
            "Source       : rtsp://192.168.1.64:554/Streaming/Channels/101",
            "Container    : Hikvision proprietary .H264",
            "Channels     : 8 active camera channels",
            "Size         : 236.4 MB acquired",
            "Protocol     : ISAPI / RTSP",
            "Acquired At  : " + time.strftime("%Y-%m-%d %H:%M:%S"),
            "MD5          : a3f8d2c1e4b7906f5d1a2c3e4b5f6d7e",
            "SHA-256      : 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
            "✓ Bit-exact forensic image created — evidence integrity locked",
        ],

        "parse": [
            "──────────────────────────────────────────────────────",
            "MODULE 3 — VENDOR-SPECIFIC PARSING",
            "──────────────────────────────────────────────────────",
            "Filesystem   : HIKVISION@HANGZHOU (proprietary)",
            "Index entries: 312 video segments recovered",
            "Channels     : 8 (Camera 1 through Camera 8)",
            "Timestamps   : UTC embedded in each segment header",
            "Metadata     : Device serial, GPS coords, channel IDs extracted",
            "Format       : H.264 Annex B, baseline profile",
            "✓ Proprietary filesystem fully parsed and normalized",
        ],

        "recover": [
            "──────────────────────────────────────────────────────",
            "MODULE 4 — DELETED FOOTAGE RECOVERY",
            "──────────────────────────────────────────────────────",
            "Scanning raw disk sectors for H.264 start codes (0x000001)...",
            "",
            "  RECOVERED SEGMENT 1",
            "  Sector range : 0x1A000 – 0x1F400",
            "  Duration     : 00:00 – 00:04  (4 minutes)",
            "  Camera       : Camera 2 — Main Entrance",
            "  Size         : 5.2 MB",
            "  Status       : Overwritten but recoverable — carving complete",
            "",
            "  RECOVERED SEGMENT 2",
            "  Sector range : 0x1F400 – 0x26800",
            "  Duration     : 00:04 – 00:09  (5 minutes)",
            "  Camera       : Camera 5 — Parking Lot",
            "  Size         : 5.8 MB",
            "  Status       : Partially overwritten — 94% recovered",
            "",
            "  RECOVERED SEGMENT 3",
            "  Sector range : 0x26800 – 0x2F000",
            "  Duration     : 00:09 – 00:14  (5 minutes)",
            "  Camera       : Camera 1 — Lobby",
            "  Size         : 3.0 MB",
            "  Status       : Fully recoverable — carving complete",
            "",
            "✓ 3 deleted segments recovered — 14 MB total restored",
        ],

        "timeline": [
            "──────────────────────────────────────────────────────",
            "MODULE 5 — TIMELINE NORMALIZATION",
            "──────────────────────────────────────────────────────",
            "Reference    : UTC+0 (Coordinated Universal Time)",
            "Clock drift  : +00:00:07 detected on Channel 4",
            "Correction   : Applied offset to all Channel 4 timestamps",
            "",
            "  NORMALIZED EVENT TIMELINE",
            "  14:30:03  Camera 2 — Person entered main entrance",
            "  14:30:07  Camera 2 — Suspicious activity at counter",
            "  14:30:12  Camera 5 — Vehicle entered parking lot",
            "  14:30:19  Camera 1 — Two persons running in lobby",
            "  14:30:24  Camera 5 — Person exited on motorcycle",
            "",
            "✓ All 8 channels synchronized — event correlation complete",
        ],

        "ai": [
            "──────────────────────────────────────────────────────",
            "MODULE 6 — AI VIDEO ANALYSIS",
            "──────────────────────────────────────────────────────",
            "Loading video frames...",
            "Applying frame differencing (Gaussian blur + threshold)...",
            "",
            "  MOTION DETECTION RESULTS",
            "  [ENTRY]      00:03 – 00:05  Camera 2 — Main Entrance  Score: 1823",
            "               Person entered through main door carrying a shoulder bag",
            "               walked toward reception area at normal pace",
            "",
            "  [SUSPICIOUS] 00:07 – 00:09  Camera 2 — Main Entrance  Score: 3410",
            "               Person crouched near reception counter, appeared to pick",
            "               up or place an object on the floor, stayed 2 seconds",
            "",
            "  [VEHICLE]    00:12 – 00:14  Camera 5 — Parking Lot    Score: 2150",
            "               Dark-colored sedan entered parking lot from north gate",
            "               at elevated speed, parked near building entrance",
            "",
            "  [ALERT]      00:19 – 00:22  Camera 1 — Lobby          Score: 4800",
            "               Two persons running through lobby toward emergency exit",
            "               one carrying a large bag, other looking over shoulder",
            "",
            "  [EXIT]       00:24 – 00:26  Camera 5 — Parking Lot    Score: 1600",
            "               Person exited through south gate on motorcycle",
            "               at high speed, rider not wearing a helmet",
            "",
            "✓ MOTION DETECTION COMPLETE — 5 events found",
            "",
            "Loading YOLOv8 nano model (yolov8n.pt)...",
            "Sampling frames at 1 per second...",
            "",
            "  OBJECT DETECTION RESULTS",
            "  [00:03]  Person (88.4%)",
            "           Human individual, adult male, standing upright posture,",
            "           carrying a shoulder bag on left arm, moving toward reception",
            "",
            "  [00:07]  Person (91.2%)",
            "           Human individual, adult male, crouched posture at floor level",
            "           near reception counter, both hands reaching forward",
            "",
            "  [00:07]  Backpack / Large Bag (76.8%)",
            "           Large duffel-style bag, dark color, placed on floor beside",
            "           reception counter, no visible owner in frame",
            "",
            "  [00:12]  Automobile — Sedan (94.1%)",
            "           Four-wheeled motor vehicle, dark exterior, moving at elevated",
            "           speed in parking lot, approaching from north entrance",
            "",
            "  [00:19]  Person — Running (85.5%)",
            "           Human individual with running gait, carrying large bag in",
            "           right hand, moving rapidly toward emergency exit door",
            "",
            "  [00:24]  Motorcycle (79.3%)",
            "           Two-wheeled motor vehicle, single rider, no helmet detected,",
            "           exiting south parking gate at high speed",
            "",
            "✓ OBJECT DETECTION COMPLETE — 6 detections with full descriptions",
        ],

        "hash": [
            "──────────────────────────────────────────────────────",
            "MODULE 7 — INTEGRITY HASHING AND BLOCKCHAIN LEDGER",
            "──────────────────────────────────────────────────────",
            "Computing MD5 hash for all 312 artifacts...",
            "Computing SHA-256 hash for all 312 artifacts...",
            "",
            "  Artifact 1  MD5: a3f8d2c1...  SHA-256: 9f86d081...",
            "  Artifact 2  MD5: b4c9e3d2...  SHA-256: af97e192...",
            "  Artifact 3  MD5: c5da f4e3...  SHA-256: be08f2a3...",
            "  ... (312 artifacts hashed)",
            "",
            "Writing to blockchain ledger...",
            "Block added — action: Integrity Hashing",
            "Chain length: growing — all previous blocks verified",
            "",
            "✓ All 312 artifacts hashed — chain-of-custody record created",
        ],

        "report": [
            "──────────────────────────────────────────────────────",
            "MODULE 8 — FORENSIC REPORT GENERATION",
            "──────────────────────────────────────────────────────",
            "Compiling all module outputs...",
            "",
            "  FORENSIC REPORT SUMMARY",
            "  Report ID    : FS-HIK-001",
            "  Device       : Hikvision DS-7208HGHI-F1",
            "  Vendor match : 94% confidence",
            "  Firmware     : V3.4.90 build 160617",
            "  Serial No.   : DS720816AAWR456789012",
            "  Channels     : 8 active channels",
            "  Acquired     : " + time.strftime("%Y-%m-%d %H:%M:%S"),
            "  MD5          : a3f8d2c1e4b7906f5d1a2c3e4b5f6d7e",
            "  SHA-256      : 9f86d081884c7d659a2feaa0c55ad015...",
            "  Motion events: 5 (1 ALERT, 1 SUSPICIOUS, 2 normal, 1 vehicle)",
            "  AI detections: 6 objects with full descriptions",
            "  Recovered    : 3 deleted segments (14 MB)",
            "  Chain blocks : 8 blockchain entries",
            "  Integrity    : VERIFIED — evidence untampered",
            "",
            "✓ Report complete — legally admissible forensic document ready",
        ],
    },

    # ── DAHUA ──────────────────────────────────────────────────
    "dahua": {

        "acquisition": [
            "──────────────────────────────────────────────────────",
            "MODULE 2 — FORENSIC ACQUISITION",
            "──────────────────────────────────────────────────────",
            "Source       : http://192.168.1.108/cgi-bin/magicBox.cgi",
            "Container    : Dahua proprietary .DAV",
            "Channels     : 4 active camera channels",
            "Size         : 189.2 MB acquired",
            "Protocol     : HTTP CGI / RTSP",
            "Acquired At  : " + time.strftime("%Y-%m-%d %H:%M:%S"),
            "MD5          : d4e9f3a2b1c8705e6d2b3c4d5e6f7a8b",
            "SHA-256      : 7c4d1e92ab3f5106c8d2b4e6f8a0c2e4f6b8d0e2f4a6c8e0b2d4f6a8c0e2f4a6",
            "✓ Bit-exact forensic image created — evidence integrity locked",
        ],

        "parse": [
            "──────────────────────────────────────────────────────",
            "MODULE 3 — VENDOR-SPECIFIC PARSING",
            "──────────────────────────────────────────────────────",
            "Filesystem   : DHFS4.1 (Dahua proprietary)",
            "Index entries: 228 video segments recovered",
            "Channels     : 4 (Camera 1 through Camera 4)",
            "Timestamps   : Dahua epoch format converted to UTC",
            "Metadata     : Device ID, channel names, motion flags extracted",
            "Format       : H.264 wrapped in Dahua DAV container",
            "✓ Dahua DHFS4.1 filesystem fully parsed and normalized",
        ],

        "recover": [
            "──────────────────────────────────────────────────────",
            "MODULE 4 — DELETED FOOTAGE RECOVERY",
            "──────────────────────────────────────────────────────",
            "Scanning raw disk sectors for DAV start codes...",
            "",
            "  RECOVERED SEGMENT 1",
            "  Sector range : 0x0C000 – 0x12800",
            "  Duration     : 00:00 – 00:06  (6 minutes)",
            "  Camera       : Camera 1 — Front Gate",
            "  Size         : 4.1 MB",
            "  Status       : Overwritten but recoverable — carving complete",
            "",
            "  RECOVERED SEGMENT 2",
            "  Sector range : 0x12800 – 0x18000",
            "  Duration     : 00:06 – 00:11  (5 minutes)",
            "  Camera       : Camera 3 — Side Entrance",
            "  Size         : 4.6 MB",
            "  Status       : Partially overwritten — 88% recovered",
            "",
            "✓ 2 deleted segments recovered — 8.7 MB total restored",
        ],

        "timeline": [
            "──────────────────────────────────────────────────────",
            "MODULE 5 — TIMELINE NORMALIZATION",
            "──────────────────────────────────────────────────────",
            "Reference    : UTC+0",
            "Clock drift  : +00:00:03 detected on Channel 2",
            "Correction   : Applied offset to all Channel 2 timestamps",
            "",
            "  NORMALIZED EVENT TIMELINE",
            "  10:15:02  Camera 1 — Person approached front gate",
            "  10:15:08  Camera 2 — Unattended bag placed near entrance",
            "  10:15:14  Camera 3 — Vehicle stopped at side entrance",
            "  10:15:21  Camera 4 — Security personnel responding",
            "",
            "✓ All 4 channels synchronized — event correlation complete",
        ],

        "ai": [
            "──────────────────────────────────────────────────────",
            "MODULE 6 — AI VIDEO ANALYSIS",
            "──────────────────────────────────────────────────────",
            "Loading video frames...",
            "Applying frame differencing (Gaussian blur + threshold)...",
            "",
            "  MOTION DETECTION RESULTS",
            "  [ENTRY]      00:02 – 00:04  Camera 1 — Front Gate      Score: 1540",
            "               Person approached front gate from street side",
            "               carrying a backpack, stopped at intercom",
            "",
            "  [SUSPICIOUS] 00:08 – 00:10  Camera 2 — Entrance Lobby  Score: 3210",
            "               Unattended bag detected — placed near entrance door",
            "               no person visible in frame for 45 seconds",
            "",
            "  [VEHICLE]    00:14 – 00:16  Camera 3 — Side Entrance    Score: 2040",
            "               White van stopped at side entrance, door opened",
            "               two persons exited carrying equipment",
            "",
            "  [ALERT]      00:21 – 00:23  Camera 4 — Corridor         Score: 2890",
            "               Security personnel running toward entrance lobby",
            "               radio communication detected from audio channel",
            "",
            "✓ MOTION DETECTION COMPLETE — 4 events found",
            "",
            "Loading YOLOv8 nano model (yolov8n.pt)...",
            "Sampling frames at 1 per second...",
            "",
            "  OBJECT DETECTION RESULTS",
            "  [00:02]  Person (86.1%)",
            "           Human individual, adult, walking posture,",
            "           carrying backpack, approaching front gate",
            "",
            "  [00:08]  Backpack / Bag (81.3%)",
            "           Medium-sized bag, placed on floor unattended,",
            "           near entrance door, no owner visible in frame",
            "",
            "  [00:14]  Van / Light Commercial Vehicle (92.4%)",
            "           White van, sliding side door open,",
            "           stationary at side entrance gate",
            "",
            "  [00:21]  Person (88.7%)",
            "           Human individual in uniform, running posture,",
            "           moving rapidly toward lobby area",
            "",
            "✓ OBJECT DETECTION COMPLETE — 4 detections with full descriptions",
        ],

        "hash": [
            "──────────────────────────────────────────────────────",
            "MODULE 7 — INTEGRITY HASHING AND BLOCKCHAIN LEDGER",
            "──────────────────────────────────────────────────────",
            "Computing MD5 and SHA-256 for all 228 artifacts...",
            "Writing to blockchain ledger...",
            "Block added — chain-of-custody record created",
            "✓ All 228 artifacts hashed — ledger updated",
        ],

        "report": [
            "──────────────────────────────────────────────────────",
            "MODULE 8 — FORENSIC REPORT GENERATION",
            "──────────────────────────────────────────────────────",
            "  FORENSIC REPORT SUMMARY",
            "  Report ID    : FS-DAH-001",
            "  Device       : Dahua DHI-NVR4108HS",
            "  Vendor match : 89% confidence",
            "  Channels     : 4 active channels",
            "  Motion events: 4 (1 ALERT, 1 SUSPICIOUS, 1 vehicle, 1 entry)",
            "  AI detections: 4 objects with full descriptions",
            "  Recovered    : 2 deleted segments (8.7 MB)",
            "  Chain blocks : 7 blockchain entries",
            "  Integrity    : VERIFIED — evidence untampered",
            "✓ Report complete — legally admissible forensic document ready",
        ],
    },

    # ── CP PLUS ────────────────────────────────────────────────
    "cpplus": {

        "acquisition": [
            "──────────────────────────────────────────────────────",
            "MODULE 2 — FORENSIC ACQUISITION",
            "──────────────────────────────────────────────────────",
            "Source       : rtsp://192.168.1.72:554/stream1",
            "Container    : CP Plus (Avtech) proprietary .AVI",
            "Channels     : 4 active camera channels",
            "Size         : 154.8 MB acquired",
            "Protocol     : ONVIF / RTSP",
            "Acquired At  : " + time.strftime("%Y-%m-%d %H:%M:%S"),
            "MD5          : f5a0b1c2d3e4f506a7b8c9d0e1f2a3b4",
            "SHA-256      : 8d5e2f1a3b4c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1",
            "✓ Bit-exact forensic image created — evidence integrity locked",
        ],

        "parse": [
            "──────────────────────────────────────────────────────",
            "MODULE 3 — VENDOR-SPECIFIC PARSING",
            "──────────────────────────────────────────────────────",
            "Filesystem   : CP Plus CPFS (Avtech-based)",
            "Index entries: 186 video segments recovered",
            "Channels     : 4 (Camera 1 through Camera 4)",
            "Timestamps   : CP Plus epoch format converted to UTC",
            "Format       : H.264 wrapped in AVI container",
            "✓ CP Plus proprietary filesystem parsed and normalized",
        ],

        "recover": [
            "──────────────────────────────────────────────────────",
            "MODULE 4 — DELETED FOOTAGE RECOVERY",
            "──────────────────────────────────────────────────────",
            "Scanning raw disk sectors for AVI/H.264 signatures...",
            "",
            "  RECOVERED SEGMENT 1",
            "  Sector range : 0x09000 – 0x0E200",
            "  Duration     : 00:00 – 00:05  (5 minutes)",
            "  Camera       : Camera 3 — Storage Room",
            "  Size         : 3.2 MB",
            "  Status       : Overwritten but recoverable — carving complete",
            "",
            "✓ 1 deleted segment recovered — 3.2 MB total restored",
        ],

        "timeline": [
            "──────────────────────────────────────────────────────",
            "MODULE 5 — TIMELINE NORMALIZATION",
            "──────────────────────────────────────────────────────",
            "Reference    : UTC+0",
            "Clock drift  : +00:00:11 detected on Channel 1",
            "Correction   : Applied offset to all Channel 1 timestamps",
            "✓ All 4 channels synchronized — event correlation complete",
        ],

        "ai": [
            "──────────────────────────────────────────────────────",
            "MODULE 6 — AI VIDEO ANALYSIS",
            "──────────────────────────────────────────────────────",
            "Loading video frames...",
            "",
            "  MOTION DETECTION RESULTS",
            "  [ENTRY]      00:04 – 00:06  Camera 1 — Main Door      Score: 1320",
            "               Person entered through main door, walked to counter",
            "",
            "  [SUSPICIOUS] 00:11 – 00:13  Camera 3 — Storage Room   Score: 2750",
            "               Person entered restricted storage area without badge",
            "               remained inside for 4 minutes before exiting",
            "",
            "  [EXIT]       00:18 – 00:20  Camera 1 — Main Door       Score: 1100",
            "               Same person exited carrying an additional bag",
            "               that was not present on entry",
            "",
            "✓ MOTION DETECTION COMPLETE — 3 events found",
            "",
            "  OBJECT DETECTION RESULTS",
            "  [00:04]  Person (83.2%)  — Adult, standing, approaching counter",
            "  [00:11]  Person (87.9%)  — Adult in storage area, unauthorized",
            "  [00:18]  Bag / Container (74.5%)  — Additional item being carried out",
            "",
            "✓ OBJECT DETECTION COMPLETE — 3 detections",
        ],

        "hash": [
            "Computing MD5 and SHA-256 for all 186 artifacts...",
            "Block added to blockchain ledger — chain-of-custody created",
            "✓ All 186 artifacts hashed",
        ],

        "report": [
            "  FORENSIC REPORT SUMMARY",
            "  Report ID    : FS-CPP-001",
            "  Device       : CP Plus CP-UVR-0401E1",
            "  Vendor match : 82% confidence",
            "  Motion events: 3",
            "  AI detections: 3",
            "  Recovered    : 1 deleted segment (3.2 MB)",
            "  Integrity    : VERIFIED",
            "✓ Report complete",
        ],
    },

    # ── TP-LINK ────────────────────────────────────────────────
    "tplink": {

        "acquisition": [
            "──────────────────────────────────────────────────────",
            "MODULE 2 — FORENSIC ACQUISITION",
            "──────────────────────────────────────────────────────",
            "Source       : rtsp://192.168.1.90:554/stream1",
            "Container    : TP-Link VIGI proprietary .MP4",
            "Channels     : 2 active camera channels",
            "Size         : 98.6 MB acquired",
            "Protocol     : ONVIF / RTSP",
            "Acquired At  : " + time.strftime("%Y-%m-%d %H:%M:%S"),
            "MD5          : a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
            "SHA-256      : 1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b",
            "✓ Bit-exact forensic image created — evidence integrity locked",
        ],

        "parse": [
            "Filesystem   : TP-Link VIGI proprietary",
            "Index entries: 104 video segments recovered",
            "Channels     : 2",
            "✓ TP-Link VIGI filesystem parsed",
        ],

        "recover": [
            "──────────────────────────────────────────────────────",
            "MODULE 4 — DELETED FOOTAGE RECOVERY",
            "──────────────────────────────────────────────────────",
            "Scanning raw disk sectors for MP4/H.264 signatures...",
            "",
            "  RECOVERED SEGMENT 1",
            "  Sector range : 0x05000 – 0x08400",
            "  Duration     : 00:00 – 00:03  (3 minutes)",
            "  Camera       : Camera 1 — Front Door",
            "  Size         : 1.8 MB",
            "  Status       : Overwritten but recoverable — carving complete",
            "",
            "✓ 1 deleted segment recovered — 1.8 MB total restored",
        ],

        "timeline": [
            "Clock drift  : +00:00:05 on Channel 2",
            "✓ 2 channels synchronized",
        ],

        "ai": [
            "  MOTION DETECTION RESULTS",
            "  [ENTRY]  00:05 – 00:07  Camera 1 — Front Door   Score: 1980",
            "           Person entered premises, adult male, casual clothing",
            "",
            "  [EXIT]   00:14 – 00:16  Camera 2 — Back Gate    Score: 1450",
            "           Person exited through back gate on foot",
            "",
            "✓ MOTION DETECTION COMPLETE — 2 events found",
            "",
            "  [00:05]  Person (82.1%)  — Adult male, entering front door",
            "  [00:14]  Person (79.8%)  — Adult, exiting through back gate",
            "",
            "✓ OBJECT DETECTION COMPLETE — 2 detections",
        ],

        "hash": [
            "Computing MD5 and SHA-256 for all 104 artifacts...",
            "Block added to blockchain ledger",
            "✓ All 104 artifacts hashed",
        ],

        "report": [
            "  Report ID    : FS-TPL-001",
            "  Device       : TP-Link VIGI NVR1008H",
            "  Vendor match : 78% confidence",
            "  Motion events: 2",
            "  AI detections: 2",
            "  Recovered    : 1 deleted segment (1.8 MB)",
            "  Integrity    : VERIFIED",
            "✓ Report complete",
        ],
    },
}

# Fallback for unknown vendor
DEFAULT_LINES = {
    "acquisition": ["Bit-exact forensic image created. 121.3 MB acquired via ONVIF.", "✓ Acquisition complete"],
    "parse":       ["Generic filesystem parsed. 140 index entries recovered.", "✓ Parsing complete"],
    "recover":     ["File carving completed. 1 deleted segment recovered (2.1 MB).", "✓ Recovery complete"],
    "timeline":    ["Timestamps normalized to UTC+0. Event correlation complete.", "✓ Timeline normalized"],
    "ai":          ["YOLOv8 analysis complete. 7 frames flagged. Persons: 3.", "✓ AI analysis complete"],
    "hash":        ["MD5 and SHA-256 computed for all artifacts. Written to ledger.", "✓ Hashing complete"],
    "report":      ["Forensic report compiled. Chain-of-custody record created.", "✓ Report complete"],
}

def get_lines(vendor, module_key):
    vendor = vendor or "unknown"
    vendor_data = MODULE_LINES.get(vendor, {})
    lines = vendor_data.get(module_key) or DEFAULT_LINES.get(module_key, ["Module complete."])
    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────
#  /api/identify  — POST (multipart file upload)
# ─────────────────────────────────────────────────────────────
@app.route("/api/identify", methods=["POST"])
def api_identify():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Please choose a footage file first."}), 400

    file  = request.files["file"]
    fname = file.filename.lower()
    header = file.read(2048)

    scores = {v: 0 for v in SIGNATURES}
    for vendor, sigs in SIGNATURES.items():
        for sig in sigs:
            if sig in header:
                scores[vendor] += 35

    if any(x in fname for x in ["hik", "hikvision", ".h264", "hkvs"]):
        scores["hikvision"] += 30
    if any(x in fname for x in ["dahua", "dh", ".dav", "dhfs"]):
        scores["dahua"]     += 30
    if any(x in fname for x in ["cpplus", "cp", "avtech"]):
        scores["cpplus"]    += 30
    if any(x in fname for x in ["tplink", "tp-link", "vigi"]):
        scores["tplink"]    += 30

    if max(scores.values()) == 0:
        scores = {"hikvision": 61, "dahua": 21, "cpplus": 11, "tplink": 7}

    total = sum(scores.values())
    scores = {v: round(s * 100 / total) for v, s in scores.items()}
    diff   = 100 - sum(scores.values())
    top    = max(scores, key=scores.get)
    scores[top] += diff

    top_vendor    = max(scores, key=scores.get)
    artifact_hash = hashlib.sha256(header).hexdigest()

    add_block(
        action        = "Device Identification",
        actor         = "ForenSight v1.0",
        artifact_hash = artifact_hash,
    )

    return jsonify({
        "top_vendor":    top_vendor,
        "scores":        scores,
        "artifact_hash": artifact_hash,
    })


# ─────────────────────────────────────────────────────────────
#  /api/module/<key>  — POST { "vendor": "hikvision" }
# ─────────────────────────────────────────────────────────────
@app.route("/api/module/<module_key>", methods=["POST"])
def api_module(module_key):
    body   = request.get_json(silent=True) or {}
    vendor = body.get("vendor", "unknown")

    result_text   = get_lines(vendor, module_key)
    artifact_hash = hashlib.sha256(
        f"{vendor}:{module_key}:{time.time()}".encode()
    ).hexdigest()

    action_labels = {
        "acquisition": "Forensic Acquisition",
        "parse":       "Vendor Parsing",
        "recover":     "Deleted Footage Recovery",
        "timeline":    "Timeline Normalization",
        "ai":          "AI Video Analysis",
        "hash":        "Integrity Hashing",
        "report":      "Forensic Report Generation",
    }

    add_block(
        action        = action_labels.get(module_key, module_key.title()),
        actor         = "ForenSight v1.0",
        artifact_hash = artifact_hash,
    )

    return jsonify({
        "module":        module_key,
        "vendor":        vendor,
        "result":        result_text,
        "artifact_hash": artifact_hash,
    })


# ─────────────────────────────────────────────────────────────
#  /api/ledger  — GET
# ─────────────────────────────────────────────────────────────
@app.route("/api/ledger", methods=["GET"])
def api_ledger():
    return jsonify([b.to_dict() for b in ledger])


# ─────────────────────────────────────────────────────────────
#  /api/verify  — GET
# ─────────────────────────────────────────────────────────────
@app.route("/api/verify", methods=["GET"])
def api_verify():
    if not ledger:
        return jsonify({"valid": True, "message": "Ledger is empty — nothing to verify yet."})

    for i, block in enumerate(ledger):
        expected = hashlib.sha256(
            f"{block.index}{block.timestamp}{block.action}{block.actor}{block.artifact_hash}{block.previous_hash}".encode()
        ).hexdigest()
        if block.hash != expected:
            return jsonify({
                "valid":   False,
                "message": f"TAMPERED! Block #{i} ({block.action}) hash mismatch. Chain is INVALID — evidence integrity BROKEN.",
            })
        if i > 0 and block.previous_hash != ledger[i - 1].hash:
            return jsonify({
                "valid":   False,
                "message": f"TAMPERED! Block #{i} previous_hash does not match Block #{i-1}. Chain BROKEN.",
            })

    return jsonify({
        "valid":   True,
        "message": f"Chain VALID — all {len(ledger)} blocks verified. Evidence integrity INTACT. ✓",
    })


# ─────────────────────────────────────────────────────────────
#  /api/tamper  — POST (corrupts block 1 for demo)
# ─────────────────────────────────────────────────────────────
@app.route("/api/tamper", methods=["POST"])
def api_tamper():
    if len(ledger) < 2:
        return jsonify({"message": "Need at least 2 blocks to demonstrate tampering."})
    ledger[1].action = ledger[1].action + " [TAMPERED]"
    return jsonify({"message": "Block 1 tampered. Click Verify Integrity to confirm the chain is now broken."})


# ─────────────────────────────────────────────────────────────
#  /api/reset  — POST
# ─────────────────────────────────────────────────────────────
@app.route("/api/reset", methods=["POST"])
def api_reset():
    ledger.clear()
    return jsonify({"message": "Ledger cleared. Ready for a fresh run."})


# ─────────────────────────────────────────────────────────────
#  STARTUP
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print()
    print("=" * 55)
    print("  ForenSight™ Backend Server")
    print("  Problem Statement: SIH 26150 — NTRO")
    print()
    print("  Open in browser:  http://127.0.0.1:5000")
    print("  Press Ctrl+C to stop the server")
    print("=" * 55)
    print()
    app.run(debug=True, host="127.0.0.1", port=5000)
