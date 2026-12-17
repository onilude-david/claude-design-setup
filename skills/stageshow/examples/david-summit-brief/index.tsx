import { Bar, Stage, Text, Window, Row, Button } from '../../kit'
import './card.css'

// Test for David's feed (10 Nov 2026): the summit's operations tool, simplified to the
// one thing that happens: the agent drafts the partner follow-ups, a person approves them.
// Real words only on the brief line and the follow-up being approved; partner names stay bars.
const ROWS: { selected?: boolean; name: number; amount: number }[] = [
  { name: 92, amount: 36 },
  { selected: true, name: 0, amount: 0 },
  { name: 70, amount: 44 },
  { name: 84, amount: 38 },
  { name: 64, amount: 48 },
  { name: 78, amount: 40 },
]
const NAV = ['Brief', 'Partners', 'Outreach', 'Venue']

export default function DavidSummitBrief() {
  return (
    <Stage width={400} height={300} compact={{ below: 400, width: 358, height: 300 }} className="sc-card"
      tokens={{ '--ss-accent': '#24478f', '--ss-accent-soft': '#e3e9f5', '--ss-accent-text': '#24478f' } as any}>
      {() => (
        <>
          <Window url="summit operations" className="sc-window">
            <aside className="sc-sidebar">
              <Bar w={20} h={20} r={6} tone={4} style={{ marginBottom: 10 }} />
              {NAV.map((label, i) => (
                <div key={i} className="sc-nav" data-on={i === 1 || undefined}>
                  <Bar w={10} h={10} r={3} tone={i === 1 ? 4 : 3} />
                  <Text className="sc-nav__label">{label}</Text>
                </div>
              ))}
            </aside>
            <div className="sc-main">
              <div className="sc-header">
                <Text className="sc-title">Follow-ups</Text>
                <Bar w={52} h={22} r={6} tone={2} />
              </div>
              <div className="sc-list">
                {ROWS.map((row, i) =>
                  row.selected ? (
                    <Row key={i} pad={0} selected className="sc-row" data-target="selected" lead={<Bar w={18} h={18} r={9} tone={4} />} title={<Text className="sc-name">Draft ready</Text>}>
                      <Text className="sc-rowamount">08:00</Text>
                    </Row>
                  ) : (
                    <Row key={i} pad={0} className="sc-row" lead={<Bar w={18} h={18} r={9} tone={2} />} title={<Bar w={row.name} tone={3} />}>
                      <Bar w={row.amount} tone={2} />
                    </Row>
                  ),
                )}
              </div>
            </div>
          </Window>

          <div className="sc-detail">
            <div className="sc-detail-head">
              <div className="sc-detail-who">
                <Text className="sc-detail-name">Partner follow-up</Text>
                <Bar w={64} h={5} tone={2} />
              </div>
            </div>
            {[48, 36].map((w, i) => (
              <div key={i} className="sc-detail-row">
                <Bar w={w} h={5} tone={3} />
                <Bar w={w - 12} h={5} tone={2} />
              </div>
            ))}
            <div className="sc-detail-row total">
              <Text className="sc-detail-label">Waiting for you</Text>
              <Button variant="primary" size="small" data-target="approve">Approve</Button>
            </div>
          </div>
        </>
      )}
    </Stage>
  )
}
