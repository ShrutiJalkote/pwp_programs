class IntegerCharPrinter:
    def print_int_char(self, n, c):
        print(f"Integer: {n}, Character: {c}")
    def print_char_int(self, c, n):
        print(f"Character: {c}, Integer: {n}")
ic=IntegerCharPrinter()
ic.print_int_char(5, 'A')
ic.print_char_int('B', 10)
