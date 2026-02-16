#solution for nested list to flattened list


nested_list = [1,[2,[3,4],5,6]]
def flatten_list(nested_list):
    flattened_list = []
    for item in nested_list:
        if isinstance(item, list):
            flattened_list.extend(flatten_list(item))
            #extend is used to add the elements of the nested list to the flattened list
        else:
            flattened_list.append(item)
    return flattened_list
print(flatten_list(nested_list))   

