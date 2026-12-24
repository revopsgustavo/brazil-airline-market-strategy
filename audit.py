from pathlib import Path
import hashlib,json,zipfile,fitz,re
from PIL import Image
Path('raw').mkdir(exist_ok=True)
p=Path('malha.pptx')
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 assert len([f for f in z.namelist() if f.endswith('.xlsx')])==3
 assert len([f for f in z.namelist() if f.startswith('ppt/notesSlides/notesSlide') and f.endswith('.xml')])==11
im=Image.new('RGB',(960,1620),'white')
for file,n in [('malha.pdf',11),('resumo.pdf',1)]:
 with fitz.open(file) as d:
  assert len(d)==n
  for i,page in enumerate(d):
   assert 'gustavo lazzarotto' in page.get_text().lower()
   assert all(page.rect.contains(fitz.Rect(*b[:4])) for b in page.get_text('blocks'))
   pix=page.get_pixmap(matrix=fitz.Matrix(.5,.5))
   if n==11:im.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%2*480,i//2*270))
   else:page.get_pixmap(matrix=fitz.Matrix(.8,.8)).save('raw/resumo.png')
  print(file,n,'páginas renderizadas')
im.save('raw/contact.png')
i=Image.open('dashboard.png');i.thumbnail((660,880));i.save('raw/dash.png')
for f in Path('.').glob('*.md'):
 for url in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if not url.startswith(('http:','https:','#')):assert (f.parent/url).exists(),(f,url)
print('Links locais OK')
