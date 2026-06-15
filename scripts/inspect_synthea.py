"""Peek inside Synthea FHIR bundles — no dependencies, just stdlib.

Usage:
    python3 scripts/inspect_synthea.py            # inspect everything in data/synthea
    python3 scripts/inspect_synthea.py <file.json>

Prints, per patient: who they are, a resource-type tally, and a sample of the
clinical-note text we'll later chunk + embed (Stages 4-5 of the runbook).
"""

import base64
import glob
import json
import sys
from collections import Counter


def load_bundles(paths):
    for path in paths:
        with open(path) as f:
            yield path, json.load(f)


def patient_name(resource):
    name = (resource.get("name") or [{}])[0]
    given = " ".join(name.get("given", []))
    return f"{given} {name.get('family', '')}".strip() or "(unknown)"


def _decode(att):
    if att.get("data"):
        try:
            return base64.b64decode(att["data"]).decode("utf-8", "replace")
        except Exception:
            return None
    return None


def note_texts(resource):
    """Pull decoded note text from a resource.

    Synthea puts narrative notes in two places: DocumentReference.content[].attachment
    and DiagnosticReport.presentedForm[]. We read both.
    """
    out = []
    for content in resource.get("content", []) or []:
        text = _decode(content.get("attachment", {}))
        if text:
            out.append(text)
    for form in resource.get("presentedForm", []) or []:
        text = _decode(form)
        if text:
            out.append(text)
    return out


def inspect(path, bundle):
    types = Counter()
    patient = None
    notes = []
    for entry in bundle.get("entry", []):
        res = entry.get("resource", {})
        rtype = res.get("resourceType", "?")
        types[rtype] += 1
        if rtype == "Patient":
            patient = res
        elif rtype in ("DocumentReference", "DiagnosticReport"):
            notes.extend(note_texts(res))

    print(f"\n=== {path.split('/')[-1]}")
    print(f"  Patient:        {patient_name(patient) if patient else '(none)'}")
    print(f"  Total resources: {sum(types.values())}")
    top = ", ".join(f"{t}={n}" for t, n in types.most_common(6))
    print(f"  Top types:      {top}")
    print(f"  Clinical notes:  {len(notes)} DocumentReference(s) with text")
    if notes:
        sample = " ".join(notes[0].split())[:280]
        print(f"  Note sample:    {sample}...")
    return len(notes)


def main():
    args = sys.argv[1:]
    paths = args if args else sorted(glob.glob("data/synthea/*.json"))
    if not paths:
        sys.exit("No bundles found. Put Synthea FHIR JSON in data/synthea/ first.")
    total_notes = sum(inspect(p, b) for p, b in load_bundles(paths))
    print(f"\nTotal note documents across {len(paths)} patient(s): {total_notes}")


if __name__ == "__main__":
    main()
