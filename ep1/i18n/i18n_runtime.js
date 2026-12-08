'use strict';
/* three languages: Tajik (the source text of the game), Uzbek, Russian.
   Everything the player reads goes through T(): dialogue, hints, menus and the text drawn on the canvas. */
const LANGS=[['tg','Тоҷикӣ'],['uz','Oʻzbekcha'],['ru','Русский']];
const TR={uz:/*UZ*/{},ru:/*RU*/{}};
const LEGAL=/*LEGAL*/{};
const FRAG=['Нав оғоз шуд','Ҳезум: ',' аз 3','Вақти бозӣ: ',' дақиқа',' · То охир расид',' · Давомаш омад!','Баъди ',' рӯз нест мешавад. То он вақт бозӣ кардан мумкин.'];
/* captions of the trailers: [from, to, {tg,uz,ru}] in seconds; kept here so the burned-in video stays language-free */
const CUES={
 t1:[[.9,3.9,{tg:'Деҳае буд, ки ҷӯй онро зинда медошт.',uz:'Bir qishloq bor edi — uni ariq tirik tutardi.',ru:'Была деревня, которую поддерживал в жизни ручей.'}],
     [5,8.6,{tg:'Рӯзе ҷӯй хушк шуд.',uz:'Bir kuni ariq qurib qoldi.',ru:'Однажды ручей пересох.'}],
     [9.6,12.8,{tg:'Бобо гуфт: «Сарчашмаро ту ёб».',uz:'Bobo dedi: «Chashmani sen top».',ru:'Дедушка сказал: «Найди исток ты».'}],
     [13.6,15.9,{tg:'Ёвар бо мушаки зираки худ ба роҳ баромад.',uz:'Yovar aqlli mushugi bilan yo‘lga chiqdi.',ru:'Ёвар отправился в путь со своим умным котом.'}],
     [16.8,20.8,{tg:'Дар охири роҳ — касе, ки садои туро намешунавад.',uz:'Yo‘lning oxirida — sening ovozingni eshitmaydigan kimdir.',ru:'В конце пути — тот, кто не слышит твоего голоса.'}],
     [21.2,23.6,{tg:'Ҳар некӣ роҳеро мекушояд.',uz:'Har bir yaxshilik bir yo‘l ochadi.',ru:'Каждое добро открывает дорогу.'}]],
};
CUES.t2=[[.9,4.6,{tg:'Об баргашт.',uz:'Suv qaytdi.',ru:'Вода вернулась.'}],
 [5.6,9.4,{tg:'Ҳар ҷӯйча бо ёрии касе кушода шуд.',uz:'Har bir ariq kimningdir yordami bilan ochildi.',ru:'Каждый арык открылся чьей-то помощью.'}],
 [10.6,13.6,{tg:'Нигаҳбон ниҳоят хоб кард.',uz:'Qo‘riqchi nihoyat uxladi.',ru:'Страж наконец уснул.'}],
 [15,20,{tg:'Умри мо кӯтоҳ аст. Некӣ боқӣ мемонад.',uz:'Umrimiz qisqa. Yaxshilik qoladi.',ru:'Наш век короток. Добро остаётся.'}],
 [22,25.6,{tg:'Дар роҳи дур чароғе пайдо шуд…',uz:'Uzoq yo‘lda bir chiroq ko‘rindi…',ru:'На далёкой дороге показался огонёк…'}]];
CUES.t3=[[.8,4.2,{tg:'Нома аз шаҳри дур омад.',uz:'Uzoq shahardan maktub keldi.',ru:'Из далёкого города пришло письмо.'}],
 [4.9,8.4,{tg:'Ёвар боз ба роҳ баромад.',uz:'Yovar yana yo‘lga chiqdi.',ru:'Ёвар вновь отправился в путь.'}],
 [9.4,13.8,{tg:'Роҳ аз байни қумҳо мегузарад…',uz:'Yo‘l qumlar orasidan o‘tadi…',ru:'Дорога идёт сквозь пески…'}],
 [15.2,18.4,{tg:'Тӯфон ҳама чизро мепӯшонад.',uz:'Bo‘ron hamma narsani ko‘mib ketadi.',ru:'Буря заметает всё.'}],
 [19.4,23.6,{tg:'Шаҳре, ки ҳама дар он хомӯш шудаанд.',uz:'Hamma jim bo‘lib qolgan shahar.',ru:'Город, в котором все замолчали.'}]];
CUES.t4=[[.9,4.2,{tg:'Шабона дар биёбон — ва нома ҳанӯз дар даст.',uz:'Sahroda tun — maktub hamon qo‘lda.',ru:'Ночь в пустыне — и письмо всё ещё в руках.'}],
 [5,8.8,{tg:'Ин ҷо бояд шунид, на фақат дид.',uz:'Bu yerda ko‘rishdan ko‘ra tinglash kerak.',ru:'Здесь нужно не только смотреть, но и слушать.'}],
 [9.6,13.2,{tg:'Қум нарм аст, роҳ — нав.',uz:'Qum yumshoq, yo‘l esa yangi.',ru:'Песок мягок, путь нов.'}],
 [14,17.4,{tg:'Чароғ дар торикӣ роҳро нишон медиҳад.',uz:'Chiroq zulmatda yo‘lni ko‘rsatadi.',ru:'Светильник показывает путь во тьме.'}],
 [18.6,22.8,{tg:'Агар овоз диҳӣ, шояд касе ҷавоб диҳад.',uz:'Ovoz bersang, kimdir javob berar.',ru:'Подашь голос — и кто-нибудь ответит.'}]];
CUES.t5=[[.9,4.8,{tg:'Ниҳоят занг садо дод.',uz:'Nihoyat, qo‘ng‘iroq jaranglab ketdi.',ru:'И колокол наконец зазвонил.'}],
 [5.6,9.8,{tg:'Шаҳр аз нав суруд хонд.',uz:'Shahar yana qo‘shiq aytdi.',ru:'Город снова запел.'}],
 [10.8,14.6,{tg:'Об бо роҳи қадимаш баргашт.',uz:'Suv qadimiy yo‘li bilan qaytdi.',ru:'Вода вернулась по старому руслу.'}],
 [15.8,20,{tg:'Ҳар кӣ шунида шавад, дигар танҳо нест.',uz:'Eshitilgan kishi endi yolg‘iz emas.',ru:'Тот, кого услышали, больше не одинок.'}],
 [21.6,25.8,{tg:'Ва дар деҳа… садои дури суруд расид.',uz:'Qishloqqa esa… uzoq qo‘shiq ovozi yetib keldi.',ru:'А в деревню… долетел далёкий отзвук песни.'}]];
const TITLES={t5:{at:26.6,main:{tg:'Охири эпизоди дуюм',uz:'Ikkinchi epizod yakuni',ru:'Конец второго эпизода'},sub:{tg:'Ташаккур, ки бозӣ кардӣ.',uz:'O‘ynaganing uchun rahmat.',ru:'Спасибо, что играл.'}},t4:{at:24.6,main:{tg:'Номаи шаҳри хомӯш',uz:'Sukunat shahri maktubi',ru:'Письмо безмолвного города'},sub:{tg:'Эпизоди дуюм',uz:'Ikkinchi epizod',ru:'Второй эпизод'}},t3:{at:25.6,main:{tg:'Номаи шаҳри хомӯш',uz:'Sukunat shahri maktubi',ru:'Письмо безмолвного города'},sub:{tg:'Эпизоди дуюм · ба зудӣ',uz:'Ikkinchi epizod · tez orada',ru:'Второй эпизод · скоро'}},t2:{at:26.2,main:{tg:'Қисми якум ба охир расид',uz:'Birinchi qism yakunlandi',ru:'Первая часть завершена'},sub:{tg:'Давомаш ба зудӣ.',uz:'Davomi tez orada.',ru:'Продолжение скоро.'}},t1:{at:24.4,sub:{tg:'Некӣ ҳеҷ гоҳ гум намешавад.',uz:'Yaxshilik hech qachon yo‘qolmaydi.',ru:'Добро никогда не пропадает.'}}};
const CT=o=>o[LANG]||o.tg;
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
