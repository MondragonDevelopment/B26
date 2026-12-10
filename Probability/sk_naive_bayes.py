import numpy as np
from sklearn.naive_bayes import BernoulliNB


if __name__ == "__main__":
    X_1 = [1, 0, 1, 0, 1]
    X_2 = [1, 1, 0, 0, 1]

    X = np.array([X_1, X_2]).T
    Y = np.array([0, 1, 0, 1, 1])
    # print(X.shape)

    clf = BernoulliNB()
    clf.fit(X, Y)

    x = np.array([1, 1])
    # print(x.shape)
    print(clf.predict([x]), clf.predict_proba([x]))
