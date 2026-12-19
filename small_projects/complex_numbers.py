class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(f"{self.real} + {self.img}j")

    def __add__(self, o):
        return Complex(self.real + o.real, self.img + o.img)

    def __sub__(self, o):
        return Complex(self.real - o.real, self.img - o.img)

    def __mul__(self, o):
        return Complex(self.real * o.real - self.img * o.img,
                       self.real * o.img + self.img * o.real)

    def __truediv__(self, o):
        d = o.real**2 + o.img**2
        return Complex((self.real * o.real + self.img * o.img) / d,
                       (self.img - o.real - self.real * o.img) / d)

num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(2, 4)
num2.showNumber()

num3 = num1 + num2
num3.showNumber()

num4 = num3 - num2
num4.showNumber()

num5 = num4 * num3
num5.showNumber()

num6 = num5 / num4
num6.showNumber()


