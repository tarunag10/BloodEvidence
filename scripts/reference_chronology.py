import json,sys,datetime,collections
def run(data,indexed):
    sources,events=data['sources'],data['events']
    if len(sources)>256 or len(events)>256:return {'schema_version':1,'error':'input_limit'}
    lookup=collections.defaultdict(list)
    ids=collections.Counter(e['id'] for e in events)
    if indexed:
        for s in sources:lookup[(s['id'],s['revision'])].append(s)
    result=[]; unsupported=[]
    for e in events:
        c=e['claim']; matches=lookup[(c['source_id'],c['revision'])] if indexed else [s for s in sources if s['id']==c['source_id'] and s['revision']==c['revision']]
        status='missing_source'; start=end=None
        if len(matches)>1:status='ambiguous_source'
        elif matches:
            b=matches[0]['text'].encode(); q=c['quote'].encode()
            if not c['quote'].strip():status='empty_quote'
            else:
                p=b.find(q)
                if p<0:status='not_found'
                elif b.find(q,p+1)>=0:status='ambiguous_quote'
                else:status='exact_match';start=p;end=p+len(q)
        v={'claim_id':c['id'],'source_id':c['source_id'],'revision':c['revision'],'status':status,'start_byte':start,'end_byte':end}
        try:datetime.date.fromisoformat(e['date']);date_ok=True
        except ValueError:date_ok=False
        count=ids[e['id']] if indexed else sum(x['id']==e['id'] for x in events)
        status='invalid_event' if not e['id'].strip() or count!=1 or not e['subject'].strip() or not date_ok else 'quotation_located' if status=='exact_match' else 'unsupported'
        if status!='quotation_located':unsupported.append(e['id'])
        result.append(dict(id=e['id'],date=e['date'],subject=e['subject'],verification=v,status=status))
    result.sort(key=lambda e:e['date'])
    conflicts=[]
    # Preserve report ordering using the same pairwise candidate scan.
    for i,a in enumerate(result):
        for j in range(i):
            b=result[j]
            if a['status']==b['status']=='quotation_located' and a['subject']==b['subject'] and a['date']!=b['date'] and a['subject'] not in conflicts:conflicts.append(a['subject'])
    return dict(schema_version=1,events=result,potential_date_conflicts=conflicts,unsupported_events=unsupported)
if __name__=='__main__':
    with open(sys.argv[2]) as f: print(json.dumps(run(json.load(f),sys.argv[1]=='indexed'),separators=(',',':')))
