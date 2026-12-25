"""Runs everything once and saves results.txt: python all.py"""
import sim_grow as s
for n in('towel','fence','wall','double'):s.run(n,1000000,60000)
s.runaway()
