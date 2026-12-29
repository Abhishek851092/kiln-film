import * as A from './painted.js';
window.make=(n,k)=>{const t0=performance.now();const c=A[n](k).image;const s=document.createElement('canvas');s.width=1600;s.height=1600*c.height/c.width;s.getContext('2d').drawImage(c,0,0,s.width,s.height);return[s.toDataURL('image/jpeg',.9),performance.now()-t0|0]};window.ready=1;
