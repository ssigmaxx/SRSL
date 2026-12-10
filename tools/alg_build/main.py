import sys,importlib
import doc
mods=sys.argv[1:] or ['a_seq']
for m in mods:
    importlib.import_module(m).run()
open('out.md','w',encoding='utf8').write('\n'.join(doc.OUT))
print(len('\n'.join(doc.OUT)))
