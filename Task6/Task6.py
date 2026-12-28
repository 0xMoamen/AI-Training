## Task 1
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder
mydata = pd.read_csv("Task6/used_cars_data.csv") # Load the cars datase

print("missing Values: ",mydata.isna().sum()) # the number of missing values per column
print('\n')
print("types: \n",mydata.dtypes) # d the data type of each column
print('\n')
print("diffTypes: \n",mydata.dtypes.value_counts()) # columns are numerical versus categorical.

# Task2 
# categories_has_na =  Mileage,Engine,Power,Seats,New_Price,Price 

def moneytousd(number,money): # to transfer currencies cause we have Lakh and Cr 
    return number*money

num_imputer = SimpleImputer(strategy="median") # we use median better for outliers , i dont know when to use the mean 

mydata['Price']=num_imputer.fit_transform(mydata[['Price']]) # fill with Median value the NaN
mydata['Seats']=num_imputer.fit_transform(mydata[['Seats']]) # fill with Median value the NaN

lakh = 0.011  # from lakh to USd
cr = 0.0022   # from cr to USD , i dont know if the prices are in usd or not, but i used the USD

prices=mydata[~mydata['New_Price'].isna()]['New_Price'].reset_index(drop=True) # the prices that are  not NaN

Crprices = [x for x in prices if 'Cr' in x] # we collect the values of Cr Currencies 
lakhprices = [x for x in prices if 'Lakh' in x] # we collect the values of Lakh Currencies 

lakhlist =[] # to store the numerical values without the "Lakh word beside it"
for x in prices:
    if 'Lakh' in x:
        x = x.strip('Lakh ')
        lakhlist.append(x)
crlist=[] # to store the numerical values without the "Cr word beside it"
for x in Crprices:
    x = x.strip("Cr ")
    crlist.append(x)

crlist = pd.array(crlist) # We cast it to array to do the array methods 
lakhlist = pd.array(lakhlist) # We cast it to array to do the array methods

lakhlist = pd.to_numeric(lakhlist) # cast the strings to float numbers 
crlist = pd.to_numeric(crlist) # cast the strings to numbers 

crlist = crlist.map(lambda x:moneytousd(x,cr)) # we tranfer the money from Cr to USD from each number
lakhlist = lakhlist.map(lambda x:moneytousd(x,lakh)) # we tranfer the money from Lahk to USD from each number

CrDic = {x: round(float(y), 6) for x, y in zip(Crprices, crlist)} # We  append the values of the original string as keys and value of numbers after we tranferred it to make map to apply on our columns
LakhDic = {x: round(float(y), 6) for x, y in zip(lakhprices, lakhlist)} #  We  append the values of the original string as keys to value of numbers after we tranferred it to make map to apply on our columns
combined = CrDic|LakhDic # We combine both cause we cant do map one by one it will make NaN

mydata["New_Price"]=mydata["New_Price"].map(combined).reset_index(drop=True) # apply the map 

mydata['New_Price'] = num_imputer.fit_transform(mydata[["New_Price"]]) # now fill the Median of the numbers !!! FINALLY

mydata['Power'] = mydata['Power'].str.replace(' bhp','') # We remove the string from the number to cast it
mydata['Power'] = pd.to_numeric(mydata['Power'],errors='coerce') # cast to numerical , the error='coerce' means force the values that we cant cast to NaN
mydata['Power'] = num_imputer.fit_transform(mydata[['Power']]) # fill the median of the numbers in the NaN
mydata['Power'] = mydata['Power'].astype(str) + ' bhp' # Add back the string to make it look like Original 


mydata['Engine'] = mydata['Engine'].str.replace(' CC','') # Same as Power  ⬆️⬆️⬆️
mydata['Engine'] = pd.to_numeric(mydata['Engine'],errors='coerce') # Same 
mydata['Engine'] = num_imputer.fit_transform(mydata[['Engine']]) # same
mydata['Engine'] = mydata['Engine'].astype(str) + ' CC' # Same
mydata['Engine'] = mydata['Engine'].str.replace('.0','')  # we just remove the tailed 0's from the number to look good not like this 16.0

has_kg = mydata['Mileage'].str.contains(' km/kg',na=False) # we save the place of data that has the km/kg to transfer it to kmpl in the end
mydata['Mileage'] = mydata['Mileage'].str.replace(' km/kg','') # remove the string from the number
mydata['Mileage'] = mydata['Mileage'].str.replace(' kmpl','') # remove the string from the number
mydata['Mileage'] = pd.to_numeric(mydata['Mileage']) # cast it
mydata.loc[has_kg,'Mileage'] = mydata.loc[has_kg,'Mileage']*0.72 # the place of the data that has km/kg tranfer it to kmpl which we need to muliply by 0.72 , i just searched for the conversion
mydata['Mileage'] = num_imputer.fit_transform(mydata[['Mileage']])  # fill with the medians of the numbers in NaN
mydata['Mileage'] = mydata['Mileage'].round(2).astype(str)+' kmpl' # we round the numbers to not look so bad and add the kmpl string  :3

label_encoder = LabelEncoder() 

mydata['Fuel_Type_Rating'] = label_encoder.fit_transform(mydata['Fuel_Type']) # make the new column to catigories it by numbers 0,1

mydata["Transmission_Rating"] = label_encoder.fit_transform(mydata['Transmission']) # make the new column to catigories it by numbers

mydata['Location_Rating'] = label_encoder.fit_transform(mydata['Location']) # make the new column to catigories it by numbers

mydata['Owner_Type'] = label_encoder.fit_transform(mydata['Owner_Type']) # make the new column to catigories it by numbers

mydata.to_csv('CLEAN.csv',index=False) # Export the csv file , i  searched it :)


 
##  I tried my best to do the task Mostly without Ai assistance 