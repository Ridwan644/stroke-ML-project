import pandas as pd 
import sqlite3 

#read the CSV file
df = pd.read_csv('data/healthcare-dataset-stroke-data.csv') 
print("Successfully Worked") 

#df.info() 
#print(df.head())

conn = sqlite3.connect("stroke.db") 
cursor = conn.cursor() 


print("Connection worked") 

#this writes a record stored in a DataFrame to a SQL database 
#it writes recrds stored in a DataFrame into a SQL database. 
#index.false tells Pandas don't write that auto generated row number as a column in the database. 
#your sql table will only have the actual columns from the CSV - nothing extra. 
df.to_sql('patients', conn, if_exists = 'replace', index=False)
print("Database created from CSV successfully") 


cursor.execute(
    """
        SELECT * FROM patients LIMIT 5; 
    """
)

#it retrieves the results from the last query that was executed 
rows = cursor.fetchall()
#it loops through every row in rows and prints it one by one 
for row in rows: 
    print(row)

cursor.execute(
    '''
        PRAGMA table_info(patients);
    '''
)

data = cursor.fetchall() 
print(data) 

#think of SQL like asking a table questions. 
#SELECT * returns all the data in the table 
#* means all columns 
# so you get every row + every column 
cursor.execute(
    '''
        SELECT SUM (CASE WHEN bmi is NULL THEN 1 ELSE 0 END) FROM patients; 
    '''
)
data1 = cursor.fetchall() 
print(data1) 

#out of the 201 missing bmi values, how many of them got strokes 
cursor.execute(
    '''
        SELECT COUNT(*) FROM patients WHERE bmi IS NULL AND stroke = 1;
    '''
)

print('-------')

data2 = cursor.fetchall() 
print(data2) 

#this sees how much missing data 
print(df.isnull().sum())

