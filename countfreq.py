#Count Frequency of Each Digit
def countFreq(n: int) -> list[int]:
    freq = [0] * 10

    if n == 0:
        freq[0] = 1

    while n > 0:
        digit = n % 10
        freq[digit] += 1
        n = n // 10

    return freq