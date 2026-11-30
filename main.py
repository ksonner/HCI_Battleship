from flask import Flask, render_template, request, jsonify 
import random 
import string 

# creating the flask app
app = Flask(__name__)

# Stores all active games using room code as the key
# Each game contains player information, ship position 
# shots fired, turn order and game status  
games = {}

# creates a random 6-char room code 
def create_room_code():
    return ''.join(
        random.choices(
            string.ascii_uppercase + string.digits, k=6
            )
        )

# -----------
# page routes 
# -----------

# Return to Home Screen
@app.route("/")
def home():
    return render_template('home_screen.html')

 
# join game page route
# displays the page where a player can enter a room
@app.route("/join")
def join_page():
    return render_template('join_game.html')

# create game page route
# displays the page that generates and show a room code 
@app.route("/start")
def start_game():
    return render_template('create_game.html')

# Displays the ship placement screen where
# players arrange their ships before the game begins
@app.route("/battleship")
def battleship():
    return render_template('battleship.html')

# Displays the main Battleship gameplay screen 
@app.route("/game_play")
def game_play():
    return render_template("game_play.html")

# Displays the waiting page until both players finish placing their ships 
@app.route("/waiting")
def waiting():
    return render_template("waiting.html")

# ----------
# API routes
# ----------

# creates a new game room
@app.route("/new_game", methods=["POST"])
def new_game():
    # creates a unique room code
    room_code = create_room_code()
    
    # create a new game entry
    games[room_code] = {
        "players": ["host"],
        
        # ship location
        "host_ships": [],
        "guest_ships": [],
        
        # are both players ready
        "host_ready": False,
        "guest_ready": False,
        
        # shots fired
        "host_shots": [],
        "guest_shots": [],
        
        # game state
        "winner": None,
        "game_over": False,
        
        "turn": "host"
    }
    return jsonify({"room_code": room_code, "role": "host"})


# allows a player to join an existing game room
@app.route("/join_game", methods=["POST"])
def join_game():
    
    # get JSON data sent from join_game.html
    data = request.json
    
    # extract room code entered by player 
    room_code = data["room_code"].upper()
    
    # check if room exists
    if room_code not in games:
        return jsonify({
            "success": False, 
            "message": "Game not found"})
        
    # prevent more than 2 players in a room
    if len(games[room_code]["players"]) >= 2:
        return jsonify({
            "success": False,
            "message": "Game is full"
        })    
        
    games[room_code]["players"].append("guest")    

    # if room exists allow player to join 
    return jsonify({
        "success": True,
        "message": "Joined game successfully"
    })
    
    
# Saves a player's ship locations after the player 
# presses the Ready button    
@app.route("/save_ships", methods=["POST"])
def save_ships():
    
    data = request.json
    
    room_code = data["room_code"].upper()    
    player = data["player"]
    ships = data["ships"]
    
    if room_code not in games:
        return jsonify({
            "success": False,
            "message": "Game not found"
        })
        
    if player == "host":
        games[room_code]["host_ships"] = ships
        
    elif player == "guest":
        games[room_code]["guest_ships"] = ships
        
    return jsonify({
        "success": True,
        "message": "Ships saved successfully"
    })
    
    
# Returns ship locations for the current player
# and the opponent's ships when needed    
@app.route("/get_ships/<room_code>/<player>") 
def get_ships(room_code, player):
    if room_code not in games:
        return jsonify({"success": False})
    if player == "host":
        return jsonify({
            "success": True,
            "your_ships": games[room_code]["host_ships"],
            "opponent_ships": games[room_code]["guest_ships"]
        })   
    else:
        return jsonify({
            "success": True,
            "your_ships": games[room_code]["guest_ships"],
            "opponent_ships": games[room_code]["host_ships"]
        })    
    
    
# Checks whether a second player has joined 
# the room and the game is ready to begin     
@app.route("/game_status/<room_code>")
def game_status(room_code):
    
    print("GAME STATUS REQUEST: ", room_code)
    print("AVAILABLE GAMES: ", list(games.keys()))
    
    if room_code not in games:
        return jsonify({"ready": False})
    
    player_count = len(games[room_code]["players"])
    
    return jsonify({
        "ready": player_count >= 2,
        "players": player_count
    })    
    
    
# Marks a player as ready after ship placement 
# has been completed     
@app.route("/player_ready", methods=["POST"])
def player_Ready():
    data = request.json
    room_code = data["room_code"].upper()
    player = data["player"]
    
    print("READY BUTTON PRESSED")
    print("player:", player)
    print("Room:", room_code)
    
    if player == "host":
        games[room_code]["host_ready"] = True
    else:
        games[room_code]["guest_ready"] = True
    return jsonify({"success": True})


# Checks whether both players have pressed
# the Ready button and are prepared to begin 
@app.route("/ready_status/<room_code>")
def ready_status(room_code):
    room_code = room_code.upper()
    if room_code not in games:
        return jsonify({"ready": False})
    
    game = games[room_code]
    
    return jsonify ({
        "ready":(
            game["host_ready"] and
            game["guest_ready"]
        ),
        "host_ready": game["host_ready"],
        "guest_ready": game["guest_ready"]
    })
    
    
# Determines whether every cell occupied by every 
# ship has been hit by enemy shots     
def all_ships_sunk(ships, shots):
    letters = "ABCDEFGHIJ"
    
    # Check every position occupied by each ship 
    for ship in ships:
        start = ship["startCell"]
        length = int(ship['length']) 
        direction = ship["direction"]
        
        col = letters.index(start[0])       
        row = int(start[1:])
        
        # Calculate each cell occupied by the ship 
        for i in range(length):
            if direction == "horizontal":
                cell = letters[col + i] + str(row)
            else:
                cell = letters[col] + str(row + i)
            if cell not in shots:
                return False    
    return True        
           
    
# Processes a player's attack, determines whether it was 
# a hit or miss, changes turns, and checks for game winner     
@app.route("/fire_shot", methods=["POST"])
def fire_shot():
    
    data = request.json
    
    room_code = data["room_code"].upper()
    player = data["player"]
    target = data["target"]
    
    game = games[room_code]
    
    # prevent shots after the game has ended
    if game["game_over"]:
        return jsonify({
            "success": False,
            "message": "The game has already ended"
        })
    
    if game["turn"] != player:
        return jsonify({
            "success": False,
            "message": "Not your turn"
        })
    
    # Remove the frontend board prefix so
    # the coordinate matches the server format 
    target = target.replace("opponent-", "")
    
    # Retrieve the player's shot history 
    player_shots = game[f"{player}_shots"]
    
    # Prevent shooting the same location twice
    if target in player_shots:
        return jsonify({
            "success": False,
            "message": "You have already fired at this location"
        })
    # Record the new shot 
    player_shots.append(target)
    
    # Track whether the shot hits or destroys an enemy ship 
    hit = False
    sunk_ship = None 
    
    # Determines which fleet should be checked 
    # based on who fired the shot 
    if player == "host":
        enemy_ships = game["guest_ships"]
    else:
        enemy_ships = game["host_ships"]
         
    # Check whether the targeted cell overlaps 
    # with enemy ship location      
    for ship in enemy_ships:
        start = ship["startCell"]
        length = int(ship["length"])
        direction = ship["direction"]
        
        letters = "ABCDEFGHIJ"
        
        col = letters.index(start[0])       
        row = int(start[1:])
        
        for i in range(length):
            if direction == "horizontal":
                current = letters[col + i] + str(row)
            else:
                current = letters[col] + str(row + i)
                
            if current == target:
                hit = True

                # Check whether every cell of this ship has been hit
                if all_ships_sunk([ship], player_shots):
                    sunk_ship = ship

                break

        if hit:
            break
    
    
    # Check for victory only after a successful hit
    if hit:
        if all_ships_sunk(
            enemy_ships,
            game[f"{player}_shots"]
        ):
            game["game_over"] = True
            game["winner"] = player

    # Switch turns if the game is still active
    if not game["game_over"]:
        if player == "host":
            game["turn"] = "guest"
        else:
            game["turn"] = "host"       
     
    # Send the shot result back to the client             
    return jsonify({
        "success": True,
        "hit": hit,
        "target": target,
        "sunk_ship": sunk_ship,
        "next_turn": game["turn"],
        "game_over": game["game_over"],
        "winner": game["winner"]
    })                    
 
    
# Returns whose turn it currently is 
# so the client can enable and disable moves     
@app.route("/turn_status/<room_code>")   
def turn_status(room_code):
    if room_code not in games:
        return jsonify({"success": False})
    
    return jsonify({
        "success": True,
        "turn": games[room_code]["turn"]
    }) 
    
    
# Returns information about whether the game has ended and who has won     
@app.route("/winner_status/<room_code>")
def winner_status(room_code):
    if room_code not in games:
        return jsonify({
            "success": False
        })    
    game = games[room_code] 
    
    return jsonify({
        "success": True,
        "game_over": game["game_over"],
        "winner": game["winner"]
    })   
    
    
# Returns all shots fired by the opponent
# so the player's board can be updated 
@app.route("/get_shots/<room_code>/<player>")
def get_shots(room_code, player):
    
    room_code = room_code.strip().upper()

    if room_code not in games:
        return jsonify({"success": False})

    game = games[room_code]

    if player == "host":
        shots_against_me = game["guest_shots"]
    else:
        shots_against_me = game["host_shots"]

    return jsonify({
        "success": True,
        "shots": shots_against_me,
        "turn": game["turn"],
        "game_over": game["game_over"],
        "winner": game["winner"]
    })
  

# ---------------    
# start flask app
# ---------------

# 0.0.0.0 allows other devices on the same network to access the app     
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)

# ---------------
# Voice control 
# 11 - 30 - 2026 

# Experimental voice control prototype
# Uses Faster-Whisper to recognize spoken commands.
# Not integrated into the final gameplay interface.

def recognize_voice_command():
    import sounddevice as sd
    from faster_whisper import WhisperModel

    sample_rate = 16000
    duration = 5

    # Load speech recognition model
    model = WhisperModel("base", device="cpu", compute_type="int8")

    # Record audio from microphone
    print("Listening for ship placement command...")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    # Convert the speech that was recorded into text 
    segments, info = model.transcribe(
        audio.flatten(),
        language="en"
    )

    command = " ".join(segment.text for segment in segments)

    return command.strip()


# Process the recognized ship placement command
def process_voice_command(command):
    command = command.lower().strip().rstrip(".")
    words = command.split()

    ship_names = [
        "carrier",
        "battleship",
        "cruiser",
        "submarine",
        "destroyer"
    ]

    # Check command format
    if len(words) != 4 or words[0] != "place":
        return None

    ship = words[1]

    if ship not in ship_names:
        return None

    # Extract start and end coords
    start_cell = words[2].upper()
    end_cell = words[3].upper()

    return {
        "ship": ship,
        "startCell": start_cell,
        "endCell": end_cell
    }


# Experimental voice recognition test
# Disabled to prevent microphone recording during gameplay.

# command = recognize_voice_command() (designed to listen to players voice and convert it into text)
# placement = process_voice_command(command) (designed to take the players text and convert it into action)
# print(placement)

# Fuiture Implementation: 
# Validate board ship lengths and coordinates 
# Improve recognition of letters and numbers that are spoken 
# Get audio directly from players browser
# Complete in entirety multiplayer voice control recognition 


#----------------