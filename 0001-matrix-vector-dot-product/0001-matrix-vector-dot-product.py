import torch

def matrix_dot_vector(a, b) -> torch.Tensor:
    
    matrix = a
    vector = b
    result = []
    
    if ( len(matrix[0]) != len(vector)):

        return -1
    else:
        for i in range(len(matrix)):
            row_sum = 0
            for j in range(len(vector)):
                row_sum += matrix[i][j] * vector[j]

            result.append(row_sum)

    return result
