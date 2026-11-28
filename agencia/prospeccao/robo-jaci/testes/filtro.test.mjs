import assert from 'node:assert/strict';
import { lerCSV, lerVCF, classificar, generoPorNome, normalizaFone, cidadeOk } from '../filtro.js';
const op = { cidades: ['Zé Doca', 'Araguanã', 'Governador Newton Bello'], ddd: '98' };
assert.equal(generoPorNome('Maria José').g, 'F');
assert.equal(generoPorNome('JOSÉ Maria').g, 'M');
assert.equal(generoPorNome('Jaci Silva').g, '?');          // serve para os dois: revisão
assert.equal(generoPorNome('Xyzlene').g, '?');             // fora da lista: nunca adivinha
assert.equal(normalizaFone('(98) 98123-4567'), '5598981234567');
assert.equal(normalizaFone('8123-4567'), '5598981234567');
assert.equal(normalizaFone('(98) 3655-1234'), '');         // fixo fica fora
assert.ok(cidadeOk('Ze Doca - MA', op.cidades)); assert.ok(cidadeOk('Gov. Newton Belo', op.cidades)); assert.ok(!cidadeOk('Santa Inês', op.cidades));
const csv = 'Name,Gender,Phone 1 - Value,Address 1 - City\nAna Paula,,98 98111-0001,Zé Doca\nCarlos,,98 98111-0002,Zé Doca\nRita,female,98 98111-0003,Santa Inês\nJaci,,98 98111-0004,Araguanã\nKely,female,11 98111-0005,\nLuana,,98 98111-0006,\n';
let r = classificar(lerCSV(csv), op);
assert.deepEqual(r.enviar.map(x => x.nome), ['Ana Paula']);
assert.deepEqual(r.revisao.map(x => x.nome).sort(), ['Jaci', 'Luana']);
assert.equal(r.fora.length, 3);
r = classificar(lerCSV(csv), { ...op, regiaoConfirmada: true });
assert.deepEqual(r.enviar.map(x => x.nome).sort(), ['Ana Paula', 'Luana']);
const vcf = 'BEGIN:VCARD\nVERSION:3.0\nFN:Francisca Lima\nTEL;TYPE=CELL:+55 98 98222-0001\nEND:VCARD\nBEGIN:VCARD\nFN:Pedro\nTEL:98982220002\nEND:VCARD\n';
r = classificar(lerVCF(vcf), { ...op, regiaoConfirmada: true });
assert.deepEqual(r.enviar.map(x => x.wa), ['5598982220001']);
console.log('filtro ok');
// importar-grupo (28/11/2026): filtro de mulheres, revisão, origem grupo, sem cidade, convite
{ const { classificarGrupo, codigoConvite } = await import('../filtro.js');
  const r = classificarGrupo([{ nome: 'Maria Souza', fone: '5598981112222' }, { nome: 'João', fone: '5598981113333' }, { nome: '', fone: '5511981114444' }, { nome: 'Clínica', fone: '5598981115555', eu: true }]);
  if (r.enviar.length !== 1 || r.enviar[0].origem !== 'grupo' || r.revisao.length !== 1 || r.fora.length !== 2) throw new Error('classificarGrupo');
  if (codigoConvite('https://chat.whatsapp.com/ABCDEFGHIJ1234567890xy') !== 'ABCDEFGHIJ1234567890xy') throw new Error('convite');
  console.log('importar-grupo ok'); }
