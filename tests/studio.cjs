// Run with node tests/studio.cjs. No network, browser or npm packages.
const fs = require('node:fs'), assert = require('node:assert/strict'), vm = require('node:vm');
const html = fs.readFileSync(__dirname+'/../index.html','utf8');
const nodes = {};
for (const [, id] of html.matchAll(/id="([^"]+)"/g)) nodes['#'+id] = {value:''};
for (const [, id, body] of html.matchAll(/<select id="(.*?)">([\s\S]*?)<\/select>/g)) {
  const el=nodes['#'+id];
  el.options=Array.from(body.matchAll(/<option(?: value="([^"]+)")?( selected)?>([^<]+)/g),
    m=>({value:m[1]||m[3],defaultSelected:!!m[2]}));
  el.value=(el.options.find(o=>o.defaultSelected)||el.options[0]).value;
}
let saved;
const doc={documentElement:{lang:'tr'},querySelector:k=>nodes[k]??{},querySelectorAll:()=>[],
  createElement:()=>({click(){},remove(){}}),body:{appendChild(){}}};
const ctx=vm.createContext({document:doc,confirm:()=>true,Blob,setTimeout:()=>{},
  URL:{createObjectURL:b=>{saved=b;return 'blob:test'}}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
const open=text=>nodes['#file'].onchange({target:{files:[{text:async()=>text}]}});
(async()=>{
  nodes['#example'].onclick();
  const story=nodes['#story'].value;
  assert.match(story,/tren/);
  nodes['#save'].onclick();
  const draft=await saved.text();
  nodes['#story'].value='';
  await open(draft);
  assert.equal(nodes['#story'].value,story);
  await open('bad');
  assert.equal(nodes['#story'].value,story);
  const raw=fs.readFileSync(__dirname+'/../examples/film.json','utf8');
  await open(raw);
  assert.equal(nodes['#format'].value,'continue');
  assert.ok(ctx.brief().includes(JSON.stringify(JSON.parse(raw))));
  nodes['#save'].onclick();
  assert.deepEqual(JSON.parse(await saved.text()).project,JSON.parse(raw));
  nodes['#format'].value='movie';
  assert.ok(!ctx.brief().includes('E01S03'));
  nodes['#save'].onclick();
  assert.equal(JSON.parse(await saved.text()).project,null);
  console.log('Studio draft, invalid file, project import and isolation OK');
})().catch(err=>{console.error(err);process.exitCode=1});
