from itertools import product


def logic_testing():
    print("=" * 100)
    print("                PROPOSITIONAL LOGIC TESTING")
    print("=" * 100)

    print(
        f"{'P':^5} {'Q':^5} {'NOT P':^7} {'NOT Q':^7} "
        f"{'AND':^7} {'OR':^7} {'XOR':^7} {'IMPLIES':^10} "
        f"{'IFF':^7} {'NAND':^7} {'NOR':^7}"
    )

    print("-" * 100)

    for p, q in product([False, True], repeat=2):

        not_p = not p
        not_q = not q
        conjunction = p and q
        disjunction = p or q
        exclusive_or = p != q
        implication = (not p) or q
        biconditional = p == q
        nand = not (p and q)
        nor = not (p or q)

        print(
            f"{int(p):^5} {int(q):^5} {int(not_p):^7} {int(not_q):^7} "
            f"{int(conjunction):^7} {int(disjunction):^7} "
            f"{int(exclusive_or):^7} {int(implication):^10} "
            f"{int(biconditional):^7} {int(nand):^7} {int(nor):^7}"
        )

    print("-" * 100)
    print("0 = False (False / F)")
    print("1 = True  (True / T)")
    print("=" * 100)


if __name__ == "__main__":
    logic_testing()
