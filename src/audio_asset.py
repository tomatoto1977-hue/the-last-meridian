"""Fail-closed audio asset manifest and integrity validation.

Validates local WAV/MP3 integrity without network access or third-party packages.
MP3 duration is never guessed; supply a measured duration_ms. Passing validation
does not approve audio quality, licensing, or human review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import wave
from pathlib import Path
from typing import Any

REQUIRED = (
    "asset_id", "project_id", "speaker_id", "provider", "voice_variant",
    "language", "script_id", "script_text_sha256", "audio_file", "mime_type",
    "file_size_bytes", "duration_ms", "audio_sha256", "rights_source_url",
    "rights_checked_at", "review_status", "revision", "created_at",
)
ALLOWED_STATUS = {"HOLD", "PENDING_REVIEW", "APPROVED", "REJECTED"}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class ValidationError(ValueError):
    pass


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wav_duration_ms(path: Path) -> int:
    try:
        with wave.open(str(path), "rb") as wav:
            frames, rate = wav.getnframes(), wav.getframerate()
            if rate <= 0 or frames <= 0:
                raise ValidationError("WAV must contain frames and a positive sample rate")
            return round(frames * 1000 / rate)
    except (wave.Error, EOFError) as exc:
        raise ValidationError(f"Invalid or unsupported WAV: {exc}") from exc


def _require_sha256(value: Any, field: str) -> None:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        raise ValidationError(f"{field} must be a lowercase 64-character SHA-256 hex digest")


def validate_manifest(data: dict[str, Any], audio_path: Path) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValidationError("Manifest root must be a JSON object")
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        raise ValidationError("Missing fields: " + ", ".join(missing))

    for key in ("asset_id", "project_id", "speaker_id", "provider", "voice_variant",
                "language", "script_id", "audio_file", "mime_type", "rights_source_url"):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValidationError(f"{key} must be a non-empty string")

    if data["review_status"] not in ALLOWED_STATUS:
        raise ValidationError("Invalid review_status")
    if type(data["revision"]) is not int or data["revision"] < 1:
        raise ValidationError("revision must be an integer >= 1")
    if type(data["file_size_bytes"]) is not int or data["file_size_bytes"] <= 0:
        raise ValidationError("file_size_bytes must be a positive integer")
    if type(data["duration_ms"]) is not int or data["duration_ms"] <= 0:
        raise ValidationError("duration_ms must be a positive integer")

    _require_sha256(data["script_text_sha256"], "script_text_sha256")
    _require_sha256(data["audio_sha256"], "audio_sha256")

    if not audio_path.is_file():
        raise ValidationError("Audio file does not exist")
    if audio_path.name != data["audio_file"]:
        raise ValidationError("audio_file does not match supplied file")

    size = audio_path.stat().st_size
    if size != data["file_size_bytes"]:
        raise ValidationError("file size mismatch")
    actual_hash = sha256_file(audio_path)
    if actual_hash != data["audio_sha256"]:
        raise ValidationError("audio SHA-256 mismatch")

    suffix = audio_path.suffix.lower()
    expected_mime = {".wav": "audio/wav", ".mp3": "audio/mpeg"}.get(suffix)
    if expected_mime is None or data["mime_type"] != expected_mime:
        raise ValidationError("Only correctly labeled WAV or MP3 files are accepted")

    if suffix == ".wav":
        measured = wav_duration_ms(audio_path)
        if data["duration_ms"] != measured:
            raise ValidationError("WAV duration mismatch")
    elif data["duration_ms"] <= 0:
        raise ValidationError("MP3 requires a positive independently measured duration_ms")

    if data["review_status"] == "APPROVED":
        if not isinstance(data["rights_checked_at"], str) or not data["rights_checked_at"].strip():
            raise ValidationError("APPROVED requires rights_checked_at")
        if not isinstance(data["created_at"], str) or not data["created_at"].strip():
            raise ValidationError("APPROVED requires created_at")

    return {
        "valid": True,
        "asset_id": data["asset_id"],
        "bytes": size,
        "sha256": actual_hash,
        "duration_ms": data["duration_ms"],
        "review_status": data["review_status"],
        "note": "Integrity validated; this does not certify audio quality or usage rights.",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("audio", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = validate_manifest(data, args.audio)
    except (OSError, json.JSONDecodeError, ValidationError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
