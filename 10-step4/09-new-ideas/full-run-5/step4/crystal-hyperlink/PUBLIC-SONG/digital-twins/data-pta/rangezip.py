"""Read selected members of a remote zip via HTTP Range requests (no full download)."""
import io, urllib.request, zipfile
class RangeFile(io.RawIOBase):
    def __init__(self, url):
        self.url = url; self.pos = 0
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": "bytes=0-0"}), timeout=60); self.size = int(r.headers["Content-Range"].split("/")[1])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, off, wh=0):
        self.pos = off if wh == 0 else self.pos + off if wh == 1 else self.size + off; return self.pos
    def readinto(self, b):
        n = len(b)
        if self.pos >= self.size: return 0
        end = min(self.pos + n, self.size) - 1
        data = urllib.request.urlopen(urllib.request.Request(self.url, headers={"Range": "bytes=%d-%d" % (self.pos, end)}), timeout=300).read()
        b[:len(data)] = data; self.pos += len(data); return len(data)
def open_zip(url): return zipfile.ZipFile(io.BufferedReader(RangeFile(url), 1 << 20))
