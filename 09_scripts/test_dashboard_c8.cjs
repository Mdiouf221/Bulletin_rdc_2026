// Exécuter avec Node sur le HTML distribué, sans serveur ni écriture de paramètres.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');
const output = path.join(__dirname, '..', '10_output');
const read = file => fs.readFileSync(path.join(output, file), 'utf8');
const settings = JSON.parse(read('dashboard_settings.json'));
const html = read('dashboard_regimes.html');
const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)]
  .map(match => match[1]).find(code => code.includes('const INDICATEURS_DATA ='));
const boot = script.lastIndexOf('(async function()');
assert.notEqual(boot, -1);
const context = vm.createContext({
  window: { questionnaire: { data: JSON.parse(read('questionnaire_data.json')) } },
  settings,
});
const run = code => vm.runInContext(code, context);
run(script.slice(0, boot));
run(`
  CURRENT_ODD_DECISIONS = settings.oddDecisions;
  CURRENT_DENOM_SETTINGS = settings.denomSettings;
  const c8 = 'ind_28_vulnerables', c2 = 'ind_22_enfants';
  const summary = (key, year, data = INDICATEURS_DATA) => buildNumeratorYearSummary(
    key, year, data.rows_regimes, data.rows_prestations, getOddIndicatorNumeratorSpec(key)
  );
`);

for (const [year, child, pam, denominator] of [
  [2024, 914222.57, 272000, 106686336],
  [2025, 448, 145030, null],
]) {
  test(`C.8 et contrôle indépendant de C.2 — ${year}`, async () => {
    const children = run(`summary(c2, ${year})`);
    const assistance = run(`summary(c8, ${year})`);
    assert.ok(Math.abs(children.total - child) < 1e-6);
    assert.ok(!children.institutions.some(inst => inst.code === 'PAM'));
    assert.equal(assistance.institutions.find(inst => inst.code === 'PAM').total, pam);
    assert.ok(Math.abs(assistance.total - (child + pam)) < 1e-6);
    assert.equal(run(`getVulnerablePopulation(${year}, INDICATEURS_DATA)`), denominator);
    const annual = run(`resolveAnnualDenominator(c8, ${year}, 'derived_vulnerable', {})`);
    if (denominator === null) await assert.rejects(annual, /Données insuffisantes/);
    else {
      assert.equal((await annual).value, denominator);
      assert.equal((100 * assistance.total / denominator).toFixed(1), '1.1');
    }
  });
}

test('Un zéro observé peut être retranché ; une composante absente ne le peut pas', () => {
  run(`const zeros = {
    rows_regimes: INDICATEURS_DATA.rows_regimes.map(r => ({ ...r, cotisants: 0 })),
    rows_prestations: INDICATEURS_DATA.rows_prestations.map(r => ({ ...r, beneficiaires: 0 })),
  };`);
  assert.equal(run('getVulnerablePopulation(2024, zeros)'),
    Number(settings.denomSettings.denominatorConstructions['global_131::2024'].value));
  for (const missing of ['rows_regimes', 'rows_prestations']) {
    assert.equal(run(`getVulnerablePopulation(2024, { ...zeros, ${missing}: [] })`), null);
  }
  assert.equal(run('summary(c8, 2024, zeros).total'), 0);
  assert.equal(run('summary(c8, 2024, {}).total'), null);
});
