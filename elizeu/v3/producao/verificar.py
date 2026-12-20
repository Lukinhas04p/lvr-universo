from pathlib import Path
import json,csv,subprocess,wave
root=Path(__file__).resolve().parents[1]
def check(ok,reason):
 if not ok:raise RuntimeError(reason)
def test(path,nb,w,h,audio):
 f=root/'video'/path
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 v=info[0];check((int(v['nb_frames']),v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['avg_frame_rate'])==(nb,w,h,'h264','yuv420p','24/1'),path)
 if audio:check(info[1]['codec_name']=='aac' and abs(float(info[1]['duration'])-nb/24)<.05,'audio')
 subprocess.run(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(f),'-f','null','-'],check=True)
 print(path,nb,'quadros')
test('Elizeu_Tres_Batidas_Horizontal.mp4',504,1280,720,True)
test('Elizeu_Tres_Batidas_Vertical.mp4',504,720,1280,True)
test('Elizeu_Movimentos_v3.mp4',1308,1280,720,False)
def intervalos(a,n):check([i for j in a for i in range(int(j['inicio']),int(j['fim'])+1)]==list(range(1,n+1)),'sobreposição ou lacuna')
intervalos(csv.DictReader((root/'producao/teaser.csv').open(encoding='utf-8'),delimiter=';'),504)
intervalos(json.loads((root/'estudo/planos.json').read_text(encoding='utf-8')),1308)
p=json.loads((root/'estudo/pontos.json').read_text());check(len(p)==1308 and all(len(q)==15 for q in p),'articulações')
for name in ['Trilha','Efeitos','Ambiente']:
 with wave.open(str(root/'som'/(name+'.wav'))) as f:check(f.getnframes()==21*48000 and f.getnchannels()==2,name)
for item in json.loads((root/'estudo/apoios.json').read_text()).values():
 check(item['desvio_maximo_horizontal_mm']<.1 and max(map(abs,item['folga_sola_mm']))<.1,'apoios')
print('Três vídeos, 16 trechos de estudo, 8 planos, 3 faixas, dados de pose e apoios conferidos.')
