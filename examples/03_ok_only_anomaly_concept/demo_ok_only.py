"""Educational synthetic demo of OK-only reference-bank anomaly detection.

In high-volume manufacturing, true defects are often too rare to train a
standard supervised classifier. This self-contained script uses 100% synthetic
images to demonstrate the core OK-only inspection workflow:
  1. Fit a normal reference median + quantile threshold strictly on OK images.
  2. Score new inspection images against the normal reference on CPU.
  3. Render a localized residual heatmap explaining where an anomaly occurred.

Usage:
  python demo_ok_only.py --selftest
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import cv2
import numpy as np


def synthesize_part(rng: np.random.Generator, defect: str | None = None) -> np.ndarray:
    """Draw a synthetic component contact pad and lead wire (100% synthetic)."""
    img = np.full((200, 260), 235, dtype=np.uint8)
    dx = int(rng.integers(-2, 3))
    dy = int(rng.integers(-2, 3))

    # Connector pad
    cv2.rectangle(img, (65 + dx, 45 + dy), (195 + dx, 125 + dy), 52, -1)
    # Normal lead wire path
    pts = np.array([[110 + dx, 125 + dy], [114 + dx, 155 + dy], [138 + dx, 170 + dy]], dtype=np.int32)
    cv2.polylines(img, [pts], False, 48, 8, cv2.LINE_AA)

    if defect == "misrouted_wire":
        bad_pts = np.array([[85 + dx, 125 + dy], [62 + dx, 158 + dy], [125 + dx, 175 + dy]], dtype=np.int32)
        cv2.polylines(img, [bad_pts], False, 40, 8, cv2.LINE_AA)
    elif defect == "edge_burr":
        cv2.line(img, (192 + dx, 55 + dy), (222 + dx, 40 + dy), 45, 4, cv2.LINE_AA)

    noise = rng.normal(0, 4.0, img.shape).astype(np.float32)
    return np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)


def align_to_pad(img: np.ndarray) -> np.ndarray:
    """Shift image so the dark connector pad centroid sits at a canonical anchor."""
    mask = (img < 120).astype(np.uint8)
    ys, xs = np.nonzero(mask[:130, 50:210])
    if len(xs) == 0:
        return img
    cx = float(xs.mean()) + 50.0
    cy = float(ys.mean())
    dx = 130.0 - cx
    dy = 85.0 - cy
    mat = np.array([[1.0, 0.0, dx], [0.0, 1.0, dy]], dtype=np.float32)
    return cv2.warpAffine(img, mat, (img.shape[1], img.shape[0]), borderValue=235)


def fit_ok_reference(ok_images: list[np.ndarray], roi: tuple[int, int, int, int], quantile: float = 0.99) -> dict:
    x1, y1, x2, y2 = roi
    aligned = [align_to_pad(im) for im in ok_images]
    stack = np.stack(aligned, axis=0).astype(np.float32)
    median_ref = np.median(stack, axis=0)
    ok_scores = []
    for im in aligned:
        diff = np.abs(im.astype(np.float32) - median_ref)[y1:y2, x1:x2]
        ok_scores.append(float(np.percentile(diff, 99)))
    threshold = float(np.quantile(ok_scores, quantile)) * 1.25
    return {"median_ref": median_ref, "threshold": threshold, "roi": roi}


def score_image(img: np.ndarray, model: dict) -> tuple[dict, np.ndarray]:
    t0 = time.perf_counter()
    x1, y1, x2, y2 = model["roi"]
    median_ref = model["median_ref"]
    aligned = align_to_pad(img)
    diff = np.abs(aligned.astype(np.float32) - median_ref)
    score = float(np.percentile(diff[y1:y2, x1:x2], 99))
    status = "NG" if score > model["threshold"] else "OK"

    heat_u8 = np.clip(diff * 2.5, 0, 255).astype(np.uint8)
    heat = cv2.applyColorMap(heat_u8, cv2.COLORMAP_JET)
    vis = cv2.cvtColor(aligned, cv2.COLOR_GRAY2BGR)
    blend = cv2.addWeighted(vis, 0.55, heat, 0.45, 0)
    ref_bgr = cv2.cvtColor(median_ref.astype(np.uint8), cv2.COLOR_GRAY2BGR)
    cv2.rectangle(vis, (x1, y1), (x2, y2), (255, 200, 0), 1)
    panel = np.hstack([vis, ref_bgr, blend])

    res = {
        "status": status,
        "anomaly_score": round(score, 2),
        "threshold": round(model["threshold"], 2),
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
    }
    return res, panel


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic OK-only anomaly detection concept demo.")
    parser.add_argument("--selftest", action="store_true", help="Run synthetic OK-only fit and evaluation.")
    parser.add_argument("--out-dir", type=Path, default=None, help="Optional directory to save 3-panel outputs.")
    args = parser.parse_args()

    rng = np.random.default_rng(7)
    ok_train = [synthesize_part(rng, defect=None) for _ in range(40)]
    model = fit_ok_reference(ok_train, roi=(45, 30, 235, 190))

    cases = [
        ("normal_ok", synthesize_part(rng, defect=None)),
        ("misrouted_wire", synthesize_part(rng, defect="misrouted_wire")),
        ("edge_burr", synthesize_part(rng, defect="edge_burr")),
    ]
    results = {}
    for name, im in cases:
        res, panel = score_image(im, model)
        results[name] = res
        if args.out_dir is not None:
            args.out_dir.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(args.out_dir / f"{name}_{res['status']}.png"), panel)

    if args.selftest:
        assert results["normal_ok"]["status"] == "OK", f"Expected OK, got {results['normal_ok']}"
        assert results["misrouted_wire"]["status"] == "NG", f"Expected NG, got {results['misrouted_wire']}"
        assert results["edge_burr"]["status"] == "NG", f"Expected NG, got {results['edge_burr']}"

    print(json.dumps({"ok": True, "threshold": round(model["threshold"], 2), "cases": results}, indent=2))


if __name__ == "__main__":
    main()
