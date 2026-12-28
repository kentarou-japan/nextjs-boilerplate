import { ROOMS, type Room } from "./site";

/** 部屋の断面図。3室とも同じ縮尺（1m = 60）で描くので、広さをそのまま見比べられます。 */
const M = 60;
const VIEW_W = 570;
const FLOOR = 372;
const LARGEST = ROOMS[ROOMS.length - 1];

function PerchedOwl({ x, y, h }: { x: number; y: number; h: number }) {
  // 高さ100の座標で描き、実寸に縮める
  return (
    <g transform={`translate(${x} ${y}) scale(${h / 100}) translate(0 -100)`}>
      <path
        className="owl-body"
        d="M-25 6 L-15 13 Q0 7 15 13 L25 6 Q31 24 28 38 Q36 62 22 88 L8 98 L0 112 L-8 98 L-22 88 Q-36 62 -28 38 Q-31 24 -25 6Z"
      />
      <circle className="owl-eye" cx="-11" cy="30" r="7" />
      <circle className="owl-eye" cx="11" cy="30" r="7" />
    </g>
  );
}

function FlyingOwl({ x, y, span }: { x: number; y: number; span: number }) {
  return (
    <g transform={`translate(${x} ${y}) scale(${span / 200})`}>
      <path
        className="owl-body"
        d="M0 -18 Q13 -18 16 -5 Q48 -34 100 -20 Q88 -2 74 0 Q66 13 52 11 Q40 22 18 17 L10 40 L-10 40 L-18 17 Q-40 22 -52 11 Q-66 13 -74 0 Q-88 -2 -100 -20 Q-48 -34 -16 -5 Q-13 -18 0 -18Z"
      />
      <circle className="owl-eye" cx="-6" cy="-6" r="3.6" />
      <circle className="owl-eye" cx="6" cy="-6" r="3.6" />
    </g>
  );
}

export default function RoomSection({ room }: { room: Room }) {
  const w = room.width * M;
  const h = room.height * M;
  const left = 14;
  const top = FLOOR - h;
  const px = (m: number) => left + m * M;
  const py = (m: number) => FLOOR - m * M;
  const [high, low] = room.perches;
  const personX = px(room.width) - 34;

  return (
    <svg
      className="section-drawing"
      viewBox={`0 0 ${VIEW_W} 410`}
      role="img"
      aria-label={`${room.name}の断面図。幅${room.width}メートル、天井高${room.height}メートル。止まり木は高さ${high.y}メートルと${low.y}メートル。`}
    >
      {room !== LARGEST && (
        <path
          className="ghost"
          d={`M${left} ${FLOOR} v${-LARGEST.height * M} h${LARGEST.width * M} V${FLOOR}`}
        />
      )}
      <rect className="room-air" x={left} y={top} width={w} height={h} />
      <path className="flight" d={`M${px(high.x)} ${py(high.y)} Q${px((high.x + low.x) / 2)} ${py(low.y) + 18} ${px(low.x)} ${py(low.y)}`} />
      {room.perches.map((p, i) => (
        <g key={i}>
          <line className="post" x1={px(p.x)} y1={py(p.y)} x2={px(p.x)} y2={FLOOR} />
          <line className="perch" x1={px(p.x) - 24} y1={py(p.y)} x2={px(p.x) + 24} y2={py(p.y)} />
          <text x={px(p.x) + 7} y={FLOOR - 9}>{p.y}m</text>
        </g>
      ))}
      <PerchedOwl x={px(high.x)} y={py(high.y)} h={room.owl.height * M} />
      <FlyingOwl
        x={px((high.x + low.x) / 2)}
        y={(py(high.y) + py(low.y)) / 2 + 2}
        span={room.owl.span * M}
      />
      {/* 身長1.6mの人 */}
      <g className="person">
        <circle cx={personX} cy={FLOOR - 88} r="8" />
        <path d={`M${personX - 12} ${FLOOR - 52} Q${personX - 12} ${FLOOR - 77} ${personX} ${FLOOR - 77} Q${personX + 12} ${FLOOR - 77} ${personX + 12} ${FLOOR - 52} L${personX + 7} ${FLOOR} L${personX - 7} ${FLOOR}Z`} />
      </g>
      <path className="shell" d={`M${left} ${FLOOR} V${top} H${left + w} V${FLOOR}`} />
      <line className="ground" x1="0" y1={FLOOR} x2={VIEW_W} y2={FLOOR} />
      <text x={left} y={FLOOR + 26}>幅 {room.width}m</text>
      <text x={left} y={top - 12}>天井高 {room.height}m</text>
    </svg>
  );
}
