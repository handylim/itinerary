# -*- coding: utf-8 -*-
import ast
p='tourguide.py'; t=open(p,encoding='utf-8').read()
def rep(old,new):
    global t
    assert t.count(old)==1,(old[:50],t.count(old)); t=t.replace(old,new)
rep("5 km of passages with more than a million stalactites, 890 m of them open to walk.", "5 km of passages with more than a million stalactites; 890 m of them can be walked.")
rep("and a garden built with the stones of a Chinese city.", "and a garden built with materials from a Chinese city.")
rep("('Five days in June.', 'The hospital was dissolved on 18 June 1945; within days about a hundred of them were dead.', 'N5:D8'),",
    "('After 18 June 1945.', 'The hospital was dissolved that day; within a few days more than a hundred of them were dead.', 'N5:D8'),")
rep("arayachi is unglazed, for jars and shisa.", "arayachi is unglazed, for the big jars.")
rep("joins fire from Hiroshima, Nagasaki and the islet where US troops first landed.", "joins fire from Hiroshima, Nagasaki and the island of Akajima, where US forces first landed.")
rep("('A manta born here.', 'A manta ray born in the tank was the first to grow up in captivity, adult in about five years.', 'N3:A16'),",
    "('A manta born here.', 'A manta ray born in the tank in 2008 grew up there, adult in about five years: a first in captivity.', 'N3:A16'),")
ast.parse(t); open(p,'w',encoding='utf-8').write(t); print('tour wording fixed')
