#!/usr/bin/env python3
"""
Generate the profession pages of MCIdentity and MCIdentityProfessionExamples.

It writes the "Professions & EXP" page of the core plugin, the page of the
add-on that brings the 21 example professions, one page per profession, and a
redirect at the address each profession page had when the core shipped them.
The profession data below is a normalised copy of the add-on's
``DefaultSettings.java``. The EXP action reference comes from the catalog in
``exp_actions.py``. Re-run the script whenever either changes. The pages
contain no code: the examples of EXP rules are rendered as plain tables.


    python3 scripts/mcoriax/generate_professions.py
"""

import os
import re

import exp_actions

ORG = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                   "docs", "mcoriax")
PLUGIN = os.path.join(ORG, "mcidentity-professions")
CORE = os.path.join(PLUGIN, "profession")
OLD = os.path.join(ORG, "mcidentity")
ADDON = os.path.join(PLUGIN, "extension", "mcidentity-profession-examples")
VERSION = "0.9.0"
SCOPE = "mcoriax"
STAT_ORDER = ["energy", "health", "food", "strength", "defense",
              "wisdom", "luck", "agility", "resilience"]

# Human-readable trigger descriptions for each supported action key.
TRIGGERS = {
    "survive_fall": "Take fall damage but survive it (by amount survived)",
    "glide_elytra": "Start gliding with an elytra (rate-limited)",
    "dodge_action": "Evade incoming damage (chance scales with agility)",
    "discover_structure": "Discover a major structure (stronghold, fortress, bastion)",
    "open_loot_chest": "Open a naturally generated loot container",
    "explore_biome": "Enter a biome for the first time this session",
    "brush_archaeology": "Brush a suspicious block",
    "sniff_sniffer_egg": "A sniffer unearths an ancient seed",
    "deal_ranged_damage": "Deal damage with a projectile such as a bow (by damage dealt)",
    "place_block": "Place a block (rewarded once per location)",
    "shear_entity": "Shear an entity such as a sheep",
    "consume_food": "Eat a food item",
    "craft_item": "Craft an item",
    "dye_item": "Dye a sheep (rate-limited)",
    "carve_pumpkin": "Carve a pumpkin with shears (once per location)",
    "play_music_disc": "Insert a music disc into an empty jukebox",
    "ignite_campfire": "Light an unlit campfire (rate-limited)",
    "plant_flower": "Plant a flower (rewarded once per location)",
    "smelt_furnace": "Extract a smelted item from a furnace",
    "milk_entity": "Milk a cow, mooshroom, or goat with a bucket",
    "brew_potion": "Collect a brewed potion from a brewing stand",
    "sculpt_chiseled_block": "Cut a chiseled block variant on a stonecutter",
    "use_smithing_template": "Take a result out of a smithing table",
    "enchant_item": "Enchant an item at an enchanting table",
    "repair_item": "Take a repaired or combined item out of an anvil",
    "consume_potion": "Drink a potion",
    "repair_trident": "Take a repaired trident out of an anvil",
    "clean_armor_trim": "Wash a trimmed armor piece in a cauldron (rate-limited)",
    "place_redstone": "Place a redstone component (once per location)",
    "activate_conduit": "Activate a conduit (once per location)",
    "create_golem": "Build a utility golem (credited to the nearest player)",
    "ride_vehicle": "Start riding a boat or minecart (rate-limited)",
    "ignite_fire": "Ignite a fire with flint and steel (rate-limited)",
    "enter_portal": "Travel through a nether or end portal (rate-limited)",
    "sleep_in_bed": "Successfully sleep in a bed (rate-limited)",
    "complete_map_fill": "Lock a map at a cartography table",
    "use_ender_eye_portal": "Place an eye of ender into an end portal frame (once per frame)",
    "harvest_crop": "Break a fully grown crop",
    "plant_crop": "Plant a crop seed",
    "hatch_egg": "A thrown egg hatches into a chick",
    "shear_sheep_color": "Shear a sheep, keyed by its wool color",
    "shear_mushroom_cow": "Shear a mooshroom (only once before it reverts)",
    "deal_damage": "Deal melee damage to another entity (by damage dealt)",
    "kill_mob": "Kill an entity",
    "critical_hit": "Land a critical melee hit",
    "apply_debuff": "Land a harmful potion on another entity",
    "summon_boss": "Summon a boss such as the Wither (credited to the nearest player)",
    "fish_caught": "Reel in a fish",
    "catch_entity_bucket": "Capture an entity in a bucket",
    "spawn_axolotl_bucket": "Release an axolotl from a bucket into the world",
    "strip_log": "Strip a log with an axe (once per location)",
    "collect_honey": "Bottle honey from a full beehive or nest",
    "harvest_sweet_berries": "Gather berries from a ripe sweet berry bush",
    "trigger_raid": "Trigger a village raid (e.g. entering with Bad Omen)",
    "win_raid": "Be credited with winning a village raid",
    "use_totem": "A totem of undying saves you from death",
    "extinguish_fire": "Extinguish a fire block (rate-limited)",
    "chop_tree": "Break a log block",
    "swim_distance": "Sprint-swim in water (per 10 blocks travelled)",
    "villager_trade": "Collect the result of a villager trade",
    "cure_zombie_villager": "Feed a golden apple to a weakened zombie villager",
    "trade_special_wandering": "Complete a trade with a wandering trader",
    "break_ore": "Break an ore block",
    "survive_explosion": "Take explosion damage but survive it (by amount survived)",
    "apply_buff": "Land a beneficial (non-healing) potion on another player",
    "heal_target": "Heal another entity with a splash potion",
    "ring_bell": "Ring a bell (rate-limited)",
    "tame_animal": "Tame an animal",
    "breed_animal": "Breed two animals",
    "leash_entity": "Leash an entity (rate-limited)",
    "feed_pet": "Feed one of your own tamed pets (rate-limited)",
    "receive_damage": "Take damage (by damage received)",
    "shield_block": "Block incoming damage with a shield",
}

# Normalised profession data (from the defaults in DefaultSettings.java).
# actions: list of (action_key, value) where value is a string (simple/range or
# numeric-condition) or a list of (subkey, value) tuples for keyed variants.
PROFESSIONS = {
    "acrobat": {
        "name": "Acrobat", "emoji": "\U0001F938", "theme": "Agility & acrobatics",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 140, "health": 80, "food": 120, "strength": 20, "defense": 10, "wisdom": 10, "luck": 25, "agility": 70, "resilience": 15},
        "actions": [
            ("survive_fall", [("1-5", "5"), ("6-15", "20"), ("16-100", "40~70")]),
            ("glide_elytra", "10~15"),
            ("dodge_action", "20"),
        ],
    },
    "archaeologist": {
        "name": "Archaeologist", "emoji": "\U0001F3FA", "theme": "Discovery & excavation",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 160, "health": 90, "food": 140, "strength": 20, "defense": 15, "wisdom": 40, "luck": 55, "agility": 25, "resilience": 20},
        "actions": [
            ("discover_structure", "80~150"),
            ("open_loot_chest", "50~80"),
            ("explore_biome", "30"),
            ("brush_archaeology", [("suspicious_sand", "40~60"), ("suspicious_gravel", "50~70")]),
            ("sniff_sniffer_egg", [("torchflower_seeds", "80"), ("pitcher_pod", "90")]),
        ],
    },
    "archer": {
        "name": "Archer", "emoji": "\U0001F3F9", "theme": "Ranged combat",
        "max": 100, "exp_up": 150, "random": "0",
        "stats": {"energy": 120, "health": 70, "food": 100, "strength": 30, "defense": 15, "wisdom": 10, "luck": 15, "agility": 60, "resilience": 10},
        "actions": [
            ("deal_ranged_damage", [("1-10", "3~6"), ("11-50", "12~22"), ("51-100", "35~55")]),
        ],
    },
    "builder": {
        "name": "Builder", "emoji": "\U0001F9F1", "theme": "Building & art",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 200, "health": 110, "food": 180, "strength": 30, "defense": 20, "wisdom": 10, "luck": 10, "agility": 10, "resilience": 40},
        "actions": [
            ("place_block", "1~2"),
            ("shear_entity", [("sheep", "4"), ("mooshroom", "8")]),
            ("consume_food", "2~4"),
            ("craft_item", "3"),
            ("dye_item", "2~4"),
            ("carve_pumpkin", "5~8"),
            ("play_music_disc", "10~15"),
            ("ignite_campfire", [("campfire", "5"), ("soul_campfire", "8")]),
            ("plant_flower", "2~4"),
        ],
    },
    "chef": {
        "name": "Chef", "emoji": "\U0001F373", "theme": "Cooking & provisions",
        "max": 100, "exp_up": 110, "random": "0",
        "stats": {"energy": 160, "health": 100, "food": 220, "strength": 15, "defense": 15, "wisdom": 40, "luck": 25, "agility": 15, "resilience": 20},
        "actions": [
            ("smelt_furnace", "3"),
            ("consume_food", "2~4"),
            ("milk_entity", "3~5"),
        ],
    },
    "crafter": {
        "name": "Crafter", "emoji": "\U0001F6E0️", "theme": "Crafting & processing",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 150, "health": 80, "food": 100, "strength": 10, "defense": 10, "wisdom": 50, "luck": 20, "agility": 10, "resilience": 10},
        "actions": [
            ("craft_item", "2"),
            ("smelt_furnace", "3"),
            ("brew_potion", "12"),
            ("sculpt_chiseled_block", "4~6"),
            ("use_smithing_template", "10~15"),
        ],
    },
    "enchanter": {
        "name": "Enchanter", "emoji": "✨", "theme": "Magic, alchemy & repair",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 180, "health": 80, "food": 100, "strength": 10, "defense": 10, "wisdom": 60, "luck": 40, "agility": 10, "resilience": 10},
        "actions": [
            ("enchant_item", "20~35"),
            ("repair_item", "8~15"),
            ("brew_potion", "12"),
            ("consume_potion", "5~10"),
            ("repair_trident", "12~20"),
            ("clean_armor_trim", "8~12"),
        ],
    },
    "engineer": {
        "name": "Engineer", "emoji": "⚙️", "theme": "Engineering & mechanics",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 180, "health": 90, "food": 130, "strength": 20, "defense": 20, "wisdom": 60, "luck": 20, "agility": 15, "resilience": 25},
        "actions": [
            ("place_redstone", "1~3"),
            ("activate_conduit", "30~50"),
            ("create_golem", [("iron_golem", "40~60"), ("snow_golem", "15~25")]),
        ],
    },
    "explorer": {
        "name": "Explorer", "emoji": "\U0001F9ED", "theme": "Exploration & travel",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 160, "health": 90, "food": 140, "strength": 20, "defense": 15, "wisdom": 20, "luck": 50, "agility": 60, "resilience": 20},
        "actions": [
            ("open_loot_chest", "50~80"),
            ("explore_biome", "30"),
            ("ride_vehicle", "3~5"),
            ("ignite_fire", "2~4"),
            ("enter_portal", [("nether", "15~25"), ("the_end", "40~60")]),
            ("sleep_in_bed", "5~10"),
            ("complete_map_fill", "25~40"),
            ("use_ender_eye_portal", "30~50"),
        ],
    },
    "farmer": {
        "name": "Farmer", "emoji": "\U0001F33E", "theme": "Agriculture & ranching",
        "max": 100, "exp_up": 110, "random": "0",
        "stats": {"energy": 150, "health": 100, "food": 200, "strength": 20, "defense": 10, "wisdom": 10, "luck": 30, "agility": 20, "resilience": 20},
        "actions": [
            ("harvest_crop", "1~3"),
            ("plant_crop", "1~2"),
            ("milk_entity", "3~5"),
            ("hatch_egg", "5~10"),
            ("shear_sheep_color", [("pink", "25"), ("brown", "15"), ("light_blue", "18")]),
            ("shear_mushroom_cow", "20~30"),
        ],
    },
    "fighter": {
        "name": "Fighter", "emoji": "⚔️", "theme": "Melee combat & bosses",
        "max": 100, "exp_up": 150, "random": "0",
        "stats": {"energy": 100, "health": 80, "food": 150, "strength": 50, "defense": 25, "wisdom": 0, "luck": 0, "agility": 0, "resilience": 0},
        "actions": [
            ("deal_damage", [("1-10", "2~5"), ("11-50", "10~20"), ("51-100", "30~50")]),
            ("kill_mob", [("zombie", "20~30"), ("skeleton", "25~35"), ("creeper", "40~60"), ("spider", "20~30"), ("enderman", "100~150")]),
            ("critical_hit", "15~25"),
            ("apply_debuff", "10~18"),
            ("summon_boss", [("wither", "200~400")]),
        ],
    },
    "fisher": {
        "name": "Fisher", "emoji": "\U0001F3A3", "theme": "Fishing",
        "max": 100, "exp_up": 100, "random": "0",
        "stats": {"energy": 100, "health": 90, "food": 120, "strength": 20, "defense": 10, "wisdom": 30, "luck": 60, "agility": 10, "resilience": 20},
        "actions": [
            ("fish_caught", "4~8"),
            ("catch_entity_bucket", [("cod", "5"), ("salmon", "5"), ("pufferfish", "8"), ("tropical_fish", "12"), ("axolotl", "25"), ("tadpole", "8")]),
            ("spawn_axolotl_bucket", "15~25"),
        ],
    },
    "gatherer": {
        "name": "Gatherer", "emoji": "\U0001F9FA", "theme": "Foraging",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 200, "health": 100, "food": 150, "strength": 40, "defense": 20, "wisdom": 0, "luck": 10, "agility": 20, "resilience": 30},
        "actions": [
            ("strip_log", "2~3"),
            ("collect_honey", "5~10"),
            ("harvest_sweet_berries", "3~5"),
        ],
    },
    "guard": {
        "name": "Guard", "emoji": "\U0001F6E1️", "theme": "Raid defense & protection",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 130, "health": 200, "food": 150, "strength": 40, "defense": 50, "wisdom": 10, "luck": 10, "agility": 15, "resilience": 45},
        "actions": [
            ("trigger_raid", "20~40"),
            ("win_raid", "150~300"),
            ("use_totem", "50~100"),
            ("extinguish_fire", "3~6"),
        ],
    },
    "lumberjack": {
        "name": "Lumberjack", "emoji": "\U0001FA93", "theme": "Woodcutting",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 190, "health": 110, "food": 160, "strength": 50, "defense": 20, "wisdom": 5, "luck": 10, "agility": 20, "resilience": 30},
        "actions": [
            ("chop_tree", "2~4"),
            ("strip_log", "2~3"),
        ],
    },
    "mariner": {
        "name": "Mariner", "emoji": "⛵", "theme": "Seafaring & aquatic",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 170, "health": 100, "food": 150, "strength": 25, "defense": 15, "wisdom": 25, "luck": 30, "agility": 50, "resilience": 25},
        "actions": [
            ("swim_distance", "2~4"),
            ("ride_vehicle", "3~5"),
            ("catch_entity_bucket", [("cod", "5"), ("salmon", "5"), ("pufferfish", "8"), ("tropical_fish", "12"), ("axolotl", "25")]),
        ],
    },
    "merchant": {
        "name": "Merchant", "emoji": "\U0001F4B0", "theme": "Trade & economy",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 150, "health": 80, "food": 120, "strength": 10, "defense": 10, "wisdom": 45, "luck": 60, "agility": 15, "resilience": 10},
        "actions": [
            ("villager_trade", [("enchanted_book", "30"), ("experience_bottle", "12"), ("emerald", "4")]),
            ("cure_zombie_villager", "100~150"),
            ("trade_special_wandering", [("emerald", "8"), ("experience_bottle", "20"), ("enchanted_book", "40")]),
        ],
    },
    "miner": {
        "name": "Miner", "emoji": "⛏️", "theme": "Mining & cave hazards",
        "max": 100, "exp_up": 130, "random": "0",
        "stats": {"energy": 200, "health": 110, "food": 150, "strength": 45, "defense": 25, "wisdom": 5, "luck": 15, "agility": 15, "resilience": 35},
        "actions": [
            ("break_ore", [("coal_ore", "2"), ("iron_ore", "4"), ("gold_ore", "6"), ("diamond_ore", "20"), ("emerald_ore", "25"), ("ancient_debris", "50")]),
            ("survive_explosion", [("1-5", "10"), ("6-15", "30"), ("16-100", "60~100")]),
        ],
    },
    "supporter": {
        "name": "Supporter", "emoji": "\U0001F49A", "theme": "Team & community aid",
        "max": 100, "exp_up": 120, "random": "0",
        "stats": {"energy": 180, "health": 100, "food": 160, "strength": 10, "defense": 20, "wisdom": 50, "luck": 20, "agility": 20, "resilience": 30},
        "actions": [
            ("apply_buff", "15~25"),
            ("heal_target", "20"),
            ("ring_bell", "3~5"),
            ("cure_zombie_villager", "100~150"),
        ],
    },
    "tamer": {
        "name": "Tamer", "emoji": "\U0001F43E", "theme": "Animal handling",
        "max": 100, "exp_up": 100, "random": "0",
        "stats": {"energy": 120, "health": 100, "food": 120, "strength": 10, "defense": 20, "wisdom": 40, "luck": 20, "agility": 30, "resilience": 10},
        "actions": [
            ("tame_animal", "25~40"),
            ("breed_animal", "8~12"),
            ("leash_entity", "5~8"),
            ("feed_pet", "2~4"),
        ],
    },
    "tanker": {
        "name": "Tanker", "emoji": "\U0001FAA8", "theme": "Defense & mitigation",
        "max": 100, "exp_up": 100, "random": "100~120",
        "stats": {"energy": 100, "health": 250, "food": 120, "strength": 0, "defense": 50, "wisdom": 0, "luck": 0, "agility": 0, "resilience": 50},
        "actions": [
            ("receive_damage", [("1-10", "5~10"), ("11-50", "20~40"), ("51-100", "60~100")]),
            ("shield_block", "10~18"),
            ("dodge_action", "20"),
        ],
    },
}

ORDER = sorted(PROFESSIONS.keys())


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def head(title, desc, up, section):
    links = "\n".join(
        '  <link rel="stylesheet" href="%scss/%s">' % (up, c)
        for c in ("shared/main.css", "shared/layout.css", "shared/components.css",
                  "mcoriax/profession/profession.css"))
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        "  <meta charset=\"UTF-8\">\n"
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n"
        "  <title>%s</title>\n"
        "  <meta name=\"description\" content=\"%s\">\n"
        "%s\n"
        "  <script>window.SITE_ROOT = \"%s\";\n"
        "    window.PAGE_SCOPE = \"%s\"; window.PAGE_SECTION = \"%s\";</script>\n"
        "</head>\n<body>\n  <div id=\"site-header\"></div>\n"
        % (esc(title), esc(desc), links, up, SCOPE, section))


def foot(up):
    return ("\n  <div id=\"site-footer\"></div>\n"
            "  <script src=\"%sjs/site.js\" defer></script>\n"
            "</body>\n</html>\n" % up)


def stat_bars(stats):
    maxv = max(stats.values()) or 1
    rows = []
    for key in STAT_ORDER:
        val = stats[key]
        pct = round(val / maxv * 100)
        rows.append(
            '    <div class="stat-bar">\n'
            '      <div class="stat-bar__top"><span class="stat-bar__name">%s</span>'
            '<span class="stat-bar__val">%d</span></div>\n'
            '      <div class="stat-bar__track"><div class="stat-bar__fill" style="width:%d%%"></div></div>\n'
            '    </div>' % (key, val, pct))
    return '  <div class="stats-grid">\n' + "\n".join(rows) + "\n  </div>"


ACTION_TITLES = {a["key"]: a["title"] for a in exp_actions.ACTIONS}


def pretty_key(key):
    """Turns a profession-file key into words: ``coal_ore`` becomes ``Coal ore``
    and an amount range such as ``1-10`` becomes ``1 to 10``."""
    key = str(key)
    if re.fullmatch(r"\d+[-~]\d+", key):
        low, high = re.split(r"[-~]", key)
        return "%s to %s" % (low, high)
    words = key.replace("_", " ")
    return words[:1].upper() + words[1:]


def pretty_exp(value):
    """Turns an EXP value into words: ``60~100`` becomes ``60 to 100 EXP``."""
    value = str(value)
    if "~" in value:
        low, high = value.split("~", 1)
        return "%s to %s EXP" % (low, high)
    return "%s EXP" % value


def plain(fragment):
    """Removes inline code markup from a catalog sentence, naming another action
    by its title and anything else in plain words."""
    def word(match):
        inner = match.group(1)
        if inner in ACTION_TITLES:
            return "“%s”" % ACTION_TITLES[inner].lower()
        return inner.replace("_", " ")
    return re.sub(r"<code>(.*?)</code>", word, fragment)


def action_title(key):
    return ACTION_TITLES.get(key, pretty_key(key))


def action_rows(actions):
    rows = []
    for key, val in actions:
        trigger = TRIGGERS.get(key, "Perform this action")
        if isinstance(val, list):
            subs = "<br>".join(
                '<span class="sub-key">%s</span>: %s' % (esc(pretty_key(sk)), esc(pretty_exp(sv)))
                for sk, sv in val)
            rows.append(
                "        <tr><td><span class=\"action-key\">%s</span></td>"
                "<td>%s</td><td>%s</td></tr>" % (esc(action_title(key)), esc(trigger), subs))
        else:
            rows.append(
                "        <tr><td><span class=\"action-key\">%s</span></td>"
                "<td>%s</td><td class=\"exp-val\">%s</td></tr>"
                % (esc(action_title(key)), esc(trigger), esc(pretty_exp(val))))
    return "\n".join(rows)


def example_table(action, snippet):
    """Renders one catalog example as a plain-language table instead of the
    profession-file text it was written as."""
    lines = [l.split("#", 1)[0].rstrip() for l in snippet.split("\n")]
    lines = [l for l in lines if l.strip()]
    head_value = lines[0].split(":", 1)[1].strip()
    if head_value:
        return ('            <p class="example-flat">Every time: <strong>%s</strong></p>'
                % esc(pretty_exp(head_value)))
    column = action["keyed_by"]
    if column.startswith("the "):
        column = column[len("the "):]
    column = column[:1].upper() + column[1:]
    rows = []
    for line in lines[1:]:
        sub, value = line.strip().split(":", 1)
        rows.append("<tr><td>%s</td><td>%s</td></tr>"
                    % (esc(pretty_key(sub.strip().strip('"'))), esc(pretty_exp(value.strip()))))
    return ('            <div class="table-wrap"><table class="example-table">'
            "<thead><tr><th>%s</th><th>EXP</th></tr></thead><tbody>%s</tbody></table></div>"
            % (esc(column), "".join(rows)))


def action_accordions():
    """Renders the per-action EXP reference as grouped accordions, with every
    example shown as a plain table rather than profession-file text.

    :return: The HTML for the whole action reference.
    """
    out = []
    for group, actions in exp_actions.actions_by_group():
        out.append('      <h3>%s</h3>' % esc(group))
        out.append('      <div class="accordion">')
        for a in actions:
            out.append('        <details class="acc">'
                       '<summary>%s <span class="action-name">%s</span></summary>'
                       % (esc(a["title"]), esc(a["key"])))
            out.append('          <div class="acc__body">')
            out.append('            <p>%s</p>' % plain(a["desc"]))
            out.append('            <p>%s</p>' % esc(exp_actions.shape_note(a)))
            for caption, snippet in a["examples"]:
                out.append('            <p class="example-label">%s</p>' % esc(caption))
                out.append(example_table(a, snippet))
            out.append('          </div>')
            out.append('        </details>')
        out.append('      </div>')
    return "\n".join(out)


def detail_page(code, p):
    up = "../../../../../"
    total = p["exp_up"] * (p["max"] - 1)
    random_note = ("randomly distributed across the six primary attributes"
                   if p["random"] != "0" else "none for this profession")
    body = []
    body.append('  <main class="container narrow">')
    body.append('    <nav class="breadcrumbs" aria-label="Breadcrumb">')
    body.append('      <a href="../../../">Home</a><span class="sep">/</span>'
                '<a href="../">Example professions</a><span class="sep">/</span>'
                '<span>%s</span>' % esc(p["name"]))
    body.append('    </nav>')
    body.append('    <div class="hero prof-hero">')
    body.append('      <div class="prof-hero__emoji" aria-hidden="true">%s</div>' % p["emoji"])
    body.append('      <div>')
    body.append('        <span class="eyebrow">Profession</span>')
    body.append('        <h1>%s</h1>' % esc(p["name"]))
    body.append('        <p class="lead">Theme: <strong>%s</strong>.</p>' % esc(p["theme"]))
    body.append('      </div>')
    body.append('    </div>')

    # Facts
    body.append('    <section class="section">')
    body.append('      <div class="facts">')
    body.append('        <div class="fact"><div class="fact__label">Max level</div>'
                '<div class="fact__value">%d</div></div>' % p["max"])
    body.append('        <div class="fact"><div class="fact__label">EXP per level</div>'
                '<div class="fact__value">%s</div>'
                '<div class="fact__sub">to advance one level</div></div>' % f'{p["exp_up"]:,}')
    body.append('        <div class="fact"><div class="fact__label">EXP to max</div>'
                '<div class="fact__value">%s</div>'
                '<div class="fact__sub">%s &times; %d levels</div></div>'
                % (f'{total:,}', f'{p["exp_up"]:,}', p["max"] - 1))
    body.append('        <div class="fact"><div class="fact__label">Bonus points</div>'
                '<div class="fact__value">%s</div>'
                '<div class="fact__sub">%s</div></div>'
                % (esc(p["random"]), esc(random_note)))
    body.append('      </div>')
    body.append('    </section>')

    # How to level up
    body.append('    <section class="section">')
    body.append('      <h2>How to level up</h2>')
    body.append('      <p>Every level takes <strong>%s EXP</strong>, and the class '
                'caps at <strong>level %d</strong>. Earn experience by performing the '
                'actions below, each set in this profession. Where the EXP is '
                'a range, such as 60 to 100, a random amount in that range is awarded '
                'each time. Where an action lists ranges of its own, such as 1 to 5, the '
                'reward depends on the amount involved, for example the damage dealt or '
                'survived.</p>'
                % (f'{p["exp_up"]:,}', p["max"]))
    body.append('      <div class="table-wrap">')
    body.append('        <table>')
    body.append('          <thead><tr><th>Action</th><th>How it triggers</th><th>EXP</th></tr></thead>')
    body.append('          <tbody>')
    body.append(action_rows(p["actions"]))
    body.append('          </tbody>')
    body.append('        </table>')
    body.append('      </div>')
    body.append('      <div class="callout callout--info"><span class="callout__icon" aria-hidden="true">\U0001F4A1</span>'
                '<div class="callout__body"><p>These are the values of the %s profession that '
                'MCIdentityProfessionExamples brings. Server owners can change them or '
                'add entirely new professions — see <a href="../../../profession/#custom">Professions &amp; EXP</a>.</p></div></div>'
                % esc(p["name"]))
    body.append('    </section>')

    # Starting stats
    body.append('    <section class="section">')
    body.append('      <h2>Starting stats</h2>')
    body.append('      <p>These are the values of the %s profession. Stats belong to the player, not to '
                'the profession, so wearing it does not change yours. You raise them with stat '
                'points, and get 100 for every level.</p>' % esc(p["name"]))
    body.append(stat_bars(p["stats"]))
    body.append('      <p class="fact__sub">Health regenerates automatically by 1% of '
                'maximum health every 5 seconds. Food governs the hunger bar only.</p>')
    body.append('    </section>')
    body.append('  </main>')

    return (head("%s — Profession — MCIdentityProfessions" % p["name"],
                 "Max level, starting stats, and how to level up the %s profession in MCIdentityProfessions."
                 % p["name"], up, "mcidentity-professions")
            + "\n".join(body) + foot(up))


def core_page():
    up = "../../../"
    body = []
    body.append('  <main class="container">')
    body.append('    <nav class="breadcrumbs" aria-label="Breadcrumb">')
    body.append('      <a href="../">MCIdentityProfessions</a><span class="sep">/</span><span>Professions</span>')
    body.append('    </nav>')
    body.append('    <span class="eyebrow">Classes &amp; leveling</span>')
    body.append('    <h1>Professions &amp; EXP</h1>')
    body.append('    <p class="lead">A player wears one profession at a time, and each profession keeps '
                'its own level and EXP. MCIdentityProfessions holds the system. The professions themselves come '
                'from the settings: yours, or those of an add-on.</p>')
    body.append('    <section class="section panel" id="get">')
    body.append('      <h2>Where professions come from</h2>')
    body.append('      <ul>'
                '<li><strong>Ready-made.</strong> <a href="../extension/mcidentity-profession-examples/">'
                'MCIdentityProfessionExamples</a> brings %d professions, such as miner, farmer and archer.</li>'
                '<li><strong>Your own.</strong> Tell the AI with <code>/profession chat</code>, or save it with <code>/mclibs settings set MCIdentityProfessions</code> as one of the <code>professions</code>. The '
                '<a href="../skill/profession-configure/">profession-configure</a> skill has examples of everything a profession can do.</li>'
                '<li><strong>From a jar.</strong> A plugin can bring professions, effects and EXP actions of its own. '
                'See the <a href="../skills/">skills</a>.</li>'
                '<li><strong>Both.</strong> When two professions use the same unique name, the one in the settings of '
                'MCIdentityProfessions wins.</li>'
                '</ul>' % len(ORDER))
    body.append('      <p>The base Player profession always exists and needs no setting. Since version 8.0.0 '
                'professions are in the database, and the files of older versions are not read. Save your own '
                'professions as settings before you update.</p>')
    body.append('    </section>')

    # How EXP works (custom-exp.md intro)
    body.append('    <section class="section panel" id="custom">')
    body.append('      <h2>How profession EXP works</h2>')
    body.append('      <p>Every profession is one block in the settings, which are in a database that all '
                'servers of a network can share. Server owners can change how any profession levels, or '
                'add a new one. A change counts after a restart.</p>')
    body.append('      <h3>What a profession sets</h3>')
    body.append('      <ul>'
                '<li><strong>A unique name</strong>, written in lower case, that identifies the profession.</li>'
                '<li><strong>A display name</strong> that players see.</li>'
                '<li><strong>The maximum level</strong> and <strong>the EXP needed per level</strong>.</li>'
                '<li><strong>Starting stats</strong> for all nine attributes. Stats belong to the player, not to the profession, so MCIdentityProfessions does not apply these when the profession is worn. Other plugins can read them.</li>'
                '<li><strong>Bonus points</strong>, which other plugins can read in the same way.</li>'
                '<li><strong>Skins</strong>, the first of which is the head shown in the profession list.</li>'
                '<li><strong>EXP rules</strong>: which of the actions below earn experience, and how much.</li>'
                '<li><strong>Effects</strong>: names of effects that other plugins add, which run while the profession is worn.</li>'
                '</ul>')
    body.append('      <div class="callout"><span class="callout__icon" aria-hidden="true">ℹ️</span>'
                '<div class="callout__body"><p>Keep the unique name of a profession that players already '
                'wear. Their level and EXP are stored under it.</p></div></div>')
    body.append('    </section>')

    # Per-action EXP reference
    body.append('    <section class="section" id="actions">')
    body.append('      <h2>EXP gain actions</h2>')
    body.append('      <p>These are the actions a profession can reward. Open one to see what '
                'triggers it, how its reward can vary, and worked examples. A reward is either '
                'a fixed amount, such as 10 EXP, or a range, such as 10 to 20 EXP, which awards '
                'a fresh random amount between the two every time. The small name beside each '
                'title is the name the action goes by in the settings. All '
                '<strong>%d actions</strong> are listed.</p>'
                % len(exp_actions.ACTIONS))
    body.append(action_accordions())
    body.append('    </section>')

    body.append('  </main>')
    return (head("Professions & EXP — MCIdentityProfessions",
                 "How professions work, where they come from, and worked examples for every one "
                 "of the %d EXP gain actions." % len(exp_actions.ACTIONS),
                 up, "mcidentity-professions")
            + "\n".join(body) + foot(up))


def addon_page():
    up = "../../../../"
    cards = []
    rows = []
    for code in ORDER:
        p = PROFESSIONS[code]
        cards.append(
            '      <a class="prof-card" href="%s/">\n'
            '        <span class="prof-card__emoji" aria-hidden="true">%s</span>\n'
            '        <span><span class="prof-card__name">%s</span><br>'
            '<span class="prof-card__theme">%s</span></span>\n'
            '      </a>' % (code, p["emoji"], esc(p["name"]), esc(p["theme"])))
        acts = ", ".join(action_title(k) for k, _ in p["actions"][:3])
        rows.append(
            '            <tr><td><a href="%s/">%s</a></td><td>%s</td>'
            '<td>%d</td><td>%s</td><td>%s</td></tr>'
            % (code, esc(p["name"]), esc(p["theme"]), p["max"],
               f'{p["exp_up"]:,}', esc(acts)))

    body = []
    body.append('  <main class="container">')
    body.append('    <nav class="breadcrumbs" aria-label="Breadcrumb">')
    body.append('      <a href="../../">MCIdentityProfessions</a><span class="sep">/</span><span>Example professions</span>')
    body.append('    </nav>')
    body.append('    <section class="hero">')
    body.append('      <span class="eyebrow">Add-on plugin &middot; MCIdentityProfessionExamples</span>')
    body.append('      <h1>%d professions, ready to wear.</h1>' % len(ORDER))
    body.append('      <p class="lead"><strong>MCIdentityProfessionExamples</strong> gives '
                '<a href="../../">MCIdentityProfessions</a> %d professions, each with its own max level, '
                'EXP rules and starting stats. Use them as they are, change them, or copy one as the start of '
                'your own.</p>' % len(ORDER))
    body.append('      <div class="btn-row" style="margin-top:1.3rem">')
    body.append('        <a class="btn btn--primary" href="https://github.com/MCOriax/mcidentity-profession-examples/releases" target="_blank" rel="noopener">Download</a>')
    body.append('        <a class="btn" href="https://github.com/MCOriax/mcidentity-profession-examples" target="_blank" rel="noopener">Source on GitHub</a>')
    body.append('        <a class="btn" href="skills/">Skills</a>')
    body.append('        <a class="btn" href="logs/">Change log</a>')
    body.append('        <a class="btn" href="LICENSE/">License</a>')
    body.append('      </div>')
    body.append('      <div class="btn-row" style="margin-top:1rem">')
    body.append('        <span class="badge badge--accent">v%s</span>' % VERSION)
    body.append('        <span class="badge badge--ok">SpigotMC</span>')
    body.append('        <span class="badge badge--ok">PaperMC</span>')
    body.append('        <span class="badge badge--ok">Folia</span>')
    body.append('        <span class="badge">Requires MCLibs 0.14.0+, MCIdentity 9.0.0+ and MCIdentityProfessions 0.1.0+</span>')
    body.append('      </div>')
    body.append('    </section>')
    body.append('    <section class="section">')
    body.append('      <h2>The professions</h2>')
    body.append('      <p>Pick one to see exactly how it levels up.</p>')
    body.append('    <div class="prof-grid">')
    body.append("\n".join(cards))
    body.append('    </div>')
    body.append('    </section>')
    body.append('    <section class="panel" id="ask-the-ai">')
    body.append('      <h2 class="section-title">Ask the AI</h2>')
    body.append('      <p><code>/mcidentityprofessionexamples ask &lt;text&gt;</code> asks the AI one question, and <code>/mcidentityprofessionexamples chat</code> starts a conversation that you end with <code>exit</code>. Both need <a href="../../../../mcpaimon/mcagents/">MCAgents</a> and <a href="../../../../mcpaimon/mcagents-chat/">MCAgentsChat</a>. The AI can change the professions of the add-on for operators.</p>')
    body.append('    </section>')
    body.append("""    <section class="panel" id="log">
      <h2 class="section-title">Event and audit log</h2>
      <p>MCIdentityProfessionExamples writes what happens to the <a href="../../../../mcengine/mclibs/#logs">log of MCLibs</a>. <code>/mcidentityprofessionexamples log events</code> shows it, and <code>/mcidentityprofessionexamples log audit</code> shows who changed what. Both need <code>mcoriax.mcidentityprofessionexamples.command.log</code>, which operators have. Commands, menus, AI tools, settings and warnings are recorded in every plugin. These entries are only in MCIdentityProfessionExamples:</p>
      <ul>
        <li><code>professions.registered</code> (event): How many professions the add-on handed to MCIdentityProfessions at the start.</li>
      </ul>
    </section>
""")
    body.append('    <section class="section panel" id="install">')
    body.append('      <h2>Install</h2>')
    body.append('      <ol>'
                '<li>Put <a href="../../../../mcengine/mclibs/">MCLibs</a> 0.14.0 or newer, <a href="../../../mcidentity/installation/">MCIdentity</a> '
                '9.0.0 or newer, <a href="../../">MCIdentityProfessions</a> 0.1.0 or newer and this jar in the plugins folder of your server.</li>'
                '<li>Restart the server. The profession list of MCIdentityProfessions now shows all of them.</li>'
                '</ol>')
    body.append('    </section>')
    body.append('    <section class="section panel" id="change">')
    body.append('      <h2>Change them</h2>')
    body.append('      <p>The professions are settings of the add-on, in the database of <a href="../../../../mcengine/mclibs/#settings">'
                'MCLibs</a>. An update never overwrites what you changed. Restart the server after a change.</p>')
    body.append('      <ul>'
                '<li><strong>With the AI:</strong> tell it what to change with <code>/mcidentityprofessionexamples chat</code>.</li>'
                '<li><strong>Change one:</strong> <code>/mclibs settings set MCIdentityProfessionExamples professions.miner.level.max 60</code>.</li>'
                '<li><strong>Remove one:</strong> <code>/mclibs settings remove MCIdentityProfessionExamples professions.miner</code>.</li>'
                '<li><strong>Get it back as it was:</strong> <code>/mclibs settings reset MCIdentityProfessionExamples professions.miner</code>.</li>'
                '<li><strong>Add your own:</strong> save it in the settings of MCIdentityProfessions. It also replaces an example with the same '
                'unique name.</li>'
                '</ul>')
    body.append('      <p>What a profession can hold is on <a href="../../profession/#custom">Professions &amp; EXP</a>.</p>')
    body.append('    </section>')
    body.append('    <section class="section panel" id="version">')
    body.append('      <h2>Check for a newer version</h2>')
    body.append('      <p>Operators see whether a newer version of the add-on exists with '
                '<code>/professionexamples version check</code>. It needs '
                '<code>mcoriax.mcidentityprofessionexamples.command.version</code>. The add-on makes the same '
                'check once after every server start and writes the result to the server log.</p>')
    body.append('    </section>')
    body.append('    <section class="section panel" id="upgrade">')
    body.append('      <h2>Coming from an older version</h2>')
    body.append('      <p>Profession files are not read any more, neither the ones of this add-on nor the ones in the '
                'folder of MCIdentity. Make your changes again as settings. Players keep their level and EXP.</p>')
    body.append('    </section>')
    body.append('    <section class="section">')
    body.append('      <h2>All professions compared</h2>')
    body.append('      <div class="table-wrap"><table>')
    body.append('        <thead><tr><th>Profession</th><th>Theme</th><th>Max level</th>'
                '<th>EXP / level</th><th>Highlighted actions</th></tr></thead>')
    body.append('        <tbody>')
    body.append("\n".join(rows))
    body.append('        </tbody>')
    body.append('      </table></div>')
    body.append('    </section>')
    body.append('  </main>')
    return (head("MCIdentityProfessionExamples — Ready-made professions",
                 "MCIdentityProfessionExamples is an add-on that gives MCIdentityProfessions %d ready-made professions."
                 % len(ORDER), up, "mcidentity-professions")
            + "\n".join(body) + foot(up))


def moved_page(path):
    """A redirect from an address in the core plugin to a page below docs/."""
    up = "../" * (4 if path.endswith("/profession/") else 5)
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <title>Moved</title>\n'
            '  <meta name="robots" content="noindex">\n'
            '  <link rel="canonical" href="https://mcengine.github.io/%s">\n'
            '  <meta http-equiv="refresh" content="0; url=%s%s">\n</head>\n<body>\n'
            '  <p>This page moved to <a href="%s%s">https://mcengine.github.io/%s</a>.</p>\n'
            '</body>\n</html>\n' % (path, up, path, up, path, path))


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", os.path.relpath(path, ORG))


def main():
    write(os.path.join(CORE, "index.html"), core_page())
    write(os.path.join(ADDON, "index.html"), addon_page())
    write(os.path.join(OLD, "profession", "index.html"), moved_page("mcoriax/mcidentity-professions/profession/"))
    for code in ORDER:
        write(os.path.join(ADDON, code, "index.html"), detail_page(code, PROFESSIONS[code]))
        write(os.path.join(OLD, "profession", code, "index.html"),
              moved_page("mcoriax/mcidentity-professions/extension/mcidentity-profession-examples/%s/" % code))
    print("Generated %d profession pages + 2 index pages." % len(ORDER))


if __name__ == "__main__":
    main()
