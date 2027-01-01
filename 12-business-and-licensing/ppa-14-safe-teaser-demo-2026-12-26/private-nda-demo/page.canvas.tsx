import {
  Page,
  Section,
  Text,
  Segmented,
  Button,
  Input,
  Toggle,
  Callout,
  Divider,
  useState,
  useProject-toolingTheme,
} from "project-tooling/canvas";
import type { ChangeEvent, CSSProperties, ReactNode } from "project-tooling/canvas";

type Tab = "demo" | "guide";
type Op = "+" | "-";

const STAGES = [
  {
    name: "Existing Vendor Path",
    vendor: 100,
    native: 0,
    vendorLabel: "All of the work",
    nativeLabel: "Lined up, not yet doing the work",
    explain:
      "Work starts on the familiar existing-platform path. The team's current GPU code keeps running as it does today. The native path is present beside it, but it is not asked to take the work yet.",
  },
  {
    name: "Starter Hybrid",
    vendor: 75,
    native: 25,
    vendorLabel: "Most of the work",
    nativeLabel: "A first native share",
    explain:
      "A starter hybrid keeps the familiar code in charge and lets a small native share begin. People do not have to rewrite everything on day one. The bars are a conceptual picture of a gradual handoff, not a measured split.",
  },
  {
    name: "Mid-Tier Hybrid",
    vendor: 40,
    native: 60,
    vendorLabel: "A smaller vendor share",
    nativeLabel: "A growing native share",
    explain:
      "As the tier rises, use of the vendor path is progressively limited and the native share grows. Existing work can keep running while the team moves across in steps.",
  },
  {
    name: "Native Pure Path",
    vendor: 0,
    native: 100,
    vendorLabel: "No longer carrying the work",
    nativeLabel: "Full native execution",
    explain:
      "The native pure path carries the work. A pure version is also part of the ladder from the lower tiers, so a switch does not have to wait for a top tier. This picture is conceptual, not a performance claim.",
  },
];

const LADDER = [
  {
    title: "Tier 1 - Guide",
    meta: "Public / free conceptual tier",
    body: "Plain-English onboarding and a conceptual sandbox. This page is that bottom tier: it shows the idea, not the product internals.",
  },
  {
    title: "Tier 2 - Test Kits",
    meta: "Commercial evaluation",
    body: "Structured compatibility test suites for hardware and software teams that want to evaluate fit before a larger step.",
  },
  {
    title: "Tier 3 - Tool",
    meta: "Mid-tier integration",
    body: "Workflow and migration tooling for commercial products. The familiar path stays available while more of the native path comes into use.",
  },
  {
    title: "Tier 4 - Translator",
    meta: "Enterprise / NDA only",
    body: "The full compatibility-bridging platform for large-scale AI and compute deployments. Details are shared only under a mutual NDA.",
  },
];

function gcd(a: bigint, b: bigint): bigint {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) {
    const t = a % b;
    a = b;
    b = t;
  }
  return a;
}

function doubleToFrac(x: number): { n: bigint; d: bigint } {
  if (x === 0) return { n: 0n, d: 1n };
  const buf = new ArrayBuffer(8);
  const view = new DataView(buf);
  view.setFloat64(0, x);
  const bits = view.getBigUint64(0);
  const sign = bits >> 63n ? -1n : 1n;
  const exp = Number((bits >> 52n) & 0x7ffn);
  const frac = bits & ((1n << 52n) - 1n);
  let mant: bigint;
  let e: number;
  if (exp === 0) {
    mant = frac;
    e = -1074;
  } else {
    mant = frac | (1n << 52n);
    e = exp - 1075;
  }
  let n = sign * mant;
  let d = 1n;
  if (e >= 0) n = n << BigInt(e);
  else d = d << BigInt(-e);
  return { n, d };
}

function addFrac(p: { n: bigint; d: bigint }, q: { n: bigint; d: bigint }): { n: bigint; d: bigint } {
  return { n: p.n * q.d + q.n * p.d, d: p.d * q.d };
}

function subFrac(p: { n: bigint; d: bigint }, q: { n: bigint; d: bigint }): { n: bigint; d: bigint } {
  return { n: p.n * q.d - q.n * p.d, d: p.d * q.d };
}

function fracToDecimal(n: bigint, d: bigint): string {
  if (d < 0n) {
    n = -n;
    d = -d;
  }
  const g = gcd(n, d);
  n = n / g;
  d = d / g;
  const neg = n < 0n;
  if (neg) n = -n;
  const intPart = n / d;
  let rem = n % d;
  if (rem === 0n) return (neg ? "-" : "") + intPart.toString();
  let frac = "";
  let guard = 0;
  while (rem !== 0n && guard < 1100) {
    rem = rem * 10n;
    frac += (rem / d).toString();
    rem = rem % d;
    guard += 1;
  }
  return (neg ? "-" : "") + intPart.toString() + "." + frac;
}

function formatFp(x: number): string {
  if (!Number.isFinite(x)) return "not a finite number";
  return String(x);
}

function parseNum(raw: string): number | null {
  const t = raw.trim();
  if (t === "") return null;
  const n = Number(t);
  if (!Number.isFinite(n)) return null;
  return n;
}

type RoundView = {
  expression: string;
  fp: number;
  exact: string;
  remainder: string;
  stored: string[];
  note: string;
};

function evaluatePair(a: number, b: number, op: Op): RoundView {
  const fp = op === "+" ? a + b : a - b;
  const fa = doubleToFrac(a);
  const fb = doubleToFrac(b);
  const exactFrac = op === "+" ? addFrac(fa, fb) : subFrac(fa, fb);
  const rem = subFrac(exactFrac, doubleToFrac(fp));
  const drift = rem.n !== 0n;
  return {
    expression: formatFp(a) + " " + op + " " + formatFp(b),
    fp,
    exact: fracToDecimal(exactFrac.n, exactFrac.d),
    remainder: fracToDecimal(rem.n, rem.d),
    stored: [
      "Stored value of the first input: " + fracToDecimal(fa.n, fa.d),
      "Stored value of the second input: " + fracToDecimal(fb.n, fb.d),
    ],
    note: drift
      ? "The ordinary floating-point result is the rounded total. The retained remainder is the exact difference between that rounded total and the exact sum of the stored inputs."
      : "For these inputs, the ordinary floating-point result already equals the exact combination of the stored inputs, so the retained remainder is 0.",
  };
}

function evaluateChain(): RoundView {
  const a = 1e16;
  const b = 1;
  const c = 1e16;
  const mid = a + b;
  const fp = mid - c;
  let exactFrac = addFrac(doubleToFrac(a), doubleToFrac(b));
  exactFrac = subFrac(exactFrac, doubleToFrac(c));
  const rem = subFrac(exactFrac, doubleToFrac(fp));
  return {
    expression: "1e16 + 1 - 1e16",
    fp,
    exact: fracToDecimal(exactFrac.n, exactFrac.d),
    remainder: fracToDecimal(rem.n, rem.d),
    stored: [
      "This preset runs left to right in ordinary floating-point arithmetic.",
      "Adding 1 to 1e16 cannot be stored in the next floating-point step, because the spacing between nearby floating-point numbers at that size is 2.",
    ],
    note: "The ordinary left-to-right result drops the added 1 and lands on 0. The exact combination of the stored inputs is 1, and that whole difference is the retained remainder.",
  };
}

function FlowBars(props: { vendor: number; native: number; vendorLabel: string; nativeLabel: string }) {
  const theme = useProject-toolingTheme();
  const row = (label: string, share: number, detail: string, color: string, active: boolean): ReactNode => (
    <div style={{ marginBottom: 12 }}>
      <div style={{ display: "flex", justifyContent: "space-between", gap: 8, flexWrap: "wrap", color: theme.text.primary, fontSize: 14 }}>
        <span>{label}</span>
        <span style={{ color: theme.text.secondary }}>{detail}</span>
      </div>
      <div style={{ marginTop: 6, height: 14, borderRadius: 8, background: theme.fill.secondary, overflow: "hidden" }}>
        <div
          style={{
            width: String(share) + "%",
            height: "100%",
            background: color,
            opacity: active ? 1 : 0.35,
            transition: "width 420ms ease, opacity 420ms ease",
          }}
        />
      </div>
    </div>
  );
  return (
    <div>
      {row("Vendor path", props.vendor, props.vendorLabel, theme.dataviz.categorical[0], props.vendor > 0)}
      {row("Native path", props.native, props.nativeLabel, theme.dataviz.categorical[1], props.native > 0)}
    </div>
  );
}

function PathSwitcher() {
  const theme = useProject-toolingTheme();
  const [step, setStep] = useState(0);
  const stage = STAGES[step];
  const chip = (i: number): CSSProperties => ({
    border: "1px solid " + (i === step ? theme.border.strong : theme.border.default),
    background: i === step ? theme.fill.accentSubtle : theme.bg.elevated,
    color: theme.text.primary,
    borderRadius: 10,
    padding: "8px 10px",
    fontSize: 13,
    cursor: "pointer",
    textAlign: "left",
  });
  return (
    <div>
      <Text>Conceptual bottom-tier demonstration. Move the slider or tap a step. The bars illustrate a gradual handoff. They are not benchmark results.</Text>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, margin: "12px 0" }}>
        {STAGES.map((s, i) => (
          <button key={s.name} type="button" onClick={() => setStep(i)} style={chip(i)}>
            {String(i + 1) + ". " + s.name}
          </button>
        ))}
      </div>
      <label style={{ display: "block", color: theme.text.secondary, fontSize: 13, marginBottom: 6 }}>
        Step {String(step + 1)} of 4: {stage.name}
      </label>
      <input
        type="range"
        min={0}
        max={3}
        step={1}
        value={step}
        aria-label="Hybrid to pure path step"
        onChange={(e: ChangeEvent<HTMLInputElement>) => setStep(Number(e.target.value))}
        style={{ width: "100%", accentColor: theme.dataviz.categorical[0] }}
      />
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap", margin: "10px 0 14px" }}>
        <Button label="Previous" onClick={() => setStep(step > 0 ? step - 1 : 0)} disabled={step === 0} />
        <Button label="Next step" variant="primary" onClick={() => setStep(step < 3 ? step + 1 : 3)} disabled={step === 3} icon="arrow-up" />
      </div>
      <FlowBars vendor={stage.vendor} native={stage.native} vendorLabel={stage.vendorLabel} nativeLabel={stage.nativeLabel} />
      <Text>{stage.explain}</Text>
      <Text>Why this matters: a team with years of code on an existing GPU platform does not need a risky day-one rewrite. The hybrid starts on the familiar path and lets the native share grow as the tier rises.</Text>
    </div>
  );
}

function SealedZone() {
  const theme = useProject-toolingTheme();
  const [inspect, setInspect] = useState(false);
  const [phase, setPhase] = useState(0);
  const box = (title: string, detail: string, active: boolean, locked: boolean): ReactNode => (
    <div
      style={{
        flex: "1 1 140px",
        minWidth: 0,
        border: "1px solid " + (active ? theme.border.strong : theme.border.default),
        borderRadius: 12,
        padding: 12,
        background: locked ? theme.fill.secondary : theme.bg.elevated,
        color: theme.text.primary,
        transition: "border-color 300ms ease, transform 300ms ease",
        transform: active ? "translateY(-2px)" : "none",
      }}
    >
      <div style={{ fontSize: 14, fontWeight: 600 }}>{title}</div>
      <div style={{ fontSize: 13, color: theme.text.secondary, marginTop: 6 }}>{detail}</div>
    </div>
  );
  const arrow = (on: boolean): ReactNode => (
    <div style={{ alignSelf: "center", color: on ? theme.text.primary : theme.text.tertiary, fontSize: 18, padding: "4px 2px" }} aria-hidden="true">
      {"->"}
    </div>
  );
  return (
    <div>
      <Text>Conceptual bottom-tier demonstration. The middle box is intentionally opaque. It shows only the boundary: a task enters, matching happens out of sight, and a matching result leaves. No internal method is shown.</Text>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "stretch", marginTop: 12 }}>
        {box("Vendor path", phase >= 1 ? "Input task has entered" : "Input task waits here", phase === 1, false)}
        {arrow(phase >= 1)}
        {box("Sealed Matching Zone", "Opaque and locked. Boundary only.", phase === 2, true)}
        {arrow(phase >= 2)}
        {box("Native path", phase >= 3 ? "Matching output emerges" : "Matching output leaves here", phase >= 3, false)}
      </div>
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginTop: 12 }}>
        <Button label="Send task" variant="primary" icon="play" onClick={() => setPhase(phase >= 3 ? 1 : phase + 1)} />
        <Button label="Reset" onClick={() => setPhase(0)} />
      </div>
      <div style={{ marginTop: 12 }}>
        <Toggle label="Inspect what each side can see" value={inspect} onChange={setInspect} />
      </div>
      {inspect ? (
        <div style={{ marginTop: 10, display: "grid", gap: 8 }}>
          <Text>Vendor path can see: its own input task and the fact that a result comes back. It cannot see the native path internals, and it cannot see inside the sealed zone.</Text>
          <Text>Native path can see: the matching output that emerges on its side. It cannot see the vendor path internals, and it cannot see inside the sealed zone.</Text>
          <Text>Sealed Matching Zone: locked and blocked from both sides. This demo shows the boundary arrows only.</Text>
        </div>
      ) : (
        <Text>Turn on the inspect toggle to see what each side can and cannot see.</Text>
      )}
    </div>
  );
}

function RoundingExplorer() {
  const theme = useProject-toolingTheme();
  const [preset, setPreset] = useState("sum");
  const [aText, setAText] = useState("0.1");
  const [bText, setBText] = useState("0.2");
  const [op, setOp] = useState<Op>("+");

  let view: RoundView | null = null;
  let error = "";
  if (preset === "chain") {
    view = evaluateChain();
  } else {
    const a = parseNum(aText);
    const b = parseNum(bText);
    if (a === null || b === null) error = "Enter two finite numbers, such as 0.1 and 0.2.";
    else view = evaluatePair(a, b, op);
  }

  const card = (title: string, value: string, detail: string): ReactNode => (
    <div style={{ border: "1px solid " + theme.border.default, borderRadius: 12, padding: 12, minWidth: 0 }}>
      <div style={{ fontSize: 13, color: theme.text.secondary }}>{title}</div>
      <div style={{ fontFamily: theme.font.mono, fontSize: 14, color: theme.text.primary, marginTop: 6, overflowWrap: "anywhere" }}>{value}</div>
      <div style={{ fontSize: 13, color: theme.text.secondary, marginTop: 6 }}>{detail}</div>
    </div>
  );

  return (
    <div>
      <Text>Conceptual bottom-tier demonstration. The arithmetic below is ordinary IEEE floating-point math plus an exact remainder. It is a public illustration of keeping a rounded total and the whole difference. It is not the product implementation.</Text>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, margin: "12px 0" }}>
        <Button label="0.1 + 0.2" variant={preset === "sum" ? "primary" : "quiet"} onClick={() => { setPreset("sum"); setAText("0.1"); setBText("0.2"); setOp("+"); }} />
        <Button label="1e16 + 1 - 1e16" variant={preset === "chain" ? "primary" : "quiet"} onClick={() => setPreset("chain")} />
        <Button label="Custom" variant={preset === "custom" ? "primary" : "quiet"} onClick={() => setPreset("custom")} />
      </div>
      {preset !== "chain" ? (
        <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "end" }}>
          <div style={{ flex: "1 1 120px", minWidth: 0 }}>
            <Input label="First value" value={aText} onChange={(v: string) => { setAText(v); setPreset("custom"); }} placeholder="0.1" />
          </div>
          <div style={{ flex: "0 1 140px" }}>
            <Segmented
              options={[{ value: "+", label: "Plus" }, { value: "-", label: "Minus" }]}
              value={op}
              onChange={(v: Op) => { setOp(v); setPreset("custom"); }}
            />
          </div>
          <div style={{ flex: "1 1 120px", minWidth: 0 }}>
            <Input label="Second value" value={bText} onChange={(v: string) => { setBText(v); setPreset("custom"); }} placeholder="0.2" />
          </div>
        </div>
      ) : null}
      {error !== "" ? <Text>{error}</Text> : null}
      {view ? (
        <div style={{ display: "grid", gap: 10, marginTop: 12 }}>
          <Text>Expression: {view.expression}</Text>
          {card("Standard floating-point result", formatFp(view.fp), "This is the ordinary rounded result. Rounding drift shows up when this display differs from the exact combination.")}
          {card("Vendor-matched rounded answer", formatFp(view.fp), "The rounded total kept as the visible answer, matching the ordinary floating-point result.")}
          {card("Exact retained remainder", view.remainder, "The whole difference between the exact combination of the stored inputs and the rounded total.")}
          {card("Exact combination of the stored inputs", view.exact, "Rounded answer plus retained remainder, shown exactly.")}
          <div style={{ border: "1px solid " + theme.border.default, borderRadius: 12, padding: 12 }}>
            <div style={{ fontSize: 14, color: theme.text.primary, fontWeight: 600 }}>Side by side</div>
            <div style={{ marginTop: 8, fontSize: 13, color: theme.text.secondary }}>Visible rounded answer stays the ordinary floating-point result.</div>
            <div style={{ marginTop: 4, fontFamily: theme.font.mono, overflowWrap: "anywhere", color: theme.text.primary }}>{formatFp(view.fp)}</div>
            <div style={{ marginTop: 8, fontSize: 13, color: theme.text.secondary }}>Retained remainder stays available beside it.</div>
            <div style={{ marginTop: 4, fontFamily: theme.font.mono, overflowWrap: "anywhere", color: theme.text.primary }}>{view.remainder}</div>
          </div>
          {view.stored.map((line) => (
            <Text key={line}>{line}</Text>
          ))}
          <Text>{view.note}</Text>
          <Text>Typed decimals such as 0.1 are stored as nearby binary floating-point values, so the exact stored inputs are shown above when they help explain the remainder.</Text>
        </div>
      ) : null}
    </div>
  );
}

function Ladder() {
  const theme = useProject-toolingTheme();
  const [open, setOpen] = useState(0);
  return (
    <div style={{ display: "grid", gap: 8 }}>
      {LADDER.map((item, i) => {
        const isOpen = open === i;
        return (
          <div key={item.title} style={{ border: "1px solid " + (isOpen ? theme.border.strong : theme.border.default), borderRadius: 12, overflow: "hidden" }}>
            <button
              type="button"
              onClick={() => setOpen(isOpen ? -1 : i)}
              style={{
                width: "100%",
                textAlign: "left",
                background: isOpen ? theme.fill.accentSubtle : theme.bg.elevated,
                color: theme.text.primary,
                border: "none",
                padding: "12px 14px",
                cursor: "pointer",
              }}
            >
              <div style={{ fontSize: 15, fontWeight: 600 }}>{item.title}</div>
              <div style={{ fontSize: 13, color: theme.text.secondary, marginTop: 2 }}>{item.meta}</div>
            </button>
            {isOpen ? (
              <div style={{ padding: "0 14px 12px", color: theme.text.primary, fontSize: 14 }}>{item.body}</div>
            ) : null}
          </div>
        );
      })}
    </div>
  );
}

export default function App() {
  const [tab, setTab] = useState<Tab>("demo");
  return (
    <Page
      title="Compatibility-Bridging GPU Software Platform"
      summary="A buyer-safe bottom-tier teaser and plain-English guide. Patent Pending (U.S. Provisional Filed Nov 23, 2026)."
      width="column"
    >
      <Segmented
        options={[
          { value: "demo", label: "Interactive teaser" },
          { value: "guide", label: "Beginner guide" },
        ]}
        value={tab}
        onChange={setTab}
      />
      <Callout lead="Bottom tier only.">
        Every widget on this page is a conceptual demonstration. It shows the public idea of a gradual hybrid path, an opaque sealed matching zone, and whole-difference rounding. It does not show product internals, and it makes no speed claim.
      </Callout>

      {tab === "demo" ? (
        <>
          <Section heading="Hybrid-to-pure path switcher" id="path">
            <PathSwitcher />
          </Section>
          <Section heading="Opaque sealed-zone visual flow" id="zone">
            <SealedZone />
          </Section>
          <Section heading="Whole-difference rounding explorer" id="rounding">
            <RoundingExplorer />
          </Section>
        </>
      ) : (
        <>
          <Section heading="The lock-in problem, in plain English" id="problem">
            <Text>Many GPU programs are written for one vendor's programming platform. The code, tools, and habits built around that platform make a move expensive. A full rewrite on day one is risky, because existing work can break while the new path is still unfamiliar.</Text>
            <Text>This platform is meant to work with the existing platform and with a native path at the same time. Familiar parts can stay while the native share grows in steps. The goal is a move that feels more like an add-on than a whole new start.</Text>
          </Section>
          <Section heading="Why a gradual hybrid beats a full rewrite" id="hybrid">
            <Text>Execution starts on the vendor path, so current work keeps running. A hybrid carries both the existing-platform path and the native path. As the tier rises, the vendor share is progressively limited and the native share grows.</Text>
            <Text>A pure native version is also part of the ladder from the lower tiers. Teams can learn the new path without throwing away the old one first.</Text>
          </Section>
          <Section heading="Three ideas this bottom tier can show" id="ideas">
            <Text>Sealed matching zone: translation between the two sides is described as happening in a zone that is locked and blocked from both sides. Each side does not see the other side's internals. This guide stops at that boundary.</Text>
            <Text>Whole-difference rounding: any rounding goes to the vendor side as a rounded total, while the difference is retained in whole. The exact value equals the vendor result plus the retained difference, so the visible answer can stay vendor-identical.</Text>
            <Text>Tiered ladder: the platform is offered as four pieces matched to the user, rather than as one product.</Text>
          </Section>
          <Section heading="Four-piece tiered ladder" id="ladder">
            <Text>Tap a card to open it. Higher pieces stay behind a mutual NDA.</Text>
            <Ladder />
          </Section>
        </>
      )}

      <Divider />
      <Section heading="NDA and licensing inquiry" id="contact">
        <Text>the project · Independent Inventor · Patent Pending · [email-redacted] · [site-redacted]</Text>
        <Text>Non-exclusive licensing options are available under mutual NDA. [site-redacted]</Text>
      </Section>
    </Page>
  );
}
