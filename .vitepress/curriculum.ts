import manifest from '../docs/curriculum.json'

export type LessonKind = 'mainline' | 'deepDives' | 'cases'

export interface Stage {
  id: string
  title: string
  subtitle: string
  duration: string
  outcome: string
  mainline: string[]
  deepDives: string[]
  cases: string[]
}

export interface CurriculumManifest {
  version: string
  requiredLessonCount: number
  stages: Stage[]
}

export interface LessonMeta {
  stage: Stage
  kind: LessonKind
  order: number
}

export const curriculum = manifest as CurriculumManifest

/** Convert a repo-relative doc path (`docs/<rel>.md`) to a VitePress route key (`/<rel>`). */
export function docPathToKey(p: string): string {
  return '/' + p.replace(/^docs\//, '').replace(/\.md$/, '')
}

/** Resolve a prerequisite path (repo-relative, absolute, or doc-relative) to a route key. */
export function resolvePrerequisiteLink(prereq: string, currentKey: string): string {
  const cleaned = prereq.trim().replace(/\.(md|html)$/, '')
  if (cleaned.startsWith('/')) return cleaned.replace(/\/$/, '')
  if (cleaned.startsWith('docs/')) return docPathToKey(cleaned + '.md')

  const baseDir = currentKey.replace(/\/[^/]*$/, '')
  const stack: string[] = []
  for (const part of `${baseDir}/${cleaned}`.split('/')) {
    if (!part || part === '.') continue
    if (part === '..') stack.pop()
    else stack.push(part)
  }
  return '/' + stack.join('/')
}

export const LESSONS_BY_PATH: Record<string, LessonMeta> = {}
export const MAINLINE_ORDER: string[] = []

const KINDS: LessonKind[] = ['mainline', 'deepDives', 'cases']

for (const stage of curriculum.stages) {
  for (const kind of KINDS) {
    stage[kind].forEach((path, index) => {
      LESSONS_BY_PATH[docPathToKey(path)] = { stage, kind, order: index + 1 }
    })
  }
  MAINLINE_ORDER.push(...stage.mainline.map(docPathToKey))
}

/** Return the next mainline lesson key, or null for the last lesson / unknown key. */
export function nextMainlineLesson(key: string): string | null {
  const index = MAINLINE_ORDER.indexOf(key)
  return index >= 0 && index + 1 < MAINLINE_ORDER.length ? MAINLINE_ORDER[index + 1] : null
}
