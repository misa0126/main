"""宗教の食タブー(投稿済み)のサムネ。PYTHONPATH=. python scripts/shukyo_shoku_tabu_6_thumb.py <出力> <素材>
素材: nikuya=ピーテル・アールツェン「聖家族の施しのある肉屋の店先」(1551年)
絵の意味: 豚と牛の頭など、宗教で禁じられることのある食べ物が1枚に並ぶ。字の上に豚の頭、下に牛の頭が見える"""
import numpy as np
from scripts.thumb_daichou_4 import put,kurasa,fin,op,O,t,kata
from scripts.thumb_toukou2_5 import koku
def nikuya(z=.80,cx=815,cy=990,x=640,y=590):
    b=put(op('nikuya').convert('RGB'),z,cx,cy,x,y)
    return koku(b,1.35,1.)*np.array((1.06,.96,.84))*kurasa(.75)      # 元の絵の自然な色のまま
if __name__=='__main__': kata.build([('禁じられた食べ物',t.ichigyou(fin(nikuya()),'禁じられた食べ物'))],O,'nikuya')
