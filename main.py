class CipherDescriptor:
    def __init__(self, cipher, shift=0, decrypt=False):
        self.cipher = cipher
        self.shift = shift
        self.decrypt = decrypt
        self.value = ""

    def __get__(self, instance, owner):
        return self.value

    def __set__(self, instance, value):
        if self.cipher == "caesar":
            self.value = self.caesar(value)
        elif self.cipher == "atbash":
            self.value = self.atbash(value)

    def caesar(self, text):
        result = ""
        for ch in text:
            if ch.isalpha():
                a = ord('a')
                x = ord(ch) - a
                if self.decrypt:
                    x -= self.shift
                else:
                    x += self.shift
                result += chr(a + x % 26)
            else:
                result += ch
        return result

    def atbash(self, text):
        result = ""
        for ch in text:
            if ch.isalpha():
                a = ord('a')
                x = ord(ch) - a
                result += chr(a + (25 - x))
            else:
                result += ch
        return result
class Message:
    caesar_enc = CipherDescriptor("caesar", shift=3)
    caesar_dec = CipherDescriptor("caesar", shift=3, decrypt=True)

    atbash_enc = CipherDescriptor("atbash")
    atbash_dec = CipherDescriptor("atbash")

m = Message()

m.caesar_enc = "hello"
print(m.caesar_enc)

m.caesar_dec = "khoor"
print(m.caesar_dec)