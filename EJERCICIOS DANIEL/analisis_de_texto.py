import pandas as pd
import numpy as np

data = np.array([[1, 4], [2, 5], [3, 4]])

matriz = pd.DataFrame(data, index=['row1', 'row2', 'row3'],
                      columns=['col1', 'col2'])

print(matriz)


