class BitStream:
    def __init__(self, length_or_buffer, length=None):
        """
        Аналог обоих конструкторов C#:
            BitStream(размер)
            BitStream(bytearray_или_bytes, длина)
        """
        if length is None:
            self.buffer = bytearray(length_or_buffer)
            self.length = length_or_buffer
        else:
            self.buffer = bytearray(length_or_buffer)
            self.length = length

        self.offset = 0
        self.bitOffset = 0

    def GetLength(self):
        return self.length if self.length > self.offset else self.offset

    def ReadBit(self):
        if self.offset >= len(self.buffer):
            return 0

        value = (self.buffer[self.offset] >> self.bitOffset) & 1
        self.bitOffset += 1

        if self.bitOffset == 8:
            self.bitOffset = 0
            self.offset += 1

        return value

    def ReadBytes(self, length):
        data = bytearray()

        i = 0
        while i < length:
            value = 0
            p = 0

            while p < 8 and i < length:
                value |= self.ReadBit() << p
                p += 1
                i += 1

            data.append(value)

        return bytes(data)

    def ReadPositiveInt(self, bitsCount):
        data = self.ReadBytes(bitsCount)

        if len(data) == 1:
            return data[0]
        if len(data) == 2:
            return int.from_bytes(data, byteorder="little", signed=False)
        if len(data) == 3:
            return (data[0] << 16) | (data[1] << 8) | data[2]
        if len(data) == 4:
            return int.from_bytes(data, byteorder="little", signed=True)

        return -1

    def ReadInt(self, bits):
        sign = 2 * self.ReadPositiveInt(1) - 1
        return sign * self.ReadPositiveInt(bits)

    def ReadIntMax32767(self):
        return self.ReadInt(15)

    def ReadPositiveVIntMax255(self):
        count = self.ReadPositiveInt(3)
        return self.ReadPositiveInt(count)

    def ReadPositiveIntMax15(self):
        return self.ReadPositiveInt(4)

    def ReadPositiveIntMax511(self):
        return self.ReadPositiveInt(9)

    def ReadPositiveIntMax32767(self):
        return self.ReadPositiveInt(15)

    def ReadBoolean(self):
        return self.ReadPositiveInt(1) == 1

    def WriteBit(self, data):
        data = int(data) & 1

        if self.bitOffset == 0:
            self.offset += 1
            self.WriteByte(0xFF)

        value = self.buffer[self.offset - 1]
        value &= ~(1 << self.bitOffset)
        value |= data << self.bitOffset
        self.buffer[self.offset - 1] = value & 0xFF
        self.bitOffset = (self.bitOffset + 1) % 8

    def WriteBits(self, bits, count):
        position = 0
        i = 0

        while i < count:
            p = 0
            while p < 8 and i < count:
                value = (bits[position] >> p) & 1
                self.WriteBit(value)
                p += 1
                i += 1
            position += 1

    def WritePositiveInt(self, value, bits):
        # C# BitConverter.GetBytes(int) использует little-endian на обычных Windows/Android.
        raw = int(value).to_bytes(4, byteorder="little", signed=True)
        self.WriteBits(raw, bits)

    def WritePositiveIntMax1(self, value):
        self.WritePositiveInt(value, 1)

    def WritePositiveIntMax3(self, value):
        self.WritePositiveInt(value, 2)

    def WritePositiveIntMax7(self, value):
        self.WritePositiveInt(value, 3)

    def WritePositiveIntMax15(self, value):
        self.WritePositiveInt(value, 4)

    def WritePositiveIntMax31(self, value):
        self.WritePositiveInt(value, 5)

    def WritePositiveIntMax63(self, value):
        self.WritePositiveInt(value, 6)

    def WritePositiveIntMax127(self, value):
        self.WritePositiveInt(value, 7)

    def WritePositiveIntMax255(self, value):
        self.WritePositiveInt(value, 8)

    def WritePositiveIntMax511(self, value):
        self.WritePositiveInt(value, 9)

    def WritePositiveIntMax1023(self, value):
        self.WritePositiveInt(value, 10)

    def WritePositiveIntMax2047(self, value):
        self.WritePositiveInt(value, 11)

    def WritePositiveIntMax4095(self, value):
        self.WritePositiveInt(value, 12)

    def WritePositiveIntMax8191(self, value):
        self.WritePositiveInt(value, 13)

    def WritePositiveIntMax16383(self, value):
        self.WritePositiveInt(value, 14)

    def WritePositiveIntMax32767(self, value):
        self.WritePositiveInt(value, 15)

    def WritePositiveIntMax65535(self, value):
        self.WritePositiveInt(value, 16)

    def WritePositiveIntMax131071(self, value):
        self.WritePositiveInt(value, 17)

    def WritePositiveIntMax262143(self, value):
        self.WritePositiveInt(value, 18)

    def WritePositiveIntMax524287(self, value):
        self.WritePositiveInt(value, 19)

    def WritePositiveIntMax1048575(self, value):
        self.WritePositiveInt(value, 20)

    def WritePositiveIntMax2097151(self, value):
        self.WritePositiveInt(value, 21)

    def WritePositiveIntMax4194303(self, value):
        self.WritePositiveInt(value, 22)

    def WritePositiveIntMax134217727(self, value):
        self.WritePositiveInt(value, 27)
        return value

    def WriteBoolean(self, value):
        self.WritePositiveInt(1 if value else 0, 1)
        return value

    def WriteInt(self, value, bits):
        if value <= -1:
            self.WritePositiveInt(0, 1)
            value = -value
        elif value >= 0:
            self.WritePositiveInt(1, 1)

        self.WritePositiveInt(value, bits)

    def WriteIntMax1(self, value):
        self.WriteInt(value, 1)

    def WriteIntMax3(self, value):
        self.WriteInt(value, 2)

    def WriteIntMax7(self, value):
        self.WriteInt(value, 3)

    def WriteIntMax15(self, value):
        self.WriteInt(value, 4)

    def WriteIntMax31(self, value):
        self.WriteInt(value, 5)

    def WriteIntMax63(self, value):
        self.WriteInt(value, 6)

    def WriteIntMax127(self, value):
        self.WriteInt(value, 7)

    def WriteIntMax255(self, value):
        self.WriteInt(value, 8)

    def WriteIntMax511(self, value):
        self.WriteInt(value, 9)

    def WriteIntMax1023(self, value):
        self.WriteInt(value, 10)

    def WriteIntMax16383(self, value):
        self.WriteInt(value, 14)

    def WriteIntMax32767(self, value):
        self.WriteInt(value, 15)

    def WriteIntMax65535(self, value):
        self.WriteInt(value, 16)

    def WritePositiveVInt(self, value, bits):
        count = 1

        if value != 0:
            if value < 1:
                count = 0
            else:
                temp = value
                count = 0
                while temp != 0:
                    count += 1
                    temp >>= 1

        self.WritePositiveInt(count - 1, bits)
        self.WritePositiveInt(value, count)

    def WritePositiveVIntMax255OftenZero(self, value):
        if value == 0:
            self.WritePositiveInt(1, 1)
            return
        self.WritePositiveInt(0, 1)
        self.WritePositiveVInt(value, 3)

    def WritePositiveVIntMax65535OftenZero(self, value):
        if value == 0:
            self.WritePositiveInt(1, 1)
            return
        self.WritePositiveInt(0, 1)
        self.WritePositiveVInt(value, 4)

    def WritePositiveVIntMax65535(self, value):
        self.WritePositiveVInt(value, 4)

    def WritePositiveVIntMax255(self, value):
        self.WritePositiveVInt(value, 3)

    def WritePositiveVIntMax16777215(self, value):
        self.WritePositiveVInt(value, 5)

    def WriteByte(self, value):
        self.EnsureCapacity(1)
        self.bitOffset = 0
        self.buffer[self.offset - 1] = value & 0xFF

    def EnsureCapacity(self, capacity):
        buffer_length = len(self.buffer)

        if self.offset + capacity > buffer_length:
            self.buffer.extend(bytearray(capacity))

    def GetByteArray(self):
        return bytes(self.buffer)

    def WritePositiveVIntOftenZero(self, v1, v2):
        if v1 == 0:
            self.WritePositiveInt(1, 1)
            return
        self.WritePositiveInt(0, 1)
        self.WritePositiveVInt(v1, v2)
