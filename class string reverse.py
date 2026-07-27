class Reverse:
    def __init__(self):
        self.s = input("Enter a string: ")

    def reverse_words(self):
        words = self.s.split()
        reversed_words = words[::-1]
        return ' '.join(reversed_words)

my_string_reverser = Reverse()

reversed_output = my_string_reverser.reverse_words()
print(f"Original string: {my_string_reverser.s}")
print(f"Reversed word-by-word: {reversed_output}")