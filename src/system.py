from preprocessing import DataPreprocessor
from model_engine import ModelEngine
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class BotIotSys:
  def __init__(self,json):
    """simulation of the attack predictor"""
    self.preprocessor=DataPreprocessor(json)
    modelPath=self.preprocessor.config["paths"]["model"]
    self.engine=ModelEngine(modelPath)
    self.X=None
    self.Y=None
    self.ypred=None
  
  def modelPredict(self,dataPath):
    """This fucntion will do the real working and call every related methods"""
    """Predict the value for whole raw dataset"""
    df=self.preprocessor.prepareData(dataPath)
    tar=self.preprocessor.targetCol
    if tar in df.columns:
      self.Y=df[tar]
    self.X=self.preprocessor.scaleData(df)
    self.ypred=self.engine.predict(self.X)
    print("Prediction Complete")

  def fetchReport(self):
    """prints classification report"""
    if self.ypred is None:
      return None
    return classification_report(self.Y,self.ypred)
  
  def visualMatrix(self):
    """outputs graph of confusion matrix"""
    cm = confusion_matrix(self.Y, self.ypred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Normal', 'Attack'], 
                yticklabels=['Normal', 'Attack'])
    plt.title('Bot-IoT Detection Results')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.show()
  
  def modelEvaluator(self):
    pass