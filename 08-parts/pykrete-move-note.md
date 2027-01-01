# Warmcrete product row — move to Pykrete-X Page (do not delete)

Moved off the Wellspring Page (“Most wanted and needed products”) so Wellspring stays power and compute only. Another worker was already editing the Pykrete-X Page, so this file is the handoff: add the content below; do not drop any existing design options (they should remain live, selectable choices — more than one could be chosen).

Pykrete-X Page: https://cursor.com/canvas/store-b0a6faaf-1374-4db9-b240-ef6a0a092671/cee57887-fb93-4824-8c72-72c9fe6beb4d

Suggested placement: a short “Market potential” section (id="market"), consistent with this Page’s style (Section, Text, Properties, double quotes). A natural spot is after “Uses for the projects” or after the PX-3 Warmcrete family write-up, with a matching Table of Contents entry. Do not add a CC0 line.

## Original Wellspring PRODUCTS row (verbatim)

```
  { id: "warmcrete", name: "Warmcrete (Pykrete-X PX-3) floating platforms and breakwaters", project: "Pykrete-X", need: 3, feas: 3, market: 2,
    marketData: "Not available yet: a sourced market size. Why: no tracker covers floating composite platforms",
    price: "Not available yet: no costed design",
    ttm: "3–6 yrs, mostly testing (estimate)", ttmYears: 5, first: "Creep and seawater lab tests, then ship-classification approval",
    missing: "Not available yet: test data. Why: no samples made." },
```

Score = need × feasibility × market = 3 × 3 × 2 = 18 (project-tooling estimates, each rated 1 to 5).

## Suggested section to paste (not yet added to the Page)

```tsx
      <Section heading="Market potential" id="market">
        <Text>Moved here from Wellspring’s product ranking so this Page stays the home for Pykrete-X. Score is need times feasibility times market size, each rated 1 to 5 by project-tooling (estimates). This is a market snapshot, not a forecast. Other design options on this Page remain available; more than one could be chosen.</Text>
        <Properties items={[
          { label: "Product", value: "Warmcrete (Pykrete-X PX-3) floating platforms and breakwaters" },
          { label: "Project", value: "Pykrete-X" },
          { label: "Market (sourced)", value: "Not available yet: a sourced market size. Why: no tracker covers floating composite platforms" },
          { label: "Price", value: "Not available yet: no costed design" },
          { label: "Time to market", value: "3–6 yrs, mostly testing (estimate)" },
          { label: "Needed first", value: "Creep and seawater lab tests, then ship-classification approval" },
          { label: "Need, feasibility, market", value: "3, 3, 2 out of 5 (estimates); score 18" },
          { label: "Not available yet / why", value: "Not available yet: test data. Why: no samples made." },
        ]} />
      </Section>
```

Add a Table of Contents item: `{ label: "Market potential", id: "market" }`.
