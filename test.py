# STEP 0: DATASET LOAD & BASIC UNDERSTANDING


#Q1. CSV file ko Pandas DataFrame me load karo aur first 5 rows dekho.
import pandas as pd
df = pd.read_csv("Heart_Disease_Prediction.csv")
print(df.to_string())


#Q2. Dataset ka shape check karo:
print(df.shape)
#   - Total rows kitni hain?
#  - Total columns kitne hain?
x = df.columns
print(len(x))


#Q3. Dataset ke saare column names list karo.
print(df.columns)


# STEP 1: DATA QUALITY CHECK (VERY IMPORTANT)
#Q4. Dataset me missing values detect karo.
print(df.isnull())

#- Kaun-kaun se columns me missing values hain?
print(df.isnull().columns)


#Q5. Har column me kitne missing values hain, ye find karo.
print(df.isnull().sum())


#Q6. Har column ke missing values ka percentage calculate karo.
print(df.isnull())

#Q7. Dataset me total duplicate rows kitni hain?
print(df.duplicated())


#Q8. Duplicate rows ko dataset se remove karo
print(df.drop_duplicates())

 #   aur naya shape check karo.
print(df.shape)


# STEP 2: MISSING DATA HANDLING
#Q9. Numeric columns aur categorical columns ko identify karo.


#Q10. Numeric columns ke missing values ko
#     mean ya median se fill karo.

#Q11. Categorical columns ke missing values ko
#     mode se fill karo.

#Q12. Verify karo ki ab dataset me
#     koi missing value nahi bachi hai.


# STEP 3: EXPLORATORY DATA ANALYSIS (EDA)

#Q13. Heart disease prediction ka target column kaunsa hai?

#Q14. Target column ka distribution find karo
     #(Heart Disease = 0 aur 1 ka count).


#Q15. Patients ki:
#     - Average age
sum = 0
count = 0
for i in df.index:
    if df.loc[i,'Age']:
        sum += df.loc[i,'Age']
        count +=1
avg = sum % count
print(avg)        

#- Minimum age
min = 0
max = 77
for i in df.index: 
    if df.loc[i, 'Age'] < max:
        max = df.loc[i,'Age']  
        min = max
print(min)        

    
#- Maximum age find karo.
max = 0
for i in df.index:
    if df.loc[i,'Age'] > max:
        max = df.loc[i, 'Age']
print(max)
        

#Q16. Gender vs Heart Disease ka analysis karo:
#     - Male aur Female count
male = 0
female = 0 
for i in df.index:
    if df.loc[i,'Sex'] == 1:
        male +=1
    else:
        female +=1
print("male_count:",male)
print("Female_Count:",female)       

#- Kis gender me heart disease zyada hai?
male_dcount = 0
female_dcount = 0
for i in df.index:
    if df.loc[i,'Sex'] == 1 and df.loc[i,'Heart Disease'] == "Presence":
        male_dcount += 1
    elif df.loc[i,'Sex'] == 0 and df.loc[i, 'Heart Disease'] =="Presence":
        female_dcount +=1
if male_dcount > female_dcount:
    print("males have high heart desease:",male_dcount) 
else:
    print("female have high deseas:",female_dcount)           


# STEP 4: RELATIONSHIP ANALYSIS

#Q17. Age ke basis par Heart Disease ka trend analyze karo.

#Q18. Cholesterol ke basis par check karo
#     ki high cholesterol walon me
#     heart disease zyada hai ya nahi.

#Q19. Smoking / Diabetes / Blood Pressure
#     (agar dataset me present ho)
#     inka Heart Disease se relation analyze karo.


# STEP 5: FINAL CLEAN DATASET

#Q20. Cleaned dataset ko ek nayi CSV file me export karo
