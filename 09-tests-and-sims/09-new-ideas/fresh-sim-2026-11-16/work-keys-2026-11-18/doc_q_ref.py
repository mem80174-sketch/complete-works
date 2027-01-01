import sys
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-redo-2026-11-18"); sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-keys-2026-11-18")
def keep():
    import doc_q, doc_fold
    return list(doc_fold.NEWQ)+[x for x in doc_q.NEW if x[0] in ("22","23","24","25","26","27","28","33","34")][:0]
