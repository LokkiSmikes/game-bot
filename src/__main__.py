from src.screen_capture import capture_screen
from mss.exception import ScreenShotError

if __name__ == "__main__":
    print("--- Viking Rise Bot ---")
    print("This script will attempt to take a screenshot.")
    print("Please run this script in a graphical environment (not a headless terminal).")
    print("-" * 20)

    try:
        print("Taking a screenshot...")
        capture_screen("screenshot.png")
        print("Screenshot saved to screenshot.png")
        print("Please check the file to make sure it was captured correctly.")
    except ScreenShotError:
        print("\nERROR: Could not take a screenshot.")
        print("This is likely because the script is not running in a graphical environment.")
        print("Please run this script on your local machine with a desktop environment.")



