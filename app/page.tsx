import Image from "next/image";
import Estimate from "./_components/Estimate";
import MotionToggle from "./_components/MotionToggle";
import RoomSection from "./_components/RoomSection";
import Tabs from "./_components/Tabs";
import { ROOMS, SITE } from "./_components/site";

const NIGHT = [
  {
    time: "17:00",
    tab: "起きる",
    word: "Hoo.",
    image: "/images/wake.webp",
    alt: "夕暮れの窓辺で目を覚ました小さなフクロウ",
    title: ["カーテンは、", "日が落ちてから。"],
    body: "日没に合わせて、明かりをゆっくり落とします。目が覚めたら、体重をはかって最初の食事。初めての夜は、枝の上から部屋を見渡す時間をたっぷりとります。",
    note: "コキンメフクロウやシロフクロウなど、明るい時間に動く子には、昼の時間割をご用意します。",
  },
  {
    time: "22:00",
    tab: "飛ぶ",
    word: "Glide.",
    image: "/images/fly.webp",
    alt: "夜の木造ホールを滑空するメンフクロウ",
    title: ["ひと晩に一度、", "ホールを貸し切る。"],
    body: "奥行き24mの飛翔ホールを、1羽ずつ30分。ほかの子と顔を合わせることはありません。飛ぶ気分でなければ、枝の上で過ごすだけでもかまいません。",
    note: "飛翔ホールの利用は、ふだんから室内で飛んでいる子に限ります。",
  },
  {
    time: "5:00",
    tab: "眠る",
    word: "Hush.",
    image: "/images/sleep.webp",
    alt: "朝の光のなか、枝の上で眠るモリフクロウ",
    title: ["朝いちばんに、", "夜をつくり直す。"],
    body: "空が白むころ、客室の遮光幕を閉めます。日中の廊下は立ち入りを止め、清掃も夕方まで行いません。次に起きるまで、部屋はずっと夜のままです。",
    note: "室温と湿度は、眠っているあいだも扉の外から確認します。",
  },
];

const CARE = [
  ["食事", "いつもの献立で", "マウス、ウズラ、ヒヨコを冷凍で常備。種類と量、切り分け方まで、ふだんの食事に合わせます。"],
  ["体重", "毎日、同じ時刻に", "体重の変化は、体調を知る手がかりです。1g単位ではかり、到着日からの推移をお伝えします。"],
  ["距離", "むやみに触れない", "スタッフから手を伸ばすことはしません。写真撮影や見学のための展示も、お断りしています。"],
  ["医療", "鳥を診る病院と", "猛禽類を診られる動物病院と連携。気になる様子があれば、昼夜を問わずご連絡します。"],
];

const LOG = [
  ["17:10", "起床。体重 512g（昨日より +3g）"],
  ["17:40", "ウズラを完食。羽づくろいを20分"],
  ["22:15", "飛翔ホールへ。端から端まで4往復"],
  ["2:30", "窓辺の枝で外を観察。鳴き声3回"],
  ["5:20", "いつもの枝で就寝"],
];

const OWNERS = [
  ["同じ部屋で", "付き添い泊", "客室の一角に、低い寝台と読書灯を置きました。1室2名まで。同じ時間に起きて、同じ朝に眠れます。"],
  ["夜の食堂で", "深夜1時の夕食", "人の食堂は19時から深夜2時まで。信州の野菜と温かい汁物を、夜ふけの体にちょうどいい量で。"],
  ["離れた場所で", "お預けの旅", "フクロウだけの宿泊もできます。夜明けに届く宿泊日誌で、その夜の過ごし方をお読みください。"],
];

const FAQ = [
  ["どんなフクロウでも泊まれますか？", "人の暮らしに慣れ、健康状態の良い子をお迎えしています。ご予約時に、種類・年齢・体重・持病をお知らせください。入手の経緯がわかる書類や、種によっては登録票の写しを確認します。"],
  ["ほかのフクロウと一緒になりませんか？", "客室は1羽につき1室です。飛翔ホールも入れ替え制で、鉢合わせしないように時間を空けています。"],
  ["犬や猫、ほかの鳥も同伴できますか？", "フクロウ専門のため、ほかの動物はご同伴いただけません。においや気配が負担になることを避けるためです。"],
  ["到着と出発は何時ですか？", "到着は16:00から20:00、出発は18:00から21:00です。眠っている時間を避けるため、日中の移動はお受けしていません。"],
  ["体調をくずしたときは？", "すぐに飼い主さまへ連絡し、かかりつけの病院か連携先の病院で診察を受けます。くしゃみ、食欲不振など気になる様子がある場合は、出発前にご相談ください。"],
];

export default function Home() {
  return (
    <>
      <a className="skip" href="#main">
        本文へ移動
      </a>
      <div className="backdrop" aria-hidden="true">
        <Image src="/images/forest.webp" alt="" fill sizes="100vw" />
      </div>

      <div className="night-intro">
        <p>
          {SITE.name} <em>Night journal.</em>
        </p>
        <span>フクロウと、夜を過ごす人のために。</span>
      </div>

      <div className="journal-shell" id="top">
        <header className="site-header">
          <a className="brand" href="#top" aria-label={`${SITE.nameJa} トップ`}>
            {SITE.nameJa}
          </a>
          <nav aria-label="メインメニュー">
            <a href="#rooms" className="desktop-nav">客室</a>
            <a href="#care" className="desktop-nav">お世話</a>
            <a href="#access" className="desktop-nav">アクセス</a>
            <MotionToggle />
            <a className="nav-book" href="#reserve">料金を見る</a>
          </nav>
        </header>

        <main id="main">
          <section className="hero" aria-labelledby="hero-title">
            <div className="hero-bg">
              <Image
                src="/images/hero.webp"
                alt="森を望む客室で、枝にとまるワシミミズク"
                fill
                priority
                sizes="(max-width: 1240px) 100vw, 1240px"
              />
            </div>
            <p className="hero-masthead" aria-hidden="true">{SITE.name}</p>
            <h1 id="hero-title">
              <span>おやすみは、</span>
              <span>朝になってから。</span>
            </h1>
            <div className="hero-caption">
              <p>
                フクロウのための、全7室のホテル。
                <br />
                夕方に起きて、夜に飛び、夜明けに眠る。
                <br />
                その暮らしに、宿のほうが合わせます。
              </p>
              <a href="#journal" className="hero-discover">
                ひと晩を、のぞいてみる <span aria-hidden="true">↓</span>
              </a>
            </div>
            <div className="hero-bottom">
              <span>フクロウ専門ホテル｜全7室</span>
              <span>
                1羽1泊 <b>38,000</b> 円〜
              </span>
            </div>
          </section>

          <div className="marquee" aria-hidden="true">
            <div className="marquee-track">
              {[0, 1].map((i) => (
                <span key={i}>
                  WAKE AT DUSK. <i>FLY AT MIDNIGHT.</i> SLEEP AT DAWN.&ensp;●&ensp;WAKE AT DUSK. <i>FLY AT MIDNIGHT.</i> SLEEP AT DAWN.&ensp;●&ensp;
                </span>
              ))}
            </div>
          </div>

          <section className="intro wrap space" id="journal">
            <h2 data-reveal>
              主役は、
              <br />
              羽のあるお客さま。
            </h2>
            <div className="intro-copy" data-reveal>
              <p>
                人の宿は、夜に静まり、朝に動き出します。多くのフクロウにとっては、ちょうど反対です。
              </p>
              <p>
                宵ノ木は、館内の時計をまるごと夜型にしました。灯り、食事、清掃、スタッフの勤務まで、すべてフクロウの一日に沿って動きます。
              </p>
              <dl className="fact-row">
                <div><dt>1羽1室</dt><dd>貸し切りの個室</dd></div>
                <div><dt>夜どおし</dt><dd>世話係が常駐</dd></div>
                <div><dt>人も一緒に</dt><dd>付き添い2名</dd></div>
              </dl>
            </div>
          </section>

          <section className="experiences" id="night" aria-labelledby="night-title">
            <div className="wrap experience-head">
              <h2 id="night-title">
                日が落ちたら、
                <br />
                一日のはじまり。
              </h2>
            </div>
            <Tabs
              className="experience-tabs"
              label="ひと晩の過ごし方"
              items={NIGHT.map((n) => ({
                label: (
                  <>
                    <b>{n.time}</b> {n.tab}
                  </>
                ),
                panel: (
                  <div className="experience-panel">
                    <figure className="experience-photo">
                      <Image src={n.image} alt={n.alt} fill sizes="(max-width: 700px) 100vw, 640px" />
                    </figure>
                    <div className="experience-copy">
                      <span className="display-word" aria-hidden="true">{n.word}</span>
                      <h3>{n.title[0]}<br />{n.title[1]}</h3>
                      <p>{n.body}</p>
                      <p className="small-note">{n.note}</p>
                    </div>
                  </div>
                ),
              }))}
            />
          </section>

          <section className="silence" aria-labelledby="silence-title">
            <Image src="/images/hall.webp" alt="月明かりが差す、吹き抜けの飛翔ホール" fill sizes="(max-width: 1240px) 100vw, 1240px" />
            <h2 id="silence-title" className="wrap" data-reveal>
              聞こえるのは、
              <br />
              森と、自分の羽音だけ。
            </h2>
            <div className="silence-bottom wrap">
              <p className="display-word" aria-hidden="true">Silence.</p>
              <p>
                フクロウの耳は、雪の下を歩くネズミの音も聞き分けるといわれます。だから床は厚い羊毛、扉は音の出ない引き戸。スタッフはフェルト底の靴で歩きます。
              </p>
            </div>
          </section>

          <section className="rooms space" id="rooms" aria-labelledby="rooms-title">
            <div className="wrap">
              <div className="rooms-heading" data-reveal>
                <p className="huge-type" aria-hidden="true">ROOM<br /><em>TO FLY.</em></p>
                <div>
                  <h2 id="rooms-title">翼の幅から、<br />部屋を選ぶ。</h2>
                  <p>客室は3種類。床の広さよりも、天井の高さと枝の間隔を先に決めました。図は同じ縮尺で、点線はいちばん大きな「みね」の輪郭です。</p>
                </div>
              </div>
              <Tabs
                className="room-tabs"
                label="客室を選択"
                items={ROOMS.map((r) => ({
                  label: (
                    <>
                      <b>{r.name}</b> <span>{r.size}のフクロウに</span>
                    </>
                  ),
                  panel: (
                    <div className="room-panel">
                      <RoomSection room={r} />
                      <div className="room-copy">
                        <h3>{r.title}</h3>
                        <p>{r.body}</p>
                        <ul>{r.features.map((f) => <li key={f}>{f}</li>)}</ul>
                        <p className="room-price">
                          <span>{r.species}</span>
                          1泊 <b>{r.price.toLocaleString("ja-JP")}</b> 円〜
                        </p>
                      </div>
                    </div>
                  ),
                }))}
              />
            </div>
          </section>

          <section className="care wrap space" id="care">
            <div className="care-top">
              <div data-reveal>
                <p className="display-word" aria-hidden="true">Gentle hands.</p>
                <h2>手をかけて、<br />手は出しすぎない。</h2>
              </div>
              <figure>
                <Image src="/images/scale.webp" width={1200} height={800} sizes="(max-width: 700px) 90vw, 480px" alt="真鍮のはかりの上で体重をはかる小さなフクロウ" />
                <figcaption>夕方の体重測定。乗ってくれるまで待ちます。</figcaption>
              </figure>
            </div>
            <div className="care-grid">
              {CARE.map(([label, title, body]) => (
                <article key={label}>
                  <span>{label}</span>
                  <h3>{title}</h3>
                  <p>{body}</p>
                </article>
              ))}
            </div>
            <details className="packing">
              <summary>お持ちいただくもの</summary>
              <p>使い慣れた止まり木や足革、移動用のケース、常用薬、健康診断の記録。においのついた布が1枚あると、初日から落ち着きやすくなります。</p>
            </details>
          </section>

          <section className="log space" aria-labelledby="log-title">
            <div className="wrap log-grid">
              <div data-reveal>
                <p className="display-word" aria-hidden="true">Dear you,</p>
                <h2 id="log-title">夜明けに届く、<br />宿泊日誌。</h2>
                <p>
                  お預かりした夜の様子を、担当の世話係が書きとめます。飼い主さまが目を覚ますころに、写真を添えてお送りします。
                </p>
              </div>
              <div className="log-sheet">
                <p className="log-title">
                  メンフクロウ「しろ」さま <span>2泊目の記入例</span>
                </p>
                <ol>
                  {LOG.map(([time, text]) => (
                    <li key={time}><time>{time}</time><span>{text}</span></li>
                  ))}
                </ol>
              </div>
            </div>
          </section>

          <section className="owners wrap space">
            <div className="owners-heading" data-reveal>
              <h2>人のための、<br />夜ふかしの支度。</h2>
              <p>そばにいても、離れていても。<br />飼い主さまの夜も整えています。</p>
            </div>
            <div className="owners-grid">
              {OWNERS.map(([where, title, body]) => (
                <article key={title}>
                  <p className="where">{where}</p>
                  <h3>{title}</h3>
                  <p>{body}</p>
                </article>
              ))}
            </div>
          </section>

          <section className="access space" id="access">
            <div className="wrap">
              <h2 data-reveal>移動は、<br />日が傾いてから。</h2>
              <div className="access-grid">
                <article>
                  <h3>電車で</h3>
                  <p>新宿駅からJR特急「あずさ」で茅野駅へ。駅からは、振動と音をおさえた専用車でお迎えします。</p>
                  <p className="small-note">鳥を連れての乗車は、各鉄道会社の持ち込み条件を事前にご確認ください。</p>
                </article>
                <article>
                  <h3>車で</h3>
                  <p>中央自動車道・諏訪ICまたは諏訪南ICから八ヶ岳方面へ。玄関の屋根下で、外気に触れずに降りられます。</p>
                  <p className="small-note">11月から4月は、冬用タイヤをご用意ください。</p>
                </article>
                <article>
                  <h3>お迎えの車で</h3>
                  <p>ご自宅までお迎えにあがります。温度を保った車内に1羽ずつ、暗く静かな状態でお連れします。</p>
                  <p className="small-note">対象地域と料金は、ご予約時にご案内します。</p>
                </article>
              </div>
            </div>
          </section>

          <section className="reserve" id="reserve" aria-labelledby="reserve-title">
            <div className="reserve-photo">
              <Image src="/images/exterior.webp" alt="夜明けの森に建つ、焼杉の外壁のホテル" fill sizes="(max-width: 1240px) 100vw, 1240px" />
            </div>
            <div className="reserve-title wrap">
              <p className="display-word" aria-hidden="true">Stay up late.</p>
              <h2 id="reserve-title">今夜は、どの枝で眠ろう。</h2>
            </div>
            <Estimate />
          </section>

          <section className="faq wrap space">
            <h2>ご予約の前に。</h2>
            {FAQ.map(([q, a]) => (
              <details key={q}>
                <summary>{q}</summary>
                <p>{a}</p>
              </details>
            ))}
          </section>
        </main>

        <footer className="site-footer">
          <div className="wrap">
            <a href="#top" className="footer-logo" aria-label="ページの先頭へ">{SITE.name}</a>
            <div className="footer-details">
              <p>フクロウ専門ホテル {SITE.nameJa}<br />長野・八ヶ岳のふもとの森</p>
              <p>掲載の施設・料金・サービスは制作見本です。<br />写真はAIで生成したイメージです。</p>
            </div>
          </div>
        </footer>
      </div>

      <a className="mobile-book" href="#reserve">客室の料金を見る</a>
    </>
  );
}
