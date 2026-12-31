class Student:
    def __init__(self,id,name,address):
        self._id = id
        self._name =name
        self._address = address
class HashTable:
    def __init__(self,capacity):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0
    def _index(self,key):
        value = 0
        for ch in key:
            value = value *31 + ord(ch)
        return value % self.capacity
    def put_id(self,value:Student):
        bucket = self.buckets[self._index(value._id)]
        for item in bucket:
            if item._id == value._id:
                item = value
        bucket.append(value)
        self._size += 1
    def get_id(self,id):
        bucket = self.buckets[self._index(id)]
        for item in bucket:
            if item._id == id:
                return item
        return None
    def put_name(self,value:Student):
        bucket = self.buckets[self._index(value._name)]
        for item in bucket:
            if item._name == value._name:
                item = value
        bucket.append(value)
        self._size += 1
    def get_name(self,name):
        bucket = self.buckets[self._index(name)]
        result = []
        for item in bucket:
            if item._name == name:
                result.append(item)
        if len(result) > 0:
            return result
        return None
    def put_address(self,value:Student):
            bucket = self.buckets[self._index(value._address)]
            for item in bucket:
                if item._name == value._address:
                    item = value
            bucket.append(value)
            self._size += 1
    def get_address(self,address):
            bucket = self.buckets[self._index(address)]
            result = []
            for item in bucket:
                if item._address == address:
                    result.append(item)
            if len(result) > 0:
                return result
            return None
#test
Sv1 = Student("SV01",'NGuyen Van Binh','thai nguyen')
Sv2 = Student("SV02",'NGuyen AN','thai nguyen')
Sv3 = Student("SV03",'NGuyen Bao nguyen','Bac Ninh')
Sv4 = Student("SV04",'NGuyen cao rao','Ha long')
ds1 = Student(10)
ds1.put_id(Sv1)
ds1.put_id(Sv2)
ds1.put_id(Sv3)
ds1.put_id(Sv4)
id = 'SV02'
result1 = ds1.get_id(id)
if result1 is not None:
    print('tim thay sinh vien ')
else:
    print('Khong tim thay sinh vien')
ds2 = HashTable(10)
ds2.put_address(Sv1)
ds2.put_address(Sv2)
ds2.put_address(Sv3)
ds2.put_address(Sv4)
rs2 = ds2.get_address('thai nguyen')
if len(rs2) > 0:
    print('tim thay')
    for sv in rs2:
        print('tim thay sinh vien')
else:
    print('khong tim thay sinh vien')
