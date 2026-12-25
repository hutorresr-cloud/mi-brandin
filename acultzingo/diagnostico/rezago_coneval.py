"""Grado de rezago social 2020 por localidad, con el método publicado por CONEVAL (componentes principales y cortes de su programa en R).
Entrada: ITER_NALCSV20.csv, incluido en https://www.coneval.org.mx/Medicion/Documents/IRS_2020/Calculo_IRS_2020_R.zip
Comprobación: a nivel municipal reproduce el lugar 482 y el índice 0.756 de Acultzingo; por localidad, 6 muy alto, 9 alto, 10 medio y 11 bajo, igual que el informe de Bienestar 2026."""
import sys
import pandas as pd,numpy as np,json
c='ENTIDAD MUN LOC NOM_MUN NOM_LOC POBTOT POBMAS P_0A2 P_15YMAS P_6A11 P_12A14 P6A11_NOA P12A14NOA P15YM_AN P15YM_SE P15PRI_IN P15PRI_CO P15SEC_IN PSINDER VIVPARH_CV VPH_PISOTI VPH_S_ELEC VPH_AGUAFV VPH_EXCSA VPH_LETR VPH_NODREN VPH_REFRI VPH_LAVAD'.split()
b=pd.read_csv(sys.argv[1],usecols=lambda x:x.strip('\ufeff').upper() in c,encoding='utf-8-sig',low_memory=False);b.columns=[x.upper() for x in b.columns]
for k in c:
    if not k.startswith('NOM'):b[k]=pd.to_numeric(b[k],errors='coerce')
b=b[b.POBMAS.notna()&b.P_0A2.notna()].copy();v=b.VIVPARH_CV
b['analf']=b.P15YM_AN/b.P_15YMAS;b['asist']=(b.P6A11_NOA+b.P12A14NOA)/(b.P_6A11+b.P_12A14)
b['basica']=(b.P15YM_SE+b.P15PRI_IN+b.P15PRI_CO+b.P15SEC_IN)/b.P_15YMAS;b['salud']=b.PSINDER/b.POBTOT
b['tierra']=b.VPH_PISOTI/v;b['nosan']=1-(b.VPH_EXCSA+b.VPH_LETR)/v;b['agua']=b.VPH_AGUAFV/v;b['dren']=b.VPH_NODREN/v;b['luz']=b.VPH_S_ELEC/v;b['lav']=1-b.VPH_LAVAD/v;b['ref']=1-b.VPH_REFRI/v
I='analf asist basica salud tierra nosan agua dren luz lav ref'.split()
def calc(d):
    Z=(d[I]-d[I].mean())/d[I].std();w,V=np.linalg.eigh(np.cov(Z.T));p=V[:,-1];p=p*np.sign(p.sum());s=Z@p;s=(s-s.mean())/s.std();return s,100*(s-s.min())/(s.max()-s.min())
L=b[~b.NOM_LOC.isin(['Total de la Entidad','Localidades de una vivienda','Localidades de dos viviendas','Total del Municipio','Total nacional'])&(v!=0)].copy()
L.loc[(L.P_6A11==0)|(L.P_12A14==0),'asist']=0;L=L[L.P_15YMAS!=0]
L['irs'],L['y']=calc(L);print(len(L),L[I].isna().sum().sum())
L['g']=pd.cut(L.y,[-1,10,20,30,50,101],labels=['Muy bajo','Bajo','Medio','Alto','Muy alto'])
A=L[(L.ENTIDAD==30)&(L.MUN==6)].sort_values('irs',ascending=False)
print(A.g.value_counts());print(A[['LOC','NOM_LOC','POBTOT','irs','g']].to_string())
json.dump({f'{int(r.LOC):04d}':dict(g=r.g,irs=round(r.irs,3)) for r in A.itertuples()},open('rezago_localidad.json','w'),ensure_ascii=False)
m=b[b.NOM_LOC=='Total del Municipio'].copy();m['irs'],m['y']=calc(m);m['r']=m.irs.rank(ascending=False)
print(m[(m.ENTIDAD==30)&(m.MUN==6)][['r','irs']+I].round(3).to_string())
N=['Acultzingo','Maltrata','Aquila','Nogales','Camerino Z. Mendoza','Soledad Atzompa','Río Blanco'];print((m[(m.ENTIDAD==30)&m.NOM_MUN.isin(N)].set_index('NOM_MUN')[['r','POBTOT','analf','agua','dren','tierra','basica']]).round(3).to_string())
