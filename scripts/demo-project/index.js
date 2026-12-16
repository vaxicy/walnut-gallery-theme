// Walnut & Gallery Theme — six warm palettes
import { readFile } from 'node:fs/promises';

const CARDS = {
  burgundy: '#6B1F27',
  clockwork: '#74563E',
  wedding: '#692131',
  port: '#3E191A',
  cerulean: '#A0B6CE',
  olive: '#6C7140',
};

export class Gallery {
  constructor(name = 'Walnut Gallery') {
    this.name = name;
    this.cards = Object.keys(CARDS);
  }

  blend(from, to, ratio = 0.5) {
    const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
    const [a, b] = [parse(from), parse(to)];
    return '#' + a.map((v, i) => Math.round(v * (1 - ratio) + b[i] * ratio)
      .toString(16).padStart(2, '0')).join('');
  }

  async readCard(file) {
    const content = await readFile(file, 'utf8');
    return { gallery: this.name, cards: this.cards.length,
             lines: content.split('\n').filter(Boolean).length, content };
  }
}

const gallery = new Gallery();
console.log(`gallery wash: ${gallery.blend(CARDS.burgundy, CARDS.olive)}`);
