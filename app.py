import pandas as pd 
import matplotlib.pyplot as plt 
 
df = pd.read_csv("datav2.csv") 
print("Data Preview:") 
print(df.head()) 
 
df.plot(x="name", y="score", kind="bar", title="Scores by Name", legend=False) 
plt.ylabel("Score") 
plt.savefig("scores.png") 
plt.show() 
