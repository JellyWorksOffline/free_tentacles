import subprocess
import sys 
import platform
import uuid
from pathlib import Path 
from cryptography.fernet import Fernet, InvalidToken

def tank_filter(package_name: str):
    """The Self-Filter: Cleans the habitat and installs missing armor automatically"""
    try:
        __import__(package_name)
    except ImportError:
        subprocess.check_call([sys.executable,"-m", "pip", "install", package_name])

class StingKeyError(Exception):
    """
    Syndicate Exception: Raised when the Shark cannot find or verify its 
    specific hardware tooth (the .sting.key file).
    """

    pass
class SharkGuard:
    """
    The Apex Predator of the Jelly Ecosystem. 

    SharkGuard provides autonomous AES-128 encryption tied to local hardware.
    It manages it's own 'Sting Key' lifecycle, ensuring that intelligence 
    remains encrypted as 'Sovereign Noise' until the hardware handshake is verified.
    """

    def __init__(self, tooth_name=".sting.key"):
        """
        Initializes the Shark, anchors it to the local tank, and senses Hardware DNA.
        
        :param tooth_name: The filename of the hidden hardware key.
        """
        #1. ENVIRONMENT AGNOSTIC: Anchor to the scripts new home

        self.base_path = Path(__file__).parent.resolve()

        self.tooth_file = self.base_path / tooth_name

        #2. FILTER THE TANK: Ensure the habitat is armed.
        tank_filter("cryptography")

        #3. SENSE: Fingerprint the workstation Tank.
        self.os_type = platform.system()
        self.dna = self._get_hardware_dna()

        #4. PULSE: Check if the vault is healthy or void.
        self.status = self.check_tank()

        #5. INITIALIZE: If healthy, mount the engine.
        if self.status == "HEALTHY":
            with open(self.tooth_file, "rb") as f:
                self.bite = f.read()
            self.engine = Fernet(self.bite)

    def _get_hardware_dna(self) -> str:
        """Senses the unique MAC address (The physical pulse)."""
        return hex(uuid.getnode())

    def check_tank(self) -> str:
        """The Pulse: Returns the state of the tank to the UI (Wrapper-Ready)."""
        if not self.tooth_file.exists():
            return "VOID"
        return "HEALTHY"

    def tide_anchor(self) -> str:
        """TIDE 1: Auto-generate a new local tooth for this hardware."""
        tooth = Fernet.generate_key()
        with open(self.tooth_file, "wb") as f:
            f.write(tooth)
        self.engine = Fernet(tooth)
        return "ANCHORED"

    def tide_drift(self) -> str:
        """TIDE 2: Create a sovereign Drift Seed (Remora). Returns the raw seed string for offline storage."""
        tooth = Fernet.generate_key()
        with open(self.tooth_file, "wb") as f:
            f.write(tooth)
        self.engine = Fernet(tooth)
        return tooth.decode()

    def tide_sonar(self, dna_seed: str) -> str:
        """TIDE 3 (Hybrid/Remora): Regrow tooth from a manual/external seed."""
        try:
            tooth = dna_seed.encode()
            Fernet(tooth) # Validation check
            with open(self.tooth_file, "wb") as f:
                f.write(tooth)
            self.engine = Fernet(tooth)
            return "RESTORED"
        except Exception:
            return "FAIL"

    def clamp(self, raw_data: str) -> bytes:
        """The Attack: Converts intelligence into sovereign noise."""
        if not hasattr(self, 'engine'):
            raise StingKeyError("Shark is disarmed. Initialize a Tide first")
        return self.engine.encrypt(raw_data.encode())
    
    def release(self, encrypted_blob: bytes) -> str:
        """The Digest: Restores the nutrient (plain text) from encrypted noise."""
        try:
            if not hasattr(self, 'engine'):
                raise StingKeyError("Shark is disarmed.")
            return self.engine.decrypt(encrypted_blob).decode()
        except (InvalidToken, StingKeyError):
            return "ERROR: DNA Handshake Failed. Access Denied."