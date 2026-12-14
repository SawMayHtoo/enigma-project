import unittest

from bombe_starter_simplified import (
    BombeSimulator, CribMenu, CandidateChecker, crib_alignments,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib(self):
        with self.assertRaises(ValueError):
            crib_alignments('ABCD', '123!')
        with self.assertRaises(ValueError):
            CribMenu('ABCD', 'AB', 0)

    def test_crib_longer_than_ciphertext(self):
        self.assertEqual(crib_alignments('AB', 'XYZ'), [])

    def test_reciprocal_contradiction(self):
        ciphertext = make_machine(positions="MCK").process_text("HELLOWORLD")
        attack = BombeSimulator(ciphertext, "HELLOWORLD")
        with self.assertRaisesRegex(ValueError, "Contradictory plugboard assignment"):
            attack.propagate(attack.menu(0), ORDER, "MCK", "L", "A")

    def test_pair_limit(self):
        attack = BombeSimulator('B', 'A')
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, 'AAA', 'A', 'C', max_pairs=0)

    def test_nonunique_candidate_for_short_crib(self):
        # Find two distinct windows with the same first-letter output.
        seen = {}
        for first in 'AB':
            for last in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                windows = first + 'A' + last
                cipher = make_machine(positions=windows).process_text('A')
                if cipher in seen:
                    choices = [seen[cipher], windows]
                    matches = BombeSimulator(cipher, 'A').search_no_plugboard(
                        orders=[ORDER], offsets=[0], positions=choices)
                    self.assertEqual(matches, [(ORDER, p, 0) for p in choices])
                    return
                seen[cipher] = windows
        self.fail('Expected at least two matching windows')

    def test_nonzero_offset(self):
        ciphertext = make_machine(positions='MCK').process_text('TESTHELLO')
        attack = BombeSimulator(ciphertext, 'HELLO')
        self.assertIn((ORDER, 'MCK', 4), attack.search_no_plugboard(
            orders=[ORDER], offsets=[4], positions=['MCK']))
        result = CandidateChecker(ciphertext, 'HELLO', 4).check(ORDER, 'MCK')
        self.assertTrue(result['matches_crib'])
        self.assertEqual(result['plaintext'], 'TESTHELLO')


if __name__ == '__main__':
    unittest.main()
