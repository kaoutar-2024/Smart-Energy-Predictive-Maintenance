from PIL import Image, ImageDraw
from pathlib import Path
import math
from live_detection import assess
frames=[]
history=[]
for tick in range(100,135):
    expected=150+60*math.sin(tick/30)
    power=expected*(.45 if tick%120>=105 else 1)
    baseline,residual,alarm=assess("solar-01",power,tick)
    history.append(power)
    im=Image.new("RGB",(720,360),"#f1f5f9")
    d=ImageDraw.Draw(im)
    d.text((25,25),"SOLAR TELEMETRY | Synthetic detector demonstration",fill="#172554")
    d.text((25,65),f"Power: {power:.1f} W   Expected: {baseline:.1f} W",fill="#172554")
    d.text((25,95),"ANOMALY" if alarm else "NORMAL",fill="#b91c1c" if alarm else "#15803d")
    d.line((30,140,30,310,690,310),fill="#64748b",width=2)
    points=[(30+i*18,310-v*.7) for i,v in enumerate(history)]
    if len(points)>1: d.line(points,fill="#0f766e",width=3)
    d.text((25,335),"Synthetic inputs evaluated by live_detection.py",fill="#475569")
    frames.append(im)
Path("results").mkdir(exist_ok=True)
frames[0].save("results/demo.gif",save_all=True,append_images=frames[1:],duration=250,loop=0)
