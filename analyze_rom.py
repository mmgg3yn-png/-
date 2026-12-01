#!/usr/bin/env python3
"""Read-only format triage for Virtual Master ROM backup payloads.

This script identifies common container signatures and optionally tests a
repeating-key XOR hypothesis. It never modifies the input or extracts data.
"""
import argparse
import collections
import hashlib
import math
import os
import sys

MAGIC = {
    "7z": bytes.fromhex("377abcaf271c"),
    "ZIP": b"PK\x03\x04",
    "GZIP": b"\x1f\x8b\x08",
    "BZIP2": b"BZh",
    "XZ": bytes.fromhex("fd377a585a00"),
    "Zstandard": bytes.fromhex("28b52ffd"),
    "LZ4 frame": bytes.fromhex("04224d18"),
    "Android sparse": bytes.fromhex("3aff26ed"),
    "SquashFS": b"hsqs",
    "SQLite": b"SQLite format 3\x00",
    "ELF": b"\x7fELF",
    "CPIO newc": b"070701",
}

def entropy(data):
    if not data:
        return 0.0
    counts = collections.Counter(data)
    n = len(data)
    return -sum((v / n) * math.log2(v / n) for v in counts.values())

def find_all(data, needle, limit=20):
    positions = []
    start = 0
    while len(positions) < limit:
        pos = data.find(needle, start)
        if pos < 0:
            break
        positions.append(pos)
        start = pos + 1
    return positions

def xor_repeating(data, key):
    return bytes(value ^ key[i % len(key)] for i, value in enumerate(data))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="ROM/backup file to inspect")
    parser.add_argument("--xor-key", help="optional repeating XOR key to test (diagnostic only)")
    args = parser.parse_args()

    if not os.path.isfile(args.file):
        parser.error("input file does not exist")

    sha = hashlib.sha256()
    with open(args.file, "rb") as stream:
        while True:
            block = stream.read(1024 * 1024)
            if not block:
                break
            sha.update(block)

    with open(args.file, "rb") as stream:
        data = stream.read()

    print("File:", os.path.abspath(args.file))
    print("Size:", len(data), "bytes")
    print("SHA256:", sha.hexdigest())
    print("Entropy:", f"{entropy(data):.6f} bits/byte")
    print("First 32 bytes:", data[:32].hex(" "))

    print("\nSignatures in original:")
    found = False
    for name, signature in MAGIC.items():
        positions = find_all(data, signature)
        if positions:
            found = True
            print(f"  {name}: {positions}")
    if not found:
        print("  No known signatures found.")

    if args.xor_key is not None:
        key = args.xor_key.encode("utf-8")
        if not key:
            parser.error("--xor-key cannot be empty")
        candidate = xor_repeating(data, key)
        print("\nRepeating XOR diagnostic:")
        print("  Key length:", len(key))
        print("  First 32 decoded bytes:", candidate[:32].hex(" "))
        print("  Decoded entropy:", f"{entropy(candidate):.6f} bits/byte")
        any_found = False
        for name, signature in MAGIC.items():
            positions = find_all(candidate, signature)
            if positions:
                any_found = True
                print(f"  {name}: {positions}")
        if not any_found:
            print("  No known signatures found after XOR.")
        print("  NOTE: signature matches alone do not prove successful decoding.")

    print("\nResult: identification only; no extraction or repacking performed.")

if __name__ == "__main__":
    main()
