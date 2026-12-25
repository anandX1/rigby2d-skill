import sys,json
for l in sys.stdin:
    try: q=json.loads(l)
    except Exception: print(l.strip()[:150]); continue
    i=q['id'].split('__')[1][:12]
    if q['clip']=='look': print(i,q['s'],'LOOK',q['board_share'],q['mascot_share'],'L',q['L_board'],q['L_back'],'dE',q['dE'],'sat',q['sat'],' '.join(q['colours']))
    elif q['clip']=='rest': print(i,q['s'],'REST blobs',q['moving_blobs'],'scr',q['screen_moving'],'brd',q['board_moving'],'still',q['longest_still_screen'],q['longest_still_board'])
    else: print(i,q['s'],q['clip'],'n',q['n'],'st',min([x for x in q['start'] if x] or [0]),'stops',q['stops'],'free',q['free_again'],'resp',q['response'],'end',q['end_round'],'fps',q['game_fps'])
