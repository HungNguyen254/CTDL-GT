class Country:
    def __init__(self,Country_id,country_name,country_continent):
        self._country_id = Country_id
        self._country_name = country_name
        self._country_continent = country_continent
class HashTable:
    def __init__(self,capacity):
        self._capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0
    def _index(self,key):
        value = 0
        for ch in key:
            value = value * 31 + ord(ch)
        return value % self._capacity
    def Put_country_id(self,value:Country):
        bucket = self.buckets[self._index(value._country_id)]
        for item in bucket:
            if item._country_id == value._country_id:
                item = value
        bucket.append(value)
        self._size += 1
    def get_country_id (self,id):
        bucket = self.buckets[self._index(id)]
        for item in bucket:
            if item._country_id == id:
                return item
        return None
    def Put_country_name(self,value:Country):
        bucket = self.buckets[self._index(value._country_name)]
        for item in bucket:
            if item._country_name == value._country_name:
                item =value
        bucket.append(value)
        self._size += 1
    def get_country_name(self,name):
        bucket = self.buckets[self._index(name)]
        for item in bucket:
            if item._country_name == name:
                return item
        return None
    def Put_country_continent(self,value:Country):
            bucket = self.buckets[self._index(value._country_continent)]
            for item in bucket:
                if item._country_continent == value._country_continent:
                    item =value
            bucket.append(value)
            self._size += 1
    def get_country_continent(self,continent):
            bucket = self.buckets[self._index(continent)]
            result = []
            for item in bucket:
                if item._country_continent == continent:
                    result.append(item)
            if len(result) > 0:
                return result
            return None
#test
ct1 = Country('Q1','VietNam','ASIAN')
ct2 = Country('Q2','China','ASIAN')
ct3 = Country('Q3','Canada','AMERICA')
ct4 = Country('Q4','WAKANDA','AFRICA')
ds = HashTable(10)
ds.Put_country_id(ct1)
ds.Put_country_id(ct2)
ds.Put_country_id(ct3)
ds.Put_country_id(ct4)
id_find = 'Q1'
result = ds.get_country_id(id_find)
if result is not None:
    print(f'Da tim thay id quoc gia co id la:{result._country_name}')
else:
    print('Khong tim thay id quoc gia')