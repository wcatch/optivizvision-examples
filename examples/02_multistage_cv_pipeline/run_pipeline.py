"""Multi-stage computer vision pipeline: CLAHE + denoise + contour counting + timing report.

Demonstrates why production CV often combines classical preprocessing with
downstream detection/measurement rather than relying on a single raw model pass.

Usage:
  python run_pipeline.py --selftest
  python run_pipeline.py --image sample.jpg --out annotated.png
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import cv2
import numpy as np


def make_synthetic_frame() -> np.ndarray:
    """Create a low-contrast, noisy synthetic scene with 6 measurable parts."""
    rng = np.random.default_rng(42)
    bg = np.full((480, 640), 75, dtype=np.uint8)
    # Uneven lighting gradient
    grad = np.linspace(-25, 25, 640, dtype=np.float32)[None, :]
    frame = np.clip(bg.astype(np.float32) + grad, 0, 255).astype(np.uint8)

    centers = [(110, 140), (270, 140), (450, 150), (140, 340), (320, 330), (500, 340)]
    for cx, cy in centers:
        cv2.circle(frame, (cx, cy), 34, 155, -1)

    noise = rng.normal(0, 6.0, frame.shape).astype(np.float32)
    noisy = np.clip(frame.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    return cv2.cvtColor(noisy, cv2.COLOR_GRAY2BGR)


def run_pipeline(image_bgr: np.ndarray, min_area: int = 800) -> tuple[np.ndarray, dict]:
    timings: dict[str, float] = {}

    t0 = time.perf_counter()
    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    timings["stage_1_clahe_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)

    t1 = time.perf_counter()
    denoised = cv2.GaussianBlur(enhanced, (5, 5), 0)
    timings["stage_2_denoise_ms"] = round((time.perf_counter() - t1) * 1000.0, 2)

    t2 = time.perf_counter()
    _, mask = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    timings["stage_3_segment_ms"] = round((time.perf_counter() - t2) * 1000.0, 2)

    t3 = time.perf_counter()
    annotated = cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)
    objects = []
    for cnt in contours:
        area = float(cv2.contourArea(cnt))
        if area < min_area:
            continue
        x, y, w, h = cv2.boundingRect(cnt)
        objects.append({"bbox_xywh": [x, y, w, h], "area_px": round(area, 1)})
        cv2.rectangle(annotated, (x, y), (x + w, y + h), (40, 210, 140), 2)
        cv2.putText(
            annotated,
            f"#{len(objects)} ({int(area)}px)",
            (x, max(16, y - 6)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.48,
            (40, 210, 140),
            1,
            cv2.LINE_AA,
        )
    timings["stage_4_measure_ms"] = round((time.perf_counter() - t3) * 1000.0, 2)
    timings["total_ms"] = round(sum(timings.values()), 2)

    report = {
        "ok": True,
        "object_count": len(objects),
        "timings": timings,
        "objects": objects,
    }
    return annotated, report


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-stage OpenCV preprocessing and counting example.")
    parser.add_argument("--selftest", action="store_true", help="Run on a synthetic noisy low-contrast frame.")
    parser.add_argument("--image", type=Path, help="Input image path.")
    parser.add_argument("--min-area", type=int, default=800, help="Minimum contour area in pixels.")
    parser.add_argument("--out", type=Path, default=None, help="Optional annotated output path.")
    args = parser.parse_args()

    if args.selftest:
        frame = make_synthetic_frame()
        annotated, report = run_pipeline(frame, min_area=args.min_area)
        assert report["object_count"] == 6, f"Expected 6 objects, got {report['object_count']}"
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(args.out), annotated)
        print(json.dumps(report, indent=2))
        return

    if not args.image:
        parser.error("Provide --image or run with --selftest.")
    frame = cv2.imread(str(args.image))
    if frame is None:
        raise FileNotFoundError(f"Could not read image: {args.image}")
    annotated, report = run_pipeline(frame, min_area=args.min_area)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(args.out), annotated)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
