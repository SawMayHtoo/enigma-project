import unittest

from enigma import ALPHABET, ROTOR_SPECS, Plugboard, Rotor, Reflector, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard_pairs(self):
        for pairs in (("AB", "BC"), ("AA",), ("A1",), ("ABC",),
                      ("AB", "CD", "EF", "GH", "IJ", "KL", "MN", "OP", "QR", "ST", "UV")):
            with self.subTest(pairs=pairs):
                with self.assertRaises(ValueError):
                    Plugboard(pairs)

    def test_invalid_rotor_position(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"], position="D")
        for position in ("?", "AB", "", 5):
            with self.subTest(position=position):
                with self.assertRaises(ValueError):
                    rotor.position = position
                self.assertEqual(rotor.position, "D")

    def test_rotor_inverse(self):
        for name, (wiring, notch) in ROTOR_SPECS.items():
            rotor = Rotor(name, wiring, notch)
            for position in ALPHABET:
                rotor.position = position
                for signal in range(26):
                    self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_double_stepping(self):
        machine = make_machine(positions="ADV")
        machine.process_text("A")
        self.assertEqual(machine.positions, "AEW")
        machine.process_text("A")
        self.assertEqual(machine.positions, "BFX")

    def test_nonletters_do_not_step(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("!? 123"), "")
        self.assertEqual(machine.positions, "AAA")
        self.assertEqual(machine.process_text("h!e l2l?o"), "ILBDA")
        self.assertEqual(machine.positions, "AAF")

    def test_round_trip(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"), order=("III", "I", "II"))
        ciphertext = make_machine(**settings).process_text("Hello, Enigma! 123")
        self.assertEqual(make_machine(**settings).process_text(ciphertext), "HELLOENIGMA")

    def test_invalid_reset_keeps_positions(self):
        machine = make_machine(positions="XYZ")
        with self.assertRaises(ValueError):
            machine.set_positions("AB?")
        self.assertEqual(machine.positions, "XYZ")
        machine.set_positions("abc")
        self.assertEqual(machine.positions, "ABC")

    def test_invalid_reflector(self):
        with self.assertRaises(ValueError):
            Reflector(ALPHABET)
        with self.assertRaises(ValueError):
            Reflector(ALPHABET[1:] + "A")

    def test_known_ciphertexts(self):
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")


if __name__ == "__main__":
    unittest.main()
