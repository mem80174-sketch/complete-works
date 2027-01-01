import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench3_gsm as g
idx = g.train_idx(48)
r = g.run('full', 'train', idx, 128, save_tokens=True, label='train-gen')
json.dump(dict(idx=idx, tokens=r['tokens'], acc=r['acc']), open(os.path.join(g.rc.DATA, 'GSM-TRAIN-GENS.json'), 'w')); os.chmod(os.path.join(g.rc.DATA, 'GSM-TRAIN-GENS.json'), 0o600)
print('done', r['acc'], r['gen_tokens'])
