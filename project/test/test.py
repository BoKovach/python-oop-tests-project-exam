import unittest

from project.tennis_player import TennisPlayer
from unittest import TestCase


class TestTennisPlayer(TestCase):
    def setUp(self) -> None:
        self.player = TennisPlayer('Boo', 30, 100)

    def test_attributes(self):
        name = 'Boo'
        age = 30
        points = 100

        self.assertEqual(name, self.player.name)
        self.assertEqual(age, self.player.age)
        self.assertEqual(points, self.player.points)

    def test_wins_list_is_empty(self):
        wins = []

        self.assertIsInstance(wins, list)
        self.assertEqual(wins, self.player.wins)

    def test_validate_name_with_2_symbols(self):
        with self.assertRaises(ValueError) as ex:
            self.player.name = 'Bo'

        self.assertEqual("Name should be more than 2 symbols!", str(ex.exception))

    def test_validate_name_with_empty_string(self):
        with self.assertRaises(ValueError) as ex:
            self.player.name = ''

        self.assertEqual("Name should be more than 2 symbols!", str(ex.exception))

    def test_validate_age_with_17_years(self):
        with self.assertRaises(ValueError) as ex:
            self.player.age = 17

        self.assertEqual("Players must be at least 18 years of age!", str(ex.exception))

    def test_validate_age_with_negative_number(self):
        with self.assertRaises(ValueError) as ex:
            self.player.age = -18

        self.assertEqual("Players must be at least 18 years of age!", str(ex.exception))

    def test_add_new_win_with_valid_data(self):
        tournament_name = 'World Tournament'
        tournament_name_two = 'Europe Tournament'

        self.player.add_new_win(tournament_name)
        expected_result_wins = [tournament_name]
        actual_result_wins = self.player.wins

        self.assertEqual(expected_result_wins, actual_result_wins)

        self.player.add_new_win(tournament_name_two)
        expected_result_wins = [tournament_name, tournament_name_two]
        actual_result_wins = self.player.wins

        self.assertEqual(expected_result_wins, actual_result_wins)

    def test_add_new_win_with_invalid_data(self):
        tournament_name = 'World Tournament'
        tournament_name_two = 'Europe Tournament'

        self.player.add_new_win(tournament_name)
        expected_result = f"{tournament_name} has been already added to the list of wins!"
        actual_result = self.player.add_new_win(tournament_name)

        self.assertEqual(expected_result, actual_result)

        self.player.add_new_win(tournament_name_two)
        expected_result = f"{tournament_name_two} has been already added to the list of wins!"
        actual_result = self.player.add_new_win(tournament_name_two)

        self.assertEqual(expected_result, actual_result)

    def test_lt_other_player_more_than_player_points(self):
        name = 'Zoe'
        age = 35
        points = 101

        other_player = TennisPlayer(name, age, points)
        expected_result = f'{name} is a top seeded player and he/she is better than {self.player.name}'
        actual_result = self.player.__lt__(other_player)

        self.assertEqual(expected_result, actual_result)

    def test_lt_player_more_than_other_player_points(self):
        name = 'Zoe'
        age = 35
        points = 99

        other_player = TennisPlayer(name, age, points)
        expected_result = f'{self.player.name} is a better player than {name}'
        actual_result = self.player.__lt__(other_player)

        self.assertEqual(expected_result, actual_result)

    def test_lt_with_equal_points(self):
        name = 'Zoe'
        age = 35
        points = 100

        other_player = TennisPlayer(name, age, points)
        expected_result = f'{self.player.name} is a better player than {name}'
        actual_result = self.player.__lt__(other_player)

        self.assertEqual(expected_result, actual_result)

    def test_str(self):
        tournament_name = 'World Tournament'
        tournament_name_two = 'Europe Tournament'

        self.player.add_new_win(tournament_name)
        self.player.add_new_win(tournament_name_two)

        expected_result = f"Tennis Player: {self.player.name}\n" \
                          f"Age: {self.player.age}\n" \
                          f"Points: {self.player.points:.1f}\n" \
                          f"Tournaments won: {', '.join(self.player.wins)}"

        actual_result = self.player.__str__()

        self.assertEqual(expected_result, actual_result)


if __name__ == "__main__":
    unittest.main()
