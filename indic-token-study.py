"""Re-measure the Indian-language token study behind /research/indic-token-cost.
Usage: RR_KEY=<Rapid Router key> python3 scripts/research/indic-token-study.py
Then copy the per-model numbers into src/data/indic-token-study.json (keep the
file's other fields) and update measured_at. Never commit the key."""
import json, os, time, urllib.request, sys
KEY = os.environ['RR_KEY']; BASE = 'https://rapidrouter.ai/api/v1'
texts = json.load(open(os.path.join(os.path.dirname(__file__), 'indic-token-texts.json')))
MODELS = ['openai/gpt-5-mini', 'openai/gpt-4o-mini', 'anthropic/claude-haiku-4-5', 'google/gemini-3.6-flash',
          'meta-llama/llama-3.3-70b-instruct', 'qwen/qwen3-235b-a22b-instruct-2507', 'deepseek/deepseek-v3.2',
          'mistralai/ministral-14b-latest', 'z-ai/glm-5.3', 'x-ai/grok-4.6', 'moonshotai/kimi-k2-instruct-0905', 'sarvam/sarvam-105b']
def prompt_tokens(model, content):
    body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': content}], 'max_tokens': 16, 'temperature': 0}).encode()
    for attempt in range(3):
        try:
            req = urllib.request.Request(BASE + '/chat/completions', data=body, headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'})
            j = json.load(urllib.request.urlopen(req, timeout=90))
            return j['usage']['prompt_tokens']
        except Exception as e:
            err = getattr(e, 'read', lambda: b'')().decode()[:160] if hasattr(e, 'read') else str(e)[:160]
            time.sleep(3)
    print('  FAIL', model, err, file=sys.stderr); return None
out = {'measured_at': time.strftime('%Y-%m-%d'), 'method': 'prompt_tokens reported by each model for the passage, minus prompt_tokens for a one-word message, so chat-template overhead cancels out', 'models': {}}
for m in MODELS:
    base = prompt_tokens(m, 'Hi')
    if base is None: continue
    row = {}
    for lang, t in texts.items():
        n = prompt_tokens(m, t)
        if n is not None: row[lang] = n - base
    out['models'][m] = row
    print(m, row, flush=True)
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'indic-token-results.json'), 'w'), ensure_ascii=False, indent=1)
print('done', len(out['models']), 'models')
