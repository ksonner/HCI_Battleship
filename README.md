# Accessible Battleship

### Teammates: Kathryn, Alex, Daniel
**Course:** CSC 355 – Human-Computer Interaction

---

## Project Overview

Our project is a more accessible and modern version of the traditional game of Battleship. The goal is to provide an inclusive multiplayer experience through multiple interaction methods that accommodate different user preferences and abilities.

## Features

- Two-player multiplayer gameplay.
- Create and join rooms using room codes.
- Mouse and keyboard controls.
- Interactive ship placement and rotation.
- Visual feedback for hits, misses, and destroyed ships.
- Win and lose notifications.
- Accessible and user-friendly interface.

## Technologies Used

- **Python:** Backend development and game logic.
- **Flask:** Web application framework and multiplayer communication.
- **HTML:** Structure of the user interface.
- **CSS:** Visual design and styling.
- **JavaScript:** User interactions and gameplay controls.

## Project Files

### Main Files

| File | Description |
|---|---|
| `main.py` | Flask server, room management, game logic, and experimental voice controls. |
| `README.md` | Project documentation and instructions. |
| `.gitignore` | Specifies files excluded from Git tracking. |

### Templates Folder

| File | Description |
|---|---|
| `home_screen.html` | Main menu. |
| `create_game.html` | Creates multiplayer rooms. |
| `join_game.html` | Allows players to join rooms. |
| `Battleship.html` | Ship placement and rotation controls. |
| `game_play.html` | Gameplay, attacks, turns, and game results. |
| `waiting.html` | Waiting screen for players. |

### Static Folder

| File | Description |
|---|---|
| `home_screen.css` | Main menu styling. |
| `create_game.css` | Room creation styling. |
| `join_game.css` | Room joining styling. |
| `battleship.CSS` | Ship and placement board styling. |
| `game_play.css` | Gameplay and win/lose popup styling. |
| `waiting.css` | Waiting screen styling and loading animation. |
| `arrow_key.png` | Keyboard control indicator. |
| `cursor.png` | Mouse control indicator. |
| `favicon.ico` | Browser tab icon. |
| `fire_gif.gif` | Ship hit animation. |

## How the Files Work Together

The Flask server in `main.py` manages multiplayer rooms, ship locations, attacks, turns, and game results. The HTML files display the different game screens, while JavaScript handles user interactions and communicates with the Flask server through HTTP requests. The CSS files, images, and animations provide the visual design and gameplay feedback.

## Required Packages and Versions

The project was developed using **Python 3.12.14**.

| Package | Version |
|---|---|
| Flask | 3.1.3 |
| Blinker | 1.9.0 |
| Click | 8.5.0 |
| ItsDangerous | 2.2.0 |
| Jinja2 | 3.1.6 |
| MarkupSafe | 3.0.4 |
| Werkzeug | 3.1.9 |

## Installation and Running the Game

**1. Clone the repository:**

```bash
git clone https://github.com/ksonner/HCI_Battleship.git
cd HCI_Battleship
```

**2. Create and activate a Python environment using Anaconda or Miniconda:**

```bash
conda create -n HCI python=3.12
conda activate HCI
```

**3. Install the required packages:**

```bash
python -m pip install Flask==3.1.3 blinker==1.9.0 click==8.5.0 itsdangerous==2.2.0 Jinja2==3.1.6 MarkupSafe==3.0.4 Werkzeug==3.1.9
```

**4. Run the application:**

```bash
python main.py
```

No separate compilation is required.

**5. Open the following URL in a web browser:**

```text
http://127.0.0.1:5001
```

Keep the terminal running while playing.

## Multiplayer Setup

- One player runs the Flask server.
- Both computers must be connected to the same accessible local network.
- The host can find their IPv4 address using `ipconfig` on Windows.
- The second player connects using `http://HOST_IP:5001`, replacing `HOST_IP` with the host's IPv4 address.
- The host creates a room and shares the room code with the second player.

Both players must connect to the same server. Use the Flask development server only on a trusted local network.

## User Instructions

1. Create or join a game using a room code.
2. Arrange your five ships on the board.
3. Indicate that you are ready and wait for your opponent.
4. Attack squares on your opponent's board.
5. Destroy all opposing ships to win the game.

### Mouse Controls

Use the mouse to select and move ships, attack board squares, and interact with buttons.

### Keyboard Controls

| Key | Ship Placement | Gameplay |
|---|---|---|
| Arrow Keys | Navigate or move ships | Navigate opponent's board |
| Enter | Activate selection or select/deselect ship | Activate selection or attack |
| R | Rotate selected ship | N/A |
| Escape | Hide selection | Clear selection |

Keyboard attacks are available during the player's turn.

## Experimental Voice Controls

The original design included voice recognition to provide hands-free interaction. A preliminary prototype was developed in `main.py` to record microphone audio, recognize speech, and extract ship placement commands.

However, due to time constraints, voice controls were not fully integrated into the gameplay interface.

### Optional Packages

| Package | Version | Purpose |
|---|---|---|
| Faster-Whisper | 1.2.1 | Speech recognition |
| SoundDevice | 0.5.6 | Microphone recording |
| Pyttsx3 | 2.99 | Planned text-to-speech |

These packages are not required for normal gameplay.

```bash
python -m pip install faster-whisper==1.2.1 sounddevice==0.5.6 pyttsx3==2.99
```

## Future Improvements

- Complete voice-control integration.
- Implement text-to-speech gameplay feedback.
- Implement direct typed coordinate input.
- Improve accessibility through additional user testing.

## Project Goal

Our goal is to demonstrate how Human-Computer Interaction principles, accessibility, and modern technologies can be applied to a traditional board game to create a more inclusive multiplayer experience.
