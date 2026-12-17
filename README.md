# FaceGuard
Locks a Windows laptop when the owner is away or an unknown face appears.

## How it works
OpenCV finds a face in the webcam image, and LBPH compares it with the owner's enrolled face.
- Nobody recognized and no face: locks after about 30 seconds
- Unknown face: locks after about 5 seconds

## How to run (inside a virtual environment)
    pip install "opencv-contrib-python<5"
    python enroll.py
    python guard.py

## Limitations
- A photo of the owner may fool it (no liveness check yet)
- Poor lighting can cause wrong locks
- Face data is stored locally and is not yet encrypted
