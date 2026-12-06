class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def getReal(self):
        return self.real

    def getImag(self):
        return self.imag

    def add(self, value=None):
        if value is None:
            return Complex(self.real, self.imag)
        elif type(value) is Complex:
            return Complex(self.real + value.getReal(), self.imag + value.getImag())
        else:
            return Complex(self.real + value, self.imag)

    def subtract(self, value=None):
        if value is None:
            return Complex(self.real, self.imag)
        elif type(value) is Complex:
            return Complex(self.real - value.getReal(), self.imag - value.getImag())
        else:
            return Complex(self.real - value, self.imag)

    def multiply(self, value=None):
        if value is None:
            return Complex(self.real, self.imag)
        elif type(value) is Complex:
            return Complex(
                (self.real * value.getReal()) - (self.imag * value.getImag()),
                (self.real * value.getImag()) + (self.imag * value.getReal()),
            )
        else:
            return Complex(self.real * value, self.imag * value)

    def divide(self, value):
        if value is None:
            return Complex(self.real, self.imag)
        elif type(value) is Complex:
            denominator = value.getReal() ** 2 + value.getImag() ** 2
            return Complex(
                ((self.real * value.getReal()) + (self.imag * value.getImag())) / denominator,
                ((self.imag * value.getReal()) - (self.real * value.getImag())) / denominator,
            )
        else:
            return Complex(self.real / value, self.imag / value)

    def conjugate(self):
        return Complex(self.real, -self.imag)

    def roundedString(self):
        return f"{str(round(self.real, 2))} + {str(round(self.imag, 2))}j"

    def equals(self, value):
        if self == value:
            return True
        elif type(value) is not Complex:
            return False

        compare = value

        return (compare.getReal() == self.getReal) and (compare.getImag == self.imag)
