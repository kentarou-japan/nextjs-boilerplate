"use client";

import { useEffect, useState } from "react";

export default function MotionToggle() {
  const [paused, setPaused] = useState(false);

  useEffect(() => {
    document.documentElement.classList.toggle("motion-paused", paused);
  }, [paused]);

  return (
    <button
      type="button"
      className="motion-toggle"
      aria-pressed={paused}
      onClick={() => setPaused((v) => !v)}
    >
      動きを止める
    </button>
  );
}
