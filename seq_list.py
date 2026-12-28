class Sqlist:
    def __init__(self, maxsize: int = 100):
        self.data = [0] * maxsize
        self.length = 0

    def get_elem(self, i: int):
        if i > self.length or i <= 0:
            raise IndexError("get_elem: index out of range")
        return self.data[i - 1]

    def locate_elem(self, e):
        for i in range(self.length):
            if self.data[i] == e:
                return i + 1
        return 0

    def insert(self, i, e):
        if i > self.length + 1 or i < 1:
            raise IndexError("insert_elem:index out of range")
        if len(self.data) == self.length:
            raise OverflowError("insert: list is full")
        for x in range(self.length - 1, i - 2, -1):
            self.data[x + 1] = self.data[x]
        self.data[i - 1] = e
        self.length += 1
        return True

    def delete(self, i):
        if i > self.length or i <= 0:
            raise IndexError("delete: index out of range")
        e = self.data[i - 1]
        for x in range(i, self.length):
            self.data[x - 1] = self.data[x]
        self.length -= 1
        return e
