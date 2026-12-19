input_list = ["123", "4567", "890", "12345"]
output_list = []
for i in range(len(input_list)):
    s = input_list[i]
    if i % 2 == 0:
        result = s + str(len(s))
    else:
        result = str(len(s)) + s
    if len(result) > 5:
        result = result[:5]
    output_list.append(result)
print("Output:", output_list)