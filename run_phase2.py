from time import perf_counter
from bombe_starter_simplified import BombeSimulator, CandidateChecker
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
CRIB = 'WETTERVORHERSAGE'
CASE_A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'
CASE_B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'


def main():
    print('CASE A — No plugboard')
    attack = BombeSimulator(CASE_A, CRIB)
    offsets = attack.alignments()
    print('Valid offsets:', offsets)
    for label, selected in [('Offset 0', [0]), ('All valid offsets', offsets)]:
        start = perf_counter()
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=selected)
        elapsed = perf_counter() - start
        print(label, 'matches:', matches)
        print('Rotor keys tested:', 26 ** 3 if selected else 0)
        print('Key/offset comparisons:', 26 ** 3 * len(selected))
        print(f'Elapsed: {elapsed:.4f} seconds')
        for order, positions, offset in matches:
            result = CandidateChecker(CASE_A, CRIB, offset).check(order, positions)
            print('Plaintext:', result['plaintext'])
            print('Crib match:', result['matches_crib'])
            print('Re-encryption matches:', make_machine(positions=positions, order=order).process_text(result['plaintext']) == CASE_A)

    print('\nCASE B — Guided unknown plugboard')
    attack = BombeSimulator(CASE_B, CRIB)
    menu = attack.menu(0)
    print('Menu edges:', menu.edges)
    print('Degrees:', dict(sorted(menu.degrees().items())))
    letter = menu.suggested_test_letter()
    print('Test letter:', letter)
    start = perf_counter()
    stops = attack.run_menu(menu, ORDER, ['AAA', 'PRA', 'ZZZ'])
    elapsed = perf_counter() - start
    print('Hypotheses tested:', 3 * 26)
    print('Partial stops:', len(stops))
    print(f'Elapsed: {elapsed:.4f} seconds')
    checker = CandidateChecker(CASE_B, CRIB, 0)
    for stop in stops:
        print('Windows:', stop['positions'], 'Partner:', stop['guessed_partner'])
        print('Pairs:', stop['pairs'], 'Fixed letters:', stop['fixed_letters'])
        print('Checked edges:', stop['checked_edges'], 'Unresolved edges:', stop['unresolved_edges'])
        result = checker.check(ORDER, stop['positions'], stop['pairs'])
        print('Treating inferred pairs as the full board:', result)
        print('Re-encryption matches:', make_machine(positions=stop['positions'], order=ORDER, pairs=stop['pairs']).process_text(result['plaintext']) == CASE_B)


if __name__ == '__main__':
    main()
