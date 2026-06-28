import argparse
# import os
# import sys
import torch
# import torch.nn as nn



#class 


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_arguments("--device", "-d", type=string, help="Select teh device we are running the model on, i.e CPU, or gpu device etc.")
    args = parser.parse_args()
    

 
    if torch.cuda.is_available():
        print("Available...")
    else:
        print("Unavailable...")




    pass
