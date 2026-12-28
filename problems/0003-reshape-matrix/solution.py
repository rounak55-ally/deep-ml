import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method

    #into single list


    list_number = []

    for i in range (len(a)):
        for j in range(len(a[0])):
            list_number.append(a[i][j])
    
    reshaped_matrix = [[0] * new_shape[1] for _ in range(new_shape[0])]

    if(len(list_number) != new_shape[0]*new_shape[1]):
        return []

    x = 0

    for i in range(new_shape[0]):
        for j in range(new_shape[1]):
            reshaped_matrix[i][j] = list_number[x]
            x += 1;
            
    return reshaped_matrix