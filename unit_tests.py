import unittest
from unittest.mock import patch, mock_open, MagicMock
from io import StringIO
import os
import sys
from game import GameInterface, LevelSelector, GameLogic, Level, Direction, Tile, LeaderboardEntry

class TestGameInterface(unittest.TestCase):
    def setUp(self):
        """Set up a GameInterface instance for testing."""
        self.game_interface = GameInterface()

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["invalid", "4", "y"])
    @patch("os.system")
    def test_display_menu_exit(self, mock_system, mock_input, mock_print):
        """Test display_menu when the user chooses to exit."""
        with patch.object(GameInterface, "confirm_exit", return_value=True):
            with self.assertRaises(SystemExit):
                self.game_interface.display_menu()

    @patch("game.LevelSelector.start")
    @patch("builtins.input", side_effect=["1", "4", "y"])
    @patch("os.system")
    def test_display_menu_play(self, mock_system, mock_input, mock_start):
        """Test display_menu when the user selects the play option."""
        with patch.object(GameInterface, "confirm_exit", return_value=True):
            with self.assertRaises(SystemExit):
                self.game_interface.display_menu()
        mock_start.assert_called_once()
        
    @patch("game.LevelSelector.read_stage", return_value=("level_data", "metadata"))
    @patch("game.Level")
    @patch("game.GameLogic.tutorial")
    @patch("builtins.input", side_effect=["2", "4", "y"])
    @patch("os.system")
    def test_display_menu_tutorial(self, mock_system, mock_input, mock_tutorial, mock_level, mock_read_stage):
        """Test display_menu when the user selects the tutorial option."""
        with patch.object(GameInterface, "confirm_exit", return_value=True):
            with self.assertRaises(SystemExit):
                self.game_interface.display_menu()
        mock_read_stage.assert_called_with("levels/tutorial.in")
        mock_tutorial.assert_called_once()

    @patch("builtins.open", new_callable=mock_open, read_data="Test documentation")
    @patch("builtins.print")
    @patch("builtins.input", return_value="")
    @patch("os.system")
    def test_show_documentation(self, mock_system, mock_input, mock_print, mock_file):
        """Test show_documentation with a valid README file."""
        self.game_interface.show_documentation()
        mock_file.assert_called_with("README.txt", encoding="utf-8")
        mock_print.assert_any_call("Test documentation")

    @patch("builtins.open", side_effect=FileNotFoundError)
    @patch("builtins.print")
    @patch("builtins.input", return_value="")
    @patch("os.system")
    def test_show_documentation_file_not_found(self, mock_system, mock_input, mock_print, mock_file):
        """Test show_documentation when README file is not found."""
        self.game_interface.show_documentation()
        mock_file.assert_called_with("README.txt", encoding="utf-8")
        mock_print.assert_any_call("Documentation file not found!")

    @patch('builtins.input', side_effect=['y'])
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_confirm_exit_yes(self, mock_input):
        """Test confirm_exit when the user inputs yes."""
        result = self.game_interface.confirm_exit(self.game_interface.TITLE)
        self.assertTrue(result)  # Should return True for "y"

        # Assert input was called once with the correct prompt
        mock_input.assert_called_once_with("\nAre you sure you want to exit? [y/n]: ")

    @patch('builtins.input', side_effect=['n'])
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_confirm_exit_no(self, mock_input):
        """Test confirm_exit when the user inputs no."""
        result = self.game_interface.confirm_exit(self.game_interface.TITLE)
        self.assertFalse(result)  # Should return False for "n"
        
        # Assert input was called once with the correct prompt
        mock_input.assert_called_once_with("\nAre you sure you want to exit? [y/n]: ")

    @patch('builtins.input', side_effect=['invalid', 'n'])
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_confirm_exit_invalid(self, mock_input):
        """Test confirm_exit when the user inputs invalid input then no."""
        result = self.game_interface.confirm_exit(self.game_interface.TITLE)
        self.assertFalse(result)  # Should return False for "n" after invalid input

        # Assert input was called twice with the correct prompt
        mock_input.assert_has_calls([
            unittest.mock.call("\nAre you sure you want to exit? [y/n]: "),
            unittest.mock.call("\nAre you sure you want to exit? [y/n]: "),
        ])

    @patch("builtins.print")
    def test_clear_screen(self, mock_print):
        """Test if clear_screen calls the appropriate OS command."""
        with patch("os.system") as mock_system:
            GameInterface.clear_screen()
            if os.name == "nt":
                mock_system.assert_called_with("cls")
            else:
                mock_system.assert_called_with("clear")

class TestLevelSelector(unittest.TestCase):
    def setUp(self):
        """Set up a LevelSelector instance for testing."""
        self.level_selector = LevelSelector()
        self.level_selector.level_descriptions = {
            "1": ("Level 1", "Description for Level 1"),
            "2": ("Level 2", "Description for Level 2"),
            "3": ("Level 3", "Description for Level 3"),
            "4": ("Level 4", "Description for Level 4"),
            "5": ("Level 5", "Description for Level 5"),
        }

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["1", "3", "6"])  # Select Level 1, then go back
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_start_level_selection(self, mock_input, mock_print):
        """Test the level selection process."""
        self.level_selector.start()
        mock_print.assert_any_call("\nAvailable Levels:\n")
        mock_print.assert_any_call("[1] Level 1")
        mock_print.assert_any_call("[2] Level 2")
        mock_print.assert_any_call("[3] Level 3")
        mock_print.assert_any_call("[4] Level 4")
        mock_print.assert_any_call("[5] Level 5")
        mock_print.assert_any_call("[6] Go back")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["1", "3"])  # Select Play, then go back
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_show_level_details_play(self, mock_input, mock_print):
        """Test showing level details and selecting to play."""
        with patch.object(LevelSelector, "play_level") as mock_play_level:
            self.level_selector.show_level_details("1")
            mock_play_level.assert_called_once_with("1")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["2", "", "3"])  # Select Leaderboard, then go back
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_show_level_details_leaderboard(self, mock_input, mock_print):
        """Test showing level details and selecting to view leaderboard."""
        with patch.object(LevelSelector, "show_leaderboard") as mock_show_leaderboard:
            self.level_selector.show_level_details("1")
            mock_show_leaderboard.assert_called_once_with("1")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["1", "n"])  # Select Play, Skip saving score
    @patch("game.GameLogic.play", return_value=(100, []))
    @patch("game.Level")
    @patch("game.LevelSelector.read_stage", return_value=(Level(layout=[]), 0))
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_play_level(self, mock_read_stage, mock_level, mock_play, mock_input, mock_print):
        """Test playing a level."""
        self.level_selector.play_level("1")
        mock_read_stage.assert_called_once_with("levels/level1/level1.in")
        mock_play.assert_called_once()

    @patch('builtins.open', new_callable=mock_open, read_data="IRA      28        2\nKYROS    28        2\n")
    @patch('sys.stdout', new_callable=StringIO)  # To capture print statements
    @patch("builtins.input", side_effect=[" "])
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_show_leaderboard(self, mock_input, mock_stdout, mock_file):
        """Test showing leaderboard with valid data."""
        self.level_selector.show_leaderboard("1")
        output = mock_stdout.getvalue().strip()
        expected_output = """=========================
Name     Score     Moves
=========================
IRA      28        2
KYROS    28        2"""
        self.assertEqual(
            output.replace(" ", "").strip(),
            expected_output.replace(" ", "").strip()
            )
        mock_file.assert_called_once_with('levels/level1/leaderboard1.txt', encoding='utf-8')

    @patch("builtins.open", side_effect=FileNotFoundError)
    @patch("builtins.print")
    @patch("builtins.input", side_effect=[" "])
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_show_leaderboard_file_not_found(self, mock_input, mock_print, mock_file):
        """Test showing leaderboard when the file is not found."""
        self.level_selector.show_leaderboard("1")
        mock_print.assert_called_with("No leaderboard data found.")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["n"])  # Skip saving score
    @patch("game.GameLogic.save_to_leaderboard")
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_save_score_skip(self, mock_save_to_leaderboard, mock_input, mock_print):
        """Test saving score when user chooses to skip."""
        level_mock = MagicMock()
        self.level_selector.save_score(level_mock, "IRA", 28, 2)
        mock_save_to_leaderboard.assert_not_called()

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["IRA", "n"])  # Valid name then skip
    @patch("game.GameLogic.save_to_leaderboard")
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_save_score_valid_name(self, mock_save_to_leaderboard, mock_input, mock_print):
        """Test saving score with a valid name."""
        level_mock = MagicMock()
        self.level_selector.save_score(level_mock, "IRA", 28, 2)
        mock_save_to_leaderboard.assert_called_once()

    @patch("builtins.open", new_callable=mock_open, read_data="""5
2
🧱🧱🧱🧱🧱
🧱🥚🟩🍳🧱
🧱🥚🟩🪹🧱
🧱🟩🟩🪹🧱
🧱🧱🧱🧱🧱""")
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_read_stage(self, mock_file):
        """Test reading stage data from a file."""
        Level, moves = self.level_selector.read_stage("level1.in")
        self.assertEqual(Level.layout, [
            ['🧱', '🧱', '🧱', '🧱', '🧱'], 
            ['🧱', '🥚', '🟩', '🍳', '🧱'], 
            ['🧱', '🥚', '🟩', '🪹', '🧱'], 
            ['🧱', '🟩', '🟩', '🪹', '🧱'], 
            ['🧱', '🧱', '🧱', '🧱', '🧱']
            ])
        self.assertEqual(moves, 2)

    @patch("builtins.open", side_effect=FileNotFoundError)
    @patch("builtins.print")
    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_read_stage_file_not_found(self, mock_print, mock_file):
        """Test reading stage data when the file is not found."""
        with self.assertRaises(FileNotFoundError):
            self.level_selector.read_stage("non_existent_file.in")
        mock_print.assert_called_with("Level non_existent_file.in file not found.")

class TestGameLogic(unittest.TestCase):
    def setUp(self):
        """Set up a GameLogic instance for testing."""
        self.level_mock = MagicMock(spec=Level)
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.PAN.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
        ]
        self.game_logic = GameLogic(self.level_mock, moves=5)

    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_roll_to_grass(self):
        """Move the egg right to grass."""
        self.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.PAN.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.level = Level(self.layout)
        self.game_logic = GameLogic(self.level, moves=5)

        points = self.game_logic.roll(Direction.LEFT)
        self.assertEqual(points, 0)  # No points added
        self.assertEqual(self.level.get_tile(0, 0), Tile.EGG)  # Egg moved left
        self.assertEqual(self.level.get_tile(0, 1), Tile.GRASS)  # Egg should be gone

    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_roll_to_nest(self):
        """Move the egg right to nest."""
        self.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.PAN.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.level = Level(self.layout)
        self.game_logic = GameLogic(self.level, moves=5)

        points = self.game_logic.roll(Direction.BACKWARD)
        self.assertEqual(points, 15)  # Add 10 points and regameing moves
        self.assertEqual(self.level.get_tile(1, 1), Tile.FILLED_NEST)  # Nest got filled
        self.assertEqual(self.level.get_tile(0, 1), Tile.GRASS)  # Egg should be gone

    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_roll_to_pan(self):
        """Move the egg right into a pan."""
        self.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.PAN.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.level = Level(self.layout)
        self.game_logic = GameLogic(self.level, moves=5)

        points = self.game_logic.roll(Direction.RIGHT)
        self.assertEqual(points, -5)  # Deduct 5 points for hitting a pan
        self.assertEqual(self.level.get_tile(0, 2), Tile.PAN)  # Pan regames as Pan
        self.assertEqual(self.level.get_tile(0, 1), Tile.GRASS)  # Egg should be gone

    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_roll_multiple_eggs_in_a_row(self):
        """Move multiple eggs into each other."""
        self.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.EGG.value],
            ]
        self.level = Level(self.layout)
        self.game_logic = GameLogic(self.level, moves=5)

        points = self.game_logic.roll(Direction.LEFT)
        self.assertEqual(points, 0)
        self.assertEqual(self.level.get_tile(0, 0), Tile.EGG)  # Egg moved left
        self.assertEqual(self.level.get_tile(0, 1), Tile.EGG)  # Egg moved left
        self.assertEqual(self.level.get_tile(0, 2), Tile.GRASS)  # Egg should be gone

    @patch("game.GameInterface.clear_screen", MagicMock())
    def test_roll_egg_into_boundary(self):
        """Test moving the egg out of bounds."""
        self.layout = [
            [Tile.EGG.value, Tile.GRASS.value, Tile.GRASS.value],
            ]
        self.level = Level(self.layout)
        self.game_logic = GameLogic(self.level, moves=5)

        points = self.game_logic.roll(Direction.LEFT)
        self.assertEqual(points, 0)
        self.assertEqual(self.level.get_tile(0, 0), Tile.EGG)  # Egg should still be there

    def test_iterate_indices(self):
        """Test iterate_indices method."""
        indices = list(self.game_logic.iterate_indices((0, 3), (0, 3), Direction.RIGHT))
        expected_indices = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
        self.assertEqual(indices, expected_indices)

    def test_get_direction_data(self):
        """Test get_direction_data method."""
        direction_data = self.game_logic.get_direction_data(Direction.LEFT)
        expected_data = (0, -1, (3,), (1, 3), "←")
        self.assertEqual(direction_data, expected_data)

    @patch("game.GameInterface.clear_screen", MagicMock())
    @patch("builtins.input", side_effect=["h", " ", "e", "y"])  # Help, then exit
    def test_play(self, mock_input):
        """Test the play method."""
        points, move_history = self.game_logic.play()
        self.assertEqual(points, 0)  # No points added as we didn't move

    def test_is_game_over_with_moves_and_eggs_and_empty_nests(self):
        """Test when there are still moves, eggs, and empty nests."""
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertFalse(self.game_logic.is_game_over())

    def test_is_game_over_no_moves(self):
        """Test when there are no more moves."""
        self.game_logic.moves = 0
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertTrue(self.game_logic.is_game_over())

    def test_is_game_over_no_eggs(self):
        """Test when there are still moves, but no eggs."""
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertTrue(self.game_logic.is_game_over())

    def test_is_game_over_no_empty_nests(self):
        """Test when there are still moves and eggs, but no empty nests."""
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.FILLED_NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertTrue(self.game_logic.is_game_over())

    def test_is_game_over_no_moves_and_no_eggs(self):
        """Test when there are no moves and no eggs."""
        self.game_logic.moves = 0
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.FILLED_NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertTrue(self.game_logic.is_game_over())

    def test_is_game_over_no_moves_and_no_empty_nests(self):
        """Test when there are no moves and no empty nests."""
        self.game_logic.moves = 0
        self.level_mock.layout = [
            [Tile.GRASS.value, Tile.EGG.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.FILLED_NEST.value, Tile.GRASS.value],
            [Tile.GRASS.value, Tile.GRASS.value, Tile.GRASS.value]
            ]
        self.assertTrue(self.game_logic.is_game_over())

    @patch("builtins.open", new_callable=MagicMock)
    def test_save_to_leaderboard(self, mock_open):
        """Test saving to the leaderboard."""
        entry = LeaderboardEntry(player="IRA", score=28, moves=2)
        self.game_logic.save_to_leaderboard("test_leaderboard.txt", entry) 
        mock_open.assert_called_once_with("test_leaderboard.txt", "w", encoding="utf-8")

if __name__ == "__main__":
    unittest.main()