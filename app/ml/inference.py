def predict_sample(model, df_row):
    prob = model.predict_proba(df_row)[:,1][0]
    pred = (prob > 0.5)
    return pred, prob
