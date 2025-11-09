# Viking Rise Bot

This project is a bot to automate the game "Viking Rise" on Ubuntu Linux.

## Getting Started

1.  **Install Python 3:** Make sure you have Python 3 installed on your system.

2.  **Install Dependencies:** Open a terminal in this directory and run the following command to install the necessary Python libraries:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Add Template Images:** Before you can run the bot, you need to add template images to the `templates` directory. These are screenshots of the game elements you want the bot to interact with (e.g., buttons, resources).

4.  **Run the Bot:** To run the bot, execute the following command from the root directory of the project:

    ```bash
    python3 -m src
    ```

## How it Works

The bot works by:

1.  Taking screenshots of the game window.
2.  Using computer vision (OpenCV) to find template images on the screen.
3.  Using PyAutoGUI to control the mouse and keyboard to interact with the game.
