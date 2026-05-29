from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

def train_model(df, cfg):

    X = df.drop("Survived", axis=1)
    y = df["Survived"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=cfg.data.test_size,
        random_state=cfg.data.random_state
    )

    if cfg.model.type == "random_forest":
        model = RandomForestClassifier(
            n_estimators=cfg.model.n_estimators,
            max_depth=cfg.model.max_depth,
            random_state=cfg.data.random_state
        )

    elif cfg.model.type == "logistic_regression":
        model = LogisticRegression(
            C=cfg.model.C,
            max_iter=cfg.model.max_iter
        )

    model.fit(X_train, y_train)
    return model