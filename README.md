**Overview**

- Converts a video file to an animated GIF using OpenCV (`cv2`) for reading frames and `imageio` for writing the GIF.
- Shows a live frame preview window you can close by pressing `q`.
- Current script converts `Time Traker.mp4` → `Time Traker.gif`, skipping frames to keep the GIF small.

**How It Works**

- Opens the input video (`main.py:12`).
- Saves every Nth frame, controlled by `frame_skip_interval` (`main.py:6`).
- Resizes frames to `output_width` × `output_height` (`main.py:9`, `main.py:10`).
- Writes a GIF at a set playback rate (`fps`) via `imageio.get_writer(..., fps=3)` (`main.py:23`).
- Optional live preview via OpenCV window; press `q` to stop early (`main.py:41`–`main.py:44`).

**Requirements**

- Python 3.8+
- Packages:
  - `opencv-python`
  - `imageio`
  - `pillow` (GIF encoding backend for imageio)

Install with: `pip install opencv-python imageio pillow`

**Setup (Windows/macOS/Linux)**

- Optional but recommended: create and activate a virtual environment.
  - Windows PowerShell: `python -m venv .venv && .\.venv\Scripts\Activate.ps1`
  - macOS/Linux (bash): `python3 -m venv .venv && source .venv/bin/activate`
- Install dependencies: `pip install opencv-python imageio pillow`

**Usage**

- Place your input video in this folder and name it exactly `Time Traker.mp4` (or change the path in the script; see Configuration).
- Run: `python main.py`
- A preview window labeled `Preview` appears; press `q` to stop early.
- Output is written to `Time Traker.gif` in the same folder.

**Configuration**

- Input video path: edit `main.py:12`
  - `cap = cv2.VideoCapture(r'Time Traker.mp4')`
- Output GIF path: edit `main.py:18`
  - `output_path = r'Time Traker.gif'`
- Frame skipping (trade-off: smoothness vs. file size): edit `main.py:6`
  - `frame_skip_interval = 15` (lower = more frames = larger, smoother GIF)
- Output dimensions: edit `main.py:9`, `main.py:10`
  - `output_width = 960`, `output_height = 540`
- GIF playback fps: edit `main.py:23`
  - `imageio.get_writer(output_path, mode='I', fps=3)`
- Disable live preview (useful on headless servers): comment out lines `main.py:41`–`main.py:44`.

**Troubleshooting**

- Error: "Error: Could not open video file." (`main.py:14`)
  - Ensure the input file exists, path is correct, and you have read permissions.
  - If the filename has spaces, keep the raw string (the current code already does).
- "Not enough frames saved for a valid GIF." (`main.py:49`)
  - Lower `frame_skip_interval` or ensure the video is longer.
- Preview window does not appear or errors on headless systems
  - Comment out the preview section (`main.py:41`–`main.py:44`).
- Colors look off in the GIF
  - The script converts BGR→RGB before writing (`main.py:32`), which is correct for OpenCV; verify any later edits keep this.

**Notes**

- Large GIFs: Reduce `output_width`/`output_height`, increase `frame_skip_interval`, or lower `fps`.
- Input formats: Any format that OpenCV can read should work (depends on your local codecs/OpenCV build).
- Keyboard control: The preview loop checks for `q` every frame (`main.py:42`).

**Future Expansion Ideas**

- Add CLI arguments for input/output paths, size, fps, and skip interval.
- Add a `requirements.txt` and simple packaging.
