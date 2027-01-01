cd "$(dirname "$0")"
while kill -0 3088951 2>/dev/null; do sleep 3; done
while kill -0 3087584 2>/dev/null; do sleep 3; done
/workspace/ocrvenv/bin/python detect.py MOT17-11-FRCNN MOT17-13-FRCNN
