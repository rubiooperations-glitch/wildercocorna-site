# Make srcset paths use the same folder prefix as src (fixes tiles copied from shallower pages). Idempotent.
import sys, glob, re
R = sys.argv[1]; n = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    h = o = open(f).read()
    def fix(m):
        tag = m.group(0)
        s = re.search(r'src="((?:\.\./)*)img/', tag)
        if not s or 'srcset="' not in tag: return tag
        pre = s.group(1)
        return re.sub(r'(srcset="|, )(?:\.\./)*img/', lambda x: x.group(1) + pre + 'img/', tag)
    h = re.sub(r'<img [^>]*>', fix, h)
    if h != o: open(f, 'w').write(h); n += 1
print(n, 'files fixed')
