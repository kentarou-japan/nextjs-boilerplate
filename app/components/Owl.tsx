type OwlProps = {
  className?: string;
  body?: string;
  face?: string;
  eye?: string;
  blink?: boolean;
  title?: string;
};

/** 手描き風のフクロウ。まぶたが数秒おきにまばたきする。 */
export default function Owl({
  className,
  body = "var(--forest)",
  face = "var(--paper-2)",
  eye = "var(--amber)",
  blink = true,
  title = "フクロウのイラスト",
}: OwlProps) {
  const chevrons = [
    [92, 196], [120, 196], [148, 196],
    [106, 214], [134, 214],
    [92, 232], [120, 232], [148, 232],
    [106, 250], [134, 250],
  ];
  return (
    <svg className={className} viewBox="0 0 240 300" role="img" aria-label={title}>
      <path d="M62 78 L46 18 L100 58 Z" fill={body} />
      <path d="M178 78 L194 18 L140 58 Z" fill={body} />
      <path
        d="M120 40 C178 40 206 82 206 142 C206 226 170 284 120 284 C70 284 34 226 34 142 C34 82 62 40 120 40 Z"
        fill={body}
      />
      {/* wings */}
      <path d="M40 150 C30 200 52 250 84 270 C70 236 62 196 64 160 Z" fill="rgba(0,0,0,.18)" />
      <path d="M200 150 C210 200 188 250 156 270 C170 236 178 196 176 160 Z" fill="rgba(0,0,0,.18)" />
      {/* facial discs */}
      <circle cx="82" cy="122" r="44" fill={face} />
      <circle cx="158" cy="122" r="44" fill={face} />
      {[82, 158].map((cx, i) => (
        <g key={cx}>
          <circle cx={cx} cy="122" r="27" fill={eye} />
          <circle cx={cx} cy="122" r="13" fill="var(--ink)" />
          <circle cx={cx + 6} cy="115" r="4.5" fill="#fff" opacity=".9" />
          {blink && (
            <rect
              className="owl-lid"
              style={{ animationDelay: `${i * 0.04}s` }}
              x={cx - 30}
              y="92"
              width="60"
              height="60"
              rx="30"
              fill={face}
            />
          )}
        </g>
      ))}
      <path d="M110 150 L130 150 L120 176 Z" fill="var(--amber-deep)" />
      {chevrons.map(([x, y]) => (
        <path
          key={`${x}-${y}`}
          d={`M${x - 8} ${y} q8 9 16 0`}
          fill="none"
          stroke={face}
          strokeWidth="2.4"
          strokeLinecap="round"
          opacity=".55"
        />
      ))}
      <path d="M96 282 v12 M104 282 v12 M136 282 v12 M144 282 v12" stroke="var(--amber-deep)" strokeWidth="4" strokeLinecap="round" />
    </svg>
  );
}
