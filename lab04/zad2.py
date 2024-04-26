import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("iris1.csv")
(train_set, test_set) = train_test_split(df.values, train_size=0.7, random_state=288486)
train_inputs = train_set[:, 0:4]
train_classes = train_set[:, 4]
test_inputs = test_set[:, 0:4]
test_classes = test_set[:, 4]

scaler = StandardScaler()

train_inputs = scaler.fit_transform(train_inputs)
test_inputs = scaler.transform(test_inputs)

for sizes in [(2), (3), (3, 3)]:
    mlp = MLPClassifier(hidden_layer_sizes=sizes, max_iter=3000)
    mlp.fit(train_inputs, train_classes)
    predictions = mlp.predict(test_inputs)
    print(accuracy_score(predictions, test_classes))

# statystycznie najlepiej radzi sobie model 3