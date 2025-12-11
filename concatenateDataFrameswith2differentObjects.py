import pandas as pd
one=pd.DataFrame({'Name':['GOURI','RASHMI'],'Age':[19,20]},index=[1,2])
two=pd.DataFrame({'Name':['ANKIT','SANTHOSH'],'Age':[21,22]},index=[3,4])
print(pd.concat([one,two]))
