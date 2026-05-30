import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


df=pd.read_csv('financial_fraud_detection_dataset.csv')
# print(df.head())
# print(df.duplicated().sum())
# print(df.isna().sum())
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.info())
# print(df.describe().transpose())

# print("\n=== AMOUNT DESCRIPTIVE ===")
# print(df['Transaction_Amount'].describe())

# Select integer columns
# int_col = df.select_dtypes(include='int')
# corr_matrix = int_col.corr()
# print(corr_matrix)
# sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
# plt.show()       

#  fraud DISTRIBUTION  value count
# p=sns.countplot(x='Fraudulent',data=df,palette=['Green','red'])
# plt.title('value count of financial fraud')
# for i in p.containers:
#     p.bar_label(i) 
# plt.show()


# pr=df['Fraudulent'].value_counts()
# plt.pie(pr.values,labels=pr.index,autopct='%1.1F%%',colors=['Green','red'])
# plt.title('persentage of financial fraud detection')
# plt.show()

# df['Fraudulent']=df['Fraudulent'].map({0:'YES',1:'NO'})
# p=df.groupby('Merchant_Category')['Fraudulent'].value_counts(normalize=True).mul(100).unstack()
# plt.figure(figsize=(12,8))
# p.plot(kind='pie',autopct=lambda x: f'{x:.1f}%',subplots=True,legend=False)
# plt.legend(labels=p.index,loc='upper center',bbox_to_anchor=(1.2, 1))
# plt.show()


# p=df.groupby('Merchant_Category')['Fraudulent'].value_counts(normalize=True).mul(100).unstack()
# l=p.plot(kind='bar')
# plt.title('percentage of fraud detection by category')
# plt.xticks(rotation=360)
# for i in l.containers:
#     l.bar_label(i,fmt='%.2f%%')
# plt.show()


# pr=df.groupby('Payment_Method')['Fraudulent'].value_counts().unstack()
# l=pr.plot(kind='barh',color=['Green','red'])
# plt.title('fraud detection count by payment Method')
# for i in l.containers:
#     l.bar_label(i)
# plt.show()


# p=df[df['Fraudulent']==1]
# l=p['Location'].value_counts()
# plt.plot(l.index,l.values,marker='o',color='red')
# for i in range(7):
#     plt.annotate(f'({l.values[i]})',(l.index[i],l.values[i]),textcoords='offset points',xytext=(0,5),ha='center')
# plt.show()

# df['Fraudulent']=df['Fraudulent'].map({0:'No',1:'Yes'})
# p=df[df['Fraudulent']=='Yes']
# p=p.groupby('Device_Type')['Fraudulent'].value_counts().unstack()
# p.plot(kind='pie',subplots=True,autopct='%1.2f%%')
# plt.title('persentage of devices that use for finance fraud detection')
# plt.show()


# plt.figure(figsize=(8,4))
# sns.histplot(df[df["Fraudulent"]==0]["Transaction_Amount"], bins=150, color="blue", label="Normal")
# sns.histplot(df[df["Fraudulent"]==1]["Transaction_Amount"], bins=100, color="red", label="Fraud")
# plt.yscale("log")
# plt.xlabel("Transaction Amount")
# plt.title("Distribution of Transaction Amount")
# plt.legend()
# plt.show()



df['Transaction_Date']=pd.to_datetime(df['Transaction_Date'],format='mixed')
df['Hour']=df['Transaction_Date'].dt.hour

# plt.figure(figsize=(10,4))
# sns.histplot(data=df, x="Hour", bins=24, hue="Fraudulent", multiple="stack",color=['Blue','red'])
# plt.title("Transaction distribution across hours (Normal vs Fraud)")
# plt.xlabel("Hour of day")
# plt.ylabel("Count")
# plt.show()


fraud_by_hour=df.groupby('Hour')['Fraudulent'].mean()*100
count_by_hour=df.groupby('Hour')['Fraudulent'].count()

# plt.figure(figsize=(10,4))
# fraud_by_hour.plot(kind="line", marker="o", color="red")
# plt.title("Fraud Rate (%) by Hour of Day")
# plt.xlabel("Hour of Day (0-24)")
# plt.ylabel("Fraud Rate (%)")
# plt.xticks([0,4,8,12,16,20,24])
# plt.grid(True)
# plt.show()

n_total = len(df)
n_fraud = int(df['Fraudulent'].sum())
print(f"Total rows: {n_total}, Fraud cases: {n_fraud}, Fraud rate: {n_fraud / n_total:.5f} ({n_fraud / n_total*100:.3f}%)")

# p=df[df['Fraudulent']==1]
# q=df[df['Fraudulent']==0]
# fraud_Amount=p['Transaction_Amount'].count()
# non_fraud__Amount=q['Transaction_Amount'].count()
# diff_amount=non_fraud__Amount-fraud_Amount
# table=pd.DataFrame({"Type":["Non Fraud",'Fraud',"Difference"],
#                     'Transaction Amount':[non_fraud__Amount,fraud_Amount,diff_amount]})
# print(table)

# Previous Transactions vs Fraud
# plt.figure(figsize=(10,5))
# sns.boxplot( x='Fraudulent',y='Previous_Transactions',data=df,palette=['green','red'])
# plt.title("Previous Transactions vs Fraud")
# plt.xlabel("Fraudulent")
# plt.ylabel("Previous Transactions")
# plt.show()


# Average previous transactions
# pivot=pd.pivot_table(df,values='Previous_Transactions',index='Fraudulent',aggfunc='sum')
# l=pivot.plot(kind='bar')
# for i in l.containers:
#     l.bar_label(i)
# plt.show()


# df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'])
# df['Day_Name'] = df['Transaction_Date'].dt.day_name()
# fraud_by_day = df.groupby('Day_Name')['Fraudulent'].mean()*100
# print(fraud_by_day)
# day_order = ['Monday','Tuesday', 'Wednesday','Thursday','Friday','Saturday','Sunday']
# fraud_by_day = fraud_by_day.reindex(day_order)
# plt.figure(figsize=(10,5))
# k=sns.barplot(x=fraud_by_day.index,y=fraud_by_day.values,color='red')
# for i in k.containers:
#     k.bar_label(i)
# plt.title("Fraud Rate by Day")
# plt.xlabel("Day")
# plt.ylabel("Fraud Percentage")
# plt.show()




# df['Age_Group'] = pd.cut( df['Account_Age_Days'], bins=[0,30,180,365,1000], labels=['New','Recent','Old','Very Old'])
# p = df.groupby('Age_Group')['Fraudulent'].count()
# k=p.plot(kind='bar')
# for i in k.containers:
#     k.bar_label(i)
# plt.title('Fraud count by Account Age Groups')
# plt.ylabel("Fraud count ")
# plt.xticks(rotation=360)
# plt.show()

# sns.boxplot( x='Fraudulent',y='Average_Spend',data=df)
# plt.title("Average Spend vs Fraud")
# plt.show()



# df['Spend_Category'] = pd.cut(df['Average_Spend'],
#     bins=[0,100,500,1000,5000],
#     labels=['Low','Medium','High','VIP']
# )
# p = df.groupby('Spend_Category')['Fraudulent'].mean()*100
# print(p)
# k=p.plot(kind='bar', color='red')
# for i in k.containers:
#     k.bar_label(i)
# plt.ylabel("Fraud Percentage")
# plt.show()
