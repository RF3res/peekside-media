"""Audio for the animation studio (kept apart from the Peekside pipeline).
studio/jobs/<job>.json: {"kind": "tts"|"sfx", "out": "studio/<folder>", "items": [...]}
tts item: {"id","voice_id","text"}            -> <id>.mp3 + <id>.json (character timing)
sfx item: {"id","text","seconds","loop"}      -> <id>.mp3
Existing files are never regenerated. Stops before the account drops below the reserve."""
import base64, glob, json, os, sys, time, urllib.error, urllib.request
KEY = os.environ.get('ELEVEN_KEY', '').strip()
if not KEY: sys.exit('no ElevenLabs key in the repository secrets')
RESERVE = 4000  # credits left for the daily Peekside videos
API = 'https://api.elevenlabs.io/v1/'

def call(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    for attempt in range(6):
        time.sleep(1.5)
        try:
            return urllib.request.urlopen(req, timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5: raise
            time.sleep(10 * (attempt + 1))

def usage():
    s = json.loads(call('user/subscription'))
    return {'used': s.get('character_count'), 'limit': s.get('character_limit'), 'reset_unix': s.get('next_character_count_reset_unix')}

failed = []
start = usage()
spent = 0
for jf in sorted(glob.glob('studio/jobs/*.json')):
    job = json.load(open(jf))
    os.makedirs(job['out'], exist_ok=True)
    for it in job['items']:
        mp3 = os.path.join(job['out'], it['id'] + '.mp3')
        if os.path.exists(mp3): continue
        estimate = len(it['text']) if job['kind'] == 'tts' else int(it.get('seconds', 5) * 40)
        if start['limit'] - start['used'] - spent - estimate < job.get('reserve', RESERVE):
            failed.append({'id': it['id'], 'error': 'skipped: would cross the credit reserve'}); continue
        spent += estimate
        try:
            if job['kind'] == 'tts':
                r = json.loads(call(f"text-to-speech/{it['voice_id']}/with-timestamps?output_format=mp3_44100_128",
                    {'text': it['text'], 'model_id': 'eleven_multilingual_v2',
                     'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8, 'style': 0.2, 'use_speaker_boost': True}}))
                open(mp3, 'wb').write(base64.b64decode(r['audio_base64']))
                json.dump(r.get('alignment'), open(mp3[:-4] + '.json', 'w'))
            else:
                data = call('sound-generation?output_format=mp3_44100_128',
                    {'text': it['text'], 'duration_seconds': it.get('seconds', 5), 'loop': bool(it.get('loop')), 'prompt_influence': 0.4})
                open(mp3, 'wb').write(data)
            print('made', mp3)
        except urllib.error.HTTPError as e:
            failed.append({'id': it['id'], 'error': f'HTTP {e.code} {e.read().decode()[:300]}'})
try: voices = {v['voice_id']: v.get('name') for v in json.loads(call('voices'))['voices']}
except urllib.error.HTTPError as e: voices = f'HTTP {e.code}'
json.dump({'before': start, 'after': usage(), 'failed': failed, 'voices': voices}, open('studio/_report.json', 'w'), indent=1)
