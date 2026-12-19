import pickle

with open("writedata.txt", "r", encoding="ascii") as file:
    hex_text = file.read()

data = pickle.loads(bytes.fromhex(hex_text))
print(data)