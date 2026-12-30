# OpenCV Burglar Presence & Motion Detector

A simple OpenCV project showing how you can build a working motion / burglar alert detector just by playing with a few numbers — no ML model, no training, just frame differencing, thresholding, and contour areas.

## How It Works

Each frame from the video (or webcam) goes through a 4-step pipeline:

1. **Convert to grayscale** so only brightness changes are compared.
2. **Compare frames `gap` steps apart** using `cv2.absdiff(frames[0], frames[-1])` to highlight what moved.
3. **Threshold the difference** with `cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)` so only noticeable brightness changes stay white.
4. **Find contours & filter by area** using `cv2.findContours(...)`. Any contour larger than `1200` pixels gets a green bounding box, triggers `"Burglar Alert"`, and saves the frame inside `burglar_images/`.

## Proof / Sample Output

Frames automatically captured by `burglar_presence.py` when motion exceeded the area threshold:

| Frame 37 | Frame 200 | Frame 453 |
| :---: | :---: | :---: |
| ![Motion detected at frame 37](burglar_images/burglar_37.jpg) | ![Motion detected at frame 200](burglar_images/burglar_200.jpg) | ![Motion detected at frame 453](burglar_images/burglar_453.jpg) |

> The detector draws green bounding boxes around regions where motion crosses the threshold, overlays `Burglar Alert`, and writes the captured frame to `burglar_images/burglar_<frame_count>.jpg`.

## Numbers You Can Play With

All tuning lives directly in [`burglar_presence.py`](burglar_presence.py):

| Parameter | Current Value | Location | What Changing It Does |
| --- | :---: | --- | --- |
| `gap` | `5` | Line 15 | Frames skipped between comparisons. Higher = catches slower movement, lower = reacts to quicker shifts. |
| Threshold value | `30` | Line 37 | Minimum brightness difference (0–255) to count as change. Higher = ignores subtle lighting/noise; lower = more sensitive. |
| Min contour area | `1200` | Lines 46 & 52 | Minimum pixel area for a moving region to trigger an alert. Higher = ignores small movements; lower = catches smaller objects. |
| Video source | `str(v_path)` (`burglary.mp4`) | Lines 10–11 | Swap line 11 to `cap = cv2.VideoCapture(0)` to use your live webcam instead of a video file. |

## Getting Started

1. **Install OpenCV:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Provide a video (or use your webcam):**
   - Place a test video named `burglary.mp4` in the same folder as `burglar_presence.py` (the sample `.mp4` clip is not included in this repository), **or**
   - Change line 11 in `burglar_presence.py` to:
     ```python
     cap = cv2.VideoCapture(0)
     ```

3. **Run the script:**
   ```bash
   python burglar_presence.py
   ```

4. **Controls & windows:**
   - **Camera Feed** — original video with frame counter.
   - **Thresholded** — binary black-and-white motion mask.
   - **Motion Detection** — bounding boxes and `Burglar Alert` overlay.
   - Press **Esc** to stop early.

Detected frames are saved automatically to `burglar_images/`.

## Notes

- Because this is pure pixel differencing, sudden lighting changes, shadows, or camera shake can trigger false positives — try nudging `gap`, the threshold (`30`), and the contour area (`1200`) to fit your scene.
- `print(contours)` prints raw contour arrays every frame; you can remove or comment it out for cleaner terminal output.
- The `Burglar Alert` label currently overlaps slightly with the `Frame Count` text at the top-left of the frame (visible in the sample images).
