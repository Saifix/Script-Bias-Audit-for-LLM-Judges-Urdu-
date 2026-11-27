"use client";
import { Segmented } from "./ui";
import { LANGS, type Lang } from "../lib/api";

/** Urdu / Hindi switch. Each language's tests are listed and summarised on their own, never mixed in one list. */
export function LanguageSwitch({ value, onChange, note }: { value: Lang; onChange: (l: Lang) => void; note?: string }) {
  return (
    <div className="tile flat lang-switch">
      <span className="eyebrow" style={{ margin: 0, minWidth: 90 }}>Language</span>
      <Segmented value={value} onChange={onChange} options={(Object.keys(LANGS) as Lang[]).map((l) => ({ value: l, label: LANGS[l].name }))} />
      {note && <span className="faint">{note}</span>}
    </div>
  );
}
