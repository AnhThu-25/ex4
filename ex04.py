# 1.Write python program:
def ex01():
# a)Convert two lists into a dictionary
    keys = ['id', 'history', 'price']
    values = [4, 'sample', 73]
    dic = dict(zip(keys, values))
    print("a) Convert two lists into a dictionary:", dic)
# b)Merge two Python dictionaries into one
dic1 = {'a': 1, 'b': 2}
dic2 = {'c': 3, 'd': 4}
merged = {**dic1, **dic2}
print("b) Merged dict:", merged)
# c)Print the value of key ‘history’ from the below dict
# {‘id’:4, ’history’:’sample’, ’price’:73}
sample_dic = {'id': 4, 'history': 'sample', 'price': 73}
print("c) Value of 'history' :", sample_dic['history'])
# a)Initialize dictionary with default values
students = ['sv1', 'sv2', 'sv3']
defaults = {"score": 0}
dic_defaults = dict.fromkeys(students, defaults)
print("a) Dict with default:", dic_defaults)
# b)Create a dictionary by extracting the keys from a given dictionary
sample = {'name': 'John', 'age': 18, 'city': 'Hanoi'}
key_extract = ['name', 'city']
new_dic = {k: sample[k] for k in key_extract}
print("b) Extract keys:", new_dic)
# c)Delete a list of keys from a dictionary
dic_test = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
keys_delete = ['a', 'd']
for k in keys_delete:
    dic_test.pop(k, None)
print("c) After delete:", dic_test)
# d)Check if a value exists in a dictionary
dic_check = {'a': 10, 'b': 20, 'c': 30}
value = 20
if value in dic_check.values():
    print("d) Value exists")
else:
    print("d) Value not found")
# e)Rename key of a dictionary
dic_rename = {'name': 'Alice', 'age': 20}
dic_rename['fullname'] = dic_rename.pop('name')
print("e) After rename:", dic_rename)
# f)Get the key of a minimum value from the following dictionary
# {‘a’:4, ’b’:18, ’c’:73}
dic_min = {'a': 4, 'b': 18, 'c': 73}
min_key = min(dic_min, key=dic_min.get)
print("f) Key with min value:", min_key)
# a)Change value of a key in a nested dictionary
dic_nested = {'student': {'name': 'Bob', 'age': 21}}
dic_nested['student']['age'] = 22
print("a) Change nested value:", dic_nested)
# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
def ex02():
    s = ("Write a Python program that counts"
         "the number of times characters appear"
         "in a text paragraph and its appearing positions.")
    stats = {}
    for ch in s:
        if stats.get(ch) is None:
            stats[ch] = 1
        else:
            dem = int(stats[ch]+1)
            stats[ch] = dem
    for key in stats.keys():
        print(f"Ky tu {key} xuat hien {stats[key]} lan")
# 3.Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
        return True

    N = 20
    primes_dict = {i+1: num for i, num in enumerate([n for n in range(2, N) if is_prime(n)])}
    print("Dictionary with prime numbers less than", N, ":", primes_dict)


if __name__ == '__main__':
    ex01()
    ex02()

# 3.Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
N = 20
primes_dict = {i + 1: num for i, num in enumerate([n for n in range(2, N) if is_prime(n)])}
print("Dictionary with prime numbers less than", N, ":", primes_dict)
