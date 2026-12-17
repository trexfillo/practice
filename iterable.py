print("===== Iterable objects & RANGE =====")
# Iterable objects > string dict tuple list range map filter

text = "MIT"
for letter in text:
    print(f"the letter: {letter}")

range_obj = range(3)  # [0, 3)
print("range_obj:", range_obj)

for ele in range_obj:
    print(f"the element: {ele}")


print("===== DICTIONARY =====")
# Dictionary is JSON object!
person = {
    "name": "Justin",
    "age": 25,
    "single": True
}
person_obj = dict(
    name="Justin",
    age=25,
    single=True
)
print(f"the person: {person}")
print(f"the person: {person_obj}")

name = person_obj["name"]
print(f"name: {name}")

# hobby = person_obj["hobby"] -> error

# method: get()
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"{person_obj}\nname: {name} \nhobby: {hobby}\nbalance: {balance}")

del person_obj["single"]
for key in person_obj:
    print(f"the key: {key} => the value: {person_obj[key]}") # or person_obj.get(key)
