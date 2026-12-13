from CNN_Function import CNN
import pandas as pd
import numpy as np
import os
from dotenv import load_dotenv , dotenv_values
load_dotenv()

def main () :

   df_data_1 = pd.read_csv(os.getenv("df_data_1"))
   df_data_2 = pd.read_csv(os.getenv("df_data_2"))
   kernel = [1,2,1]
   print(df_data_1.head())
   print(df_data_2.head())

if __name__ == "__main__" :
    main() ;
