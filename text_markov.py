#!/usr/bin/env python3
"""Markov chain text generator — zero deps."""
import random
from collections import defaultdict

class MarkovChain:
    def __init__(self, order=2):
        self.order=order; self.chain=defaultdict(list)
    def train(self, text):
        words=text.split()
        for i in range(len(words)-self.order):
            key=tuple(words[i:i+self.order])
            self.chain[key].append(words[i+self.order])
    def generate(self, length=50, seed=None):
        if seed is not None: random.seed(seed)
        key=random.choice(list(self.chain.keys()))
        words=list(key)
        for _ in range(length-self.order):
            key=tuple(words[-self.order:])
            if key not in self.chain: break
            words.append(random.choice(self.chain[key]))
        return ' '.join(words)

def test():
    mc=MarkovChain(2)
    text="the cat sat on the mat the cat ate the rat the dog chased the cat"
    mc.train(text)
    assert len(mc.chain)>0
    gen=mc.generate(20, seed=42)
    assert len(gen.split())>=2
    print(f"Generated: {gen}"); print("All tests passed!")
if __name__=="__main__": test()
