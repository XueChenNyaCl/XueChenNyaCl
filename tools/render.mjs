import { readFileSync } from 'node:fs';
import { marked } from './marked.mjs';

const documents = JSON.parse(readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(documents.map(body => marked.parse(body, { gfm: true }))));
