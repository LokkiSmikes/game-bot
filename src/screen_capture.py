import mss
import mss.tools

def capture_screen(file_path: str):
    """
    Captures the entire screen and saves it to a file.

    Args:
        file_path: The path to save the screenshot to.
    """
    with mss.mss() as sct:
        # Get a screenshot of the 1st monitor
        sct_img = sct.grab(sct.monitors[1])

        # Save to the picture file
        mss.tools.to_png(sct_img.rgb, sct_img.size, output=file_path)

