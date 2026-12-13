import pandas as pd # import pandas as pd
data = pd.read_csv("Titanic-Dataset.csv") # read csv file
print(data.head(6)) # display data 
print(data.shape) # display rows and columns 
rows , coloumn = data.shape 
print(rows) # display rows after storing
print(data.shape[0]) # display rows through tuples
print(data.shape[1]) #Since it is a tuple it can access ordered,immutable objects here it is coloums 
print(data.columns) # to display coloums 

print(data.isnull()) # to check each individualc cells adnn returns true or false 
print(data.isnull().sum()) # gives the total missing values per coloumns
print(data.isnull().sum(axis=1)) # gives the total missing values per rows
print(data.isnull().sum().sum()) # to check missing values in entire dataset 

print(data.duplicated().sum())

print(data.dtypes)