from functools import cmp_to_key

def compare_by_length(a,b):
    return len(a)-len(b)
words=["elephant","cat","tiger","ant"]
h=sorted(words,key=cmp_to_key(compare_by_length))
print(h)