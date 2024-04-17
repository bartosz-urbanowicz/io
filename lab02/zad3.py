from sklearn import datasets
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
import matplotlib.pyplot as plt

iris = datasets.load_iris()
iris_df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
iris_df['species'] = iris.target
# print(iris_df.describe())

# plt.scatter(iris_df['sepal length (cm)'], iris_df['sepal width (cm)'], c=iris_df['species'])
# plt.title('Original Dataset')
# plt.xlabel('Sepal Length')
# plt.ylabel('Sepal Width')
# plt.show()

# scaler = MinMaxScaler()
# iris_minmax = iris_df.copy()
# iris_minmax[['sepal length (cm)', 'sepal width (cm)']] = scaler.fit_transform(iris_df[['sepal length (cm)', 'sepal width (cm)']])
# plt.scatter(iris_minmax['sepal length (cm)'], iris_minmax['sepal width (cm)'], c=iris_minmax['species'])
# plt.title('Min-Max Normalised Dataset')
# plt.xlabel('Sepal Length')
# plt.ylabel('Sepal Width')
# plt.show()

scaler = StandardScaler()
iris_scaled = iris_df.copy()
iris_scaled[['sepal length (cm)', 'sepal width (cm)']] = scaler.fit_transform(iris_df[['sepal length (cm)', 'sepal width (cm)']])
plt.scatter(iris_scaled['sepal length (cm)'], iris_scaled['sepal width (cm)'], c=iris_scaled['species'])
plt.title('Z-Score Scaled Dataset')
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.show()
