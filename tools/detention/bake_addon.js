// ===== BAKE for the website Detention player (2026-12-02) =====
window.bake=function(){
  ensurePend(); const A=PEN1.at(60), slip=6, rot=A.rot; const out={rot:rot,slip:slip,P1:P1,tiles:[]};
  // off layer: wall posts, cord, sign shadow, the hanging dead sign
  const off=document.createElement('canvas');off.width=W;off.height=H;
  const c=Math.cos(-rot), s_=Math.sin(-rot);
  const bx=P1[0]+(BOOT0[0]-P1[0])*c-(BOOT0[1]-P1[1])*s_, by=P1[1]+slip+(BOOT0[0]-P1[0])*s_+(BOOT0[1]-P1[1])*c;
  const keep=ctx; ctx=off.getContext('2d');
  cordBands(imgs.cords,bx-BOOT0[0],by-BOOT0[1],rot,99); cordBands(imgs.cord,bx-BOOT0[0],by-BOOT0[1],rot,99);
  const sc=document.createElement('canvas');sc.width=W;sc.height=H;const sx=sc.getContext('2d');
  sx.drawImage(imgs.unlit,0,0); sx.drawImage(imgs.jacks,0,0); sx.drawImage(imgs.jack,0,0);
  const shc=document.createElement('canvas');shc.width=W;shc.height=H;const sg=shc.getContext('2d');
  sg.drawImage(sc,0,0);sg.globalCompositeOperation='source-in';sg.fillStyle='#000';sg.fillRect(0,0,W,H);
  ctx.save();ctx.translate(9,14);xf(P1,rot,slip);ctx.filter='blur(9px)';ctx.globalAlpha=0.38;ctx.drawImage(shc,0,0);ctx.restore();
  ctx.save();xf(P1,rot,slip);ctx.drawImage(sc,0,0);ctx.restore();
  out.off=off.toDataURL('image/png');
  // flicker tiles (sign-local, unrotated): one per (side, ignition wave), the cups, the lettering panel
  const tile=(maskFn)=>{ const da=maskA.data; for(let i=0;i<W*H;i++){ da[i*4]=255;da[i*4+1]=255;da[i*4+2]=255;da[i*4+3]=maskFn(i)?255:0; }
    mAc.getContext('2d').putImageData(maskA,0,0); maskedLit(liveC,mAc,8);
    const tc=document.createElement('canvas');tc.width=W;tc.height=H;const g=tc.getContext('2d');
    g.drawImage(liveC,0,0); g.globalCompositeOperation='lighter'; g.filter='blur(22px)';g.globalAlpha=0.5;g.drawImage(liveC,0,0); g.filter='blur(6px)';g.globalAlpha=0.4;g.drawImage(liveC,0,0); return tc; };
  const crop=(tc,meta)=>{ const d=tc.getContext('2d').getImageData(0,0,W,H).data; let x0=W,y0=H,x1=-1,y1=-1;
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){ if(d[(y*W+x)*4+3]>3){ if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; } }
    if(x1<0)return; const w=x1-x0+1,h=y1-y0+1, o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(tc,x0,y0,w,h,0,0,w,h);
    meta.x=x0;meta.y=y0;meta.w=w;meta.h=h;meta.png=o.toDataURL('image/png'); out.tiles.push(meta); };
  const bins={}; for(let i=0;i<W*H;i++){ const f=TM[i*4+2]; if(f===0)continue; const T=((TM[i*4]<<8)|TM[i*4+1]); if(T>=65535)continue; const w=Math.floor(T/1000*K/BIN), s=(i%W)<537?0:1; (bins[s+'_'+w]=bins[s+'_'+w]||[]).push(i); }
  for(const key in bins){ const set=new Set(bins[key]); const [s,w]=key.split('_').map(Number); crop(tile(i=>set.has(i)),{kind:'sec',s:s,bin:w}); }
  crop(tile(i=>TM[i*4+2]===1&&(i%W)<537),{kind:'cups',s:0}); crop(tile(i=>TM[i*4+2]===1&&(i%W)>=537),{kind:'cups',s:1});
  const pc=document.createElement('canvas');pc.width=W;pc.height=H;const pg=pc.getContext('2d');
  pg.save();pg.beginPath();pg.rect(PANEL.x,PANEL.y,PANEL.w,PANEL.h);pg.clip();pg.drawImage(imgs.dead,0,0);pg.globalCompositeOperation='lighter';pg.filter='blur(14px)';pg.globalAlpha=0.35;pg.drawImage(imgs.dead,0,0);pg.restore();
  crop(pc,{kind:'panel'});
  ctx=keep; return out;
};
