#!/usr/bin/env node
/**
 * check_specs.mjs — Viber v2 Specialist Lens Spec Grammar validator & blast-radius inspector.
 * Pure Node.js, zero external dependencies. Works in both `pure` and `cli` modes.
 *
 * Validates:
 *   1. YAML frontmatter presence & allowed `state` values (draft | verified | stale | deprecated)
 *   2. Allowed `basis` values (observed | probed | stated | mixed)
 *   3. Every `uses:` target resolves to an existing file (supports cross-lens relative links!)
 *   4. Unused underscore primitives (`_<primitive>/*.md` with 0 incoming `uses:` links)
 *   5. Reverse dependency / blast-radius lookup (`--blast-radius <rel-path>`)
 *
 * Usage:
 *   node check_specs.mjs <docs-root> [--blast-radius <rel-path>] [--strict] [--json]
 *
 * Exit codes:
 *   0 = clean (or blast-radius query completed)
 *   1 = validation errors found (broken `uses:` links, invalid `state`/`basis`, or missing frontmatter in --strict)
 *   2 = usage error
 */
import { readdir, readFile } from 'node:fs/promises';
import { join, relative, dirname, resolve, basename } from 'node:path';
import { existsSync } from 'node:fs';

const VALID_STATES = new Set(['draft', 'verified', 'stale', 'deprecated']);
const VALID_BASES = new Set(['observed', 'probed', 'stated', 'mixed']);

const args = process.argv.slice(2);
let docsRoot = null;
let blastTarget = null;
let strict = false;
let asJson = false;

for (let i = 0; i < args.length; i++) {
  if (args[i] === '--blast-radius' && args[i + 1]) {
    blastTarget = args[++i].replace(/\\/g, '/');
  } else if (args[i] === '--strict') {
    strict = true;
  } else if (args[i] === '--json') {
    asJson = true;
  } else if (!args[i].startsWith('-') && !docsRoot) {
    docsRoot = resolve(args[i]);
  }
}

if (!docsRoot || !existsSync(docsRoot)) {
  console.error('Usage: node check_specs.mjs <docs-root> [--blast-radius <rel-path>] [--strict] [--json]');
  process.exit(2);
}

async function walk(dir) {
  const entries = await readdir(dir, { withFileTypes: true });
  const files = [];
  for (const e of entries) {
    if (e.name.startsWith('.git') || e.name === 'node_modules') continue;
    const full = join(dir, e.name);
    if (e.isDirectory()) files.push(...await walk(full));
    else if (e.name.endsWith('.md')) files.push(full);
  }
  return files;
}

/**
 * Minimal, safe YAML frontmatter parser covering scalars and inline/block string lists.
 */
function parseFrontmatter(text) {
  const normalized = text.replace(/\r\n/g, '\n');
  if (!normalized.startsWith('---\n')) return null;
  const end = normalized.indexOf('\n---\n', 4);
  const endAlt = end === -1 && normalized.endsWith('\n---') ? normalized.length - 4 : end;
  if (endAlt === -1) return null;

  const block = normalized.slice(4, endAlt);
  const data = {};
  let currentKey = null;

  for (const rawLine of block.split('\n')) {
    const line = rawLine.replace(/\s+#.*$/, '');
    if (!line.trim()) continue;

    const listMatch = line.match(/^\s*-\s+(.*)$/);
    if (listMatch && currentKey) {
      if (!Array.isArray(data[currentKey])) data[currentKey] = [];
      const val = listMatch[1].trim().replace(/^["']|["']$/g, '');
      if (val) data[currentKey].push(val);
      continue;
    }

    const kvMatch = line.match(/^([A-Za-z0-9_-]+)\s*:\s*(.*)$/);
    if (kvMatch) {
      const key = kvMatch[1].trim();
      const rawVal = kvMatch[2].trim();
      currentKey = key;

      if (rawVal === '') {
        data[key] = [];
      } else if (rawVal.startsWith('[') && rawVal.endsWith(']')) {
        const inner = rawVal.slice(1, -1).trim();
        data[key] = inner
          ? inner.split(',').map(s => s.trim().replace(/^["']|["']$/g, '')).filter(Boolean)
          : [];
      } else {
        data[key] = rawVal.replace(/^["']|["']$/g, '');
      }
    }
  }
  return data;
}

function isUnderscorePrimitive(relPath) {
  const parts = relPath.split('/');
  return parts.some(p => p.startsWith('_') && p !== '_shared') && basename(relPath) !== 'index.md';
}

function resolveUseTarget(fromFile, rawRef) {
  const clean = rawRef.split('#')[0].trim().replace(/^<|>$/g, '');
  if (!clean || clean.startsWith('http://') || clean.startsWith('https://')) return null;
  // Relative to current file first; fallback to docsRoot
  const relCandidate = resolve(dirname(fromFile), clean);
  if (existsSync(relCandidate)) return relCandidate;
  const rootCandidate = resolve(docsRoot, clean);
  if (existsSync(rootCandidate)) return rootCandidate;
  return relCandidate; // return unresolved canonical path for error reporting
}

const allFiles = await walk(docsRoot);
const fileSet = new Set(allFiles);
const reverseDeps = new Map(); // targetRel -> Set<consumerRel>
const stateCounts = { draft: 0, verified: 0, stale: 0, deprecated: 0, unspecified: 0 };
const errors = [];
const warnings = [];
const parsedDocs = [];

for (const file of allFiles) {
  const rel = relative(docsRoot, file).replace(/\\/g, '/');
  const base = basename(file);
  if (base === 'index.md' || base.startsWith('_context') || base.startsWith('_conventions') ||
      base.startsWith('_states') || base.startsWith('_interactions') || base.startsWith('_helpers')) {
    continue;
  }

  const text = await readFile(file, 'utf8');
  const fm = parseFrontmatter(text);

  if (!fm) {
    stateCounts.unspecified++;
    if (strict) errors.push({ file: rel, kind: 'missing-frontmatter', detail: 'No YAML frontmatter found' });
    continue;
  }

  parsedDocs.push({ file: rel, fm });

  if (fm.state) {
    if (!VALID_STATES.has(fm.state)) {
      errors.push({ file: rel, kind: 'invalid-state', detail: `state="${fm.state}" not in [draft, verified, stale, deprecated]` });
    } else {
      stateCounts[fm.state]++;
      if (fm.state === 'stale') {
        warnings.push({ file: rel, kind: 'stale-spec', detail: 'Spec is marked stale and needs audit/refresh' });
      }
    }
  } else {
    stateCounts.unspecified++;
    if (strict) errors.push({ file: rel, kind: 'missing-state', detail: 'Frontmatter missing `state` field' });
  }

  if (fm.basis && !VALID_BASES.has(fm.basis)) {
    errors.push({ file: rel, kind: 'invalid-basis', detail: `basis="${fm.basis}" not in [observed, probed, stated, mixed]` });
  }

  const uses = Array.isArray(fm.uses) ? fm.uses : (typeof fm.uses === 'string' && fm.uses ? [fm.uses] : []);
  for (const ref of uses) {
    const resolved = resolveUseTarget(file, ref);
    if (!resolved) continue;
    if (!fileSet.has(resolved) && !existsSync(resolved)) {
      errors.push({ file: rel, kind: 'broken-uses', detail: `uses target not found: "${ref}"` });
    } else {
      const targetRel = relative(docsRoot, resolved).replace(/\\/g, '/');
      if (!reverseDeps.has(targetRel)) reverseDeps.set(targetRel, new Set());
      reverseDeps.get(targetRel).add(rel);
    }
  }
}

// Detect unused underscore primitives inside _<primitive>/ subdirectories
for (const file of allFiles) {
  const rel = relative(docsRoot, file).replace(/\\/g, '/');
  const parts = rel.split('/');
  const inPrimitiveDir = parts.slice(0, -1).some(p => p.startsWith('_') && p !== '_shared' && p !== '_journeys');
  if (inPrimitiveDir && basename(file) !== 'index.md') {
    const consumers = reverseDeps.get(rel);
    if (!consumers || consumers.size === 0) {
      warnings.push({ file: rel, kind: 'unused-primitive', detail: 'Shared underscore primitive has 0 incoming `uses:` links' });
    }
  }
}

// Handle --blast-radius query (BFS across transitive reverse dependencies)
if (blastTarget) {
  const direct = [...(reverseDeps.get(blastTarget) || [])].sort();
  const visited = new Set([blastTarget]);
  const queue = [...direct];
  const transitive = [];
  while (queue.length > 0) {
    const curr = queue.shift();
    if (visited.has(curr)) continue;
    visited.add(curr);
    transitive.push(curr);
    for (const next of (reverseDeps.get(curr) || [])) {
      if (!visited.has(next)) queue.push(next);
    }
  }

  const result = { target: blastTarget, direct, transitive: transitive.sort() };
  if (asJson) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(`Blast Radius for: ${blastTarget}`);
    console.log(`  Direct consumers (${direct.length}):`);
    for (const d of direct) console.log(`    - ${d}`);
    if (transitive.length > direct.length) {
      console.log(`  All transitive consumers (${transitive.length}):`);
      for (const t of result.transitive) console.log(`    - ${t}`);
    }
  }
  process.exit(0);
}

const summary = {
  docsRoot: docsRoot.replace(/\\/g, '/'),
  specsWithFrontmatter: parsedDocs.length,
  stateCounts,
  errors,
  warnings,
};

if (asJson) {
  console.log(JSON.stringify(summary, null, 2));
} else {
  console.log(`Viber Spec Check: ${parsedDocs.length} specs with frontmatter`);
  console.log(`  States: verified=${stateCounts.verified}, draft=${stateCounts.draft}, stale=${stateCounts.stale}, deprecated=${stateCounts.deprecated}, unspecified=${stateCounts.unspecified}`);
  if (errors.length) {
    console.log(`\nErrors (${errors.length}):`);
    for (const e of errors) console.log(`  [ERROR] ${e.file} (${e.kind}): ${e.detail}`);
  }
  if (warnings.length) {
    console.log(`\nWarnings (${warnings.length}):`);
    for (const w of warnings) console.log(`  [WARN]  ${w.file} (${w.kind}): ${w.detail}`);
  }
  if (!errors.length && !warnings.length) {
    console.log('  Clean: 0 errors, 0 warnings.');
  }
}

process.exit(errors.length > 0 ? 1 : 0);
