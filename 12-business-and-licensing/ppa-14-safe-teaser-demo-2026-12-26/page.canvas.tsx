import {
  Page,
  Section,
  Text,
  Segmented,
  Button,
  Callout,
  Divider,
  useState,
  useProject-toolingTheme,
} from "project-tooling/canvas";
import type { ChangeEvent, CSSProperties } from "project-tooling/canvas";

type Tab = "teaser" | "guide";

const STAGES = [
  {
    name: "Legacy Single-Vendor Stack",
    legacy: 100,
    next: 0,
    legacyLabel: "Current workloads stay here",
    nextLabel: "Not yet in the plan",
    explain:
      "Today the GPU work runs on one vendor's stack. Code, tools, and team habits are tied to that vendor. A move that starts with a full rewrite puts current work at risk.",
  },
  {
    name: "Starter Hybrid",
    legacy: 70,
    next: 30,
    legacyLabel: "Familiar stack still carries most work",
    nextLabel: "A first step onto the new path",
    explain:
      "A starter hybrid lets the team keep familiar work running while a first portion moves. Operations do not have to stop for a day-one rewrite. The bars are a picture of a business transition, not a measured result.",
  },
  {
    name: "Multi-Vendor Transition",
    legacy: 40,
    next: 60,
    legacyLabel: "A smaller share of the old stack",
    nextLabel: "More work on the transition path",
    explain:
      "The team can run across more than one vendor path while the move continues. Existing workloads stay available, and the organization chooses the pace.",
  },
  {
    name: "Native Target Hardware",
    legacy: 0,
    next: 100,
    legacyLabel: "No longer required for the moved work",
    nextLabel: "Work runs on the target hardware",
    explain:
      "The destination is native target hardware, reached in phases rather than by a risky cutover. This is a business picture of the journey, not a performance claim.",
  },
];

const NDA_ITEMS = [
  "Architecture walkthrough",
  "Technical specs",
  "Private demo",
  "Custom licensing tiers",
];

const PATH = [
  {
    title: "Step 1 - Overview Guide",
    meta: "Public starting point",
    body: "A plain-English overview of the business problem and the phased path. This page is that overview.",
  },
  {
    title: "Step 2 - Evaluation Kits",
    meta: "After mutual NDA",
    body: "Evaluation material for teams that want to judge fit before a larger commercial step.",
  },
  {
    title: "Step 3 - Integration Tooling",
    meta: "Commercial integration",
    body: "Tooling for teams that are ready to bring the platform into products and workflows.",
  },
  {
    title: "Step 4 - Enterprise Licensing",
    meta: "Under mutual NDA",
    body: "Enterprise licensing for larger deployments. Terms and the private demo are discussed only under a mutual NDA.",
  },
];

function PhaseSwitcher() {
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
  const bar = (label: string, share: number, detail: string, color: string) => (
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
            transition: "width 420ms ease",
          }}
        />
      </div>
    </div>
  );
  return (
    <div>
      <Text>Public teaser. Move the slider or tap a phase to see how a GPU migration can proceed without a risky day-one rewrite. The bars illustrate a business transition. They are not benchmark results.</Text>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, margin: "12px 0" }}>
        {STAGES.map((s, i) => (
          <button key={s.name} type="button" onClick={() => setStep(i)} style={chip(i)}>
            {String(i + 1) + ". " + s.name}
          </button>
        ))}
      </div>
      <label style={{ display: "block", color: theme.text.secondary, fontSize: 13, marginBottom: 6 }}>
        Phase {String(step + 1)} of 4: {stage.name}
      </label>
      <input
        type="range"
        min={0}
        max={3}
        step={1}
        value={step}
        aria-label="Phased migration step"
        onChange={(e: ChangeEvent<HTMLInputElement>) => setStep(Number(e.target.value))}
        style={{ width: "100%", accentColor: theme.dataviz.categorical[0] }}
      />
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap", margin: "10px 0 14px" }}>
        <Button label="Previous" onClick={() => setStep(step > 0 ? step - 1 : 0)} disabled={step === 0} />
        <Button label="Next phase" variant="primary" onClick={() => setStep(step < 3 ? step + 1 : 3)} disabled={step === 3} />
      </div>
      {bar("Legacy single-vendor stack", stage.legacy, stage.legacyLabel, theme.dataviz.categorical[0])}
      {bar("Path toward native target hardware", stage.next, stage.nextLabel, theme.dataviz.categorical[1])}
      <Text>{stage.explain}</Text>
      <Text>Business value: teams can keep current GPU workloads running, move in phases, and avoid betting the operation on a full rewrite on day one.</Text>
    </div>
  );
}

function NdaPreview() {
  const theme = useProject-toolingTheme();
  return (
    <div style={{ border: "1px solid " + theme.border.default, borderRadius: 12, padding: 14 }}>
      <div style={{ fontSize: 16, fontWeight: 600, color: theme.text.primary }}>What is behind the NDA</div>
      <div style={{ marginTop: 6, fontSize: 14, color: theme.text.secondary }}>
        After a mutual NDA, evaluation can include:
      </div>
      <ul style={{ margin: "8px 0 0", paddingLeft: 18, color: theme.text.primary }}>
        {NDA_ITEMS.map((item) => (
          <li key={item} style={{ marginBottom: 4 }}>{item}</li>
        ))}
      </ul>
      <div style={{ marginTop: 10, fontSize: 14, color: theme.text.secondary }}>
        This public page stops at the business problem and the invitation to talk under NDA.
      </div>
    </div>
  );
}

function EvalPath() {
  const theme = useProject-toolingTheme();
  const [open, setOpen] = useState(0);
  return (
    <div style={{ display: "grid", gap: 8 }}>
      {PATH.map((item, i) => {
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
  const [tab, setTab] = useState<Tab>("teaser");
  return (
    <Page
      title="Compatibility-Bridging GPU Software Platform"
      summary="Patent Pending. Non-exclusive licensing available under mutual NDA. A public teaser for buyers who want a private demo."
      width="column"
    >
      <Segmented
        options={[
          { value: "teaser", label: "Interactive teaser" },
          { value: "guide", label: "Beginner guide" },
        ]}
        value={tab}
        onChange={setTab}
      />
      <Callout lead="Public teaser.">
        This page describes the business problem and a phased way to move GPU workloads. A private demo and licensing discussion are available under mutual NDA.
      </Callout>

      {tab === "teaser" ? (
        <>
          <Section heading="Phased migration switcher" id="phases">
            <PhaseSwitcher />
          </Section>
          <Section heading="What is behind the NDA" id="nda">
            <NdaPreview />
          </Section>
        </>
      ) : (
        <>
          <Section heading="GPU vendor lock-in, in plain English" id="lockin">
            <Text>Many GPU programs, tools, and team habits are built around one vendor's software stack. That tie makes a move costly. If the only option is a full rewrite, current work can break while the new environment is still unfamiliar.</Text>
            <Text>The business problem is simple: organizations want a way off a single-vendor stack without stopping the work they already run.</Text>
          </Section>
          <Section heading="Why phased migration beats a full rewrite" id="phased">
            <Text>A phased migration keeps current workloads running while the team moves in steps. A starter hybrid, a multi-vendor transition, and a later move to native target hardware let the organization choose the pace.</Text>
            <Text>That is safer for operations than replacing everything on day one. The private details of how a migration is carried out are shared under mutual NDA.</Text>
          </Section>
          <Section heading="Four-step commercial evaluation path" id="path">
            <Text>Tap a step to open it. Later steps are for evaluation and licensing under mutual NDA.</Text>
            <EvalPath />
          </Section>
        </>
      )}

      <Divider />
      <Section heading="NDA and licensing inquiry" id="contact">
        <Text>the project · Independent Inventor · Patent Pending · [email-redacted] · [site-redacted]</Text>
        <Text>Non-exclusive licensing available under mutual NDA. [site-redacted]</Text>
      </Section>
    </Page>
  );
}
