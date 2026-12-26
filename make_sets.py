import json
from pathlib import Path
root=Path('projects/minecraft-secrets')
sets=root/'sets'
def fill(a,b,block): return {'op':'fill','from':a,'to':b,'block':block}
def write(id,theme,palette,ops,sky,mobs,props,camera):
 d={'schemaVersion':'1.0.0','kind':'VoxelSet','id':id,'theme':theme,'mcVersion':'1.21.10','palette':palette,'ops':ops,'sky':sky,'mobs':mobs,'props':props,'characters':[],'cameras':[camera]}
 (sets/f'{id}.voxel.json').write_text(json.dumps(d,indent=2)+'\n')
hero=lambda at:[{'id':'hero','mob':'player','variant':'wide/steve','at':at,'facing':0,'action':'idle'}]
forest={'d':'dirt','g':'grass_block','l':'oak_log','lv':'oak_leaves'}
trees=[fill([-14,0,5],[-14,8,5],'l'),fill([-18,6,2],[-10,10,8],'lv'),fill([14,0,6],[14,9,6],'l'),fill([10,7,3],[18,11,9],'lv'),fill([-18,0,18],[-18,8,18],'l'),fill([-22,6,14],[-14,10,22],'lv'),fill([18,0,17],[18,8,17],'l'),fill([14,6,13],[22,10,21],'lv')]
pal=dict(forest)
pal.update({'cat':'spruce_planks'})
ops=[fill([-32,-3,-32],[32,-2,32],'d'),fill([-32,-1,-32],[32,-1,32],'g')]+trees
m=hero([0,0,-7])+[{'id':'creeper','mob':'creeper','at':[2,0,2],'facing':180,'action':'idle'},{'id':'cat','mob':'cat','at':[-2,0,5],'facing':0,'action':'idle'}]
write('cat-territory','forest',pal,ops,{'preset':'day','fogNear':15,'fogFar':55},m,[],{'id':'cat-clearing','position':[0,4,-15],'lookAt':[0,1.4,0],'fov':48})
pal={'d':'dirt','g':'grass_block','h':'honey_block','l':'oak_log','lv':'oak_leaves'}
ops=[fill([-32,-3,-32],[32,-2,32],'d'),fill([-32,-1,-32],[32,-1,32],'g'),fill([-2,0,1],[2,14,3],'h')]+trees[:4]
write('honey-tower','forest',pal,ops,{'preset':'day','fogNear':18,'fogFar':70},hero([4,0,0]),[],{'id':'honey-slide','position':[7,8,-15],'lookAt':[0,6,0],'fov':50})
pal={'n':'netherrack','s':'soul_sand','l':'lava','b':'basalt','q':'quartz_block'}
ops=[fill([-32,-3,-32],[32,-2,32],'n'),fill([-32,-1,-32],[32,-1,32],'n'),fill([-8,-1,2],[-3,-1,16],'l'),fill([12,-1,4],[18,-1,16],'l'),fill([-16,0,8],[-16,10,8],'b'),fill([16,0,18],[16,12,18],'b'),fill([-19,8,5],[-13,11,11],'b'),fill([13,9,15],[19,13,21],'b')]
write('nether','nether',pal,ops,{'preset':'nether','fogNear':5,'fogFar':35},hero([0,0,-5]),[{'id':'nether-bed','item':'red_bed','at':[0,0,2],'facing':0}],{'id':'nether-bed-wide','position':[0,5,-18],'lookAt':[0,1,1],'fov':48})
# map shot environments; preserve cameras 01-03 exactly
p=sets/'anchors.json'; a=json.loads(p.read_text()); a['shotSets'].update({'04':'cat-territory','05':'honey-tower','06':'nether','07':'plains'}); a['cameras'].update({'cat-clearing':{'pos':[0,4,-15],'look':[0,1.4,0],'fov':48},'honey-slide':{'pos':[7,8,-15],'look':[0,6,0],'fov':50},'nether-bed-wide':{'pos':[0,5,-18],'look':[0,1,1],'fov':48},'outro-medium':{'pos':[0,4,-15],'look':[0,1.5,-6],'fov':45}}); p.write_text(json.dumps(a,indent=2)+'\n')
p=root/'anim/autokey.json'; d=json.loads(p.read_text()); d['shots']['04'].update({'set':'cat-territory','cam':{'from':'cat-clearing','move':'push'}}); d['shots']['05'].update({'set':'honey-tower','cam':{'from':'honey-slide','move':'drift'}}); d['shots']['06'].update({'set':'nether','cam':{'from':'nether-bed-wide','move':'push'}}); d['shots']['07'].update({'set':'plains','cam':{'from':'outro-medium','move':'drift'}}); p.write_text(json.dumps(d,indent=2)+'\n')
