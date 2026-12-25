"""The job of a sound, judged from its name (we cannot hear it). First rule that fits wins."""
import re
RULES = [('music win', r'winlevel_loop|win_?\d_?music|music_win|mus_show|fanfare|winmusic|bgm.*win'), ('music bonus', r'(bgm|mus|music).*(bonus|free|feast|harvest|slaughter|gold|encore|late|strings|super|fs)'), ('music base', r'^(bgm|mus_|music)|_bgm_|music_(bg|base|loop|music)|bg_(idle|hit)'),
 ('ambience', r'(^|_)amb|torches|^air_|_loop_amb'), ('tease', r'anticipat|tease|bait_(idle|start)|gasp|oooh'),
 ('character voice', r'(^|_)vo_|voice|laugh|announcer|(^|_)chr_|sfx_character|character\d?_|twerk|^gal_|growl|bellow|roar|reign|woohoo|ghost_win|grunt|act_|cheer_m|slump|operator|cat_|meow|moan|scream|yawn'),
 ('press', r'(bet|reel|spin)_?start|btn_spin|spin_start|^spin_\d|press_\d|reelstart|spin_leave|^spin'), ('reel stop', r'reel_?(stop|land)|column|symbol_land_l|^land|^last|reel_loop|symbol_(appear|fall)|^high_|^hook|lows?_land'),
 ('win tier', r'threshold|wincap|popup_|big_?win|mega|epic|insane|nice_win|super_?win|max_?win|slam_|^fan_|tier_|^end_|winlevel|title|word|legendary|^epic|full'), ('count-up', r'count|coin_?loop|coins|number_evolve|amount_inc|money_score|^tick_\d|increase'),
 ('scatter lands', r'fs_(land|fall)|scatter_land|ticket|bonus_land|^bell'), ('bonus start or end', r'fs_(intro|win|outro|act|retrig|start)|bonus_(start|end)|(blood|lazy)_bonus|transition|totalwin|total|intro|outro|scatter_(win|act|spawn)|retrigger|game_enter|curtain|card|scene|bonus$|flood|swell'),
 ('special lands or acts', r'wild|mult|bomb|tongue|special|prize|magnet|dynamite|boxer|collector|key|eye|staff|redrop|mystery|bong|leaf|versus|punch|shoot|explode|feature|f\d_|grind|firesteel|switch|chip|heart|coin_|clock|bloodline|hns|bite|chop|chomp|maul|kill|hack|ram|stomp|charge|zap|level|soul|jaws|suck|gulp|chew|crash|giant|grow|rose|heave|hand|rip|yank|throw|smash|touch|mag_|rod_|gun|bomb|roller|copy|poster|plate|lock|peel|stamp|squeegee|brawl|rat_'),
 ('small win', r'win|payline|cluster|pop\d|line|pay|hit|chain|link|note|gather|drop|tight|taut|bank|seal|reveal|dissolve|connect|match'), ('buttons', r'click|btn|ui|button|menu|hover|bet_?level|toy|page|buy|toggle|minus|plus|balance|turbo')]
# names the rules would misread, set by hand
FIX = {'audio_base.mp3': 'music base', 'audio_swing.mp3': 'music bonus', 'audio_tower.mp3': 'music bonus', 'audio_dirt.mp3': 'music bonus', 'audio_bigwin.mp3': 'music win', 'sfx_sign.mp3': 'scatter lands', 'sfx_riser.mp3': 'tease', 'sfx_land.mp3': 'reel stop', 'sfx_press.mp3': 'press', 'sfx_award.mp3': 'small win', 'sfx_rev.mp3': 'special lands or acts', 'sfx_wildland.mp3': 'special lands or acts', 'sfx_stomp.mp3': 'special lands or acts', 'sfx_horn.mp3': 'bonus start or end', 'sfx_cash.mp3': 'count-up',
 'audio_BirdsAndWind.mp3': 'ambience', 'audio_music-loop.mp3': 'music base', 'audio_birdshoot.mp3': 'press', 'audio_Woosh.mp3': 'press', 'audio_stretch.mp3': 'press', 'audio_wooshLong.mp3': 'special lands or acts', 'audio_powerup.mp3': 'special lands or acts', 'audio_apply-multiplier.mp3': 'special lands or acts', 'audio_collect.mp3': 'special lands or acts', 'audio_Volcano.mp3': 'special lands or acts', 'audio_Explosion.mp3': 'special lands or acts', 'audio_Hit.mp3': 'special lands or acts', 'audio_lose.mp3': 'loss', 'audio_fadeout.mp3': 'round end', 'audio_enableBonus.mp3': 'bonus start or end', 'audio_win_small.mp3': 'small win', 'audio_win.mp3': 'win tier', 'audio_win_big.mp3': 'win tier'}
def role(n):
    if n in FIX: return FIX[n]
    n = re.sub(r'^(audio|sfx|assets|music)_(?=.*\.)', lambda m: '' if m[1] in ('audio', 'sfx', 'assets') else m[0], n); n = re.sub(r'\.(ogg|mp3|m4a|wav|opus|webm)$', '', n.lower())
    return next((r for r, x in RULES if re.search(x, n)), 'other')
def event(n):          # name without its take number, so variants fall together
    n = re.sub(r'\.(ogg|mp3|m4a|wav|opus|webm)$', '', n.lower()); return re.sub(r'(_?\d+|_last)$', '', n)
if __name__ == '__main__':
    import json, glob, os, sys
    for f in sys.argv[1:] or glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache', 'sound', 'measures', '*.json')):
        d = json.load(open(f)); R = {}
        for s in d['sounds']: R.setdefault(role(s['name']), []).append(s['name'])
        print('==', d['label']); [print('  ', k, len(v), ' '.join(v)[:400]) for k, v in R.items()]
