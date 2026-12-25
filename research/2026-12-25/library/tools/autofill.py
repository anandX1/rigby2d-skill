"""Fill EMPTY fields in games/*/facts.json from the structured data already in the repo.
Never overwrites a value somebody has written. Safe to rerun.   python -X utf8 autofill.py [game]"""
import datetime as dt, os, statistics as st, sys
import lib
import from_rigs
from seed_games import SEED, ALIASES

R = lambda *p: os.path.join(lib.REPO, *p)
ATLAS, IDEAS, CAT, DARK = R('studio/library/maths/atlas/data'), R('studio/library/ideas/data'), R('docs/research/category-dec25'), R('docs/research/dark-comedy')
STAT_DAY = '2026-12-23'
VOL = ('_VLOW', '_LOW', '_HIGH', '_EXTREME')


def adjusted(details):
    """Same method as docs/research/dark-comedy/scripts/rank_proven.py."""
    last, rows = dt.date.fromisoformat(STAT_DAY), []
    for k, g in details.items():
        if not g or not g.get('facts') or not g.get('tot') or not g['facts'].get('released'):
            continue
        p, days = g['tot']['players'], [x['players'] for x in g['days'] if x['players']]
        age = (last - dt.date.fromisoformat(g['facts']['released'][:10])).days
        if p < 1000 or age < 21 or len(days) < 20:
            continue
        rows.append(dict(k=k, age=age, dpp=sum(days) / p, hold=st.mean(days[-8:-1]) / st.mean(days[:7])))
    rows.sort(key=lambda r: r['age'])
    return {r['k']: (round(r['dpp'] / st.median(x['dpp'] for x in rows[max(0, i - 40):i + 41]), 2), round(r['hold'], 2))
            for i, r in enumerate(rows)}


def r4(x, n=5):
    return None if x is None else round(x, n)


def middle_band(bands, wins_only=False):
    """The range, in times the bet, that holds the middle result. wins_only leaves out bets that paid nothing."""
    rows = [b for b in bands if not (wins_only and b[1] == 0)]
    half, total = sum(b[2] for b in rows) / 2, 0
    for lo, hi, p, _ in rows:
        total += p
        if p and total >= half:
            return [lo, hi]


def merge(old, new):
    """Put new values only where old is empty."""
    for k, v in new.items():
        if isinstance(v, dict) and isinstance(old.get(k), dict):
            merge(old[k], v)
        elif not lib.full(old.get(k)) and lib.full(v) and not (k == 'advantages' and old.get(k) == []):
            old[k] = v


def add_source(f, sid, what, path, date, label, fields):
    if not any(s.get('id') == sid for s in f['sources']):
        f['sources'].append(dict(id=sid, what=what, path=path, date=date, label=label, fields=fields))


def main(only=None):
    details = lib.load_json(os.path.join(CAT, 'cache-look/details.json'))
    adj = adjusted(details)
    exact = {}
    for row in lib.load_json(os.path.join(ATLAS, 'exact.json')):
        exact.setdefault(row['game'], []).append(row)
    modes = lib.load_json(os.path.join(ATLAS, 'modes.json'))
    names = {}
    for r in lib.read_csv(os.path.join(CAT, 'C-studio-releases.csv')):
        names[(r['studio'], ''.join(c for c in r['name'].lower() if c.isalnum()))] = r
    looks = {r['game_key']: r for r in lib.read_csv(os.path.join(CAT, 'D-look-and-mechanics-tags.csv'))}
    rigs = {}
    for k, v in lib.load_json(os.path.join(DARK, 'cache/acts/facts.json')).items():
        g, skel = k.split('/', 1)
        rigs.setdefault(g, {})[skel] = v
    master = {r['key']: r for r in lib.read_csv(os.path.join(DARK, 'games-master.csv'))}
    changed = 0
    for slug, (group, rig, mascot, parent) in SEED.items():
        if only and only not in slug:
            continue
        gid = lib.game_id(slug)
        path = os.path.join(lib.GAMES, gid, 'facts.json')
        f = lib.load_json(path) if os.path.exists(path) else {}
        for k, v in lib.load_json(TEMPLATE).items():
            f.setdefault(k, v)
        studio, game = slug.split('/')
        d = details.get(slug) or {}
        fact = d.get('facts') or {}
        key = ''.join(c for c in game.lower() if c.isalnum())
        trimmed, day = key.lstrip('0123456789') or key, (fact.get('released') or '')[:10]
        c = names.get((studio, key)) or names.get((studio, trimmed)) or next(
            (r for (s, n), r in names.items() if s == studio and r['date'] == day and (n.startswith(trimmed) or trimmed.startswith(n))), {})
        g = master.get(slug) or {}
        title = ' '.join(w.capitalize() for w in game.replace('_', '-').split('-') if not w.isdigit() or w != game.split('-')[0])
        new = dict(id=gid, name=g.get('name') or c.get('name') or title, studio=studio, released=(fact.get('released') or c.get('date') or g.get('released') or '')[:10] or None,
                   sequel_of=None)
        f['set'] = group
        if parent:
            new['notes'] = f'Weaker game from the same studio as {lib.game_id(parent)}; kept for comparison.'
        if slug in ALIASES:
            new['aliases'] = ALIASES[slug]
        if d.get('tot'):
            t = d['tot']
            a, h = adj.get(slug, (None, None))
            new['stats'] = dict(players_30d=t['players'], bets=t['bets'], turnover=t['turnoverUsd'], days_per_player_adj=a, hold=h, date=STAT_DAY)
            add_source(f, 'insights-30d', 'Engine Insights, 30 days to 23 Dec 2026 (our saved copy)', 'docs/research/category-dec25/cache-look/details.json', STAT_DAY, 'MEASURED', ['stats', 'released'])
        if c.get('players_all_time'):
            new.setdefault('stats', {})['players_all'] = int(float(c['players_all_time']))
            add_source(f, 'insights-all', 'Studio release list: all-time players, max win, RTP, spread', 'docs/research/category-dec25/C-studio-releases.csv', '2026-12-25', 'MEASURED', ['stats.players_all', 'maths.sd', 'modes'])
        if g:
            months = [int(x) for x in (g.get('monthly_players') or '').split(';') if x]
            st_ = new.setdefault('stats', {})
            for k, col in (('players_30d', 'players_30d'), ('bets', 'bets_30d'), ('turnover', 'turnover_30d'), ('players_all', 'players_all')):
                if st_.get(k) is None and g.get(col):
                    st_[k] = int(float(g[col]))
            st_.setdefault('date', '2026-12-24')
            if months:
                st_.update(best_month=max(months), players_by_month=months)
            add_source(f, 'games-master', 'Our table of 6,754 Engine games: players by month, turnover, prices', 'docs/research/dark-comedy/games-master.csv', '2026-12-25', 'MEASURED', ['stats', 'released', 'maths.sd'])
        sd = fact.get('standardDeviation') or (float(g['sd']) if g.get('sd') else None)
        if sd and slug not in ('mirror-image-gaming/drop-the-boss-2-maralago', 'mirror-image-gaming/drop-the-neta'):
            new['maths'] = {'sd': round(sd, 1)}
        ex = exact.get(slug) or []
        # Candy Swipe publishes 48 hashed copies of its base table, so its rows are written by hand.
        if ex and slug != 'coreffect-interactive/candy-swipe':
            base = next((r for r in ex if r['mode'].lower() == 'base'), None)
            main_rows = [r for r in ex if not r['mode'].endswith(VOL)]
            new['modes'] = [dict(name=r['mode'], price=r['cost'], rtp=round(r['rtp'], 4), max=r['max'], guarantees=None,
                                 max_one_in=round(r['max_one_in']) if r['max_one_in'] else None, no_win=r4(r['zero'], 4),
                                 above_price=r4(r['profit'], 4)) for r in main_rows]
            if len(main_rows) != len(ex):
                new['modes_by_volatility'] = [dict(name=r['mode'], price=r['cost'], no_win=r4(r['zero'], 4), above_price=r4(r['profit'], 4),
                                                   max_one_in=round(r['max_one_in']) if r['max_one_in'] else None) for r in ex if r['mode'].endswith(VOL)]
            if base:
                ge50 = sum(b[2] for b in base['bands'] if b[0] >= 50)
                new.setdefault('maths', {}).update(
                    no_win=r4(base['zero'], 4), below_price=r4(max(0, 1 - base['zero'] - base['profit']), 4), above_price=r4(base['profit'], 4),
                    odds={'2': r4(base['ge2']), '5': r4(base['ge5']), '10': r4(base['ge10']), '50': r4(ge50), '100': r4(base['ge100'], 6), '1000': r4(base['ge1000'], 7)},
                    median_win_band=middle_band(base['bands'], True))
            bonus = next((r for n in ('bonus', 'bonus_1', 'bonus-one', 'super') for r in ex if r['mode'].lower() == n), None)
            if bonus and bonus['zero'] < 0.001:
                new.setdefault('maths', {}).update(bonus_avg=round(bonus['rtp'] * bonus['cost'], 1), bonus_median_band=middle_band(bonus['bands']),
                                                   bonus_measured_on=f"{bonus['mode']} at {bonus['cost']}x")
            add_source(f, 'atlas-exact', 'Our exact payout tables read from the public game maths', 'studio/library/maths/atlas/data/exact.json', '2026-12-17', 'MEASURED', ['maths', 'modes'])
        elif (modes.get(slug) or {}).get('modes') and slug != 'coreffect-interactive/candy-swipe' and slug != 'coreffect-interactive/bouncy-skelly':
            m = modes[slug]
            new['modes'] = [dict(name=x['mode'], price=x['cost'], rtp=round(x['rtp'] / 100, 4), max=x['max'], guarantees=None,
                                 max_one_in=round(x['max_one_in']) if x.get('max_one_in') else None,
                                 above_price=round(x['profit'] / 100, 4) if x.get('profit') is not None else None) for x in m['modes']]
            z, pr = m.get('zero'), m['modes'][0].get('profit')
            if z is not None and pr is not None:
                new.setdefault('maths', {}).update(no_win=round(z / 100, 4), above_price=round(pr / 100, 4), below_price=round(1 - (z + pr) / 100, 4))
            add_source(f, 'atlas-modes', 'Mode list with prices, top prize and win share', 'studio/library/maths/atlas/data/modes.json', '2026-12-17', 'MEASURED', ['maths', 'modes'])
        elif c.get('modes') and c['modes'] != '-':
            rtp = float(c['rtp']) if c.get('rtp') else None
            rows = []
            for part in c['modes'].split(';'):
                n, _, price = part.strip().rpartition(' ')
                try:
                    rows.append(dict(name=n, price=float(price.rstrip('x')), rtp=rtp, max=float(c['maxwin']) if c.get('maxwin') else None, guarantees=None))
                except ValueError:
                    pass
            new['modes'] = rows
        lk = looks.get(slug) or {}
        if lk.get('look'):
            new['style'] = lk['look']
            new['look_tags'] = {k: lk[k] for k in ('look', 'big_face', 'cast', 'dominant_colour', 'main_mechanic') if lk.get(k)}
            add_source(f, 'look-tags', 'Look and mechanic tags given from the cover and official text', 'docs/research/category-dec25/D-look-and-mechanics-tags.csv', '2026-12-25', 'OPINION', ['style', 'look_tags'])
        if not (c.get('theme') and c['theme'] != 'other') and g.get('theme') not in (None, '', 'other') and g.get('theme_conf') in ('high', 'medium'):
            c = dict(c, theme=g['theme'])
        if c.get('theme') and c['theme'] != 'other':
            new['theme'] = c['theme']
            add_source(f, 'theme-tags', 'Theme group given from the name and official text', 'docs/research/category-dec25/C-studio-releases.csv', '2026-12-25', 'OPINION', ['theme'])
        sk = rigs.get(rig) or {}
        if sk:
            if mascot in sk:
                m = sk[mascot]
                new['mascot'] = dict(pieces=m['slots'], bones=m['bones'], springs=m['springs'],
                                     animations=[dict(name=n, seconds=s, trigger=None) for n, s, _ in m['anims'] if s])
            add_source(f, 'rig-measure', 'Bones, pieces, springs and seconds measured from the game rigs', 'docs/research/dark-comedy/cache/acts/facts.json', '2026-12-25', 'MEASURED', ['mascot', 'symbols', 'wins', 'timing', 'effects'])
            sheet = dict(game=gid, note='Our own measurements: skeleton name, bones, pieces (slots), springs, and every animation as [name, seconds, moving bones]. No art.',
                         source='docs/research/dark-comedy/cache/acts/facts.json', date='2026-12-25',
                         skeletons=[dict(name=n, bones=v['bones'], pieces=v['slots'], springs=v['springs'], anims=v['anims']) for n, v in sorted(sk.items())])
            changed += lib.save_json(os.path.join(lib.GAMES, gid, 'rigs.json'), sheet)
            new.update(from_rigs.read(sheet))
        merge(f, new)
        changed += lib.save_json(path, f)
    print(f'{len(SEED) if not only else "selected"} games checked, {changed} files changed')


TEMPLATE = os.path.join(lib.TOOLS, 'facts-template.json')
if __name__ == '__main__':
    lib.save_json(TEMPLATE, lib.EMPTY)
    main(sys.argv[1] if len(sys.argv) > 1 else None)
