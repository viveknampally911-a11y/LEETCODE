class MyCircularQueue(object):

    def __init__(self, k):
        self.k = k
        self.q = [0] * k
        self.f = 0
        self.s = 0

    def enQueue(self, value):
        if self.isFull():
            return False
        self.q[(self.f + self.s) % self.k] = value
        self.s += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        self.f = (self.f + 1) % self.k
        self.s -= 1
        return True

    def Front(self):
        if self.isEmpty():
            return -1
        return self.q[self.f]

    def Rear(self):
        if self.isEmpty():
            return -1
        return self.q[(self.f + self.s - 1) % self.k]

    def isEmpty(self):
        return self.s == 0

    def isFull(self):
        return self.s == self.k
