// Filtro do público do Robô Jaci (conta Lindson, 28/11/2026): lê o export de contatos (CSV do Google/planilha ou VCF do celular)
// e separa em ENVIAR, REVISÃO MANUAL e FORA. Nunca adivinha: o que não dá para confirmar vai para a revisão (a Jaci marca no painel).
// Público: mulheres (Lindson: "envie pra mulheres no geral"; sem trava de idade: idade_minima null) de Zé Doca, Araguanã e Governador Newton Bello.
// Gênero: coluna de gênero/sexo, se houver; senão, lista de prenomes (frequentes no ranking de nomes do Censo IBGE 2010).
// Nome que não está em nenhuma lista, ou que serve para os dois sexos, vai para a revisão.

export const sa = t => String(t || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim();

const F = `maria ana francisca antonia adriana juliana marcia fernanda patricia aline sandra camila amanda bruna jessica leticia julia luciana vanessa mariana
gabriela vera vitoria larissa claudia beatriz rita luana sonia renata eliane josefa simone natalia cristina carla debora rosangela jaqueline rosa daniela
aparecida marlene terezinha raimunda andreia fabiana lucia raquel ines tatiane priscila taina rafaela sabrina rayane railane raissa thais tais isabela isabel
isabelly sophia sofia alice laura valentina helena heloisa manuela livia lorena lara yasmin yasmim emanuelly emanuele kamila kamilly eduarda clara cecilia
giovanna geovana ingrid joana joelma jordana josiane joseane josilene katia keila kelly keyla lais lidiane lilian luzia madalena marcela margarida mirian
miriam monica nadia neide nilza noemia olga paula paloma pamela poliana regina rosilene rosiane roseane sara sarah silvana silvia solange sueli suely
tania telma valeria vania vilma viviane zuleide antonieta conceicao socorro graca gracinha dalva dora edna eliana elisa elisangela elizangela erica erika
estela ester esther eva fatima flavia francilene franciele gisele glaucia gloria iara iolanda irene ivone jane janaina janete jaqueline joice joyce
jucilene julieta karina karine kassia lidia lindalva lourdes lucilene lucimar luiza luisa magna mara marli marly marta michele michelle milena nayara
nathalia odete paulina rayssa rebeca rosana rosimeire roberta samara samanta selma shirley stefany stephanie tamires talita thalita valdirene vitoria
yara zilda zenaide benedita domingas edileuza elaine elza eunice francinete ivanilde ivaneide joana jociane lucineide marinete maristela nubia odaleia
rosineide sebastiana valdenice vanda zelia ana_clara anna gleiciane gleice gleyce rosilda deusimar deuzimar tereza teresa hellen helen kesia keziah
dayane daiane diana dayana daniele danielle cleide cleidiane cleonice creuza laudiceia leidiane leide luana lucelia marcilene marileide nadja neila
nilda rosalina rosely silvania sirlene suelen suellen thamires vitoria waleska yasmin brenda bianca carolina caroline karoline catarina luna mirella
mirela agatha agata pietra melissa stella lavinia maite olivia ayla elis aurora antonella marina jade nicole kiara`.split(/\s+/);
const M = `jose joao antonio francisco carlos paulo pedro lucas luiz luis marcos gabriel rafael daniel marcelo bruno eduardo felipe raimundo rodrigo manoel
manuel mateus matheus andre fernando fabio leonardo gustavo guilherme leandro tiago thiago anderson ricardo marcio jorge sebastiao alexandre roberto
edson diego vitor victor sergio claudio cesar adriano domingos geraldo otavio vinicius samuel enzo arthur artur davi david heitor bernardo miguel
lorenzo theo benicio henrique murilo caio joaquim nicolas samuel emanuel wesley wellington welington jefferson jonas josue juliano junior kleber
leonel lindson mario mauricio messias moises nelson osmar otavio raul reinaldo renato ronaldo rubens sandro silvio valdir valdemar wagner walter
washington william wilson zeca ze cicero damiao edivaldo edvaldo elias erivaldo everton evandro flavio gilberto gilson hugo igor ivan jair joel
josimar leo leonidas luciano marcio mauro nilton orlando osvaldo pablo railson raimundinho ramon reginaldo rogerio romario sidney valter vando
cristiano denis diogo douglas elton emerson ezequiel fabricio gean gilmar hercules isaac jadson jhonatan jonathan kaio kaue luan marlon natan nathan
otaviano patrick pietro renan ruan saulo tales thales vagner yuri`.split(/\s+/);
// nomes usados pelos dois sexos ou que confundem (vão sempre para revisão)
const AMB = `jaci darci darcy juraci jurací valdeci deuzimar deusimar francis ariel cris alex dani jo zezé ivani nilce iraci aci noeli
eli dede neném nenem rosi lu ju gabi rafa mel pri tati vivi didi dudu`.split(/\s+/).map(sa);
const FEM = new Set(F.map(sa)), MAS = new Set(M.map(sa)), AMBS = new Set(AMB);
for (const a of AMBS) { FEM.delete(a); MAS.delete(a); }

export function generoPorNome(nome) {
  const p = sa(String(nome || '').replace(/^(dra?|sra?|dona|tia|prof[a]?)\.?\s+/i, '')).split(/[^a-z]+/).filter(Boolean)[0] || '';
  if (!p) return { g: '?', motivo: 'sem nome' };
  if (AMBS.has(p)) return { g: '?', motivo: `nome "${p}" serve para os dois sexos` };
  if (FEM.has(p)) return { g: 'F' };
  if (MAS.has(p)) return { g: 'M' };
  return { g: '?', motivo: `nome "${p}" fora da lista` };
}
export function generoPorColuna(v) {
  const s = sa(v); if (!s) return null;
  if (/^(f|fem|feminino|female|woman|mulher)$/.test(s)) return 'F';
  if (/^(m|masc|masculino|male|man|homem)$/.test(s)) return 'M';
  return null;
}

// telefone: só celular brasileiro; sem DDD (8/9 dígitos) assume 98, o DDD de Zé Doca
export function normalizaFone(t) {
  let d = String(t || '').replace(/\D/g, '');
  if (d.startsWith('0')) d = d.replace(/^0+/, '').replace(/^\d{2}(?=\d{10,11}$)/, ''); // 0XX operadora
  if (d.length === 8 && /^[6-9]/.test(d)) d = '9' + d;   // celular antigo sem o 9
  if (d.length === 9) d = '98' + d;
  if (d.length === 10 && /^[6-9]/.test(d[2])) d = d.slice(0, 2) + '9' + d.slice(2);
  if (d.length === 11) d = '55' + d;
  if (d.length === 12 && d.startsWith('55') && /[6-9]/.test(d[4])) d = d.slice(0, 4) + '9' + d.slice(4); // id do WhatsApp sem o 9
  return /^55\d{2}9\d{8}$/.test(d) ? d : '';
}

export function cidadeOk(c, cidades) {
  const s = sa(c).replace(/\s*[-/,(].*$/, '').replace(/\s+/g, ' ');
  return cidades.map(sa).some(x => s === x || (x === 'governador newton bello' && /^(gov\.?|governador) ?newton bel+o$/.test(s)) || (x === 'ze doca' && /^z[eé] ?doca$/.test(s)));
}

// ---- leitura de CSV (Google Contacts, Outlook ou planilha) e VCF ----
export function lerCSV(txt) {
  txt = String(txt).replace(/^﻿/, '');
  const sep = (txt.split('\n')[0].match(/;/g) || []).length > (txt.split('\n')[0].match(/,/g) || []).length ? ';' : ',';
  const linhas = []; let cel = '', lin = [], q = false;
  for (let i = 0; i < txt.length; i++) {
    const ch = txt[i];
    if (q) { if (ch === '"' && txt[i + 1] === '"') { cel += '"'; i++; } else if (ch === '"') q = false; else cel += ch; }
    else if (ch === '"') q = true; else if (ch === sep) { lin.push(cel); cel = ''; }
    else if (ch === '\n' || ch === '\r') { if (ch === '\r' && txt[i + 1] === '\n') i++; lin.push(cel); linhas.push(lin); lin = []; cel = ''; }
    else cel += ch;
  }
  if (cel || lin.length) { lin.push(cel); linhas.push(lin); }
  const cab = (linhas.shift() || []).map(sa);
  const col = (...re) => cab.findIndex(h => re.some(r => r.test(h)));
  const iNome = col(/^nome$/, /^name$/, /^nome completo$/, /^display name$/), iPri = col(/^first name$/, /^given name$/, /^primeiro nome$/),
    iSob = col(/^last name$/, /^family name$/, /^sobrenome$/), iGen = col(/^genero$/, /^sexo$/, /^gender$/),
    iCid = col(/^cidade$/, /^municipio$/, /address 1 - city/, /^city$/, /home city/), iOri = col(/^origem$/, /^regiao$/, /^cidade de origem$/),
    iNasc = col(/^nascimento$/, /^data de nascimento$/, /^birthday$/), iIdade = col(/^idade$/);
  const iTel = cab.map((h, i) => /phone|telefone|celular|whatsapp|fone|mobile/.test(h) && !/type|tipo|label/.test(h) ? i : -1).filter(i => i >= 0);
  return linhas.filter(l => l.some(x => x.trim())).map(l => ({
    nome: (iNome >= 0 && l[iNome]) || [l[iPri], l[iSob]].filter(Boolean).join(' '),
    fones: iTel.flatMap(i => String(l[i] || '').split(/:::|\/|;/)).map(x => x.trim()).filter(Boolean),
    genero: iGen >= 0 ? l[iGen] : '', cidade: iCid >= 0 ? l[iCid] : '', origem: iOri >= 0 ? l[iOri] : '',
    nascimento: iNasc >= 0 ? l[iNasc] : '', idade: iIdade >= 0 ? l[iIdade] : ''
  }));
}
export function lerVCF(txt) {
  const out = [];
  for (const bloco of String(txt).replace(/\r?\n[ \t]/g, '').split(/BEGIN:VCARD/i).slice(1)) {
    const c = { nome: '', fones: [], genero: '', cidade: '', origem: '', nascimento: '', idade: '' };
    for (const l of bloco.split(/\r?\n/)) {
      const k = l.slice(0, l.indexOf(':')).toUpperCase(), v = l.slice(l.indexOf(':') + 1).trim();
      if (/^FN\b/.test(k)) c.nome = v; else if (/^N\b/.test(k) && !c.nome) c.nome = v.split(';').reverse().filter(Boolean).join(' ');
      else if (/^(ITEM\d+\.)?TEL\b/.test(k)) c.fones.push(v); else if (/^(X-)?GENDER\b/.test(k)) c.genero = v.split(';')[0];
      else if (/^(ITEM\d+\.)?ADR\b/.test(k)) c.cidade = v.split(';')[3] || ''; else if (/^BDAY\b/.test(k)) c.nascimento = v;
    }
    out.push(c);
  }
  return out;
}

// decide cada contato. opcoes: {cidades, ddd:'98', regiaoConfirmada:false}
export function classificar(contatos, op) {
  const enviar = [], revisao = [], fora = [], vistos = new Set();
  for (const c of contatos) {
    const nome = String(c.nome || '').trim(), wa = c.fones.map(normalizaFone).find(Boolean);
    if (!wa) { fora.push({ nome, motivo: 'sem celular válido' }); continue; }
    if (vistos.has(wa)) continue; vistos.add(wa);
    const gc = generoPorColuna(c.genero), gn = gc ? { g: gc } : generoPorNome(nome);
    if (gn.g === 'M') { fora.push({ nome, wa, motivo: 'masculino' }); continue; }
    let regiao = '', motivoR = '';
    if (c.cidade) { if (cidadeOk(c.cidade, op.cidades)) regiao = c.cidade; else { fora.push({ nome, wa, motivo: 'outra cidade: ' + c.cidade }); continue; } }
    else if (wa.slice(2, 4) !== op.ddd) { fora.push({ nome, wa, motivo: 'DDD ' + wa.slice(2, 4) + ' (fora da região)' }); continue; }
    else if (c.origem && cidadeOk(c.origem, op.cidades)) regiao = 'origem: ' + c.origem;
    else if (c.origem) { fora.push({ nome, wa, motivo: 'origem fora da região: ' + c.origem }); continue; }
    else if (op.regiaoConfirmada) regiao = 'lista da clínica (DDD 98)';
    else motivoR = 'cidade não informada (marque a coluna origem)';
    const item = { nome, wa, cidade: regiao.replace(/^origem: /, ''), origem: regiao };
    const motivos = [gn.g === '?' ? gn.motivo : '', motivoR].filter(Boolean);
    if (motivos.length) revisao.push({ ...item, status: 'revisao', motivo: motivos.join(' · ') }); else enviar.push({ ...item, status: 'fila' });
  }
  return { enviar, revisao, fora };
}

// ---- importar-grupo.js (28/11/2026): participantes do grupo da clínica
export const codigoConvite = t => { const m = String(t || '').match(/chat\.whatsapp\.com\/(?:invite\/)?([A-Za-z0-9]{10,40})/); return m ? m[1] : (/^[A-Za-z0-9]{18,40}$/.test(String(t).trim()) ? String(t).trim() : ''); };

// classifica os participantes: homem sai, nome ambíguo/sem nome vai para revisão, mulher vai para a fila. Cidade não conta.
export function classificarGrupo(pessoas) {
  const enviar = [], revisao = [], fora = [], vistos = new Set();
  for (const p of pessoas) {
    const wa = normalizaFone(p.fone); const nome = String(p.nome || '').trim();
    if (!wa) { fora.push({ nome, motivo: 'sem celular válido' }); continue; }
    if (vistos.has(wa)) continue; vistos.add(wa);
    if (p.eu) { fora.push({ nome, wa, motivo: 'é o número da clínica' }); continue; }
    const item = { nome: nome || 'Cliente', wa, cidade: '', origem: 'grupo' };
    const g = nome ? generoPorNome(nome) : { g: '?', motivo: 'sem nome no contato' };
    if (g.g === 'M') fora.push({ ...item, motivo: 'masculino' });
    else if (g.g === 'F') enviar.push({ ...item, status: 'fila', motivo: 'grupo da clínica' });
    else revisao.push({ ...item, status: 'revisao', motivo: 'grupo da clínica · ' + (g.motivo || 'nome não identificado') });
  }
  return { enviar, revisao, fora };
}

