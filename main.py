import struct
import hashlib  # Используется только для проверки правильности


def left_rotate(n, b):
    return ((n << b) | (n >> (32 - b))) & 0xFFFFFFFF


def sha1(message):
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    if isinstance(message, str):
        message = message.encode('utf-8')

    ml = len(message) * 8

    message += b'\x80'
    while (len(message) * 8) % 512 != 448:
        message += b'\x00'

    message += struct.pack('>Q', ml)

    for i in range(0, len(message), 64):
        chunk = message[i:i + 64]
        w = list(struct.unpack('>16L', chunk)) + [0] * 64

        for j in range(16, 80):
            w[j] = left_rotate(w[j - 3] ^ w[j - 8] ^ w[j - 14] ^ w[j - 16], 1)

        a, b, c, d, e = h0, h1, h2, h3, h4

        for j in range(80):
            if 0 <= j <= 19:
                f = (b & c) | ((~b) & d)
                k = 0x5A827999
            elif 20 <= j <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif 40 <= j <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            elif 60 <= j <= 79:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (left_rotate(a, 5) + f + e + k + w[j]) & 0xFFFFFFFF
            e = d
            d = c
            c = left_rotate(b, 30)
            b = a
            a = temp

        h0 = (h0 + a) & 0xFFFFFFFF
        h1 = (h1 + b) & 0xFFFFFFFF
        h2 = (h2 + c) & 0xFFFFFFFF
        h3 = (h3 + d) & 0xFFFFFFFF
        h4 = (h4 + e) & 0xFFFFFFFF

    return '{:08x}{:08x}{:08x}{:08x}{:08x}'.format(h0, h1, h2, h3, h4)


if __name__ == "__main__":
    input_str = "The quick brown fox jumps over the lazy dog"
    print(f"Input string: '{input_str}'")

    # 1. Результат нашей функции
    my_result = sha1(input_str)
    print(f"My Implementation: {my_result}")

    # 2. Результат эталонной библиотеки
    lib_result = hashlib.sha1(input_str.encode()).hexdigest()
    print(f"Hashlib Library:   {lib_result}")

    # 3. Сравнение
    if my_result == lib_result:
        print("\nStatus: SUCCESS (Hashes match)")
    else:
        print("\nStatus: ERROR (Hashes do not match)")