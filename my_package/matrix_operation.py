def matrix_addition(matrix1, matrix2):
    result=[]
    for i in range(len(matrix1)):
        row=[]
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    return result
def matrix_subtraction(matrix1, matrix2):
    result=[]
    for i in range(len(matrix1)):
        row=[]
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] - matrix2[i][j])
        result.append(row)
    return result
def matrix_multiplication(matrix1, matrix2):
    result=[]
    for i in range(len(matrix1)):
        row=[]
        for j in range(len(matrix2[0])):
            sum=0
            for k in range(len(matrix2)):
                sum+=matrix1[i][k] * matrix2[k][j]
            row.append(sum)
        result.append(row)
    return result
def matrix_division(matrix1, matrix2):
    result=[]
    for i in range(len(matrix1)):
        row=[]
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] / matrix2[i][j])
        result.append(row)
    return result
