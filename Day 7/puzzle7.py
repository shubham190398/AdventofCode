class Coordinates:
    def __init__(self):
        self.coordinates = {}


    def is_at(self, key, values):
        self.coordinates[key] = values

    def is_from(self, new_key, old_key, distance):
        if old_key in self.coordinates.keys() and len(self.coordinates[old_key]) == 2:
            self.coordinates[new_key] = [self.coordinates[old_key][0] + distance[0], self.coordinates[old_key][1] + distance[1]]
        else:
            self.coordinates[new_key] = [0] + [old_key] + distance


    def is_between(self, new_key, old_key1, old_key2):
        if old_key1 in self.coordinates.keys() and old_key2 in self.coordinates.keys() and\
            len(self.coordinates[old_key1]) == 2 and len(self.coordinates[old_key2]) == 2:
                self.coordinates[new_key] = [(self.coordinates[old_key1][0] + self.coordinates[old_key2][0])//2, (self.coordinates[old_key1][1] + self.coordinates[old_key2][1])//2]
        else:
            self.coordinates[new_key] = [1] + [old_key1] + [old_key2]


    def update(self):
        with open("input_puzzle7.txt") as f:
            instructions = f.read().splitlines()

        for line in instructions:
            if "is at" in line:
                self.is_at(line.split(" is at ")[0], [int(line.split(" is at ")[1].split(',')[0]), int(line.split(" is at ")[1].split(',')[1])])
            elif "from" in line:
                self.is_from(line.split(" is ")[0], line.split(" from ")[1], [int(line.split(" is ")[1].split(" from ")[0].split(',')[0]), int(line.split(" is ")[1].split(" from ")[0].split(',')[1])])
            else:
                self.is_between(line.split(" is ")[0], line.split(" between ")[1].split(" and ")[0], line.split(" between ")[1].split(" and ")[1])

        while True:
            for key, values in self.coordinates.items():
                if len(values) > 2:

                    if values[0] == 0:
                        self.is_from(key, values[1], [values[2], values[3]])
                    else:
                        self.is_between(key, values[1], values[2])

            if len(self.coordinates['SHOVEL']) == 2:
                break

coords = Coordinates()
coords.update()
print(coords.coordinates['SHOVEL'])