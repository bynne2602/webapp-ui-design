"""Tìm reference giống một ảnh (P3, bản đầu): perceptual hash (dHash 64-bit) + khoảng cách Hamming.

Cần Pillow. Không dùng CLIP — chỉ bắt được ảnh gần giống về bố cục/độ sáng, không hiểu ngữ nghĩa.
"""
from __future__ import annotations


def dhash(path, size: int = 8) -> str:
    from PIL import Image  # type: ignore
    img = Image.open(path).convert("L").resize((size + 1, size), Image.LANCZOS)
    px = list(img.get_flattened_data()) if hasattr(img, "get_flattened_data") else list(img.getdata())
    bits = 0
    for row in range(size):
        for col in range(size):
            left = px[row * (size + 1) + col]
            right = px[row * (size + 1) + col + 1]
            bits = (bits << 1) | (1 if left > right else 0)
    return f"{bits:016x}"


def hamming(a: str, b: str) -> int:
    return bin(int(a, 16) ^ int(b, 16)).count("1")


def refs_like(image_path, refs: list[dict], limit: int = 5, max_distance: int = 24) -> list[tuple[int, dict]]:
    h = dhash(image_path)
    scored = []
    for r in refs:
        for m in r.get("media") or []:
            if m.get("phash"):
                d = hamming(h, m["phash"])
                if d <= max_distance:
                    scored.append((d, r))
                break
    scored.sort(key=lambda x: x[0])
    return scored[:limit]
