import sys,collections; sys.path.insert(0,'.')
import audit_words as A
M,n=A.all_messages(); print('messages',len(M),'supp',n, 'first',M[0]['id'],M[0]['date'][:30],'last',M[-1]['id'],M[-1]['date'][:30])
mp=A.cited_map(); print('ids cited',len(mp))
cites={k:sum(v.values()) for k,v in mp.items()}
C=collections.Counter(A.classify(m,cites)[0].split(' (')[0].split(' —')[0] for m in M); print(C)
# line 512 check
print('512 blank in TEXT:', A.RAW[511]=='')
