import re, html
def load(p):
    t=open(p,encoding='utf-8-sig').read()
    d={}
    for g,x in re.findall(r'<Text>\s*<GUID>(\d+)</GUID>\s*<Text>(.*?)</Text>\s*</Text>',t,re.S):
        d[int(g)]=x
    return d
