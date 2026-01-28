import os
os.makedirs('../images', exist_ok=True)
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

# Load data
data = pd.read_csv(r"C:\Users\Jacintha\OneDrive\Desktop\data_visualization_project\data\dataset.csv")

# Bar Graph
plt.figure()
plt.bar(data['Category'], data['Value'])
plt.title("Bar Graph Example")
plt.xlabel("Category")
plt.ylabel("Value")
plt.savefig('../images/bar_graph.png')
plt.show()


plt.figure()
plt.pie(data['Value'], labels=data['Category'], autopct='%1.1f%%')
plt.title("Pie Chart Example")
plt.savefig('../images/pie_chart.png')
plt.show()

plt.figure()
img = Image.open(r"C:\Users\Jacintha\OneDrive\Desktop\data_visualization_project\images\sample.jpg")
plt.imshow(img)
plt.axis('off')
plt.title("Image Plot Example")
plt.show()

