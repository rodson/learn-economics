/** Pure Canvas 2D shareable learning card export (zero new dependencies). */

export interface StageProgress {
  id: string
  done: number
  total: number
}

export interface LearningCardData {
  completed: number
  total: number
  stageProgress: StageProgress[]
  startedAt: string
}

const W = 960
const H = 540
const FONT_STACK =
  '-apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif'

function drawRoundedRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number
): void {
  ctx.beginPath()
  ctx.moveTo(x + r, y)
  ctx.arcTo(x + w, y, x + w, y + h, r)
  ctx.arcTo(x + w, y + h, x, y + h, r)
  ctx.arcTo(x, y + h, x, y, r)
  ctx.arcTo(x, y, x + w, y, r)
  ctx.closePath()
}

function drawBar(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  ratio: number,
  activeColor: string
): void {
  drawRoundedRect(ctx, x, y, w, h, h / 2)
  ctx.fillStyle = '#1f2937'
  ctx.fill()
  const fillW = w * Math.max(0, Math.min(1, ratio))
  if (fillW <= 0) return
  drawRoundedRect(ctx, x, y, fillW, h, h / 2)
  ctx.fillStyle = activeColor
  ctx.fill()
}

export function exportLearningCard(data: LearningCardData): boolean {
  if (typeof document === 'undefined') return false

  const canvas = document.createElement('canvas')
  const dpr = 2
  canvas.width = W * dpr
  canvas.height = H * dpr
  const ctx = canvas.getContext('2d')
  if (!ctx) return false
  ctx.scale(dpr, dpr)

  const today = new Date().toISOString().slice(0, 10)
  const total = Math.max(0, data.total)
  const completed = Math.max(0, Math.min(total, data.completed))
  const pct = total > 0 ? Math.round((completed / total) * 100) : 0

  // Background & frame
  const grad = ctx.createLinearGradient(0, 0, W, H)
  grad.addColorStop(0, '#0b1120')
  grad.addColorStop(1, '#0f172a')
  ctx.fillStyle = grad
  ctx.fillRect(0, 0, W, H)

  drawRoundedRect(ctx, 20, 20, W - 40, H - 40, 20)
  ctx.strokeStyle = '#1e293b'
  ctx.lineWidth = 2
  ctx.stroke()

  // Brand pill & export date
  drawRoundedRect(ctx, 52, 44, 255, 32, 16)
  ctx.fillStyle = 'rgba(16, 185, 129, 0.16)'
  ctx.fill()
  ctx.strokeStyle = 'rgba(52, 211, 153, 0.45)'
  ctx.lineWidth = 1
  ctx.stroke()
  ctx.fillStyle = '#34d399'
  ctx.font = `600 14px ${FONT_STACK}`
  ctx.fillText('LEARN ECONOMICS · 学习成果卡', 68, 65)

  ctx.fillStyle = '#64748b'
  ctx.font = `500 14px ${FONT_STACK}`
  ctx.textAlign = 'right'
  ctx.fillText(`生成日期：${today}`, W - 52, 65)
  ctx.textAlign = 'left'

  // Title & subtitle
  ctx.fillStyle = '#f8fafc'
  ctx.font = `700 30px ${FONT_STACK}`
  ctx.fillText('我的投资系统课学习成果卡', 52, 118)

  ctx.fillStyle = '#94a3b8'
  ctx.font = `400 16px ${FONT_STACK}`
  ctx.fillText(`${total} 课主线 · 六阶段闯关 · 开源可学完`, 52, 148)

  // Mainline progress card
  drawRoundedRect(ctx, 52, 168, W - 104, 100, 12)
  ctx.fillStyle = '#111827'
  ctx.fill()
  ctx.strokeStyle = '#1f2937'
  ctx.lineWidth = 1.2
  ctx.stroke()
  drawRoundedRect(ctx, 52, 168, 5, 100, 3)
  ctx.fillStyle = '#10b981'
  ctx.fill()

  ctx.fillStyle = '#94a3b8'
  ctx.font = `500 14px ${FONT_STACK}`
  ctx.fillText('主线总进度', 74, 196)
  ctx.textAlign = 'right'
  ctx.fillText(`开始日期：${data.startedAt || today}`, W - 74, 196)
  ctx.textAlign = 'left'

  ctx.fillStyle = '#34d399'
  ctx.font = `700 36px ${FONT_STACK}`
  ctx.fillText(`${completed}/${total}`, 74, 236)
  ctx.fillStyle = '#f8fafc'
  ctx.font = `700 24px ${FONT_STACK}`
  ctx.textAlign = 'right'
  ctx.fillText(`${pct}%`, W - 74, 236)
  ctx.textAlign = 'left'
  drawBar(ctx, 74, 248, W - 148, 8, total > 0 ? completed / total : 0, '#10b981')

  // Six-stage completion bars (2 columns x 3 rows)
  ctx.fillStyle = '#e2e8f0'
  ctx.font = `600 15px ${FONT_STACK}`
  ctx.fillText('六阶段完成度', 52, 294)
  ctx.fillStyle = '#64748b'
  ctx.font = `500 13px ${FONT_STACK}`
  ctx.textAlign = 'right'
  ctx.fillText('L0 → L5', W - 52, 294)
  ctx.textAlign = 'left'

  const colW = (W - 104 - 16) / 2
  const cellH = 50
  data.stageProgress.slice(0, 6).forEach((stage, index) => {
    const col = index % 2
    const row = Math.floor(index / 2)
    const x = 52 + col * (colW + 16)
    const y = 306 + row * (cellH + 10)
    const stageTotal = Math.max(0, stage.total)
    const stageDone = Math.max(0, Math.min(stageTotal, stage.done))
    const ratio = stageTotal > 0 ? stageDone / stageTotal : 0

    drawRoundedRect(ctx, x, y, colW, cellH, 10)
    ctx.fillStyle = '#111827'
    ctx.fill()
    ctx.strokeStyle = '#1f2937'
    ctx.lineWidth = 1.2
    ctx.stroke()
    drawRoundedRect(ctx, x, y, 4, cellH, 2)
    ctx.fillStyle = stageDone > 0 ? '#10b981' : '#334155'
    ctx.fill()

    ctx.fillStyle = '#e2e8f0'
    ctx.font = `600 14px ${FONT_STACK}`
    ctx.fillText(stage.id, x + 16, y + 21)
    ctx.fillStyle = stageDone > 0 ? '#34d399' : '#94a3b8'
    ctx.font = `600 13px ${FONT_STACK}`
    ctx.textAlign = 'right'
    ctx.fillText(`${stageDone}/${stageTotal}`, x + colW - 16, y + 21)
    ctx.textAlign = 'left'
    drawBar(ctx, x + 16, y + 32, colW - 32, 7, ratio, '#10b981')
  })

  // Footer
  ctx.strokeStyle = '#1e293b'
  ctx.lineWidth = 1
  ctx.beginPath()
  ctx.moveTo(52, 488)
  ctx.lineTo(W - 52, 488)
  ctx.stroke()

  ctx.fillStyle = '#94a3b8'
  ctx.font = `600 13px ${FONT_STACK}`
  ctx.fillText('github.com/rodson/learn-economics · 25 课开源金融理财与投资系统课', 52, 510)
  ctx.fillStyle = '#64748b'
  ctx.font = `400 12px ${FONT_STACK}`
  ctx.textAlign = 'right'
  ctx.fillText('仅作学习记录分享，不构成投资建议', W - 52, 510)
  ctx.textAlign = 'left'

  try {
    const link = document.createElement('a')
    link.download = `learn-economics-learning-card-${today}.png`
    link.href = canvas.toDataURL('image/png')
    link.click()
    return true
  } catch {
    return false
  }
}
