"use client";

import { useState } from "react";
import { COMPANION_PRICE, ROOMS, SITE, type RoomId } from "./site";

const yen = (n: number) => n.toLocaleString("ja-JP");

function Stepper({
  label,
  value,
  unit,
  min,
  max,
  onChange,
}: {
  label: string;
  value: number;
  unit: string;
  min: number;
  max: number;
  onChange: (n: number) => void;
}) {
  return (
    <div className="stepper" role="group" aria-label={label}>
      <span className="field-label">{label}</span>
      <div>
        <button type="button" aria-label={`${label}を減らす`} disabled={value <= min} onClick={() => onChange(value - 1)}>
          −
        </button>
        <output aria-live="polite">
          {value}
          <small>{unit}</small>
        </output>
        <button type="button" aria-label={`${label}を増やす`} disabled={value >= max} onClick={() => onChange(value + 1)}>
          ＋
        </button>
      </div>
    </div>
  );
}

export default function Estimate() {
  const [roomId, setRoomId] = useState<RoomId>("m");
  const [nights, setNights] = useState(1);
  const [people, setPeople] = useState(0);
  const room = ROOMS.find((r) => r.id === roomId)!;
  const total = (room.price + people * COMPANION_PRICE) * nights;

  const body = `お部屋：${room.name}（${room.size}）\n泊数：${nights}泊\n付き添い：${people}名\n料金の目安：${yen(total)}円\n\nフクロウの種類・年齢：\nご希望の日程：\n`;
  const mailto = `mailto:${SITE.reserveEmail}?subject=${encodeURIComponent("宿泊のお問い合わせ")}&body=${encodeURIComponent(body)}`;

  return (
    <div className="booking-sheet wrap">
      <div className="estimate-fields">
        <fieldset>
          <legend className="field-label">フクロウの大きさ</legend>
          <div className="size-options">
            {ROOMS.map((r) => (
              <label key={r.id}>
                <input type="radio" name="size" value={r.id} checked={r.id === roomId} onChange={() => setRoomId(r.id)} />
                <span>
                  <b>{r.size}</b>
                  {r.name}
                </span>
              </label>
            ))}
          </div>
        </fieldset>
        <div className="stepper-row">
          <Stepper label="泊数" value={nights} unit="泊" min={1} max={14} onChange={setNights} />
          <Stepper label="付き添い" value={people} unit="名" min={0} max={2} onChange={setPeople} />
        </div>
      </div>
      <div className="estimate-total">
        <p className="field-label">料金の目安</p>
        <p className="price" aria-live="polite">
          <b>{yen(total)}</b>円
        </p>
        <p className="small-note">
          1羽1室・税込。食事、体重測定、宿泊日誌を含みます。付き添いは1名1泊{yen(COMPANION_PRICE)}円です。
        </p>
        {SITE.reserveEmail ? (
          <a className="book-button" href={mailto}>
            この内容で問い合わせる <span aria-hidden="true">↗</span>
          </a>
        ) : (
          <p className="book-pending">ご予約の受付は、ただいま準備中です。</p>
        )}
      </div>
    </div>
  );
}
