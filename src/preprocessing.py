import pandas as pd
import json
import joblib as jb
import numpy as np

class DataPreprocessor:
  def __init__(self,jsonPath):
    """Preprocessing to be done on Bot Iot"""
    with open(jsonPath,"r") as f:
      self.config=json.load(f)
    self.featureList=self.config["features"]
    self.targetCol=self.config["target"]
    self.mappings=self.config["mappings"]
    self.scaler=jb.load(self.config["paths"]["scaler"])
  
  def portCategorizer(self,port):
    """This is changing port values to a group value"""
    """Binning"""
    if port<=0:
      return 0
    elif 1 <= port <= 1023:
      return 1
    elif 1024 <= port <= 49151:
      return 2
    else:
      return 3
  
  def prepareData(self,dataPath):
    """Preparing DataFrame"""
    #handles both parquet and csv
    df=pd.read_parquet(dataPath) if dataPath.endswith('.parquet') else pd.read_csv(dataPath)
    colsToKeep=self.featureList+[self.targetCol]
    df=df[colsToKeep].copy()
    #required mappings
    for col,mapping in self.mappings.items():
      if col in df.columns:
        df[col] = df[col].str.lower().map(mapping).fillna(0).astype('int8')
    #required grouping
    for col in ['sport','dport']:
      df[col]=pd.to_numeric(  df[col],errors='coerce').fillna(-1).astype(np.int64)
      df[col]=df[col].apply(self.portCategorizer)
    #datatype reduction 
    for col in df.select_dtypes(include=['float64']).columns:
      df[col] = df[col].astype(np.float32)
    for col in df.select_dtypes(include=['int64']).columns:
      df[col] = df[col].astype(np.int32)
    return df
  
  def scaleData(self,df):
    """Scaling features from Dataframe"""
    df=df[self.featureList]
    return self.scaler.transform(df.astype(np.float32))
