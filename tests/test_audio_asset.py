import hashlib
import tempfile
import unittest
import wave
from pathlib import Path

from src.audio_asset import ValidationError, validate_manifest


class AudioAssetTests(unittest.TestCase):
    def make_wav(self, path: Path) -> int:
        with wave.open(str(path), "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(8000)
            wav.writeframes(b"\x00\x00" * 8000)
        return 1000

    def manifest(self, path: Path, duration: int) -> dict:
        return {
            "asset_id": "test-001", "project_id": "THE_LAST_MERIDIAN",
            "speaker_id": "NARRATOR_TEST", "provider": "test",
            "voice_variant": "test", "language": "en-US",
            "script_id": "EP01_TEST", "script_text_sha256": "a" * 64,
            "audio_file": path.name, "mime_type": "audio/wav",
            "file_size_bytes": path.stat().st_size, "duration_ms": duration,
            "audio_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "rights_source_url": "https://example.invalid/terms",
            "rights_checked_at": None, "review_status": "HOLD",
            "revision": 1, "created_at": "2026-12-05T00:00:00Z"
        }

    def test_valid_wav_hold_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.wav"
            duration = self.make_wav(path)
            result = validate_manifest(self.manifest(path, duration), path)
            self.assertTrue(result["valid"])
            self.assertEqual(result["review_status"], "HOLD")

    def test_rejects_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.wav"
            duration = self.make_wav(path)
            data = self.manifest(path, duration)
            data["audio_sha256"] = "0" * 64
            with self.assertRaises(ValidationError):
                validate_manifest(data, path)

    def test_rejects_duration_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.wav"
            duration = self.make_wav(path)
            with self.assertRaises(ValidationError):
                validate_manifest(self.manifest(path, duration + 1), path)

    def test_rejects_approval_without_rights_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.wav"
            duration = self.make_wav(path)
            data = self.manifest(path, duration)
            data["review_status"] = "APPROVED"
            with self.assertRaises(ValidationError):
                validate_manifest(data, path)


if __name__ == "__main__":
    unittest.main()
