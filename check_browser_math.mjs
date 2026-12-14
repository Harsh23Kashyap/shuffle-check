import fs from 'node:fs';import assert from 'node:assert/strict';import {inspect} from './site/model.mjs';
const cases=JSON.parse(fs.readFileSync('results/cases.json'));const site=JSON.parse(fs.readFileSync('site/data.json'));assert.deepEqual(site.cases,cases);assert.deepEqual(site.summary,JSON.parse(fs.readFileSync('results/summary.json')));
let n=0;for(const row of cases.filter(r=>r.kind==='core')){const x=inspect(row.head);assert.equal(x.valid,row.guard_accepts);assert.deepEqual(x.covariance,row.covariance_block);assert.equal(x.errorSquared,row.covariance_error_squared);n++}
assert.throws(()=>inspect([-1,0,1,2]));assert.throws(()=>inspect([0,1,2]));console.log(`All ${n} core browser mappings and complete study projection checked.`);
