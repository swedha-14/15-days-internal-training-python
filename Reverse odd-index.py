input_list = ["12345", "67890", "45678", "13579"]
output_list = []
for i in range(0, len(input_list), 2):
    a = input_list[i]
    b = input_list[i+1][::-1]
    result = str(int(a) + int(b))
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
print("Output:", output_list)