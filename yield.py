#yield creates a generator!!
# -> it pauses the function , can resume latter , give value one by one
def simple_gen():
    yield "hello"
    yield "how are you"
for value in simple_gen():
    print(value)