Egg Roll is the world's latest gaming sensation today!

Egg Roll is a fun terminal-based puzzle game where you guide eggs to their nests while avoiding pans and maximizing your score.
Navigate through levels by tilting the grid in various directions and strategically using limited moves.

Open the game by running:
python3.12 main.py
in your Linux terminal!

Features
> Interactive Levels: Players roll eggs across grid-based levels using directions.
> Multiple Stages: The game has five distinct levels, each sporting unique layouts.
> Leaderboard: Keeps track of high scores for each level.
> Tutorial: Step-by-step instructions for new players.

How to Play
> The game is played on a grid containing the following elements:
	🥚 (Egg): Must be guided to 🪹 (Nest).
	🟩 (Grass): Empty space where eggs can move.
	🪹 (Empty Nest): Where eggs need to land to score points.
	🍳 (Pan): Causes point deductions if eggs fall into them.
	🧱 (Wall): Acts as an unpassable obstacle for eggs.
> Use directional commands to "tilt" the grid, moving the eggs in the specified direction until they stop or collide with obstacles.
	l: Move eggs to the left.
	r: Move eggs to the right.
	f: Move eggs forward (up).
	b: Move eggs backward (down).
	h: See commands.
	e: Exit the game.

Rules
> Eggs move continuously in the specified direction until they encounter:
	Empty Nest (🪹): They turn into 🪺 (Full Nest), scoring 10 points.
	Pan (🍳): They disappear, deducting 5 points for each egg cooked.
	Wall (🧱): They stop.
	Full Nest (🪺): They stop.
	Another Egg (🥚): They stop.
> The game ends when:
	a. You run out of moves.
	b. No more nests are unfilled.
	c. No eggs are left on the grid.

Implementation
> Key Files and Folders
	> game.py
		> Contains source code and is required to run the game itself.
	> unit_tests.py
		> This verifies that the game file functions correctly (see Unit Tests section for more details).
	> README.txt
		> This file.
	> levels
		> Contains subfolders for each level, containing the stage and leaderboard data.
	> docs
		> Contains .html files with detailed descriptions for each method and class defined in game.py.
			> Open modules.html to see contents.
> How the Code Works
	> Menu
		> Menus are implemented through nested while loops, breaking if the player has chosen to exit a certain menu.
		> The program starts at the main menu, where they are given options to choose from levels, view the tutorial, read the documentation, and exit.
			> Choosing the first option leads them to another menu that shows the games levels, and an option to go back.
				> Choosing a level option prompts them to play, view the leaderboard, or go back.
					> Choosing to play puts them into the game (see Game section).
					> Choosing to view the leaderboard will let the program read from the certain level's leaderboard file and print to the screen.
			> Choosing the second option puts them into the tutorial, where they are guided by a narrator on how the game works.
				> Players are guided to see what happens when eggs fall into a pan and when they roll into nests.
			> Choosing the third option prints the contents of this file to their screen.
			> Choosing to exit clears the screen and terminates the program completely.
	> Game
		> The game utilizes grids to represent the stages, wherein depending on the directional input, the eggs' neighbors on the grid are checked.
			> If their neighbor is grass, then they can move there.
			> If their neighbor is a nest, then they are put in the nests and the player scores points equal to 10 + moves left including current move.
			> If their neighbor is a pan, then the eggs get cooked and the player loses 5 points.
		> The game also takes in 'h' and 'e' inputs, showing the help screen and prompting the player for exit correspondingly.
		> The game ends if there are no more eggs or empty nests on the grid, or if there are no moves left.
			> Their total score is the score they have obtained from rolling, plus the number of moves they have not used.
	> Implementation
		> The program was implemented through the usage of classes, dataclasses, and enums.
			> Classes
				> Level: An object representation of stage data, holding methods for displaying the level and updating tiles.
				> GameInterface: Class containing the methods for the user interface including the main menu, help screens, and level selections.
				> LevelSelector: Class containing the methods for the level select screen managing the level selection menu and the loading of level data from external files.
				> GameLogic: Class containing the core logic for gameplay. It handles the game's mechanics, such as the movement of eggs, scoring, and determining the game-over condition.
			> Dataclasses
				> LeaderboardEntry: Responsible for handling the leaderboard, including saving the player’s score and sorting it in the correct order.
			> Enums
				> Tile: Defines possible tile types like grass, pans, bricks, nests, and eggs.
				> Direction: Defines the directions forward, backward, left, and right.
			

Unit Tests
> The test file verifies the functionality of various components within a game application, including GameInterface, LevelSelector, and GameLogic. Each test uses unittest and mocks external dependencies to isolate the behavior being tested.
> To run these unit tests, you can use a Python testing framework such as unittest or pytest. Simply execute the following command in your terminal or command prompt: 
    > bash pytest unit_tests.py
> Test Descriptions 
	> TestGameInterface
		> test_display_menu_exit: Test display_menu when the user chooses to exit.
		> test_display_menu_play: Test display_menu when the user selects the play option.
		> test_display_menu_tutorial: Test display_menu when the user selects the tutorial option.
		> test_show_documentation: Test show_documentation with a valid README file.
		> test_show_documentation_file_not_found: Test show_documentation when README file is not found.
		> test_confirm_exit_yes: Test confirm_exit when the user inputs yes.
		> test_confirm_exit_no: Test confirm_exit when the user inputs no.
		> test_confirm_exit_invalid: Test confirm_exit when the user inputs invalid input then no.
		> test_clear_screen: Test if clear_screen calls the appropriate OS command.
	> TestLevelSelector
		> test_start_level_selection: Test the level selection process.
		> test_show_level_details_play: Test showing level details and selecting to play.
		> test_show_level_details_leaderboard: Test showing level details and selecting to view leaderboard.
		> test_play_level: Test playing a level.
		> test_show_leaderboard: Test showing leaderboard with valid data.
		> test_show_leaderboard_file_not_found: Test showing leaderboard when the file is not found.
		> test_save_score_skip: Test saving score when user chooses to skip.
		> test_save_score_valid_name: Test saving score with a valid name.
		> test_read_stage: Test reading stage data from a file.
		> test_read_stage_file_not_found: Test reading stage data when the file is not found.
	> TestGameLogic
		> test_roll_to_grass: Move the egg right to grass.
		> test_roll_to_nest: Move the egg right to nest.
		> test_roll_to_pan: Move the egg right into a pan.
		> test_roll_multiple_eggs_in_a_row: Move multiple eggs into each other.
		> test_roll_egg_into_boundary: Test moving the egg out of bounds.
		> test_iterate_indices: Test iterate_indices method.
		> test_get_direction_data: Test get_direction_data method.
		> test_play: Test the play method.
		> test_is_game_over_with_moves_and_eggs_and_empty_nests: Test when there are still moves, eggs, and empty nests.
		> test_is_game_over_no_moves: Test when there are no more moves.
		> test_is_game_over_no_eggs: Test when there are still moves, but no eggs.
		> test_is_game_over_no_empty_nests: Test when there are still moves and eggs, but no empty nests.
		> test_is_game_over_no_moves_and_no_eggs: Test when there are no moves and no eggs.
		> test_is_game_over_no_moves_and_no_empty_nests: Test when there are no moves and no empty nests.
		> test_save_to_leaderboard: Test saving to the leaderboard.

Bonus
> Main Menu: The game utilizes a main menu for easy access to level select, tutorial, documentation and exiting the program.
> Level Select: The game does not need to be purely ran through bash commands; a level select is dedicated for playing with designated levels.
> Tutorial: The game has an option for a tutorial which guides through the mechanics of the game!
> Instructions: The help command 'h' during gameplay will show the controls for the game.
> Fancier User Interface: Title cards for the main menu and level select are there, plus titles and descriptions for each level!
> Persistent Leaderboard: A .txt file is dedicated for each level, saving the names of players, their scores and moves used after completing a level. These are also viewable even after closing the program.
> Exit Level and Exit Game: Exit arguments are dedicated for exiting both levels and games, making it easier to quit.

Created by Ronaldvince Yrlwin Aquino and Gabrielle Kyros Lim, 2025.