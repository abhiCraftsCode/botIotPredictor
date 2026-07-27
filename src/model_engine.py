import joblib as jb

class ModelEngine:
  def __init__(self,path):
    """Model to be used"""
    self.model=jb.load(path)
  
  def predict(self,x):
    """Predicts values for given x dataset"""
    """Assuming dataset is preprocessed and scaled"""
    return self.model.predict(x)

  def predictProba(self,x):
    """Prediction Probability"""
    return self.model.predict_proba(x)