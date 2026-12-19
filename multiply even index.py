input_list = ["123", "456", "789", "321"]
output_list = []
for i in range(0, len(input_list), 2):
    a = str(int(input_list[i]) * 2)
    b = input_list[i+1][::-1]
    result = a + b
    if len(result) > 6:
        result = result[-6:]
    output_list.append(result)
print("Output:", output_list)