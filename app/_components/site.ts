/** 施設名・料金・連絡先はここだけ書き換えれば全体に反映されます。 */
export const SITE = {
  name: "YOINOKI",
  nameJa: "宵ノ木",
  /** 予約を受けるメールアドレス。空のあいだは「受付準備中」と表示します。 */
  reserveEmail: "",
};

export type RoomId = "s" | "m" | "l";

export type Room = {
  id: RoomId;
  name: string;
  size: string;
  species: string;
  price: number;
  /** 以下は断面図の実寸（メートル） */
  width: number;
  height: number;
  perches: { x: number; y: number }[];
  owl: { height: number; span: number };
  title: string;
  body: string;
  features: string[];
};

export const ROOMS: Room[] = [
  {
    id: "s",
    name: "こずえ",
    size: "小型",
    species: "コキンメフクロウ・コノハズクの仲間",
    price: 38000,
    width: 4,
    height: 2.8,
    perches: [
      { x: 0.8, y: 1.7 },
      { x: 2.1, y: 1.2 },
    ],
    owl: { height: 0.25, span: 0.56 },
    title: "隠れられる場所を、多めに。",
    body: "小さな子は、姿を隠せるだけで落ち着きます。巣箱と枝葉を多く入れ、枝から枝へ短く飛べる間隔にしました。",
    features: ["巣箱 2か所", "止まり木 高さ1.2m・1.7m", "昼に動く種には、朝型の時間割"],
  },
  {
    id: "m",
    name: "うろ",
    size: "中型",
    species: "メンフクロウ・モリフクロウ",
    price: 52000,
    width: 6,
    height: 3.8,
    perches: [
      { x: 1, y: 2.6 },
      { x: 3.6, y: 1.5 },
    ],
    owl: { height: 0.36, span: 0.9 },
    title: "木の洞に似せた、奥まった寝床。",
    body: "壁の奥に、木の洞のような寝床をしつらえました。目が覚めたら、2.6mの枝から部屋の端まで滑空できます。",
    features: ["壁埋め込みの寝床", "止まり木 高さ1.5m・2.6m", "音の響きをおさえる羊毛の壁"],
  },
  {
    id: "l",
    name: "みね",
    size: "大型",
    species: "ワシミミズク・シロフクロウ",
    price: 78000,
    width: 9,
    height: 5.4,
    perches: [
      { x: 1.5, y: 3.8 },
      { x: 5.6, y: 1.8 },
    ],
    owl: { height: 0.68, span: 1.7 },
    title: "広げた翼が、どこにも触れない。",
    body: "翼を広げると2m近くになる子もいます。幅9mの吹き抜けに、しっかり握れる太さの枝を2本だけ。シロフクロウには低めの室温で整えます。",
    features: ["天井高 5.4m", "止まり木 高さ1.8m・3.8m", "室温を1℃単位で個別調整"],
  },
];

export const COMPANION_PRICE = 18000;
