def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    vector = []

    if not matrix or not matrix[0]:
        return vector
    
    if mode == 'column':

        new_matrix = [[0 for i in range(len(matrix))] for j in range(len(matrix[0]))]

        for i in range(len(matrix[0])):
            for j in range(len(matrix)):
                new_matrix[i][j] = matrix[j][i]
            
        
        column = len(matrix[0])

        for i in range(len(new_matrix)):
            sum = 0
            for j in range(len(new_matrix[0])):
                sum += new_matrix[i][j]
            
            vector.append(sum/len(matrix))
    else:

        row = len(matrix)

        for i in range(len(matrix)):
            sum = 0
            for j in range(len(matrix[0])):
                sum += matrix[i][j]
            
            vector.append(sum/len(matrix[0]))
    
    return vector

    



