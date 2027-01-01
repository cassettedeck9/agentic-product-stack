#!/usr/bin/env python3
"""Validate attributed, open-ended review notes. Does not interpret speech or grant approval."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
from typing import Any

OPTIONS = tuple(f'option-{i}' for i in range(1,6))

class ReviewError(ValueError):
    pass

def require(ok: bool, message: str) -> None:
    if not ok: raise ReviewError(message)

def string(value: Any, name: str) -> str:
    require(isinstance(value,str) and bool(value.strip()), f'{name} must be nonempty text.')
    return value

def validate(data: Any, *, complete: bool = False, sections: set[str] | None = None) -> dict[str, Any]:
    require(isinstance(data,dict) and data.get('schema_version')==2,'Expected review schema_version 2.')
    messages=data.get('messages'); require(isinstance(messages,list),'messages must be a list.')
    source: dict[str,str]={}
    for m in messages:
        require(isinstance(m,dict),'Each source message must be an object.')
        mid=string(m.get('id'),'message id'); string(m.get('text'),'message text')
        require(mid not in source,'Duplicate source message ID.'); source[mid]=m['text']
    options=data.get('options'); require(isinstance(options,list),'options must be a list.')
    require(all(isinstance(o,dict) for o in options),'Option review entries must be objects.')
    require([o.get('id') for o in options]==list(OPTIONS),'Exactly five stable option review slots are required.')
    pending=[]
    for o in options:
        status=o.get('status'); require(status in ('pending','reviewed','skipped_by_user'),'Unknown review status.')
        mids=o.get('message_ids',[])
        require(isinstance(mids,list) and all(isinstance(m,str) and m in source for m in mids),'Unknown source message reference.')
        if status=='pending': pending.append(o['id'])
        else:
            require(isinstance(o.get('viewed_revision'),int) and not isinstance(o['viewed_revision'],bool) and o['viewed_revision']>=1,'Record the viewed option revision.')
            require(bool(mids),'A reviewed/skipped option needs actual user-message evidence.')
        if status=='skipped_by_user':
            quote=string(o.get('skip_quote'),'explicit skip quote')
            require(any(quote in source[mid] for mid in mids),'Skip wording is not present in the cited user message.')
    feedback=data.get('feedback'); require(isinstance(feedback,list),'feedback must be a list.')
    seen: set[str]=set(); supersessions=[]
    for f in feedback:
        require(isinstance(f,dict),'Each feedback item must be an object.')
        fid=string(f.get('id'),'feedback id'); require(fid not in seen,'Duplicate feedback ID.'); seen.add(fid)
        mid=f.get('message_id'); require(isinstance(mid,str) and mid in source,'Feedback needs a known user message.')
        quote=string(f.get('quote'),'feedback quote'); require(quote in source[mid],'Feedback quote is not verbatim in the cited message.')
        string(f.get('interpretation'),'interpretation')
        require(f.get('strength') in ('direction','preference','uncertainty'),'Unknown feedback strength.')
        require(f.get('treatment') in ('keep','change','remove','explore','unresolved'),'Unknown feedback treatment.')
        scopes=f.get('scopes'); require(isinstance(scopes,list) and bool(scopes),'Feedback needs option/section attribution.')
        for scope in scopes:
            require(isinstance(scope,dict) and scope.get('option') in OPTIONS,'Unknown scoped option.')
            sid=string(scope.get('section'),'scope section')
            if sections is not None:
                require(sid=='overall' or sid in sections,'Unknown scoped section; clarify ambiguous dictation.')
        prior=f.get('supersedes')
        if prior is not None:
            string(prior,'supersedes'); require(prior!=fid,'Feedback cannot supersede itself.'); supersessions.append((fid,prior))
    for _,prior in supersessions: require(prior in seen,'Superseded feedback ID does not exist.')
    edges=dict(supersessions)
    for start in edges:
        chain=set(); cur=start
        while cur in edges:
            require(cur not in chain,'Cyclic feedback supersession.'); chain.add(cur); cur=edges[cur]
    if complete: require(not pending, f'Review remaining options or obtain actual user skips: {pending}')
    return {'ok':True,'ready_for_synthesis_brief':not pending,'pending':pending,'feedback_items':len(feedback),
            'synthesis_authorized':False,'limits':'Validates records and excerpts, not interpretation, human identity, actual review or approval.'}

def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--file',type=Path,required=True); p.add_argument('--complete',action='store_true')
    p.add_argument('--plan',type=Path)
    a=p.parse_args()
    try:
        require(a.file.stat().st_size <= 2*1024*1024,'Review file exceeds 2 MiB.')
        d=json.loads(a.file.read_text(encoding='utf-8')); sections=None
        if a.plan:
            plan=json.loads(a.plan.read_text(encoding='utf-8')); sections=set(plan['section_registry'])
        print(json.dumps(validate(d,complete=a.complete,sections=sections),indent=2)); return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'ok':False,'error':str(exc)}),file=sys.stderr); return 2

if __name__=='__main__': raise SystemExit(main())
