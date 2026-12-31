class HashTable:
    def __init__(self,capacity):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0
    def _index(self,key):
        value = 0
        for ch in key:
            value = value * 31 + ord(ch)
        return value % self.capacity
    def put(self,key,value):
        bucket = self.buckets[self._index(key)]

        for value in bucket:
            if value[0] == key:
                value[1] = value
                return
        bucket.append([key,value])
        self._size += 1
    def get(self,key):
        bucket = self.buckets[self._index(key)]
        for value in bucket:
            if value[0] == key:
                return value[1]
        return None
ds = HashTable(10)
ds.put('SV01','Nguyen Hung Cuong')
ds.put('SV02','Nguyen Hung Dong')
ds.put('SV03','Nguyen Hung Cao')
id = 'SV03'
result = ds.get(id)
if result is not None:
    print(f'Tim thay sinh vien {result[1]} co ma:{id}')
else:
    print('Khong tim thay sinh vien')