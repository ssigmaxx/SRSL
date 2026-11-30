import subprocess,sys
S='/tmp/claude-0/-home-user-SRSL/091bdeb7-aa1d-5cef-8636-8e52baa628af/scratchpad/'
body=subprocess.run(['pandoc',S+'guide.md','-f','gfm','-t','html5'],capture_output=True,text=True).stdout
# drop the in-file TOC-less first title kept; remove the study-guide h1 title? keep.
sh=open(S+'ia/shell.html').read()
js=''.join(open(S+'ia/'+f).read()+'\n' for f in ['core.js','labs.js','study.js'])
out=sh.replace('/*CSS*/',open(S+'ia/app.css').read()).replace('/*GUIDE*/',body).replace('/*JS*/',js.replace('</script>','<\\/script>'))
open('/home/user/SRSL/SRSL_STUDY_GUIDE_INTERACTIVE.html','w').write(out);print(len(out))
