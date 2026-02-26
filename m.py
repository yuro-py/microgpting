# CHAPTER 1 : SETUP(IMPORTING AND DATASET)
import math
import os
import random

random.seed(42)

if not os.path.exists('input.txt'):
    import urllib.request
    names_url = 'https://raw.githubusercontent.com/karpathy/makemore/988aa59/names.txt'
    urllib.request.urlretrieve(names_url, 'input.txt')

docs = [line.strip() for line in open('input.txt') if line.strip()]
random.shuffle(docs)
print(f"num docs : {len(docs)}")

# CHAPTER 2 : TOKENIZER(STRING -> NUMBERS)
uchars = sorted(set(''.join(docs)))
BOS = len(uchars) # special "beginning of sequence" token
vocab_size = BOS + 1
print(f"vocab size = {vocab_size}")

# CHAPTER 3 : AUTOGRAD -> HEART OF DEEP LEARNING
