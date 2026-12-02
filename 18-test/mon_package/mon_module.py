
def my_split(str, char=' '):
    res = []
    current_list = []
    for c in str:
        if(c != char):
            current_list.append(c)
        else:
            res.append(''.join(current_list))
            current_list = []
    res.append(''.join(current_list))
    return res
