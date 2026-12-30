import test from 'node:test'
import assert from 'node:assert/strict'
import * as model from './engine.mjs'
test('correlation removes gain',()=>{const x=model.sample(1);assert.ok(model.covariance(x,false)[2][2]>9);assert.equal(model.covariance(x,true)[2][2],1)})
test('opposite phase survives',()=>assert.ok(model.covariance(model.sample(-1),true)[0][1]<-.7))
test('constant samples give zero',()=>assert.equal(model.covariance([[1,1]],true)[0][0],0))
