"""Fail-closed JP Narrator Studio ZIP receiver for THE LAST MERIDIAN EP01.

Offline/manual ZIP ingest boundary only. No HTTP endpoint, network calls, synthesis,
or creative approval are performed by this module.
"""
from __future__ import annotations
import argparse, hashlib, json, re, stat, wave, zipfile
from pathlib import Path, PurePosixPath
from typing import Any
SOURCE_CUE_SHEET_BLOB='4912539236713f106312d9c079da72e37965c45f'
MODEL_ID='gradium/phonon-31m-en'; MODEL_REV='92741c5b07d085ff840e26fea8ce43110b87852f'
RUNTIME='phonon-tts@0.10.2'; VOICE_CATALOG='gradium/phonon-voices'
VOICE_CATALOG_REV='0ee17205f254b5abc43b266c8a0f215565c352f7'
VOICE_NAME='Bryony'; VOICE_ID='gfP44RlHwr2kEwk7'
ALLOWED_CUES=tuple(f'NAR-{i:03d}' for i in range(1,31)); REQUIRED_NOTICE='CREDIT.txt'
MAX_ARCHIVE_BYTES=250*1024*1024; MAX_ENTRIES=80; SHA_RE=re.compile(r'^[0-9a-f]{64}$')
class HandoffError(ValueError): pass
def sha256(data:bytes)->str: return hashlib.sha256(data).hexdigest()
def _safe_name(name:str)->bool:
    if not name or '\\' in name or name.startswith('/'): return False
    p=PurePosixPath(name); return not any(x in ('','.','..') for x in p.parts) and not p.is_absolute()
def _wav_duration_ms(raw:bytes)->int:
    import io
    try:
        with wave.open(io.BytesIO(raw),'rb') as w:
            if w.getnframes()<=0 or w.getframerate()<=0: raise HandoffError('WAV empty or invalid sample rate')
            if w.getnchannels()!=1 or w.getsampwidth()!=2 or w.getframerate()!=24000: raise HandoffError('WAV must be mono 16-bit PCM 24kHz')
            return round(w.getnframes()*1000/w.getframerate())
    except (wave.Error,EOFError) as exc: raise HandoffError(f'Invalid WAV: {exc}') from exc
def validate_package(package:Path)->tuple[dict[str,Any],dict[str,bytes]]:
    if not package.is_file(): raise HandoffError('Package ZIP does not exist')
    if package.stat().st_size>MAX_ARCHIVE_BYTES: raise HandoffError('Package exceeds 250 MiB')
    try: zf=zipfile.ZipFile(package)
    except zipfile.BadZipFile as exc: raise HandoffError('Invalid ZIP archive') from exc
    with zf:
        infos=zf.infolist(); names=[i.filename for i in infos]
        if not 1<=len(infos)<=MAX_ENTRIES: raise HandoffError('Unexpected ZIP entry count')
        if sum(i.file_size for i in infos)>MAX_ARCHIVE_BYTES: raise HandoffError('Total uncompressed ZIP size exceeds 250 MiB')
        if len(names)!=len(set(names)): raise HandoffError('Duplicate ZIP entry names')
        for i in infos:
            if not _safe_name(i.filename): raise HandoffError(f'Unsafe ZIP path: {i.filename}')
            mode=(i.external_attr>>16)&0xffff
            if stat.S_ISLNK(mode): raise HandoffError('Symbolic links forbidden')
            if i.file_size>40*1024*1024: raise HandoffError(f'Entry too large: {i.filename}')
        bad=zf.testzip()
        if bad: raise HandoffError(f'ZIP CRC failure: {bad}')
        files={i.filename:zf.read(i) for i in infos if not i.is_dir()}
    if 'manifest.json' not in files or REQUIRED_NOTICE not in files: raise HandoffError('manifest.json and CREDIT.txt required')
    try: m=json.loads(files['manifest.json'].decode('utf-8'))
    except (UnicodeDecodeError,json.JSONDecodeError) as exc: raise HandoffError('Invalid UTF-8 manifest JSON') from exc
    if not isinstance(m,dict) or m.get('schema')!='tlm.studio-handoff.v1': raise HandoffError('Unsupported manifest schema')
    if m.get('project_id')!='THE_LAST_MERIDIAN' or m.get('episode_id')!='EP01': raise HandoffError('Wrong project/episode')
    if m.get('source_cue_sheet_blob_sha')!=SOURCE_CUE_SHEET_BLOB: raise HandoffError('Cue source blob mismatch')
    if m.get('engine')!='phonon' or m.get('model_id')!=MODEL_ID or m.get('model_revision')!=MODEL_REV or m.get('runtime')!=RUNTIME: raise HandoffError('Phonon model/runtime mismatch')
    if m.get('voice_catalog')!=VOICE_CATALOG or m.get('voice_catalog_revision')!=VOICE_CATALOG_REV: raise HandoffError('Voice catalogue mismatch')
    if m.get('voice_name')!=VOICE_NAME or m.get('voice_id')!=VOICE_ID: raise HandoffError('Only approved Bryony voice ID accepted')
    if m.get('rights_status')!='COMMERCIAL_USE_CLEARED' or m.get('fallback_used') is not False: raise HandoffError('Rights gate/fallback check failed')
    cues=m.get('cues')
    if not isinstance(cues,list) or len(cues)!=30: raise HandoffError('Exactly 30 narrator cues required')
    ids=[c.get('cue_id') for c in cues if isinstance(c,dict)]
    if tuple(ids)!=ALLOWED_CUES: raise HandoffError('Cue IDs must be NAR-001 through NAR-030 in order')
    seen=set()
    for c in cues:
        if not isinstance(c,dict): raise HandoffError('Cue must be an object')
        for k in ('audio_path','audio_sha256','source_text_sha256','duration_ms'):
            if k not in c: raise HandoffError(f'{c.get("cue_id")} missing {k}')
        p=c['audio_path']
        if not isinstance(p,str) or not _safe_name(p) or not p.startswith('audio/'): raise HandoffError('Unsafe audio path')
        if p in seen or p not in files: raise HandoffError('Missing/duplicate cue audio')
        seen.add(p)
        if not isinstance(c['audio_sha256'],str) or not SHA_RE.fullmatch(c['audio_sha256']) or sha256(files[p])!=c['audio_sha256']: raise HandoffError(f'Audio hash mismatch: {c["cue_id"]}')
        if not isinstance(c['source_text_sha256'],str) or not SHA_RE.fullmatch(c['source_text_sha256']): raise HandoffError('Invalid source text SHA')
        if type(c['duration_ms']) is not int or c['duration_ms']<=0 or _wav_duration_ms(files[p])!=c['duration_ms']: raise HandoffError(f'WAV duration mismatch: {c["cue_id"]}')
    extra={n for n in files if n.lower().endswith(('.wav','.mp3','.m4a'))}-seen
    if extra: raise HandoffError('Unexpected audio files: '+', '.join(sorted(extra)))
    return m,files
def ingest(package:Path,destination:Path)->dict[str,Any]:
    m,files=validate_package(package); batch=m.get('batch_id')
    if not isinstance(batch,str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,80}',batch): raise HandoffError('Invalid batch_id')
    target=destination/'EP01'/batch
    if target.exists(): raise HandoffError('Batch exists; takes are never overwritten')
    target.parent.mkdir(parents=True,exist_ok=True); staging=target.with_name(target.name+'.staging')
    if staging.exists(): raise HandoffError('Staging directory exists')
    staging.mkdir()
    try:
        for name,raw in files.items():
            out=staging.joinpath(*PurePosixPath(name).parts); out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(raw)
        receipt={'received':True,'creative_approval':'PENDING_REVIEW','package_sha256':sha256(package.read_bytes()),'batch_id':batch,'cue_count':len(m['cues'])}
        (staging/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8'); staging.rename(target)
    except Exception:
        import shutil; shutil.rmtree(staging,ignore_errors=True); raise
    return {'received':True,'destination':str(target),'batch_id':batch,'cue_count':len(m['cues']),'creative_approval':'PENDING_REVIEW'}
def main()->int:
    p=argparse.ArgumentParser(description='Validate and ingest JP Narrator Studio EP01 ZIP'); p.add_argument('package',type=Path); p.add_argument('--destination',type=Path,default=Path('production/incoming_audio')); a=p.parse_args()
    try: result=ingest(a.package,a.destination)
    except (OSError,HandoffError) as exc: print(json.dumps({'received':False,'error':str(exc)})); return 1
    print(json.dumps(result,indent=2)); return 0
if __name__=='__main__': raise SystemExit(main())