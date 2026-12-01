# VirtualMaster ROM Tools

A research project for identifying and, once the format is verified, extracting and rebuilding Virtual Master backup ROM files.

## Current verified status

- The supplied `rom.zip` was not recognized as a standard ZIP, GZIP, ZLIB, BZIP2, XZ, or Zstandard stream.
- Applying the XOR key reported for some external Virtual Master ROM assets (`%z89aviCM0KkbEs9`) did **not** produce a valid 7z archive for this backup file.
- Therefore this project does not yet claim that the backup ROM has been decrypted or extracted.

## Goal

1. Identify the backup container and its exact format.
2. Implement a verified decoder/extractor.
3. Preserve metadata and file layout.
4. Implement a compatible repacker and round-trip validation.

## Run

```bash
python analyze_rom.py /path/to/rom.zip
```

Optional XOR-key test (diagnostic only):

```bash
python analyze_rom.py /path/to/rom.zip --xor-key '%z89aviCM0KkbEs9'
```

The tool writes diagnostic output only. It does not modify the input file or claim successful extraction.

## Important

Do not publish personal backup metadata (IMEI, IMSI, ICCID, MAC addresses, or network identifiers). Keep original backups unchanged and work on copies.

## Status

**Research / format identification.** A verified decoder and repacker are not implemented yet.
