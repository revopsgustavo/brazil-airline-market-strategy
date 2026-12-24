import zipfile as z,io
def fix(src,dest):
 with z.ZipFile(src) as x,z.ZipFile(dest,'w',z.ZIP_DEFLATED) as y:
  for file in x.namelist():
   b=x.read(file)
   if file.endswith('.xlsx'):
    o=io.BytesIO();fix(io.BytesIO(b),o);b=o.getvalue()
   if file=='xl/styles.xml':b=b.replace(b'<x:font />',b'<x:font><x:name val="Liberation Sans"/><x:sz val="11"/></x:font>').replace(b'<x:xf />',b'<x:xf fontId="0" applyFont="1" />')
   y.writestr(file,b)
fix('raw/draft.pptx','raw/font.pptx')
