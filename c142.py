import seaborn as sea
import matplotlib.pyplot as plt

data=sea.load_dataset('tips')

sea.set_style("darkgrid")

print(data.head())
print(data.info())

plt.figure()
sea.scatterplot(x='total_bill', y='tip',data=data)
plt.title('scatter graph')
plt.show()

plt.figure()
sea.lineplot(x='size', y='tip',data=data)
plt.title('line plot')
plt.show()

plt.figure()
sea.barplot(x='day', y='total_bill',data=data)
plt.title('count graph')
plt.show()

plt.figure()
sea.countplot(x='day',data=data)
plt.title('count graph')
plt.show()

plt.figure()
sea.boxplot(x='day', y='total_bill',data=data)
plt.title('box graph')
plt.show()
