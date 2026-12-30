"""Static and abstract state-machine tests, not a Victoria 3 engine emulator."""
from pathlib import Path
import datetime as dt
import json
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "mod"
NS = "epoch_gbr"
TOKEN = re.compile(r'\s+|#[^\n]*|"(?:\\.|[^"\\])*"|\?=|>=|<=|!=|[{}=<>]|[^\s{}=<>?#"]+')

def tokens(text):
    out = []
    at = 0
    while at < len(text):
        match = TOKEN.match(text, at)
        if not match:
            raise ValueError(f"Unrecognised token at offset {at}")
        token = match.group()
        at = match.end()
        if not token.isspace() and not token.startswith("#"):
            out.append(token)
    return out

def parse(path):
    data = tokens(path.read_text(encoding="utf-8-sig"))
    at = 0
    ops = {"=", "?=", "<", ">", "<=", ">=", "!="}
    def block(nested=False):
        nonlocal at
        result = []
        while at < len(data):
            key = data[at]
            at += 1
            if key == "}":
                if not nested:
                    raise ValueError("Unexpected closing brace")
                return result
            if key in ops or key == "{":
                raise ValueError(f"Unexpected token {key}")
            if at < len(data) and data[at] in ops:
                op = data[at]
                at += 1
                if at == len(data):
                    raise ValueError("Missing value")
                value = data[at]
                at += 1
                if value == "{":
                    value = block(True)
                elif value in ops or value == "}":
                    raise ValueError("Unexpected value "+value)
                result.append((key, op, value))
            else:
                result.append((key, None, None))
        if nested:
            raise ValueError("Unclosed block")
        return result
    return block()

def values(block, key):
    return [value for k, _, value in block if k == key]

def one(block, key):
    v = values(block,key)
    assert len(v) == 1, (key, v)
    return v[0]

def game_date(s):
    return dt.date(*map(int,s.split(".")))

def passes(trigger, country, player, when, flags):
    # Deliberately supports only THIS candidate's documented predicate subset.
    # A failing unknown operator must not silently simulate a false success.
    for key,op,value in trigger:
        if key == "c:GBR" and op == "?=" and value == "root":
            ok = country == "GBR"
        elif key == "is_player" and op == "=" and value == "yes":
            ok = player
        elif key == "game_date" and op in (">=", "<"):
            ok = when >= game_date(value) if op == ">=" else when < game_date(value)
        elif key == "has_variable" and op == "=":
            ok = value in flags
        elif key == "NOT" and op == "=":
            ok = not passes(value,country,player,when,flags)
        elif key == "OR" and op == "=":
            ok = any(passes([clause],country,player,when,flags) for clause in value)
        else:
            raise AssertionError(f"Not in verified subset: {key} {op} {value}")
        if not ok:
            return False
    return True

def apply_effects(block,flags):
    for key,op,value in block:
        assert op == "="
        if key == "set_variable":
            assert value.startswith(NS+"_"), value
            flags.add(value)
        elif key == "hidden_effect":
            apply_effects(value,flags)
        elif key in ("name", "default_option", "custom_tooltip"):
            pass
        else:
            raise AssertionError(f"Unapproved effect: {key}")

class PrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = parse(MOD/"events/epoch_gbr_events.txt")
        cls.events = {k:v for k,o,v in cls.source if k.startswith(NS+".")}
        cls.pulses = parse(MOD/"common/on_actions/epoch_gbr_pulse.txt")
        cls.pulse = one(cls.pulses,"epoch_gbr_history_pulse")
        cls.ids = [k for k,o,v in one(cls.pulse,"events") if o is None]
    def available(self,date,flags,country="GBR",player=True):
        args = (country,player,game_date(date),flags)
        if not passes(one(self.pulse,"trigger"),*args):
            return []
        return [k for k in self.ids if passes(one(self.events[k],"trigger"),*args)]
    def fire(self,event,choice,flags):
        event = self.events[event]
        apply_effects(one(event,"immediate"),flags)
        apply_effects(values(event,"option")[choice],flags)
    def test_jomini_source_encoding(self):
        # The game reads script .txt and localization .yml as UTF-8 with BOM.
        # Parsing with utf-8-sig alone would silently accept a missing BOM.
        for path in sorted(MOD.rglob("*")):
            if path.suffix not in (".txt", ".yml") or not path.is_file():
                continue
            raw=path.read_bytes()
            with self.subTest(path=str(path.relative_to(MOD))):
                self.assertTrue(raw.startswith(b"\xef\xbb\xbf"), str(path))
                decoded=raw.decode("utf-8-sig")
                self.assertFalse(decoded.startswith("\ufeff"), "duplicate BOM")
        # Keep launcher metadata as ordinary UTF-8 JSON, not a game script.
        self.assertFalse((MOD/".metadata/metadata.json").read_bytes().startswith(b"\xef\xbb\xbf"))
    def test_thumbnail_metadata_and_dimensions(self):
        m=json.loads((MOD/".metadata/metadata.json").read_text())
        self.assertEqual(m["picture"],"thumbnail.png")
        for path,size in ((MOD/m["picture"],(512,512)),(MOD/".metadata/thumbnail.png",(600,333))):
            data=path.read_bytes()
            self.assertEqual(data[:8],b"\x89PNG\r\n\x1a\n")
            self.assertEqual(data[12:16],b"IHDR")
            self.assertEqual(struct.unpack(">II",data[16:24]),size)
            self.assertLess(len(data),1024*1024)
            self.assertTrue(data.endswith(b"IEND\xaeB`\x82"))
    def test_metadata_and_package_scope(self):
        metadata = json.loads((MOD/".metadata/metadata.json").read_text())
        self.assertEqual(metadata["game_id"],"victoria3")
        self.assertEqual(metadata["supported_game_version"],"1.15.3")
        self.assertEqual(metadata["version"],"0.1.0-alpha.4")
        self.assertEqual(set(str(p.relative_to(MOD)) for p in MOD.rglob("*") if p.is_file()),{
            ".metadata/metadata.json", ".metadata/thumbnail.png", "thumbnail.png","events/epoch_gbr_events.txt",
            "common/on_actions/epoch_gbr_pulse.txt", "common/journal_entries/epoch_gbr_journal.txt",
            "localization/english/epoch_gbr_journal_l_english.yml",
            "localization/simp_chinese/epoch_gbr_journal_l_simp_chinese.yml",
            "localization/english/epoch_gbr_l_english.yml",
            "localization/simp_chinese/epoch_gbr_l_simp_chinese.yml",
            "common/character_roles/epoch_person_focus.txt",
            "common/character_interactions/epoch_person_interactions.txt",
            "common/scripted_triggers/epoch_person_triggers.txt",
            "common/scripted_effects/epoch_person_effects.txt",
            "common/on_actions/epoch_person_lifecycle.txt",
            "events/epoch_person_events.txt",
            "localization/english/epoch_person_l_english.yml",
            "localization/simp_chinese/epoch_person_l_simp_chinese.yml"
        })
    def test_events_and_localization(self):
        self.assertEqual(one(self.source,"namespace"),NS)
        self.assertEqual(len(self.events),5)
        self.assertEqual(len(self.source),6)
        self.assertEqual(set(self.ids),set(self.events))
        self.assertEqual(len(self.ids),5)
        vanilla=one(self.pulses,"on_monthly_pulse_country")
        self.assertEqual(vanilla,[("on_actions","=",[("epoch_gbr_history_pulse",None,None),("epoch_person_maintenance",None,None)])])
        keys=set()
        for event in self.events.values():
            self.assertEqual(one(event,"type"),"country_event")
            self.assertEqual(one(event,"fire_only_once"),"yes")
            self.assertEqual(one(event,"placement"),"root")
            self.assertEqual(set(k for k,_,_ in event),{
                "type","placement","title","desc","flavor","duration","fire_only_once","trigger","immediate","option"})
            for field in ("title","desc","flavor"):
                keys.add(one(event,field))
            self.assertEqual(sum(values(o,"default_option")==["yes"] for o in values(event,"option")),1)
            for option in values(event,"option"):
                keys.update([one(option,"name"),one(option,"custom_tooltip")])
                apply_effects(option,set())
            apply_effects(one(event,"immediate"),set())
        for lang in ("english","simp_chinese"):
            file=MOD/f"localization/{lang}/epoch_gbr_l_{lang}.yml"
            raw=file.read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))
            lines=raw.decode("utf-8-sig").splitlines()
            self.assertEqual(lines[0],"l_"+lang+":")
            found={}
            for line in lines[1:]:
                m=re.fullmatch(r' ([a-zA-Z0-9_.]+):0 (".*")',line)
                self.assertIsNotNone(m,line)
                k,v=m.groups()
                self.assertNotIn(k,found)
                found[k]=json.loads(v)
                self.assertTrue(found[k])
            self.assertEqual(keys,set(found))
    def journal(self):
        source = parse(MOD/"common/journal_entries/epoch_gbr_journal.txt")
        return one(source,"je_epoch_gbr_crown_and_cabinet")
    def journal_active_candidate(self,date,flags,country="GBR",player=True):
        j=self.journal()
        args=(country,player,game_date(date),flags)
        return all(passes(one(j,k),*args) for k in ("is_shown_when_inactive","possible"))
    def journal_status(self,date,flags):
        block=one(one(self.journal(),"status_desc"),"first_valid")
        for key,op,value in block:
            if key=="desc": return value
            assert key=="triggered_desc"
            if passes(one(value,"trigger"),"GBR",True,game_date(date),flags):
                return one(value,"desc")
        self.fail("No fallback")
    def journal_outcome(self,date,flags):
        for outcome in values(self.journal(),"outcome"):
            if passes(one(outcome,"trigger"),"GBR",True,game_date(date),flags):
                return one(outcome,"conclusion_desc")
        return None
    def test_journal_engine_required_fields(self):
        # Runtime log of 1.15.3 found both fields missing, even though a
        # previous version's published schema marked group as optional.
        j = self.journal()
        self.assertEqual(one(j, "group"), "je_group_historical_content")
        self.assertEqual(one(j, "activation_description"), [("always", "=", "yes")])
        # Activation description is a presentation trigger, not a new
        # gameplay condition/effect. Separate actual eligibility remains.
        self.assertTrue(self.journal_active_candidate("1836.1.1", set()))
        self.assertFalse(self.journal_active_candidate("1836.1.1", set(), "FRA"))
        self.assertFalse(self.journal_active_candidate("1836.1.1", set(), "GBR", False))
    def test_journal_contract_and_localisation(self):
        j=self.journal()
        self.assertEqual(one(j,"context"),"country")
        self.assertEqual(one(j,"can_deactivate"),"yes")
        self.assertEqual(one(j,"transferable"),"no")
        self.assertEqual(one(j,"can_revolution_inherit"),"no")
        self.assertEqual(set(k for k,_,_ in j),{"group","context","activation_description","is_shown_when_inactive","possible","can_deactivate","transferable","can_revolution_inherit","reason","status_desc","outcome"})
        keys={"je_epoch_gbr_crown_and_cabinet",one(j,"reason")}
        for key,_,value in one(one(j,"status_desc"),"first_valid"):
            keys.add(value if key=="desc" else one(value,"desc"))
        outcomes=values(j,"outcome")
        self.assertEqual(len(outcomes),2)
        for o in outcomes:
            self.assertEqual(one(o,"effect"),[]) # reading only; no state writes or extra event
            self.assertEqual(set(k for k,_,_ in o),{"header","effect_header","conclusion_desc","color","trigger","effect"})
            keys.update(one(o,k) for k in ("header","effect_header","conclusion_desc"))
        for lang in ("english","simp_chinese"):
            raw=(MOD/f"localization/{lang}/epoch_gbr_journal_l_{lang}.yml").read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))
            lines=raw.decode("utf-8-sig").splitlines()
            self.assertEqual(lines[0],"l_"+lang+":")
            found={}
            for line in lines[1:]:
                m=re.fullmatch(r' ([a-zA-Z0-9_.]+):0 (".*")',line)
                self.assertIsNotNone(m,line)
                k,v=m.groups();self.assertNotIn(k,found);found[k]=json.loads(v)
                self.assertTrue(found[k])
            self.assertEqual(keys,set(found))
    def test_journal_four_paths_matches_actual_event_flags(self):
        for first in (0,1):
            for second in (0,1):
                flags=set()
                self.assertTrue(self.journal_active_candidate("1836.1.1",flags))
                self.assertEqual(self.journal_status("1836.1.1",flags),"je_epoch_gbr_status_pending")
                self.apply_immediate("epoch_gbr.1",flags)
                self.assertEqual(self.journal_status("1836.2.1",flags),"je_epoch_gbr_status_intro_open")
                self.apply_choice("epoch_gbr.1",first,flags)
                self.assertEqual(self.journal_status("1836.2.1",flags),["je_epoch_gbr_status_cabinet","je_epoch_gbr_status_crown"][first])
                accession=f"epoch_gbr.{2+first}"
                self.apply_immediate(accession,flags)
                self.assertEqual(self.journal_status("1837.6.20",flags),"je_epoch_gbr_status_accession_open")
                self.apply_choice(accession,second,flags)
                self.assertEqual(self.journal_status("1837.6.20",flags),["je_epoch_gbr_status_archive","je_epoch_gbr_status_record"][second])
                self.assertTrue(self.journal_active_candidate("1838.6.28",flags))
                self.assertIsNone(self.journal_outcome("1838.6.28",flags))
                final=f"epoch_gbr.{4+second}"
                self.apply_immediate(final,flags)
                self.assertEqual(self.journal_status("1838.6.28",flags),"je_epoch_gbr_status_final_open")
                self.apply_choice(final,0,flags)
                self.assertEqual(self.journal_outcome("1838.6.28",flags),"je_epoch_gbr_completed")
                self.assertFalse(self.journal_active_candidate("1838.6.28",flags))
                self.assertEqual(self.journal_outcome("1839.1.1",flags),"je_epoch_gbr_completed")
    def apply_immediate(self,id,flags):
        apply_effects(one(self.events[id],"immediate"),flags)
    def apply_choice(self,id,index,flags):
        apply_effects(values(self.events[id],"option")[index],flags)
    def test_journal_identity_windows_and_expiry(self):
        empty=set()
        for country,player in (("FRA",True),("GBR",False)):
            self.assertFalse(self.journal_active_candidate("1836.1.1",empty,country,player))
        for date in ("1835.12.31","1837.6.20","1839.1.1"):
            self.assertFalse(self.journal_active_candidate(date,empty))
        self.assertIsNone(self.journal_outcome("1838.12.31",empty))
        self.assertEqual(self.journal_outcome("1839.1.1",empty),"je_epoch_gbr_expired")
        # Existing partial Alpha.1 flags may inform a candidate journal, but
        # actual cross-version save compatibility is unverified.
        self.assertTrue(self.journal_active_candidate("1838.1.1",{"epoch_gbr_intro_seen"}))
        self.assertFalse(self.journal_active_candidate("1838.1.1",{"epoch_gbr_intro_seen","epoch_gbr_chapter_complete"}))

    def test_all_four_reading_paths_and_reload(self):
        for first in (0,1):
            for second in (0,1):
                flags=set()
                self.assertEqual(self.available("1835.12.31",flags),[])
                self.assertEqual(self.available("1836.2.1",flags),["epoch_gbr.1"])
                self.fire("epoch_gbr.1",first,flags)
                self.assertEqual(self.available("1836.3.1",flags),[])
                self.assertEqual(self.available("1837.6.19",flags),[])
                accession=f"epoch_gbr.{2+first}"
                self.assertEqual(self.available("1837.6.20",flags),[accession])
                self.fire(accession,second,flags)
                # Simulate preservation of flags across a reload; does NOT
                # certify that Victoria 3's save serialisation does this.
                flags=set(json.loads(json.dumps(sorted(flags))))
                self.assertEqual(self.available("1837.7.1",flags),[])
                self.assertEqual(self.available("1838.6.27",flags),[])
                end=f"epoch_gbr.{4+second}"
                self.assertEqual(self.available("1838.6.28",flags),[end])
                self.fire(end,0,flags)
                self.assertEqual(self.available("1838.8.1",flags),[])
                self.assertIn("epoch_gbr_chapter_complete",flags)
                self.assertEqual(len([v for v in flags if v.startswith("epoch_gbr_path_")]),1)
                self.assertEqual(self.available("1839.1.1",flags),[])
    def test_no_wrong_country_ai_late_or_unresolved(self):
        for date in ("1836.2.1","1837.7.1","1838.7.1"):
            for country,player in (("FRA",True),("GBR",False)):
                self.assertEqual(self.available(date,set(),country,player),[])
        self.assertEqual(self.available("1840.1.1",set()),[])
        self.assertEqual(self.available("1837.7.1",{"epoch_gbr_intro_seen"}),[])
        self.assertEqual(self.available("1838.7.1",{"epoch_gbr_accession_seen"}),[])
        # If stale/inconsistent flags both exist, the first branch wins;
        # the shared seen guard prevents both dossier variants being offered.
        self.assertEqual(self.available("1837.7.1",{"epoch_gbr_path_cabinet","epoch_gbr_path_crown"}),["epoch_gbr.2"])
        self.assertEqual(self.available("1838.7.1",{"epoch_gbr_accession_seen","epoch_gbr_archive_requested","epoch_gbr_record_only"}),["epoch_gbr.4"])

if __name__=="__main__":
    unittest.main(verbosity=2)
