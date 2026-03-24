import numpy as np

def calculate(data):  # Renamed from 'list' to 'data'
    if len(data) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(data).reshape(3, 3)

    return {
        'mean': [
            list(np.mean(matrix, axis=0)),
            list(np.mean(matrix, axis=1)),
            np.mean(matrix)
        ],
        'variance': [
            list(np.var(matrix, axis=0)),
            list(np.var(matrix, axis=1)),
            np.var(matrix)
        ],
        'standard deviation': [
            list(np.std(matrix, axis=0)),
            list(np.std(matrix, axis=1)),
            np.std(matrix)
        ],
        'max': [
            list(np.max(matrix, axis=0)),
            list(np.max(matrix, axis=1)),
            np.max(matrix)
        ],
        'min': [
            list(np.min(matrix, axis=0)),
            list(np.min(matrix, axis=1)),
            np.min(matrix)
        ],
        'sum': [
            list(np.sum(matrix, axis=0)),
            list(np.sum(matrix, axis=1)),
            np.sum(matrix)
        ]
    }