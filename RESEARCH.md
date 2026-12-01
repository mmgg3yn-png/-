# Repository research and compatibility notes

This document records public GitHub tools reviewed for the supplied Virtual Master backup payload.

## Input under investigation

- File: `rom.zip` (inner file from the user's Virtual Master backup)
- Size: 86,529,984 bytes
- SHA-256: `ba7f0de1697ef2e707300a80c0ad7b5727996d79da20496725f4f4fdfc3b7882`

## Local tests already performed on the actual file

The payload did not validate as any of the following:
- ZIP, GZIP, ZLIB, BZIP2, XZ, or Zstandard
- Repeating-key XOR using `%z89aviCM0KkbEs9` followed by a 7z signature check

The XOR test did not yield a 7z header. This key is therefore **not verified for this backup file**. A key reported for separately downloaded ROM assets must not be assumed to apply to backup containers.

## Public repositories reviewed

| Repository | Purpose stated by its README | Fit for this file |
|---|---|---|
| [kelexine/rom-dumper](https://github.com/kelexine/rom-dumper) | Generic Android firmware/archive extraction: ZIP/7z/TAR, payload.bin, super.img, IMG, DAT, OZIP and related formats | Not a Virtual Master backup decoder; the input did not identify as its listed standard formats |
| [spannaa/romTool](https://github.com/spannaa/romTool) | Extract system images and APKs from OTA ROM ZIPs | Not suitable until the backup container is decoded into a recognized OTA/image format |
| [DumprX/DumprX](https://github.com/DumprX/DumprX) | Collection of firmware-specific extractors and image tools | No documented Virtual Master backup format support found |
| [Kakathic/Tool-Tree](https://github.com/Kakathic/Tool-Tree) | Android ROM/APK unpacking and repacking for known image formats | No documented Virtual Master backup container support found |
| [SeemalT/Android-ROM-Extraction-and-Decompilation](https://github.com/SeemalT/Android-ROM-Extraction-and-Decompilation) | Extract/decompile Android system partitions and APKs | Downstream analysis tool, not a decoder for this container |

## Conclusion

None of the reviewed repositories documents a decoder for Virtual Master's `rom.zip` backup payload. Running a generic system-image extractor against unidentified high-entropy bytes would be guesswork and would not establish a valid extraction.

## Required next evidence

The correct next step is to inspect the Virtual Master APK version used to create/restore this backup, or obtain the app's documented backup format. In particular, locate the backup and restore code paths and determine:
- container framing and record layout;
- compression/encryption mode;
- key derivation and key source, if encryption is used;
- integrity checks and metadata;
- exact repacking requirements.

Do not brute-force keys or claim success based only on a plausible file signature.

## Binary upload limitation in this workflow

The connected GitHub actions available in this session can create text files and Git objects from supplied text, but do not expose a binary upload or Git LFS object-upload action. Therefore the 86.5 MB backup itself has not been uploaded to this repository. No private backup bytes have been published.
