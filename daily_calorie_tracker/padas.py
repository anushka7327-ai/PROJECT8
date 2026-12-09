# import pandas as pd
# data = ['a':2 'b':3]
# s = pd.Series(data)
# # print(s)
# # print(s.values)
# # print(s.index)
# # print(s.dtype)
# # print(s.shape)
# print(s.div(a+b))
# print(s.add(a+b))
# print(s.mul(a*b))
# df = pd.DataFrame([
# ["Anushka",22,34],
# ["Pari",29,55]
# ],columns=["Name","Age","Marks"])
# # print(df)
# # df["Grade"] = ["A","B"]
# # df["Total"] = df["Age"]+5
# # print(df[df["Age"]==29])
# # print(df)
# df["Name"]
# # df[""]
# print(df)
# df.loc
import pandas as pd
data = {
    "Name":["Neha","Anushka","anu"],
    "Age":[21,44,56],
    "Marks":[88,96,84]
}
df = pd.DataFrame(data)
df.to_csv("new_students.csv",index = False)
# print("File written successfully!")
print(df) 
print("File written successfully!")