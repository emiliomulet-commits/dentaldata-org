// Genera mapa.json (trazados SVG de la UE) a partir de Natural Earth 1:50m (dominio público).
// Solo hace falta repetirlo si cambia la UE o el encuadre:
//   npm i world-atlas@2.0.2 topojson-client@3 topojson-simplify@3 d3-geo@3 && node mapa.mjs
import {createRequire} from 'module';import fs from 'fs';
const req=createRequire(process.env.MAPA_MODULES||import.meta.url);
const {merge,feature}=req('topojson-client'),{presimplify,simplify}=req('topojson-simplify'),d3=req('d3-geo');
const topo=req('world-atlas/countries-50m.json');
const UE={'040':['AT','Österreich','Austria'],'056':['BE','België / Belgique','Belgium'],'100':['BG','България','Bulgaria'],'191':['HR','Hrvatska','Croatia'],'196':['CY','Κύπρος','Cyprus'],'203':['CZ','Česko','Czechia'],'208':['DK','Danmark','Denmark'],'233':['EE','Eesti','Estonia'],'246':['FI','Suomi','Finland'],'250':['FR','France','France'],'276':['DE','Deutschland','Germany'],'300':['GR','Ελλάδα','Greece'],'348':['HU','Magyarország','Hungary'],'372':['IE','Éire','Ireland'],'380':['IT','Italia','Italy'],'428':['LV','Latvija','Latvia'],'440':['LT','Lietuva','Lithuania'],'442':['LU','Lëtzebuerg','Luxembourg'],'470':['MT','Malta','Malta'],'528':['NL','Nederland','Netherlands'],'616':['PL','Polska','Poland'],'620':['PT','Portugal','Portugal'],'642':['RO','România','Romania'],'703':['SK','Slovensko','Slovakia'],'705':['SI','Slovenija','Slovenia'],'724':['ES','España','Spain'],'752':['SE','Sverige','Sweden']};
const W=1000,H=980;
const proj=d3.geoAzimuthalEqualArea().rotate([-10,-52]).precision(.2);
// Encuadre: de Portugal a Chipre y de Creta a Laponia
proj.fitExtent([[24,20],[W-18,H-20]],{type:'MultiPoint',coordinates:[[-10.4,51.5],[-9.5,37],[34.6,35],[33.8,34.6],[26,70.1],[24,34.8],[31,64]]});
proj.clipExtent([[-60,-60],[W+60,H+60]]);
const round=s=>s.replace(/-?\d+\.\d+/g,n=>String(+(+n).toFixed(1)));
const t2=simplify(presimplify(topo),.0016);
const geos=t2.objects.countries.geometries;
const nombre=g=>g.properties.name;
const lejos=g=>{const [[a,b],[c,d]]=d3.geoBounds(feature(t2,g));return false};
const path=d3.geoPath(proj);
// quita islotes de menos de `min` unidades cuadradas
const limpio=(geom,min,p=path)=>{const polys=geom.type==='Polygon'?[geom.coordinates]:geom.coordinates;
  const f=polys.map(c=>({type:'Polygon',coordinates:c})).filter(q=>p.area(q)>min);
  return {type:'MultiPolygon',coordinates:(f.length?f:[{coordinates:polys[0]}]).map(q=>q.coordinates)}};
const out={ancho:W,alto:H,paises:[],vecinos:'',recuadros:[]};
for(const [id,[iso,nat,en]] of Object.entries(UE)){
  // Chipre: la isla entera es territorio de la UE
  const gs=geos.filter(g=>g.id===id||(iso==='CY'&&/Cyprus|Dhekelia|Akrotiri/.test(nombre(g))));
  const m=limpio(merge(t2,gs),iso==='MT'?0:1.6);
  const c=path.centroid({type:'Polygon',coordinates:m.coordinates.map(x=>x).sort((a,b)=>path.area({type:'Polygon',coordinates:b})-path.area({type:'Polygon',coordinates:a}))[0]});
  out.paises.push({iso,nativo:nat,en,d:round(path(m)),c:c.map(x=>+x.toFixed(1))});
}
const cy=g=>/Cyprus|Dhekelia|Akrotiri/.test(nombre(g));
out.vecinos=round(path(limpio(merge(t2,geos.filter(g=>!UE[g.id]&&!cy(g)&&nombre(g)!=='Antarctica')),8)));
// Recuadros: archipiélagos atlánticos, cada uno con su escala
const t10=req('world-atlas/countries-10m.json');const g10=t10.objects.countries.geometries;
for(const [iso,id,n,bb] of [['PT','620','Açores',[[-31.4,36.8],[-24.9,39.9]]],['PT','620','Madeira',[[-17.4,32.3],[-16.2,33.2]]],['ES','724','Canarias',[[-18.3,27.5],[-13.3,29.5]]]]){
  const geo=feature(t10,g10.find(g=>g.id===id)).geometry;
  const dentro=geo.coordinates.filter(p=>{const [x,y]=p[0][0];return x>=bb[0][0]&&x<=bb[1][0]&&y>=bb[0][1]&&y<=bb[1][1]});
  const g={type:'MultiPolygon',coordinates:dentro};const w=110,h=62;
  const p=d3.geoPath(d3.geoMercator().fitExtent([[10,8],[w-10,h-8]],g));
  out.recuadros.push({iso,nombre:n,w,h,d:round(p(limpio(g,.3,p)))});
}
fs.writeFileSync(new URL('./mapa.json',import.meta.url),JSON.stringify(out,null,1));
for(const p of out.paises)console.log(p.iso,p.d.length,p.c.join(','));console.log('vecinos',out.vecinos.length,out.recuadros.map(r=>r.nombre+' '+r.d.length));
