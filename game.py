import time
import os
from dataclasses import dataclass
from enum import Enum
from typing import List, Tuple, Union, Generator

class Direction(Enum):
    """Data for directional equivalents of game user input."""
    LEFT = "l"
    RIGHT = "r"
    FORWARD = "f"
    BACKWARD = "b"

class Tile(Enum):
    """Data for tile equivalents of game emoji representations."""
    GRASS = "🟩"
    EGG = "🥚"
    NEST = "🪹"
    FILLED_NEST = "🪺"
    PAN = "🍳"
    WALL = "🧱"

@dataclass
class LeaderboardEntry:
    """Leaderboard entry containing player data.

    Parameters:
        player: The name of the player.
        score: The score obtained by the player from the game completion.
        moves: The moves taken by the player in the game.
    """
    player: str
    score: int
    moves: int

class Level:
    """Level object based on stage data.

    Attributes:
        layout: List of lists of strings representation of level data.
    """
    def __init__(self, layout: List[List[str]]):
        self.layout = layout

    def display(self):
        """Print level to the terminal screen."""
        for row in self.layout:
            print("".join(row))

    def update_tile(self, row: int, col: int, new_tile: Tile):
        """Update tile based on index.

        Args:
            row: Index of list containing tile.
            col: Index of tile string in indexed list based on row.
            new_tile: New tile to update index with.
        """
        self.layout[row][col] = new_tile.value

    def get_tile(self, row: int, col: int) -> Tile:
        """Get tile based on index.

        Args:
            row: Index of list containing tile.
            col: Index of tile string in indexed list based on row.
        
        Returns:
            Tile: Tile type according to row and col.
        """
        return Tile(self.layout[row][col])

class GameInterface:
    """Class containing methods for interface.
    
    Attributes:
        TITLE: Constant string representing title card in menu.
        OPTIONS: Constant string representing options in menu. 
    """
    TITLE = R""".---------------------------------------.
|   _____              ____       _ _   |
|  | ____|__ _  __ _  |  _ \ ___ | | |  |
|  |  _| / _` |/ _` | | |_) / _ \| | |  |
|  | |__| (_| | (_| | |  _ < (_) | | |  |
|  |_____\__, |\__, | |_| \_\___/|_|_|  |
|        |___/ |___/                    |
'---------------------------------------'"""
    OPTIONS = """

[1] Play
[2] Tutorial
[3] Documentation
[4] Exit
"""
        
    def display_menu(self):
        """Display the main menu."""
        while True:
            self.clear_screen()
            print(self.TITLE + self.OPTIONS)
            inp = input("What do you want to do? ")
            if inp == "1":
                level_selector = LevelSelector()
                level_selector.start()
            elif inp == "2":
                level, _ = LevelSelector.read_stage("levels/tutorial.in")
                GameLogic(level, _).tutorial()
            elif inp == "3":
                self.show_documentation()
            elif inp == "4":
                if self.confirm_exit(self.TITLE):
                    self.clear_screen()
                    exit()
            else:
                print("Invalid input!")
                time.sleep(1.5)

    def show_documentation(self):
        """Display the game documentation."""
        self.clear_screen()
        try:
            with open("README.txt", encoding="utf-8") as f:
                print(f.read())
        except FileNotFoundError:
            print("Documentation file not found!")
        input("\nEnter anything to go back: ")

    @staticmethod
    def confirm_exit(show: Union[Level, str]) -> bool:
        """Ask the user to confirm exit.

        Asks for input 'y' or 'n' for yes or no respectively.
        If input is something else, show that input is invalid.
        
        Args:
            show: Level or string to be shown before exit prompt.

        Returns:
            bool: True if input is 'y', False if 'n'.
        """
        while True:
            GameInterface.clear_screen()
            print(show) if isinstance(show, str) else show.display()
            inp = input("\nAre you sure you want to exit? [y/n]: ").lower()   
            if inp == "y":
                return True
            elif inp == "n":
                return False
            else:
                print("Invalid input!")
                time.sleep(1.5)

    @staticmethod
    def clear_screen():
        """Clear the terminal screen."""
        clear_cmd = "cls" if os.name == "nt" else "clear"
        os.system(clear_cmd)

class LevelSelector:
    """Class containing methods for level select menu.
    
    Attributes:
        OPTIONS: Constant string showing level options.
        LEADERBOARD_HEADING: Constant string representing 
            leaderboard heading.
        level_descriptions: Contains titles and descriptions 
            of each level.
        tutorial_lines: Contains lines to be iterated through in
            GameLogic's tutorial method.
        
    """
    OPTIONS = """
[1] Play
[2] Leaderboard
[3] Go back
"""
    LEADERBOARD_HEADING = """=========================
Name     Score     Moves                      
========================="""

    def __init__(self):
        self.level_descriptions = {
            "1": (
                "Underpanned 🍳", 
                "Two eggs were stared at menacingly by a pan. " 
                "Help them avoid it!"
                ),
            "2": (
                "Nawawala Yung Dalawa ❓", 
                "The eggs may easily already get home; " 
                "well, except for two! Please help them get home safely."
                ),
            "3": (
                "Back To The Past 🪹", 
                "An egg has found a dead end, but does not remember its "
                "past route. Can you help it get back to its nest?" 
                ),
            "4": (
                "Twisted Tunnels 🌀", 
                "Eggy and Eggsy were caught in a whirlpool of pans, " 
                "with the only way out through twisted tunnels! " 
                "Help them get out safely."
                ),
            "5": (
                "Spiral of Doom 🏰", 
                "The Three MuskEggteers have found themselves in a panny "
                "situation: in the Spiral of Doom! Most of the walls are "
                "deadly pans, but can they get out in a heroic fashion?"
                ),
        }
        self.tutorial_lines = {
            1: "Welcome to Egg Roll!",
            2: "In this game, you have to let the eggs home to their nests.",
            3: "Avoid letting them fall into the pans, or they won't have a "
               "happy ending!",
            4: "For this level, we'll be using dummy eggs, so no eggs will be "
               "harmed.",
            5: "Try typing 'l', 'f', or 'b' to let them roll into the pans. ",
            6: "We don't want that to happen in a real game!",
            7: "Now, type 'r' to let the eggs roll right! ",
            8: "You got 88 points for leading the eggs home!",
            9: "This'll be what you'll do for your journey in Egg Roll.",
            10: "Good luck in helping the others!"
        }

    def start(self):
        """Start the level selection process."""
        while True:
            GameInterface.clear_screen()
            print(GameInterface.TITLE)
            print("\nAvailable Levels:\n")
            for key, (title, _) in self.level_descriptions.items():
                print(f"[{key}] {title}")
            print("[6] Go back")

            file_to_open = input("\nEnter level: ")
            if file_to_open in self.level_descriptions.keys():
                self.show_level_details(file_to_open)
            elif file_to_open == "6":
                break
            else:
                print("Invalid input!")
                time.sleep(1.5)

    def show_level_details(self, level_id: str):
        """Display level details.

        Provides options to play, view leaderboard, or go back.
        If input is, other than '1', '2', or '3', show that input is invalid.

        Args:
            level_id: ID of input level.
        """
        while True:
            GameInterface.clear_screen()
            title, description = self.level_descriptions[level_id]
            print(f"{title}\n\n{description}")
            print(self.OPTIONS)
            inp = input("Select action: ")
            if inp == "1":
                self.play_level(level_id)
            elif inp == "2":
                self.show_leaderboard(level_id)
            elif inp == "3":
                break
            else:
                print("Invalid input!")
                time.sleep(1.5)

    def play_level(self, level_id: str):
        """Simulate level gameplay.

        If level file exists, start a game instance
        and get play data after completion.
        Print prompt if file does not exist.
        
        Args:
            level_id: ID of input level.
        """
        try:
            level, moves = self.read_stage(
                f"levels/level{level_id}/level{level_id}.in"
                )
            game_logic = GameLogic(level, moves)  # Create a GameLogic instance

            # Start the gameplay loop
            points, moves_taken = game_logic.play()

            # Check if the game is over and save the score if necessary
            if game_logic.is_game_over():
                self.save_score(level, level_id, points, moves_taken)

        except FileNotFoundError:
            print(f"Level {level_id} file not found.")
            time.sleep(1.5)


    def show_leaderboard(self, level_id: str):
        """Display the leaderboard for a level.

        Print LEADERBOARD_HEADING and leaderboard data
        if at least one entry exists.
        If none, print either no leaderboard entry or data
        found depending on existence of file.
        
        Args:
            level_id: ID of input level.
        """
        GameInterface.clear_screen()
        try:
            with open(
                f"levels/level{level_id}/leaderboard{level_id}.txt", 
                encoding="utf-8"
                ) as f:
                data = f.read()
            if not data.strip():
                print("No leaderboard entry yet!")
            else:
                print(self.LEADERBOARD_HEADING)
                print(data.strip())
        except FileNotFoundError:
            print("No leaderboard data found.")
        input("\nEnter anything to go back: ")

    def save_score(self, level: Level, level_id: str, points: int, moves: int):
        """Prompt player to save to the level's leaderboard.
        
        If name input consists of 3-6 letters, accept name
        and save to leaderboard.
        If name consists of other characters or not 3-6 characters
        in length, prompt that input is invalid.

        Args:
            level: Level for display after completion.
            level_id: ID of level completed.
            points: Score obtained from gameplay.
            moves: Moves taken during gameplay.
        """
        while True:
            GameInterface.clear_screen()
            level.display()
            print(f"\nTotal score: {points}")
            name = input(
                "\nEnter a 3-6 letter name to save your score! " 
                "(type 'n' to skip): "
                )
            if name == "n":
                break
            elif 3 <= len(name) <= 6:
                ascii_reprs = [ord(char.lower()) for char in name]
                if min(ascii_reprs) >= 97 and max(ascii_reprs) <= 122:
                    GameLogic.save_to_leaderboard(
                        f"levels/level{level_id}/leaderboard{level_id}.txt", 
                        LeaderboardEntry(name, points, moves)
                        )
                    break
                else:
                    GameLogic.show_prompt(
                        level, 
                        "Name must consist of letters only!", 
                        delay=True
                        )
                    continue
            else:
                GameLogic.show_prompt(
                    level, 
                    "Name must be 3-6 letters long!",
                    delay=True
                    )

    @staticmethod
    def read_stage(file_name: str) -> Tuple[Level, int]:
        """Read level data from a file.
        
        Args:
            file_name: File name containing level data.

        Returns:
            Tuple[Level, int]: Stage and number of moves required.

        Raises:
            FileNotFoundError: If file containing data does not exist.
        """
        level = []
        try:
            with open(file_name, encoding="utf-8") as f:
                rows = int(f.readline())  # Read grid size
                moves = int(f.readline())  # Read number of moves allowed
                for _ in range(rows):  # Read grid rows
                    level.append(list(f.readline().strip()))
            return Level(level), moves
        except FileNotFoundError:
            print(f"Level {file_name} file not found.")
            raise  # Re-raise the exception after printing

class GameLogic:
    """Class containing core logic for gameplay.
    
    Attributes:
        HELP: A constant string for the help screen.
        level: Stage data of level to be played.
        moves: Number of moves to complete level.
        points: Current points obtained. Defaults to 0.
        move_history: Moves made in gameplay. Defaults to [].
    """
    HELP = """
Tilt Directions:
'l': Left
'r': Right
'f': Forward
'b': Backward

Commands:
'h': Help (this menu)
'e': Exit
                        
P.S., you can enter multiple commands in one go!"""

    def __init__(self, level: Level, moves: int):
        self.level = level
        self.moves = moves
        self.points = 0
        self.move_history = []

    def roll(self, direction: Direction) -> int:
        """Logic for rolling into a direction.
        
        Checks for tile types next to eggs and does appropriate
        action depending on types.
        If consecutive frames are equal, i.e. no move done,
        break loop and return points obtained from move.

        Args:
            direction: Direction to roll into.

        Returns:
            int: Total points obtained from roll.
        """
        (
            di, dj, 
            outer_range, 
            inner_range, 
            _
            ) = self.get_direction_data(direction)
        points_from_move = 0
        is_moved = True

        while is_moved:
            is_moved = False
            GameInterface.clear_screen()
            self.level.display()
            time.sleep(0.25)

            for i, j in self.iterate_indices(
                outer_range, inner_range, 
                direction
                ):
                current_tile = self.level.get_tile(i, j)
                if current_tile == Tile.EGG:
                    next_row, next_col = i + di, j + dj
                    next_tile = self.level.get_tile(next_row, next_col)

                    if next_tile == Tile.GRASS:
                        self.level.update_tile(
                            next_row, next_col, 
                            Tile.EGG
                            )
                        self.level.update_tile(i, j, Tile.GRASS)
                        is_moved = True
                    elif next_tile == Tile.NEST:
                        self.level.update_tile(
                            next_row, next_col, 
                            Tile.FILLED_NEST
                            )
                        self.level.update_tile(i, j, Tile.GRASS)
                        points_from_move += 10 + self.moves
                        is_moved = True
                    elif next_tile == Tile.PAN:
                        self.level.update_tile(i, j, Tile.GRASS)
                        points_from_move -= 5
                        is_moved = True

        GameInterface.clear_screen()
        self.level.display()
        return points_from_move

    def iterate_indices(self, outer_range: Tuple, 
                        inner_range: Tuple, direction: Direction) -> Generator[
                            Tuple[int, int], None, None
                            ]:
        """Yield indices for iteration of roll method.
        
        Args:
            outer_range: Tuple containing args for outer range.
            inner_range: Tuple containing args for inner range.
            direction: Direction to be rolled into.

        Returns:
            Generator[Tuple[int, int], None, None]: Generator yielding indices for iteration.

        Raises:
            TypeError: If direction is invalid.
        """
        if direction in (Direction.LEFT, Direction.RIGHT):
            for i in range(*outer_range):
                for j in range(*inner_range):
                    yield i, j
        elif direction in (Direction.FORWARD, Direction.BACKWARD):
            for j in range(*outer_range):
                for i in range(*inner_range):
                    yield i, j
        else:
            raise TypeError("Invalid direction.")

    def get_direction_data(self, direction: Direction) -> Tuple:
        """Return needed direction data for roll method.
        
        Args:
            direction: Direction whose data is needed.

        Returns:
            Tuple: Data for direction.
        """
        data = {
            Direction.LEFT: (
                0, -1, 
                (len(self.level.layout),), 
                (1, len(self.level.layout[0])), 
                "←"
                ),
            Direction.RIGHT: (
                0, 1, 
                (len(self.level.layout),), 
                (len(self.level.layout[0]) - 2, -1, -1), 
                "→"
                ),
            Direction.FORWARD: (
                -1, 0, 
                (len(self.level.layout[0]),), 
                (1, len(self.level.layout)), 
                "↑"
                ),
            Direction.BACKWARD: (
                1, 0, 
                (len(self.level.layout[0]),), 
                (len(self.level.layout) - 2, -1, -1), 
                "↓"
                ),
        }

        return data[direction]

    def play(self) -> Tuple[int, int]:
        """Main game loop.

        Runs while game is not yet in endgame.
        Prints current level state, previous moves, remaining moves,
        points obtained, and prompt for help.
        Iterates through input commands.
        If input is in direction types, roll according to direction.
        If input is 'e', prompt for exit.
        If input is 'h', show help screen.
        If input is not recognized, prompt invalid input 
        and break iteration.

        Returns:
            Tuple[int, int]: Points obtained and moves taken correspondingly.
        """
        while not self.is_game_over():
            GameInterface.clear_screen()
            self.level.display()

            print("\nPrevious moves:", "".join(self.move_history))
            print("Remaining moves:", self.moves)
            print("Points:", self.points)
            print("Type 'h' for help!")

            inputs = input("\nEnter move(s)/command: ")
            for inp in inputs:
                if self.moves == 0:
                    self.show_prompt(
                        self.level, 
                        "Maximum moves reached!", 
                        delay=True
                        )
                    return self.points, len(self.move_history)

                if inp.lower() in [d.value for d in Direction]:
                    direction = Direction(inp.lower())
                    self.points += self.roll(direction)
                    self.move_history.append(
                        self.get_direction_data(direction)[4]
                        )
                    self.moves -= 1
                elif inp.lower() == "e":
                    if GameInterface.confirm_exit(self.level):
                        return self.points, len(self.move_history)
                elif inp.lower() == "h":
                    self.show_prompt(self.level, self.HELP)
                else:
                    self.show_prompt(self.level, "Invalid input!", delay=True)
                    break

        return self.points, len(self.move_history)

    def is_game_over(self) -> bool:
        """Check if the stage is in an endgame state.
        
        Returns:
            bool: True if no moves, eggs, or empty nests left,
                False otherwise.
        """
        eggs_left = any(
            Tile.EGG.value in row 
            for row in self.level.layout
            )
        empty_nests_left = any(
            Tile.NEST.value in row 
            for row in self.level.layout
            )
        return self.moves == 0 or not eggs_left or not empty_nests_left

    def tutorial(self):
        """Runs the tutorial."""
        GameInterface.clear_screen()
        self.tutorial_talk(self.level, range(1, 5))
        self.tutorial_step(
            self.level, 
            [Direction.BACKWARD, Direction.FORWARD, Direction.LEFT], 
            5
            )
        self.tutorial_talk(self.level, range(6, 7))
        level, _ = LevelSelector.read_stage("levels/tutorial.in")
        self.tutorial_step(level, [Direction.RIGHT], 7)
        self.tutorial_talk(level, range(8, 11))

    def tutorial_talk(self, level: Level, lines: range):
        """Method for dialogue in the tutorial.
        
        Args:
            level: Tutorial level to be printed.
            lines: Range for lines/dialogue to be printed.
        """
        for line in lines:
            self.show_prompt(level, LevelSelector().tutorial_lines[line])

    def tutorial_step(self, level: Level, req_moves: List[Direction], 
                       line: int):
        """Method for moving in the tutorial.

        If input is in required moves, continue from this step.
        If input is a move but not in required moves, 
        prompt user to try again.
        If input is not a move, prompt user to try from given
        commands.
        
        Args:
            level: Tutorial level to be printed.
            req_moves: Directions required to be followed.
            line: Line to be printed.
        """
        while True:
            GameInterface.clear_screen()
            level.display()
            inp = input("\n" + LevelSelector().tutorial_lines[line]).lower()

            try:
                inp = Direction(inp)
                if inp in req_moves:
                    GameLogic(level, 1).roll(inp)
                    break
                else:
                    self.show_prompt(level, "Try again!", delay=True)
            except ValueError:
                self.show_prompt(
                    level, 
                    "Try again with the shown command/s!", 
                    delay=True
                    )
    
    @staticmethod
    def show_prompt(level: Level, prompt: str, delay: bool = False):
        """Print level and prompt. 
        
        If delay is set to True, the prompt will delay for 1.5 seconds. 
        At default, the function will ask for any input to continue.

        Args:
            level: Level to be printed.
            prompt: Prompt to be printed.
            delay: For function to either delay or ask for input.
                Defaults to False.
        """
        GameInterface.clear_screen()
        level.display()
        print("\n" + prompt)

        if delay:
            time.sleep(1.5)
        else:
            input("\nEnter anything to continue: ")

    @staticmethod
    def save_to_leaderboard(directory: str, entry: LeaderboardEntry):
        """Save the user's name, score and moves to the leaderboard.
        
        Args:
            directory: File to save score into.
            entry: Data from player that completed the game.
        """
        if os.path.exists(directory):
            with open(directory, "r", encoding="utf-8") as file:
                leaderboard = [line.strip().split() for line in file]
                leaderboard = [
                    (player, int(score), int(moves)) 
                    for player, score, moves in leaderboard
                    ]
        else:
            leaderboard = []

        leaderboard.append((entry.player, entry.score, entry.moves))
        leaderboard.sort(key=lambda x: (x[2], x[0]))
        leaderboard.sort(key=lambda x: x[1], reverse=True)

        with open(directory, "w", encoding="utf-8") as file:
            for player, score, moves in leaderboard:
                file.write(f"{player:<9}{score:<10}{moves}\n")

if __name__ == "__main__":
    GameInterface().display_menu()