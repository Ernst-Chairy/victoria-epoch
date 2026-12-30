"""Execute the candidate's narrow character/office state contract in an abstract model.
Not a Jomini parser or game engine. Unknown expressions/effects fail closed.
"""
from dataclasses import dataclass, field
import json
import re
import unittest
from test_prototype import MOD, parse, one, values

MARKER = "character_role_epoch_person_focus"
FOCUS = "epoch_person_focus"
BASE = "epoch_person_"
TRIGGERS = dict((k,v) for k,_,v in parse(MOD/"common/scripted_triggers/epoch_person_triggers.txt"))
EFFECTS = dict((k,v) for k,_,v in parse(MOD/"common/scripted_effects/epoch_person_effects.txt"))
ACTIONS = dict((k,v) for k,_,v in parse(MOD/"common/character_interactions/epoch_person_interactions.txt"))
LIFECYCLE = dict((k,v) for k,_,v in parse(MOD/"common/on_actions/epoch_person_lifecycle.txt"))
EVENTS = dict((k,v) for k,_,v in parse(MOD/"events/epoch_person_events.txt") if k.startswith("epoch_person."))
@dataclass(eq=False)
class Country:
    tag: str = "GBR"
    player: bool = True
    variables: dict = field(default_factory=dict)
@dataclass(eq=False)
class Group:
    in_government: bool = False
@dataclass(eq=False)
class Person:
    name: str
    owner: Country
    historical: bool = True
    alive: bool = True
    exile: bool = False
    void: bool = False
    sovereign: bool = False
    leader: bool = False
    interest_group: Group | None = None
    roles: set = field(default_factory=lambda: {"vanilla_role"})
    variables: dict = field(default_factory=dict)
@dataclass
class Context:
    current: object
    root: object
    actor: object
    prev: object = None
    scopes: dict = field(default_factory=dict)
    notifications: list = field(default_factory=list)
    def move(self, target):
        return Context(target,self.root,self.actor,self.current,self.scopes,self.notifications)

def resolve(key, c):
    if key=="owner": return getattr(c.current,"owner",None)
    if key=="interest_group": return getattr(c.current,"interest_group",None)
    if key=="scope:actor": return c.actor
    if key.startswith("scope:"): return c.scopes.get(key.split(":",1)[1])
    if key.startswith("var:"): return getattr(c.current,"variables",{}).get(key.split(":",1)[1])
    if key=="root": return c.root
    if key=="prev": return c.prev
    if key=="this": return c.current
    if key.startswith("c:"):
        for obj in (c.actor,c.current,getattr(c.current,"owner",None),c.root,getattr(c.root,"owner",None)):
            if isinstance(obj,Country) and obj.tag==key[2:]: return obj
        return None
    raise AssertionError("Unknown reference "+key)

def predicate(block,c):
    attrs={"is_historical":"historical","is_character_alive":"alive","is_in_exile_pool":"exile",
           "is_in_void":"void","is_ruler_of_own_country":"sovereign","is_interest_group_leader":"leader",
           "is_in_government":"in_government","is_player":"player"}
    for k,op,v in block:
        if k in attrs:
            assert op=="=" and v in ("yes","no")
            result=getattr(c.current,attrs[k])==(v=="yes")
        elif k=="has_role": result=v in c.current.roles
        elif k=="has_variable": result=v in c.current.variables
        elif k in TRIGGERS:
            assert v=="yes"; result=predicate(TRIGGERS[k],c)
        elif k=="NOT": result=not predicate(v,c)
        elif k=="OR": result=any(predicate([a],c) for a in v)
        elif k=="custom_tooltip":
            result=predicate([(a,b,d) for a,b,d in v if a!="text"],c)
        elif k in ("owner","interest_group") or k.startswith(("var:","c:")):
            obj=resolve(k,c)
            result=obj is not None and (predicate(v,c.move(obj)) if isinstance(v,list) else obj is resolve(v,c))
        else:
            raise AssertionError(f"Unverified predicate {k} {op} {v}")
        if not result: return False
    return True

def apply(block,c):
    for k,op,v in block:
        if k=="if":
            if predicate(one(v,"limit"),c): apply([(a,b,d) for a,b,d in v if a!="limit"],c)
        elif k in ("owner","interest_group") or k.startswith("var:"):
            obj=resolve(k,c)
            if obj is not None: apply(v,c.move(obj))
        elif k in EFFECTS:
            assert v=="yes";apply(EFFECTS[k],c)
        elif k=="save_scope_as":
            assert v.startswith(BASE);c.scopes[v]=c.current
        elif k=="set_variable":
            if isinstance(v,list): key=one(v,"name");val=resolve(one(v,"value"),c)
            else:key=v;val=True
            assert key.startswith(BASE);c.current.variables[key]=val
        elif k=="remove_variable":
            assert v==FOCUS;c.current.variables.pop(v,None)
        elif k=="replace_character_roles":
            assert one(v,"remove_all")=="no"
            for kind,mutator in (("add",c.current.roles.add),("remove",c.current.roles.discard)):
                for a in values(v,kind):
                    assert a==[(MARKER,None,None)]
                    mutator(MARKER)
        elif k=="trigger_event":
            e=one(v,"id")
            assert e in EVENTS and one(v,"days")=="0"
            assert isinstance(c.current,Country) and predicate(one(EVENTS[e],"trigger"),Context(c.current,c.current,c.actor))
            c.notifications.append(e)
        elif k=="custom_tooltip":
            assert v.startswith(BASE)
        else:
            raise AssertionError("Unknown or disallowed effect "+k)
def interact(key,p,actor,forced=False):
    c=Context(p,p,actor)
    a=ACTIONS[key]
    if forced or all(predicate(one(a,t),c) for t in ("potential","possible")):
        apply(one(a,"effect"),c)
    return c.notifications
def available(key,p,actor):
    c=Context(p,p,actor)
    return all(predicate(one(ACTIONS[key],f),c) for f in ("potential","possible"))
def pulse(country):
    c=Context(country,country,country)
    a=LIFECYCLE["epoch_person_maintenance"]
    if predicate(one(a,"trigger"),c):apply(one(a,"effect"),c)
def death(person):
    person.alive=False;c=Context(person,person,person.owner)
    a=LIFECYCLE["epoch_person_death_notice"]
    if predicate(one(a,"trigger"),c):apply(one(a,"effect"),c)
CHOOSE=BASE+"choose";LEAVE=BASE+"leave";CROWN=BASE+"crown_briefing";GOV=BASE+"government_memorandum";PRIVATE=BASE+"private_reflection"
class FocusTest(unittest.TestCase):
    def setUp(self):
        self.gb=Country()
        self.crown=Person("Historical sovereign",self.gb,sovereign=True)
        self.member=Person("Historical politician",self.gb,leader=True,interest_group=Group(True))
    def select(self,p):
        self.assertTrue(available(CHOOSE,p,self.gb))
        interact(CHOOSE,p,self.gb)
        self.assertIs(self.gb.variables[FOCUS],p)
        self.assertIn(MARKER,p.roles)
    def test_marker_is_not_a_real_office(self):
        obj=one(parse(MOD/"common/character_roles/epoch_person_focus.txt"),MARKER)
        self.assertEqual(set(k for k,_,_ in obj),{"texture","priority","auto_assigned","spawn_characters_to_pool","should_use_title_in_name"})
        for k in ("auto_assigned","spawn_characters_to_pool","should_use_title_in_name"):self.assertEqual(one(obj,k),"no")
        self.assertEqual(one(obj,"priority"),"1")
    def test_only_living_historical_owned_person(self):
        for p,actor in [(Person("generated",self.gb,historical=False),self.gb),(Person("dead",self.gb,alive=False),self.gb),
            (Person("exile",self.gb,exile=True),self.gb),(Person("inactive",self.gb,void=True),self.gb),(Person("unowned",None),self.gb),(Person("foreign",Country("FRA")),self.gb),(self.crown,Country("FRA")),
            (Person("AI",Country("GBR",False)),Country("GBR",False))]:
            self.assertFalse(available(CHOOSE,p,actor));interact(CHOOSE,p,actor,forced=True);self.assertNotIn(MARKER,p.roles)
        self.assertNotIn(FOCUS,self.gb.variables)
    def test_selection_is_person_not_office_and_no_duplicate(self):
        self.select(self.crown);self.assertFalse(available(CHOOSE,self.crown,self.gb))
        self.select(self.member); self.assertNotIn(MARKER,self.crown.roles)
        self.assertIn("vanilla_role",self.crown.roles);self.assertIn("vanilla_role",self.member.roles)
        self.assertEqual(interact(LEAVE,self.member,self.gb),[])
        self.assertNotIn(FOCUS,self.gb.variables);self.assertEqual(self.member.roles,{"vanilla_role"})
    def test_actual_office_change_restricts_actions_without_rebinding(self):
        self.select(self.member)
        self.assertFalse(available(CROWN,self.member,self.gb))
        self.assertTrue(available(GOV,self.member,self.gb))
        self.assertEqual(interact(GOV,self.member,self.gb),["epoch_person.2"])
        self.assertFalse(available(GOV,self.member,self.gb))
        self.member.interest_group.in_government=False;pulse(self.gb)
        self.assertIs(self.gb.variables[FOCUS],self.member)
        self.assertTrue(available(PRIVATE,self.member,self.gb))
        self.assertEqual(interact(PRIVATE,self.member,self.gb),["epoch_person.3"])
        self.assertFalse(available(PRIVATE,self.member,self.gb))
        self.member.interest_group.in_government=True
        self.assertFalse(available(GOV,self.member,self.gb))  # the same person remembers.
        self.select(self.crown)
        self.assertTrue(available(CROWN,self.crown,self.gb))
        self.assertFalse(available(PRIVATE,self.crown,self.gb))
        self.assertEqual(interact(CROWN,self.crown,self.gb),["epoch_person.1"])
        self.assertEqual(interact(CROWN,self.crown,self.gb,forced=True),[])
        # Losing a throne does not silently switch the player to the successor.
        self.crown.sovereign=False;pulse(self.gb)
        self.assertIs(self.gb.variables[FOCUS],self.crown)
        self.assertTrue(available(PRIVATE,self.crown,self.gb))
    def test_death_and_monthly_fallback_do_not_auto_choose_successor(self):
        self.select(self.crown);death(self.crown)
        self.assertNotIn(FOCUS,self.gb.variables);self.assertFalse(available(CROWN,self.crown,self.gb))
        self.select(self.member);self.member.alive=False;pulse(self.gb);self.assertNotIn(FOCUS,self.gb.variables)
        other=Person("New historical person",self.gb)
        self.select(other);self.gb.player=False;pulse(self.gb)
        self.assertNotIn(FOCUS,self.gb.variables);self.assertNotIn(MARKER,other.roles)
        self.gb.player=True;self.assertTrue(available(CHOOSE,other,self.gb))
    def test_selectable_person_leaving_country_is_not_transferred(self):
        self.select(self.member);self.member.owner=Country("FRA");pulse(self.gb)
        self.assertNotIn(FOCUS,self.gb.variables);self.assertNotIn(MARKER,self.member.roles)
        self.assertFalse(available(CHOOSE,self.member,self.gb))
    def test_no_unauthorised_narrative_and_bilingual_keys(self):
        self.assertEqual(set(ACTIONS),{CHOOSE,LEAVE,CROWN,GOV,PRIVATE})
        for k,a in ACTIONS.items():
            self.assertEqual(one(one(a,"ai_chance"),"value"),"0")
            self.assertEqual(one(one(a,"effect"),"if")[0][2],one(a,"possible"))
            self.assertEqual(one(a,"show_requirements"),"yes")
        keys={MARKER,*ACTIONS,CHOOSE+"_tt",LEAVE+"_tt",CROWN+"_requirement",GOV+"_requirement",PRIVATE+"_requirement","epoch_person.private_record_tt"}
        # event localizations are explicitly referenced; options have no game effects.
        for e in EVENTS.values():
            for k in ("title","desc","flavor"):keys.add(one(e,k))
            opt=one(e,"option")
            self.assertEqual(set(k for k,_,_ in opt),{"name","default_option","custom_tooltip"})
            keys.add(one(opt,"name"))
            self.assertEqual(one(opt,"custom_tooltip"),"epoch_person.private_record_tt")
        for lang in ("english","simp_chinese"):
            rows=(MOD/f"localization/{lang}/epoch_person_l_{lang}.yml").read_text(encoding="utf-8-sig").splitlines()
            self.assertEqual(rows[0],"l_"+lang+":")
            found={}
            for line in rows[1:]:
                m=re.fullmatch(r' ([a-zA-Z0-9_.]+):0 (".*")',line);self.assertIsNotNone(m)
                k,v=m.groups();self.assertNotIn(k,found);found[k]=json.loads(v)
            self.assertEqual(set(found),keys)
            self.assertTrue(all(found.values()))
if __name__=="__main__":unittest.main(verbosity=2)
