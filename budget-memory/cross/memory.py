"""Append-only visual memory. Resize once per observation, never rewrite committed turns."""
import base64,hashlib,io,json,time
from PIL import Image
from strategy import MODES

class VisualHistory:
    def __init__(self,mode):
        self.size=MODES[mode].size
        self.tokens=self.size[0]*self.size[1]//1024
        self.past=[]
        self.pending=None
        self.digest=hashlib.sha256()

    def prepare(self,text,paths):
        assert self.pending is None and len(paths)==3
        start=time.monotonic()
        data=[]
        for p in paths:
            with Image.open(p) as image, io.BytesIO() as stream:
                rgb=image.convert("RGB")
                if rgb.width*3!=rgb.height*4:
                    raise ValueError(f"Expected 4:3 views, got {rgb.size}")
                rgb.resize(self.size,Image.Resampling.LANCZOS).save(stream,format="JPEG",quality=90)
                data.append(stream.getvalue())
        mid=time.monotonic()
        parts=[{"type":"image_url","image_url":{"detail":"low","url":"data:image/jpeg;base64,"+base64.b64encode(b).decode("ascii")}} for b in data]
        end=time.monotonic()
        self.pending={"role":"user","content":[{"type":"text","text":text},*parts]}
        step=len(self.past)//2+1
        meta=dict(image_count=3*step,archive_sha256=self.digest.hexdigest(),size=self.size,
                  jpeg_sha256=[hashlib.sha256(b).hexdigest() for b in data],
                  text_sha256=hashlib.sha256(text.encode()).hexdigest(),
                  resize_s=mid-start,base64_s=end-mid)
        return [*self.past,self.pending],meta

    def commit(self,reply):
        assert self.pending is not None
        pair=[self.pending,{"role":"assistant","content":reply}]
        self.past.extend(pair)
        self.digest.update(json.dumps(pair,separators=(",",":")).encode())
        self.pending=None
