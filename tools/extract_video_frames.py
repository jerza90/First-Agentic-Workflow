"""Extract representative frames from a video into a local output folder."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import imageio_ffmpeg


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract frames from a video file.")
    parser.add_argument("video", help="Path to the video file.")
    parser.add_argument(
        "--output",
        default="tmp/video_frames",
        help="Folder where frames should be written.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=6,
        help="Number of representative frames to extract.",
    )
    return parser.parse_args()


def duration_seconds(ffmpeg: str, video: Path) -> float:
    command = [
        ffmpeg,
        "-i",
        str(video),
        "-f",
        "null",
        "-",
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    output = result.stderr
    marker = "Duration: "
    if marker not in output:
        return 0.0
    duration = output.split(marker, 1)[1].split(",", 1)[0].strip()
    hours, minutes, seconds = duration.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def extract_frames(ffmpeg: str, video: Path, output: Path, count: int) -> list[Path]:
    output.mkdir(parents=True, exist_ok=True)
    duration = duration_seconds(ffmpeg, video)
    if duration <= 0:
        offsets = [0]
    else:
        step = duration / (count + 1)
        offsets = [step * number for number in range(1, count + 1)]

    written = []
    stem = video.stem
    for index, offset in enumerate(offsets, start=1):
        frame_path = output / f"{stem}_frame_{index:02d}.jpg"
        command = [
            ffmpeg,
            "-y",
            "-ss",
            f"{offset:.2f}",
            "-i",
            str(video),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(frame_path),
        ]
        subprocess.run(command, capture_output=True, text=True, check=True)
        written.append(frame_path)
    return written


def main() -> int:
    args = parse_args()
    video = Path(args.video)
    output = Path(args.output)

    if not video.exists():
        print(f"Video not found: {video}")
        return 1

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    written = extract_frames(ffmpeg, video, output, args.count)
    print(f"Extracted {len(written)} frame(s):")
    for frame in written:
        print(f"- {frame}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
