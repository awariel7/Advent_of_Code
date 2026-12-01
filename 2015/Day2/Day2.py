def get_amount_of_paper(present_dimensions):
    first_index = present_dimensions.find('x')
    second_index = present_dimensions.find('x', first_index + 1)
    # third_index = present_dimensions.find('x', second_index + 1)
    p_len = int(present_dimensions[0:first_index])
    p_wid = int(present_dimensions[first_index+1:second_index])
    p_hei = int(present_dimensions[second_index+1:])
    dim_arr = [p_len*p_wid, p_wid*p_hei, p_hei*p_len]
    dim_arr_ribbon = [p_len, p_wid, p_hei]
    dim_arr.sort()
    dim_arr_ribbon.sort()
    lowest_dim = dim_arr[0]
    total_square = 2*p_len*p_wid + 2*p_wid*p_hei + 2*p_hei*p_len + lowest_dim
    ribbon = 2*dim_arr_ribbon[0] + 2*dim_arr_ribbon[1] + p_len * p_wid * p_hei
    return(total_square, ribbon)

with open("input2", "r") as file:
    lines = [line.rstrip() for line in file]
print(lines[0])
li = 0
result_paper = 0
result_ribbon = 0
while li < len(lines):
    number, rib_num = get_amount_of_paper(lines[li])
    result_paper += number
    result_ribbon += rib_num
    print(lines[li], number, result_paper, rib_num)
    li += 1
print(result_paper, result_ribbon)