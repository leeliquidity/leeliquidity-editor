#!/usr/bin/env python3
"""Hide private parts of a screenshot for good: the detail is destroyed, not just softened.
  blur.py in.png out.png --box 120,80,420,120 --box 40,60,110,130 [--crop x0,y0,x1,y1]
A box is left,top,right,bottom in the ORIGINAL image's pixels. Open the result and zoom in before using it."""
import argparse, sys
import cv2

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('src')
ap.add_argument('out')
ap.add_argument('--box', action='append', default=[])
ap.add_argument('--crop')
a = ap.parse_args()
im = cv2.imread(a.src)
if im is None:
    sys.exit('Cannot read ' + a.src)
H, W = im.shape[:2]


def box(s):
    x0, y0, x1, y1 = [int(float(v)) for v in s.split(',')]
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if x1 - x0 < 4 or y1 - y0 < 4:
        sys.exit(f'Box {s} is outside the image ({W}x{H}) or too small')
    return x0, y0, x1, y1


for s in a.box:
    x0, y0, x1, y1 = box(s)
    r = im[y0:y1, x0:x1]
    h, w = r.shape[:2]
    small = cv2.resize(r, (max(2, min(7, round(w / h * 2))), 2), interpolation=cv2.INTER_AREA)
    im[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 5)
if a.crop:
    x0, y0, x1, y1 = box(a.crop)
    im = im[y0:y1, x0:x1]
cv2.imwrite(a.out, im)
print(a.out, im.shape[1], 'x', im.shape[0], len(a.box), 'areas hidden')
