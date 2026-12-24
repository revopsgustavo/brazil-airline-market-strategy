import {execFileSync} from 'node:child_process'
import {Presentation,PresentationFile} from '@oai/artifact-tool'
import fs from 'node:fs/promises'
import path from 'node:path'
const p=Presentation.create({slideSize:{width:1280,height:720}})
const rows=JSON.parse(await fs.readFile('raw/story.json'))
const face="Liberation Sans",fontPolicy={basis:"design",families:[face]}
for(const [i,[sec,title,key,body,src,chart,questions]] of rows.entries()){
 let s=p.slides.add(),dark=i===0||i===8,fg=dark?'#FFFFFF':'#102E43',accent=dark?'#82E4CD':'#007463'
 s.background.fill=dark?'#102E43':'#FAFBF8'
 function txt(name,text,left,top,width,height,size,bold=false,color=fg){
 const a=s.shapes.add({name,geometry:'textbox',position:{left,top,width,height},fill:'none',line:{fill:'none',width:0,style:'solid'}})
 a.text=text;a.text.style={typeface:face,fontSize:size+'pt',bold,color,verticalAlignment:'top',insets:{left:0,right:0,top:0,bottom:0},wrap:'square'}
 }
 txt('Tema',sec,66,42,1150,36,14,true,accent)
 txt('Título',title,66,103,1160,125,i?32:37,true)
 txt('Destaque',key,66,244,1150,64,26,true,accent)
 txt('Análise',body,66,328,chart?535:1100,286,chart?17:20)
 if(chart){
 txt('Unidade',chart[0],632,294,600,42,17,true)
 let style={typeface:face,fontSize:'17pt',color:fg}
 s.charts.add(i===6?'line':'bar',{position:{left:632,top:340,width:585,height:282},categories:chart[2],series:[{name:chart[0],values:chart[1],fill:accent,...(i===6?{line:{fill:accent,width:4,style:'solid'}}:{})}],hasLegend:false,barOptions:{direction:'column'},dataLabels:{showValue:true,position:i===6?'top':'outEnd',textStyle:style},xAxis:{textStyle:style},yAxis:{textStyle:style,majorGridlines:{style:'solid',fill:'#D9E3E6',width:1}}})
 }
 txt('Fonte','Gustavo Lazzarotto   /   Projeto independente     •     '+src,66,645,1110,63,16)
 txt('Página',String(i+1).padStart(2,'0'),1186,654,60,40,12,true,accent)
 s.speakerNotes.text=src+' | ANAC e BCB (SGS 433). Ver manifest.json e fontes.md.\n'+questions
}
await(await PresentationFile.exportPptx(p)).save('raw/draft.pptx')
execFileSync('python',['fonts.py'])
const dir=process.env.HOME+'/.codex/skills/builtins/presentations/container_tools'
if(process.env.CODEX_PRIMARY_RUNTIME_PYTHON){
 const {finalizePresentation}=await import(dir+'/artifact_tool_utils.mjs')
 await finalizePresentation({workspaceDir:process.cwd(),candidatePath:path.resolve('raw/font.pptx'),finalPath:path.resolve('raw/final/valid.pptx'),pythonExecutable:process.env.CODEX_PRIMARY_RUNTIME_PYTHON,integrityValidatorPath:dir+'/inspect_presentation_package_integrity.py',layoutValidatorPath:dir+'/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[4,5,7],fontPolicy,verifyArtifactToolImport:true,receiptPath:path.resolve('raw/receipt.json')})
}else await fs.copyFile('raw/font.pptx','raw/final/valid.pptx')
