# import pickle

# l=[10,20,30,40]

# file=open("writedata.txt","wb")

# pickle.dump(l,file)
# print("Data sucessfully written to file!")
# writepickle.py
# import pickle

# data = [10, 20, 30, 40]
# pickled = pickle.dumps(data, protocol=3)

# hex_text = " ".join(
#     pickled[i:i + 2].hex()
#     for i in range(0, len(pickled), 2)
# )

# with open("writedata.txt", "w", encoding="ascii") as file:
#     file.write(hex_text)

