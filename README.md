\# ForenSight

Multi-vendor DVR/NVR forensic analysis platform with a blockchain chain of

custody. Built for Smart India Hackathon, Problem Statement 26150 (NTRO).


\# The problem

DVR/NVR brands (Hikvision, Dahua, CP Plus, TP-Link and others) store footage

in proprietary formats, so investigators need a different tool for each brand.

That slows investigations and makes evidence harder to defend in court.


\# What ForenSight does

One pipeline for any supported vendor:

1\. Device identification - scans file signatures and scores each vendor by confidence

2\. Forensic acquisition - MD5 and SHA-256 hashing at the moment of collection

3\. Vendor-specific parsing - normalizes proprietary structures

4\. Deleted footage recovery - signature-based file carving

5\. Timeline normalization - clock drift correction across cameras

6\. AI video analysis - motion, object and action findings

7\. Blockchain ledger - every action is a hash-linked block; tampering breaks the chain

8\. Forensic report - findings, hashes and chain of custody in one record

Tamper demo: modify a block, click Verify Integrity, and the chain is

reported INVALID with the exact block that was altered.


\# Tech stack

\- Backend: Python, Flask, Flask-CORS, hashlib (MD5, SHA-256)

\- Frontend: HTML, CSS, JavaScript

\- Blockchain: custom hash-linked ledger in Python

\- Data: JSON files in backend/data/ per vendor


\# How to run

1\. Open a terminal in the backend folder

2\. python -m pip install flask flask-cors

3\. python app.py

4\. Open http://127.0.0.1:5000 in your browser


\# Prototype note

This is a hackathon prototype. Vendor parsing output is simulated using the JSON files in backend/data/, standing in for a real proprietary-format parser, and the AI analysis results are scripted demo output. Hashing, the blockchain ledger and tamper detection are working code.


\# Future scope

\- Real disk-image parsers for Hikvision and Dahua

\- Live YOLOv8 analysis on real footage

\- Live RTSP/ONVIF acquisition from real devices

\- Face recognition across cameras and cloud deployment


\# Team

Parvini Gupta,Mitali Bajam,Saranya Venna,Rudransh Pandey,Sahasra,Vivaan Singh, Symbiosis Institute of Technology, Hyderabad

## Screenshots

### Vendor identification
![Vendor identification](screenshots/02-identify.png)

### AI video analysis
![AI analysis](screenshots/03-ai-analysis.png)

### Blockchain chain of custody
![Valid chain](screenshots/04-ledger-valid.png)

### Tamper detection
![Tamper detected](screenshots/05-tamper.png)
