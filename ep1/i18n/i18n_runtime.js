'use strict';
/* three languages: Tajik (the source text of the game), Uzbek, Russian.
   Everything the player reads goes through T(): dialogue, hints, menus and the text drawn on the canvas. */
const LANGS=[['tg','Тоҷикӣ'],['uz','Oʻzbekcha'],['ru','Русский']];
const TR={uz:/*UZ*/{},ru:/*RU*/{}};
const LEGAL=/*LEGAL*/{};
const FRAG=['Нав оғоз шуд','Ҳезум: ',' аз 3','Вақти бозӣ: ',' дақиқа',' · То охир расид',' · Давомаш омад!','Баъди ',' рӯз нест мешавад. То он вақт бозӣ кардан мумкин.'];
let LANG='tg';
function setLang(l){if(!TR[l]&&l!=='tg')l='tg';LANG=l;try{document.documentElement.lang=l;document.title=T('Ҷӯйи бобо')}catch(e){}}
function T(s){if(LANG==='tg'||typeof s!=='string'||!s)return s;const t=TR[LANG];if(t[s]!==undefined)return t[s];
  if(s.startsWith('✦ ')){const r=t[s.slice(2)];if(r!==undefined)return '✦ '+r}
  let o=s,hit=false;for(const f of FRAG)if(o.includes(f)){o=o.split(f).join(t[f]);hit=true}return hit?o:s}
const LT=()=>LEGAL[LANG]||LEGAL.tg;
const UI=k=>(LT().ui||LEGAL.tg.ui)[k];
/* canvas text is translated at the last moment, so no level code needs to know about languages */
(function(){const C=CanvasRenderingContext2D.prototype,ft=C.fillText,mt=C.measureText,st=C.strokeText;
  C.fillText=function(s,...a){return ft.call(this,T(s),...a)};C.measureText=function(s){return mt.call(this,T(s))};C.strokeText=function(s,...a){return st.call(this,T(s),...a)}})();
