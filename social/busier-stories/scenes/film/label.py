from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
W,H=1000,1050
def make():
    im=Image.new('RGB',(W,H),(24,58,140)); d=ImageDraw.Draw(im)
    cx,cy=W/2,H*0.50
    for i in range(24):
        a0=i*math.pi/12; a1=a0+math.pi/24
        if i%1==0:
            d.polygon([(cx,cy),(cx+1600*math.cos(a0),cy+1600*math.sin(a0)),(cx+1600*math.cos(a1),cy+1600*math.sin(a1))],fill=(40,86,178))
    # red top band with stars
    d.rectangle([0,0,W,150],fill=(200,38,44)); d.rectangle([0,150,W,166],fill=(255,255,255))
    def star(x,y,r,fill):
        pts=[]
        for k in range(10):
            rr=r if k%2==0 else r*0.42; a=-math.pi/2+k*math.pi/5; pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
        d.polygon(pts,fill=fill)
    for k in range(5): star(140+k*180,76,44,(255,255,255))
    osw='oswald-latin-700-normal.ttf'
    f1=ImageFont.truetype(osw,250); f2=ImageFont.truetype(osw,280)
    def text_c(t,y,f,fill,sh=(12,30,84),off=10,dx=0):
        w=d.textlength(t,font=f); x=(W-w)/2+dx
        d.text((x+off,y+off),t,font=f,fill=sh); d.text((x,y),t,font=f,fill=fill); return x,w
    text_c('OBAMA',150,f1,(255,255,255))
    text_c("O's",400,f2,(255,210,63),dx=-40)
    # bowl
    bx,by=cx-190,925
    d.chord([bx-235,by-215,bx+235,by+185],0,180,fill=(236,236,240))
    d.chord([bx-235,by-215,bx+235,by+185],18,162,fill=(200,38,44))
    d.chord([bx-235,by-255,bx+235,by+145],0,180,fill=(250,250,250))
    d.ellipse([bx-235,by-100,bx+235,by+30],fill=(250,250,250))
    d.ellipse([bx-212,by-86,bx+212,by+16],fill=(244,236,214))
    import random; r=random.Random(7)
    for k in range(30):
        a=r.uniform(0,2*math.pi); q=r.uniform(0,1)**.5; x=bx+170*q*math.cos(a); y=by-36+34*q*math.sin(a)
        d.ellipse([x-30,y-16,x+30,y+16],outline=(206,140,52),width=11)
    # price sticker
    sx,sy,sr=W-235,H-205,140
    pts=[]
    for k in range(32):
        rr=sr if k%2==0 else sr*0.86; a=k*math.pi/16; pts.append((sx+rr*math.cos(a),sy+rr*math.sin(a)))
    d.polygon([(x+8,y+10) for x,y in pts],fill=(12,30,84)); d.polygon(pts,fill=(226,40,46))
    f3=ImageFont.truetype(osw,158); t='$40'; w=d.textlength(t,font=f3)
    lay=Image.new('RGBA',(int(w)+40,260),(0,0,0,0)); ImageDraw.Draw(lay).text((20,0),t,font=f3,fill=(255,255,255,255))
    lay=lay.rotate(10,expand=True,resample=Image.BICUBIC); im.paste(lay,(int(sx-lay.width/2),int(sy-lay.height/2)-8),lay)
    return im
if __name__=='__main__': make().save('label.png')
