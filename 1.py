import pandas as pd
import numpy as np
exam_data = {'Students':['Shweta', 'Ankita', 'Rohan', 'Sonal', 'Amit','Katherine','James','Dima','Kevin',"Jonas"]
        , 'Scores':[85, 62, 90, 55, 78, 99, 80, 75, 88, 92] 
        , 'Attempts':[1, 3, 2, 4, 2, 1, np.nan, 2, 1, 1]
        , 'Qualify':['Yes', "np.nan", 'Yes', 'No', 'Yes', 'Yes', 'No', 'No', 'Yes', 'Yes']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
pd_data = pd.DataFrame(exam_data , index=labels)
print("Summary of the basic information of this dataframe and its data: ")
print(pd_data.info())
