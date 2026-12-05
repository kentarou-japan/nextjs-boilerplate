import Owl from "./components/Owl";

const nav = [
  { href: "#concept", label: "名前のはなし" },
  { href: "#contents", label: "特徴" },
  { href: "#menu", label: "メニュー" },
  { href: "#staff", label: "スタイリスト" },
  { href: "#access", label: "アクセス" },
];

const names = [
  {
    kanji: "不苦労",
    reading: "ふくろう",
    title: "髪の苦労を、持ち帰らせない。",
    body: "朝のブローに20分。雨の日のうねり。伸びてきた根元。毎日のちいさな苦労を、カットの設計とホームケアの提案で、ひとつずつ減らしていきます。",
  },
  {
    kanji: "福来郎",
    reading: "ふくろう",
    title: "帰り道に、福がくるように。",
    body: "鏡に映る自分が少し好きになると、その夜の帰り道が少し明るくなる。私たちは、そのささやかな「いいこと」を仕上げにお渡ししたいと思っています。",
  },
  {
    kanji: "夜目",
    reading: "よめ",
    title: "暗がりでも、癖を見抜く。",
    body: "フクロウは夜目がきき、首は270°まわります。乾いた髪・濡れた髪・横顔・後ろ姿。全方位から見て、生えぐせや毛流れを見極めてから鋏を入れます。",
  },
];

const contents = [
  {
    no: "01",
    en: "Night Salon",
    title: "22時まで、ひらいています。",
    body: "最終受付は20:30。仕事帰りでも、慌てずに座れる時間に。夜の枠は照明を落とし、音楽も静かに。",
    page: "p.08",
  },
  {
    no: "02",
    en: "Two Seats Only",
    title: "席は2つだけ。",
    body: "同じ時間に担当するのはひとりだけ。カウンセリングから仕上げまで、同じスタイリストが最後まで。",
    page: "p.12",
  },
  {
    no: "03",
    en: "Mimizuku Counseling",
    title: "ミミズク・カウンセリング。",
    body: "耳を澄ますように、15分かけてお話をうかがいます。マイクロスコープで頭皮と毛先を一緒に確認します。",
    page: "p.16",
  },
  {
    no: "04",
    en: "Quiet Care",
    title: "話さなくても、大丈夫。",
    body: "予約時に「静かに過ごしたい」を選べます。会話は最小限に。眠ってしまっても、もちろん。",
    page: "p.20",
  },
];

const menu = [
  {
    cat: "Cut",
    ja: "カット",
    items: [
      { name: "カット（シャンプー・ブロー込み）", price: "6,600" },
      { name: "前髪カット", price: "1,650" },
      { name: "メンズカット", price: "5,500" },
      { name: "学生カット（高校生まで）", price: "4,400" },
    ],
  },
  {
    cat: "Color",
    ja: "カラー",
    items: [
      { name: "リタッチカラー（根元5cmまで）", price: "6,050" },
      { name: "フルカラー", price: "8,800" },
      { name: "白髪ぼかしハイライト", price: "13,200" },
      { name: "夜色ブラウン（季節限定）", price: "9,900" },
    ],
  },
  {
    cat: "Care",
    ja: "ケア",
    items: [
      { name: "森のトリートメント（3ステップ）", price: "4,950" },
      { name: "うねりケア・縮毛矯正", price: "17,600" },
      { name: "ふくろうヘッドスパ 30分", price: "5,500" },
      { name: "ふくろうヘッドスパ 60分", price: "9,900" },
    ],
  },
];

const staff = [
  {
    role: "店主 / スタイリスト",
    name: "森野 ふくみ",
    kana: "Fukumi Morino",
    nick: "メンフクロウ",
    body: "表参道のサロンで14年。朝から晩まで走り回る日々のなかで、「ひとりの髪とちゃんと向き合える場所」をつくりたくて、この店をひらきました。得意はショートとボブ、くせ毛を活かすカット。",
    colors: { body: "#b98a55", face: "#f6eee2", eye: "#2a2420" },
  },
  {
    role: "スタイリスト / スパニスト",
    name: "夜野 ミミ",
    kana: "Mimi Yoruno",
    nick: "ミミズク",
    body: "ヘッドスパの指名がいちばん多いスタイリスト。眠ってしまうお客さまがいちばん多い、とも言います。カラーは透明感のある暗めトーンが得意。",
    colors: { body: "#5b5146", face: "#e9dfcd", eye: "#d79a35" },
  },
];

const voices = [
  {
    text: "朝のブローが20分から5分になりました。名前のとおり、本当に苦労が減った。",
    who: "30代・会社員",
  },
  {
    text: "21時に予約できる美容室を、ずっと探していました。帰り道が少し楽しみになります。",
    who: "40代・看護師",
  },
  {
    text: "「話さなくていい」を選べるのがうれしい。スパの途中で毎回眠ってしまいます。",
    who: "20代・デザイナー",
  },
];

const flow = [
  { step: "予約", body: "Web・LINE・お電話で。時間と「静かに過ごす」の希望を選びます。" },
  { step: "カウンセリング", body: "乾いた状態で15分。マイクロスコープで頭皮と毛先を一緒に見ます。" },
  { step: "施術", body: "最後まで同じスタイリストが担当。ほかのお客さまと重なりません。" },
  { step: "ホームケア", body: "明日からの乾かし方を、あなたの癖に合わせてお伝えします。" },
];

const faqs = [
  {
    q: "当日の予約はできますか？",
    a: "空きがあれば、当日でもご予約いただけます。夜の枠は埋まりやすいため、LINEで前日までのご予約がおすすめです。",
  },
  {
    q: "子ども連れでも大丈夫ですか？",
    a: "はい。個室のような2席のつくりなので、お子さまと一緒でも気兼ねなくお過ごしいただけます。ベビーカーのまま入店できます。",
  },
  {
    q: "本物のフクロウはいますか？",
    a: "いません。いるのは、店内の置き物が37羽と、フクロウ好きのスタイリストがふたりです。",
  },
  {
    q: "キャンセルの連絡はいつまでですか？",
    a: "前日の22時までにご連絡ください。当日のキャンセルは、次回以降のご予約で調整させていただく場合があります。",
  },
];

export default function Home() {
  return (
    <>
      <header className="site-header">
        <a href="#top" className="logo" aria-label="フクロウ美容院 トップへ">
          <Owl className="logo-owl" blink={false} title="" />
          <span className="logo-text">
            <span className="logo-en">FUKURŌ</span>
            <span className="logo-ja">フクロウ美容院</span>
          </span>
        </a>
        <nav className="site-nav" aria-label="メインメニュー">
          {nav.map((n) => (
            <a key={n.href} href={n.href}>
              {n.label}
            </a>
          ))}
        </nav>
        <a href="#reserve" className="btn btn-small">
          予約する
        </a>
      </header>

      <main id="top">
        {/* ───────── HERO / 表紙 ───────── */}
        <section className="hero">
          <div className="hero-meta">
            <span>No.01</span>
            <span>Winter Issue 2026</span>
            <span>特集　夜の美容室</span>
          </div>

          <h1 className="hero-masthead" aria-label="FUKURŌ フクロウ美容院">
            FUKUR<span className="macron">Ō</span>
          </h1>

          <div className="hero-body">
            <p className="hero-vertical">
              夜の森で、
              <br />
              髪をととのえる。
            </p>

            <div className="hero-visual">
              <div className="moon" aria-hidden="true" />
              <div className="stars" aria-hidden="true">
                {Array.from({ length: 14 }).map((_, i) => (
                  <span
                    key={i}
                    style={{ left: `${(i * 37) % 100}%`, top: `${(i * 53) % 100}%`, animationDelay: `${i * 0.3}s` }}
                  />
                ))}
              </div>
              <Owl className="hero-owl" title="枝にとまり、まばたきをするフクロウ" />
              <div className="branch" aria-hidden="true" />
            </div>

            <div className="hero-lead">
              <p className="kicker">Cover Story</p>
              <p className="hero-copy">
                22時まで。
                <br />
                2席だけの、
                <br />
                ちいさな美容室。
              </p>
              <p className="hero-text">
                髪の苦労を、持ち帰らせない。
                <br />
                夜目のきくフクロウのように、
                <br />
                あなたの髪の癖を見極めます。
              </p>
              <a href="#reserve" className="btn">
                今夜の空きを見る
                <span aria-hidden="true">→</span>
              </a>
            </div>
          </div>

          <div className="ticker" aria-hidden="true">
            <div className="ticker-track">
              {Array.from({ length: 2 }).map((_, k) => (
                <span key={k}>
                  OPEN 11:00 — 22:00　✦　完全予約制　✦　2 SEATS ONLY　✦　西荻窪駅 徒歩4分　✦　火曜定休　✦
                </span>
              ))}
            </div>
          </div>
        </section>

        {/* ───────── CONCEPT / 名前のはなし ───────── */}
        <section id="concept" className="section concept">
          <div className="section-head" data-reveal>
            <p className="section-no">Feature 01</p>
            <h2 className="section-title">
              <span className="en">Why “Fukurō”?</span>
              店の名前の、3つのはなし。
            </h2>
          </div>
          <div className="names">
            {names.map((n, i) => (
              <article key={n.kanji} className="name-card" data-reveal style={{ transitionDelay: `${i * 0.12}s` }}>
                <p className="name-reading">{n.reading}</p>
                <p className="name-kanji">{n.kanji}</p>
                <h3>{n.title}</h3>
                <p>{n.body}</p>
              </article>
            ))}
          </div>
        </section>

        {/* ───────── CONTENTS / 特徴（目次風） ───────── */}
        <section id="contents" className="section toc-section">
          <div className="section-head" data-reveal>
            <p className="section-no">Contents</p>
            <h2 className="section-title">
              <span className="en">In This Issue</span>
              フクロウ美容院の、4つのこと。
            </h2>
          </div>
          <ol className="toc">
            {contents.map((c) => (
              <li key={c.no} className="toc-item" data-reveal>
                <span className="toc-no">{c.no}</span>
                <div className="toc-main">
                  <p className="toc-en">{c.en}</p>
                  <h3>{c.title}</h3>
                  <p className="toc-body">{c.body}</p>
                </div>
                <span className="toc-page">{c.page}</span>
              </li>
            ))}
          </ol>
        </section>

        {/* ───────── NIGHT ───────── */}
        <section className="night" aria-labelledby="night-title">
          <div className="night-sky" aria-hidden="true">
            {Array.from({ length: 40 }).map((_, i) => (
              <span
                key={i}
                style={{ left: `${(i * 41) % 100}%`, top: `${(i * 29) % 100}%`, animationDelay: `${i * 0.17}s` }}
              />
            ))}
          </div>
          <div className="night-inner" data-reveal>
            <p className="kicker kicker-light">Night Salon　20:00 — 22:00</p>
            <h2 id="night-title" className="night-title">
              仕事のあとに、
              <br />
              静かな一時間を。
            </h2>
            <p className="night-text">
              20時からの「夜の枠」は、照明をひとつ落として、音楽を小さくします。
              <br />
              シャンプー台から見上げる天井には、ちいさな星。
              <br />
              ここでは、急がなくていい。
            </p>
            <dl className="night-data">
              <div>
                <dt>最終受付</dt>
                <dd>20:30</dd>
              </div>
              <div>
                <dt>同時刻の予約</dt>
                <dd>1名</dd>
              </div>
              <div>
                <dt>夜の枠の追加料金</dt>
                <dd>0円</dd>
              </div>
            </dl>
          </div>
        </section>

        {/* ───────── MENU ───────── */}
        <section id="menu" className="section menu">
          <div className="section-head" data-reveal>
            <p className="section-no">Feature 02</p>
            <h2 className="section-title">
              <span className="en">Menu &amp; Price</span>
              メニューと料金
            </h2>
            <p className="section-note">価格はすべて税込です。ロング料金はいただきません。</p>
          </div>
          <div className="menu-grid">
            {menu.map((m, i) => (
              <div key={m.cat} className="menu-block" data-reveal style={{ transitionDelay: `${i * 0.1}s` }}>
                <h3 className="menu-cat">
                  <span className="en">{m.cat}</span>
                  <span className="ja">{m.ja}</span>
                </h3>
                <ul>
                  {m.items.map((it) => (
                    <li key={it.name} className="menu-item">
                      <span className="menu-name">{it.name}</span>
                      <span className="menu-leader" aria-hidden="true" />
                      <span className="menu-price">¥{it.price}</span>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
          <div className="menu-recommend" data-reveal>
            <p className="kicker">Editor’s Pick</p>
            <p className="menu-recommend-title">はじめての方へ「不苦労セット」</p>
            <p className="menu-recommend-body">
              カット＋森のトリートメント＋ふくろうヘッドスパ30分
              <span className="price-old">¥17,050</span>
              <span className="price-new">¥13,200</span>
            </p>
          </div>
        </section>

        {/* ───────── STAFF ───────── */}
        <section id="staff" className="section staff">
          <div className="section-head" data-reveal>
            <p className="section-no">Feature 03</p>
            <h2 className="section-title">
              <span className="en">Interview</span>
              鋏をもつ、2羽のフクロウ。
            </h2>
          </div>
          <div className="staff-grid">
            {staff.map((s) => (
              <article key={s.name} className="staff-card" data-reveal>
                <div className="staff-portrait">
                  <Owl className="staff-owl" {...s.colors} title={`${s.name}の似顔絵（${s.nick}）`} />
                  <span className="staff-nick">愛称　{s.nick}</span>
                </div>
                <div className="staff-text">
                  <p className="staff-role">{s.role}</p>
                  <h3 className="staff-name">{s.name}</h3>
                  <p className="staff-kana">{s.kana}</p>
                  <p>{s.body}</p>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* ───────── VOICE ───────── */}
        <section className="section voice">
          <div className="section-head" data-reveal>
            <p className="section-no">Letters</p>
            <h2 className="section-title">
              <span className="en">From Our Guests</span>
              お客さまからの、おたより。
            </h2>
          </div>
          <div className="voice-grid">
            {voices.map((v, i) => (
              <figure key={v.who} className="voice-card" data-reveal style={{ transitionDelay: `${i * 0.12}s` }}>
                <blockquote>{v.text}</blockquote>
                <figcaption>— {v.who}</figcaption>
              </figure>
            ))}
          </div>
        </section>

        {/* ───────── FLOW ───────── */}
        <section className="section flow">
          <div className="section-head" data-reveal>
            <p className="section-no">How To</p>
            <h2 className="section-title">
              <span className="en">Your Visit</span>
              ご来店の流れ
            </h2>
          </div>
          <ol className="flow-list">
            {flow.map((f, i) => (
              <li key={f.step} data-reveal style={{ transitionDelay: `${i * 0.1}s` }}>
                <span className="flow-no">{String(i + 1).padStart(2, "0")}</span>
                <h3>{f.step}</h3>
                <p>{f.body}</p>
              </li>
            ))}
          </ol>
        </section>

        {/* ───────── FAQ ───────── */}
        <section className="section faq">
          <div className="section-head" data-reveal>
            <p className="section-no">Q &amp; A</p>
            <h2 className="section-title">
              <span className="en">Questions</span>
              よくあるご質問
            </h2>
          </div>
          <div className="faq-list" data-reveal>
            {faqs.map((f) => (
              <details key={f.q} className="faq-item">
                <summary>
                  <span className="faq-q">Q.</span>
                  {f.q}
                </summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </section>

        {/* ───────── ACCESS ───────── */}
        <section id="access" className="section access">
          <div className="section-head" data-reveal>
            <p className="section-no">Information</p>
            <h2 className="section-title">
              <span className="en">Access</span>
              森の小径の、2階です。
            </h2>
          </div>
          <div className="access-grid">
            <dl className="info" data-reveal>
              <div>
                <dt>店名</dt>
                <dd>フクロウ美容院 FUKURŌ</dd>
              </div>
              <div>
                <dt>住所</dt>
                <dd>東京都杉並区西荻北3丁目 森の小径ビル2F</dd>
              </div>
              <div>
                <dt>アクセス</dt>
                <dd>JR中央線「西荻窪」北口より徒歩4分</dd>
              </div>
              <div>
                <dt>営業時間</dt>
                <dd>
                  11:00 — 22:00
                  <small>（最終受付 カット20:30 / カラー19:30）</small>
                </dd>
              </div>
              <div>
                <dt>定休日</dt>
                <dd>毎週火曜・第3水曜</dd>
              </div>
              <div>
                <dt>席数</dt>
                <dd>2席（完全予約制）</dd>
              </div>
            </dl>
            <div className="map" data-reveal aria-label="西荻窪駅北口からお店までの略地図" role="img">
              <svg viewBox="0 0 400 300" aria-hidden="true">
                <rect width="400" height="300" fill="var(--paper-2)" />
                <path d="M0 230 H400" stroke="var(--ink)" strokeWidth="10" opacity=".85" />
                <path d="M0 230 H400" stroke="var(--paper)" strokeWidth="4" strokeDasharray="14 12" />
                <path d="M120 0 V300" stroke="#fff" strokeWidth="16" />
                <path d="M120 120 H400" stroke="#fff" strokeWidth="12" />
                <path d="M250 120 C270 90 300 80 330 60" stroke="#fff" strokeWidth="8" fill="none" />
                {[
                  [40, 60], [70, 150], [190, 60], [210, 170], [350, 170], [370, 30], [30, 280], [300, 270],
                ].map(([x, y]) => (
                  <circle key={`${x}-${y}`} cx={x} cy={y} r="14" fill="var(--moss)" opacity=".35" />
                ))}
                <rect x="70" y="212" width="100" height="36" rx="4" fill="var(--forest)" />
                <text x="120" y="236" textAnchor="middle" fontSize="14" fill="var(--paper)" fontFamily="var(--sans)">
                  西荻窪駅
                </text>
                <path
                  d="M120 210 V120 H300 C310 112 316 104 318 96"
                  stroke="var(--amber)"
                  strokeWidth="3"
                  strokeDasharray="6 6"
                  fill="none"
                />
                <circle cx="320" cy="88" r="16" fill="var(--amber)" />
                <circle cx="315" cy="86" r="3" fill="var(--ink)" />
                <circle cx="325" cy="86" r="3" fill="var(--ink)" />
                <text x="320" y="56" textAnchor="middle" fontSize="13" fill="var(--ink)" fontFamily="var(--sans)" fontWeight="700">
                  FUKURŌ
                </text>
                <text x="150" y="112" fontSize="11" fill="var(--ink)" opacity=".6" fontFamily="var(--sans)">
                  北口商店街
                </text>
              </svg>
            </div>
          </div>
        </section>

        {/* ───────── RESERVE ───────── */}
        <section id="reserve" className="reserve">
          <div className="reserve-inner" data-reveal>
            <Owl className="reserve-owl" title="予約を待つフクロウ" />
            <p className="kicker kicker-light">Reservation</p>
            <h2 className="reserve-title">今夜、予約をひとつ。</h2>
            <p className="reserve-text">
              ご予約は24時間、WebとLINEで承ります。
              <br />
              お電話は営業時間内にどうぞ。
            </p>
            <div className="reserve-actions">
              <a href="#reserve" className="btn btn-amber">
                Webで予約する <span aria-hidden="true">→</span>
              </a>
              <a href="#reserve" className="btn btn-ghost">
                LINEで予約する
              </a>
              <a href="tel:0300000000" className="reserve-tel">
                <span>TEL</span> 03-0000-0000
              </a>
            </div>
          </div>
        </section>
      </main>

      <footer className="site-footer">
        <div className="footer-logo">
          <span className="logo-en">FUKURŌ</span>
          <span className="logo-ja">フクロウ美容院</span>
        </div>
        <p className="footer-note">
          ※ 本サイトは架空の美容院を題材にしたデモサイトです。店舗情報・料金・お客さまの声はすべて架空のものです。
        </p>
        <p className="copyright">© 2026 FUKURŌ hair salon</p>
      </footer>
    </>
  );
}
