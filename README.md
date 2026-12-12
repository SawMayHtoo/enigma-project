# Enigma Simulator — Phase 1

A text-based Python implementation of a simplified three-rotor Enigma I machine.

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run the simulator

```bash
python3 enigma.py
```

Enter three starting window letters (default AAA), optional plugboard pairs separated by spaces, and a message. To decrypt, run the program again with the same starting windows and plugboard pairs and enter the ciphertext.

With starting windows AAA and no plugboard pairs, HELLOWORLD produces ILBDAAMTAZ and final windows AAK.

## Run the tests

```bash
python3 -m doctest -v enigma_starter_simplified.py
python3 -m unittest -v test_enigma_public_simplified.py test_enigma_student.py
python3 classical_ciphers.py
```

## Files

- `enigma.py`: completed simulator.
- `enigma_starter_simplified.py`: identical implementation retained under the starter filename for the original public tests.
- `test_enigma_public_simplified.py`: provided public tests.
- `test_enigma_student.py`: additional automated tests.
- `classical_ciphers.py`: Caesar, substitution and Vigenere exercises from Part A.

## Limitations

Only historical rotors I, II and III and reflector B are supplied. All ring settings are fixed at A. The console uses rotor order I-II-III; other orders of these three rotors can be selected with `make_machine`. Up to ten nonoverlapping plugboard pairs are allowed. Messages are converted to uppercase English letters A-Z; nonletters are discarded without stepping. The simulator has no GUI, network features or codebreaking implementation. It is for education, not modern secure communication.
