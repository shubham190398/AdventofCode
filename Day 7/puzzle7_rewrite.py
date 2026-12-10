from fractions import Fraction


class Coordinates:
    def __init__(self):
        self.coordinates = {}

    def get(self, key):
        if key not in self.coordinates:
            self.coordinates[key] = ({key: Fraction(1)}, Fraction(0), Fraction(0))
        return self.coordinates[key]

    @staticmethod
    def combine(a1, b1, a2, b2):
        terms = {}
        for a, b in ((a1, b1), (a2, b2)):
            for key, values in a[0].items():
                terms[key] = terms.get(key, 0) + b * values

        terms = {k: c for k,c in terms.items() if c!=0}
        return terms, b1 * a1[1] + b2 * a2[1], b1 * a1[2] +  b2 * a2[2]

    def define(self, key, expr):
        if key not in self.coordinates:
            self.coordinates[key] = expr
            return

        diff = self.combine(self.coordinates[key], 1, expr, -1)
        if not diff[0]:
            assert diff[1] == 0 and diff[2] == 0, f"there's a contradiction at {key}"
            return

        var, c = next(iter(diff[0].items()))
        rest = ({k: -v / c for k, v in diff[0].items() if k != var}, -diff[1] / c, -diff[2] / c)

        for k, (terms, x, y) in self.coordinates.items():
            if var in terms:
                f = terms[var]
                without = ({t: v for t, v in terms.items() if t != var}, x, y)
                self.coordinates[k] = self.combine(without, 1, rest, f)

    def is_at(self, key, values):
        self.define(key, ({}, Fraction(values[0]), Fraction(values[1])))

    def is_from(self, new_key, old_key, distance):
        self.define(new_key, self.combine(self.get(old_key), 1, ({}, Fraction(distance[0]), Fraction(distance[1])), 1))

    def is_between(self, new_key, old_key1, old_key2):
        self.define(new_key, self.combine(self.get(old_key1), Fraction(1, 2), self.get(old_key2), Fraction(1, 2)))

    def update(self, path="input_puzzle7.txt"):
        with open(path) as f:
            instructions = f.read().splitlines()
        for line in instructions:
            if " is at " in line:
                key, xy = line.split(" is at ")
                self.is_at(key, [int(v) for v in xy.split(',')])
            elif " from " in line:
                key, rest = line.split(" is ")
                dist, old = rest.split(" from ")
                self.is_from(key, old, [int(v) for v in dist.split(',')])
            elif " between " in line:
                key, rest = line.split(" is between ")
                a, b = rest.split(" and ")
                self.is_between(key, a, b)

    def position(self, key):
        terms, x, y = self.coordinates[key]
        return None if terms else f"{x},{y}"


coords = Coordinates()
coords.update()
print("SHOVEL:", coords.position('SHOVEL'))
print("X:", coords.position('X'))
