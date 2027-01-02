import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor as TP
UA=['-A','Mozilla/5.0','-s','--retry','3']
def get(u,o):
    os.makedirs(os.path.dirname(o),exist_ok=True)
    if not os.path.exists(o) or os.path.getsize(o)==0: subprocess.run(['curl',*UA,'-o',o,u])
def files(a): return json.loads(subprocess.run(['curl',*UA,'https://api.polyhaven.com/files/'+a],capture_output=True).stdout)
def model(a,res='1k'):
    try:
        g=files(a)['gltf'][res]['gltf'];get(g['url'],f'ph/m/{a}/{a}.gltf')
        for k,v in g['include'].items(): get(v['url'],f'ph/m/{a}/{k}')
        return a,round((g['size']+sum(v['size'] for v in g['include'].values()))/1e6,1)
    except Exception as e: return a,repr(e)
def tex(a):
    f=files(a);r=[]
    for k in ('Diffuse','Rough','nor_gl'):
        if k in f: get(f[k]['2k']['jpg']['url'],f'ph/t/{a}/{k}.jpg');r.append(k)
    return a,r
def hdr(a): get(files(a)['hdri']['4k']['hdr']['url'],f'ph/h/{a}.hdr');return a,os.path.getsize(f'ph/h/{a}.hdr')
M='sofa_02 sofa_03 modern_arm_chair_01 mid_century_lounge_chair modern_coffee_table_01 marble_bust_01 horse_statue_01 bronze_whale_statue potted_plant_01 potted_plant_02 pachira_aquatica_01 ceramic_vase_01 ceramic_vase_02 ceramic_vase_03 brass_vase_01 brass_vase_03 decorative_book_set_01 throw_pillows_01 shrub_03 shrub_02 shrub_04 island_tree_01 island_tree_02 tree_small_02 jacaranda_tree side_table_01 brass_candleholders outdoor_table_chair_set_01'.split()
T='black_walnut_veneer_01 white_stucco white_plaster_02 precast_stone_paving rectangular_paving leafy_grass grass_ground wool_boucle velour_velvet travertine smoked_walnut_veneer'.split()
with TP(12) as p:
    fs=[p.submit(model,a) for a in M]+[p.submit(tex,a) for a in T if a!='travertine']+[p.submit(hdr,a) for a in('qwantani_dusk_2_puresky','qwantani_dusk_1_puresky','belfast_sunset_puresky')]
    for f in fs:
        try:print(*f.result())
        except Exception as e:print('ERR',repr(e))
