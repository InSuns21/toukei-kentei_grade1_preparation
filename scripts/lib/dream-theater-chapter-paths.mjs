import path from 'node:path';

// Course identifiers may contain internal digits (e.g. M3T1 -> M3T).
// Legacy suffixes such as CAT1-01, GEO3A and U3-01 retain their leading
// letter course, and F0- remains its explicit historical exception.
export function courseForChapterId(id) {
  if (id.startsWith('F0-')) return 'F0';
  const internalDigitCourse = /^([A-Z]+(?:[0-9]+[A-Z]+)+)[0-9]+$/.exec(id);
  return internalDigitCourse?.[1] ?? (/^[A-Z]+/.exec(id)?.[0] ?? '');
}

/**
 * Resolve the canonical location of a DREAM THEATER chapter by ID, using the
 * in-memory catalog derived from the public contents page. Do not derive
 * category from chapter-ID prefixes or alphabetical order.
 */
export function chapterPathsFromIndex(index) {
  if (!Array.isArray(index?.sections)) throw Error('Invalid DREAM THEATER index');
  const paths = new Map();
  for (const section of index.sections) {
    const cat=section.name;
    if (typeof cat !== 'string' || !cat || !Array.isArray(section.paths)) {
      throw Error('Invalid DREAM THEATER category metadata');
    }
    for (const href of section.paths) {
      const dir=path.posix.dirname(href);
      const id=path.posix.basename(dir);
      const course=courseForChapterId(id);
      const expected='textbook/volumes/dream_thater/'+cat+'/'+course+'/'+id+'/index.md';
      if (href !== expected || !/^[A-Za-z][A-Za-z0-9_-]*$/.test(id)) {
        throw Error('Invalid canonical chapter path: '+href);
      }
      if (paths.has(id)) throw Error('Duplicate DREAM THEATER chapter ID: '+id);
      paths.set(id,href);
    }
  }
  return paths;
}

export function resolveChapter(index,id) {
  const paths=chapterPathsFromIndex(index);
  if (!paths.has(id)) throw Error('Unknown DREAM THEATER chapter ID: '+id);
  return paths.get(id);
}
