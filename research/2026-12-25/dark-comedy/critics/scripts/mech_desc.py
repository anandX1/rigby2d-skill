"""Print stored descriptions: python -X utf8 mech_desc.py <max letters> <part of key> ..."""
import json,os,sys
D=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/mech_desc.json',encoding='utf8'))
for a in sys.argv[2:]:
    for k in D:
        if a in k:print('###',k,'\n',D[k][:int(sys.argv[1])],'\n')
