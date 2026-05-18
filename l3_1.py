class Fraction(object):
    def __init__(self, num, den):
        self.__num = num
        self.__den = den
        self.reduce()

    def __str__(self):
        return "%d/%d" % (self.__num, self.__den)

    def reduce(self):
        g = Fraction.gcd(self.__num, self.__den)
        # Сделал деление целочисленным (//), чтобы не ломать типы в Python 3
        self.__num //= g
        self.__den //= g

    @staticmethod
    def gcd(n, m):
        if m == 0:
            return n
        else:
            return Fraction.gcd(m, n % m)

    # --- Мои дополнения к классу ---

    def __neg__(self):
        """Унарный минус (-frac): меняю знак у числителя."""
        return Fraction(-self.__num, self.__den)

    def __invert__(self):
        """Оператор тильда (~frac): переворачиваю дробь вверх тормашками."""
        return Fraction(self.__den, self.__num)

    def __pow__(self, power):
        """Возведение в степень (frac**n): возвожу отдельно числитель и знаменатель."""
        return Fraction(self.__num ** power, self.__den ** power)

    def __float__(self):
        """Приведение к float(frac): обычное деление числителя на знаменатель."""
        return self.__num / self.__den

    def __int__(self):
        """Приведение к int(frac): целочисленное деление."""
        return self.__num // self.__den


# --- Тестирование из условия задания ---
frac = Fraction(7, 2)
print(-frac)        # Выводит: -7/2
print(~frac)        # Выводит: 2/7
print(frac**2)      # Выводит: 49/4
print(float(frac))  # Выводит: 3.5
print(int(frac))    # Выводит: 3
