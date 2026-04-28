
🦈SharkGuard: Sovereign Layer 01

The Hardware-Bound Encryption Engine for the Jelly Syndicate.

SharkGuard is an Apex Predator designed for absolute data sovereignty. Unlike standard cloud-based encryption, SharkGuard marries intelligence directly to the physical DNA of your workstation. If the hardware pulse doesn’t match the data, the Shark stays clamped.

### Core Architecture
* **Engine:** Cryptography (Fernet)
* **Cipher:** AES-128 in CBC mode with a 128-bit IV
* **Handshake:** Hardware MAC Address (UUID)

I. The Engineering Physics (The "Why")

Most AI applications leak data because they rely on centralized, third-party key management. SharkGuard operates on Sovereign Logic:

Hardware DNA Fingerprinting: Uses uuid.getnode() to sense the unique MAC address of your workstation. This entropy forms the "Handshake" required to unlock the engine.

Sovereign Noise: Intelligence is converted into AES-128 encrypted bytes. Without the specific Apex Tooth (.sting.key) generated on your local hardware, your data is mathematically indistinguishable from random noise.

Airlocked Execution: Encryption and decryption occur entirely in local memory. No cloud, no APIs, no "Phone Home" protocols.

II.

The Tide Protocols (Lifecycle Management)

We manage a Cryptographic Lifecycle through three distinct Tides:

Tide Protocol Function

Tide 1 Anchor

Generates a unique Apex Tooth (.sting.key) locked to your specific hardware DNA.

Tide 2 Drift

Creates a Remora Seed—a portable, high-entropy string for offline disaster recovery.

Tide 3 Sonar

Injects a Remora Seed to regrow a destroyed Apex Tooth, restoring the hardware handshake.


III.

The Command Center (CLI)

SharkGuard features a high-fidelity Rich CLI designed for the professional terminal. It is Agnostic by design—adapting its visual glow to your terminal's capacity while remaining decoupled from the underlying engine.
Bash
# Check the pulse of your local habitat
python sg.py status

# Anchor the Shark to your current workstation
python sg.py anchor

# Generate a Sovereign Backup (Remora Seed)
python sg.py drift

# The Attack: Secure a file, folder, or raw intel
python sg.py clamp "Private Intelligence"
python sg.py clamp ./sensitive_folder --tier apex



IV.

Implementation Guide

To integrate the Predator into your own sovereign builds as a library:

Python

from shark_guard import SharkGuard, StingKeyError

# 1. Initialize the Predator (Hardware Sensing)
shark = SharkGuard()

# 2. The Attack (Secure the intelligence)
intelligence = "Top Secret 10k Client Info"
clamped_blob = shark.clamp(intelligence)

# 3. The Release (Verify Hardware Handshake)
try:
    restored = shark.release(clamped_blob)
    print(f"Restored Nutrient: {restored}")
except StingKeyError:
    print("SYNDICATE ALERT: DNA Handshake Failed. Access Denied.")



V. ⚠️ The Sovereign Warning: Key Integrity

CRITICAL: This is a Zero-Backdoor Architecture.

The Black Hole Effect: If the .sting.key is deleted and you do not possess a Remora Seed (Tide 2), any data clamped with that specific tooth is PERMANENTLY UNRECOVERABLE. There is no "Forgot Password".

The Amputation Rule: Moving encrypted data to a new machine without performing a Tide 3 (Sonar) restoration will trigger a permanent StingKeyError.

Physical Security: Your sovereignty is only as strong as your physical backup. Keep your Remora Seeds on hardened, offline hardware.

VI.

The Sovereign Habitat (Docker)

SharkGuard is shipped as an Immutable Habitat. Using Docker ensures the engine runs in an Environmentally Pure state, making it OS-Agnostic and immune to host-level library conflicts.

Bash

# Spin up the Sovereign Station

docker build -t shark_guard .
docker run shark_guard status



🪼 The Jelly Heartbeat
Every SharkGuard build features the Jelly Pulse. It is the rhythmic, biological signal that the system is alive, thinking, and protecting your interests.
Status: [ OFFLINE | SOVEREIGN | OPERATIONAL ]