#!/usr/bin/env python3
"""Static acceptance checks for image workflow; NOT a live model/host E2E test."""
from pathlib import Path
import hashlib, json, sys
import yaml
root=Path(__file__).resolve().parents[1]
core=(root/'canonical/core.md').read_bytes()
skill=(root/'canonical/skills/visual-concept-design/behavior.md').read_bytes()
legacy=(root/'assistant/instructions.md').read_bytes()
cfg=yaml.safe_load((root/'gpt-project.yaml').read_text())
targets={'chat', 'plugin', 'claude_project', 'claude_skills', 'claude_plugin', 'opencode'}
checks={
 'source instruction exact parity': core+skill == legacy,
 'image generation invoked explicitly': 'Anropa sedan alltid **Image generation**' in skill.decode(),
 'no synthetic image fallback': 'Skapa ingen SVG-placeholder' in skill.decode(),
 'uploaded sketch preservation': 'Vid uppladdad skiss: analysera och fastställ bevarandeprinciper först.' in skill.decode(),
 'design reference is specification': 'Bildprompten härleds och är aldrig primär källa.' in skill.decode(),
 'locks require user confirmation': 'Lås endast efter användarens bekräftelse.' in skill.decode(),
 'image generation error path': 'försök exakt en gång till' in skill.decode(),
 'handoff limits documented': 'Lova inte färdiga sprites' in skill.decode(),
 'project versioned export': 'Senaste godkända zip är källan.' in skill.decode(),
 'six runtime targets configured': set(cfg['build_system']['runtime_targets']) == targets and set(cfg['build_system']['targets']) == targets | {'project'} and all(cfg['runtime'][d['runtime_key']]['enabled'] for d in cfg['build_system']['runtime_targets'].values()) and cfg['runtime']['custom_gpt']['enabled'] is False,
}
report={'scope':'static source contract only; no model calls or image generation executed','checks':checks,'passed':sum(checks.values()),'total':len(checks),'source_sha256':hashlib.sha256(legacy).hexdigest()}
print(json.dumps(report,indent=2,ensure_ascii=False))
sys.exit(0 if all(checks.values()) else 1)
