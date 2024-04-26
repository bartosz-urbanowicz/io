import pandas as pd
from sklearn import tree
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("diabetes.csv")
(train_set, test_set) = train_test_split(df.values, train_size=0.7, random_state=288486)
train_inputs = train_set[:, 0:8]
train_classes = train_set[:, 8]
test_inputs = test_set[:, 0:8]
test_classes = test_set[:, 8]

scaler = StandardScaler()

train_inputs = scaler.fit_transform(train_inputs)
test_inputs = scaler.transform(test_inputs)

tree1 = tree.DecisionTreeClassifier()
tree1.fit(train_inputs, train_classes)
print("decision tree:", tree1.score(test_inputs, test_classes))

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(train_inputs, train_classes)
print("knn:", knn.score(test_inputs, test_classes))

gnb = GaussianNB()
gnb.fit(train_inputs, train_classes)
print("gnb:", gnb.score(test_inputs, test_classes))

# mlp1 = MLPClassifier(hidden_layer_sizes=(6, 3), max_iter=500)
# mlp1 = MLPClassifier(hidden_layer_sizes=(6, 3), max_iter=500, activation='logistic')
mlp1 = MLPClassifier(hidden_layer_sizes=(6, 3), max_iter=500, activation='logistic')
mlp1.fit(train_inputs, train_classes)
predictions = mlp1.predict(test_inputs)
print("mlp:", accuracy_score(predictions, test_classes))
conf_matrix = confusion_matrix(test_classes, predictions)

#mlp radzi sobie najlepiej

plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['No Diabetes', 'Diabetes'], yticklabels=['No Diabetes', 'Diabetes'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

# gorsze dla wykrywania cukrzycy są błędy FN, których jest więcej