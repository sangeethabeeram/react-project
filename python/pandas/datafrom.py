import pandas as p
data=p.DataFrame([("sai","Hr",50000,"channai"),("mouni","tester",30000,"delhi"),("jyo","developer",40000,"hyd"),
("nandu","ceo",100000,"mumbai")],columns=["name","role","salary","location"])
# print(data)
# data.to_excel("data.xlsx",index=False)
# data.to_csv("data2.csv",index=False)
# data.to_json("data3.json",index=False)
data.to_html("data4.html",index=False)