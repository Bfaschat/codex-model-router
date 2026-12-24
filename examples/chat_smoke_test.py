"""Synthetic checkout fixture from the native chat routing smoke test."""

def checkout_total(unit_price_cents, quantity):
    if type(unit_price_cents) is not int or not 0 <= unit_price_cents <= 100_000:
        raise ValueError("unit_price_cents must be an int from 0 to 100000")
    if type(quantity) is not int or not 1 <= quantity <= 20:
        raise ValueError("quantity must be an int from 1 to 20")
    return unit_price_cents * quantity


class IntChild(int):
    pass


def run():
    valid = [(0,1,0), (0,20,0), (100000,1,100000), (100000,20,2000000), (1,1,1), (99999,19,1899981), (125,3,375)]
    invalid = [(-1,1),(100001,1),(0,0),(0,21),(125,-1),(-1,21)]
    for bad in (True, False, 1.0, '1', None, IntChild(1)):
        invalid.extend([(bad,2),(125,bad)])
    for p,q,want in valid:
        got = checkout_total(p,q)
        assert type(got) is int and got == want, (p,q,want,got,type(got))
    for p,q in invalid:
        try:
            checkout_total(p,q)
        except ValueError:
            pass
        else:
            raise AssertionError(('accepted invalid input',repr(p),type(p),repr(q),type(q)))
    print(f'PASS: {len(valid)} valid totals, {len(invalid)} rejected pairs')


if __name__ == "__main__":
    run()
