"""Regression checks for the official 23 September 2026 update.

Expected values come from Battle Profiles and Rules Updates, September 2026,
and points from the Battle Profiles of December 2026, which supersede them.
These checks inspect the catalogue; they do not emulate a roster-building client.
"""
import functools
import unittest
import xml.etree.ElementTree as ET


@functools.lru_cache(None)
def root(file):
    return ET.parse(file).getroot()


def by_id(file, id):
    return next(e for e in root(file).iter() if e.get('id') == id)


def named(file, name, path='{*}entryLinks/{*}entryLink'):
    return next(e for e in root(file).findall(path) if e.get('name') == name)


def values(profile):
    return {e.get('name'): e.text for e in profile.findall('{*}characteristics/{*}characteristic')}


class OfficialErrataTests(unittest.TestCase):
    def test_ogor_points_and_free_formation(self):
        # December 2026: Maw-cult Fanatics is free again.
        expected = {'Redd the Maw, High Slaughtermaster': 420,
                    'Morga the Mighty, Overtyrant': 400, 'Gluttons': 220,
                    'Hunters with Sabrefangs': 180, 'Maulbeast Raiders': 190}
        for name, cost in expected.items():
            with self.subTest(name=name):
                self.assertEqual(float(named('Ogor Mawtribes.cat', name)
                                       .find('{*}costs/{*}cost').get('value')), cost)
        formation = by_id('Ogor Mawtribes.cat', 'ae26-07a1-9b69-4549')
        self.assertEqual(formation.find('{*}costs/{*}cost').get('value'), '0')

    def test_single_model_stormdrakes_keep_separate_cost(self):
        file = 'Stormcast Eternals.cat'
        self.assertEqual(by_id(file, '33e3-dae2-fe70-22a7').find('{*}costs/{*}cost').get('value'), '280')
        self.assertEqual(by_id(file, '2ec3-5b38-8e3c-c9b4').find('{*}costs/{*}cost').get('value'), '140')

    def test_askurgan_reinforcement_has_sixteen_models(self):
        file = 'Soulblight Gravelords - Library.cat'
        unit = named(file, 'Askurgan Trueblades', '{*}sharedSelectionEntries/{*}selectionEntry')
        base, reinforced = 0, 0
        for model in unit.findall('{*}selectionEntries/{*}selectionEntry'):
            if model.get('type') != 'model':
                continue
            constraint = next(c for c in model.findall('{*}constraints/{*}constraint')
                              if c.get('type') == 'max' and c.get('scope') == 'parent')
            n = int(constraint.get('value'))
            modifiers = [m for m in model.findall('{*}modifiers/{*}modifier')
                         if m.get('field') == constraint.get('id')]
            self.assertEqual(len(modifiers), 1)
            self.assertEqual(modifiers[0].find('{*}repeats/{*}repeat').get('childId'),
                             '1b37-82b8-c062-eb82')
            base += n
            reinforced += n + int(modifiers[0].get('value'))
        self.assertEqual((base, reinforced), (8, 16))

    def test_reinforcement_does_not_duplicate_pyregheist_champion(self):
        champion = by_id('Nighthaunt - Library.cat', '1638-5e5b-b784-c160')
        cap = next(c for c in champion.findall('{*}constraints/{*}constraint')
                   if c.get('scope') == '5f08-4648-c0e8-e7d9')
        self.assertEqual(cap.get('value'), '1')
        self.assertFalse(champion.findall('{*}modifiers/{*}modifier'))

    def test_new_support_hero_requires_regimental_permission(self):
        butcher = named('Ogor Mawtribes.cat', 'Butcher')
        membership = [m for m in butcher.findall('{*}modifierGroups/{*}modifierGroup/{*}modifiers/{*}modifier')
                      if m.get('value') == 'bf4e-4b1b-7055-2ec8' and not m.get('affects')]
        self.assertEqual(len(membership), 1)
        hidden = next(m for m in butcher.findall('{*}modifiers/{*}modifier')
                      if m.get('field') == 'hidden')
        self.assertTrue(any(c.get('childId') == '8f4b-1fa6-3128-8405' and
                            c.get('type') == 'notInstanceOf' for c in hidden.iter()))

    def test_seraphon_support_choices_share_one_limit(self):
        # BSData 4ac427f: Favoured Spawning closes with a joining Starpriest or
        # Starseer under Kroak or a Slann, and the Starseer has its own 0-1 cap.
        file = 'Seraphon.cat'
        spawning = by_id(file, 'd252-534-cc7e-8040')
        blockers = {c.get('childId') for g in spawning.iter()
                    if g.tag.endswith('localConditionGroup') and g.get('type') == 'lessThan'
                    for c in g.iter() if c.tag.endswith('condition')}
        self.assertTrue({'4a6d-57cc-4f15-dd3a', '8b73-3877-1870-fce1'} <= blockers)
        starseer = by_id(file, '8b73-3877-1870-fce1')
        cap = starseer.find('{*}constraints/{*}constraint')
        self.assertEqual((cap.get('type'), cap.get('value')), ('max', '-1'))
        opened = next(m for m in starseer.findall('{*}modifiers/{*}modifier')
                      if m.get('field') == cap.get('id'))
        self.assertEqual(opened.get('value'), '1')
        leaders = {c.get('childId') for c in opened.iter() if c.tag.endswith('condition')}
        self.assertTrue({'b137-2ba4-aec4-ee33', '74bb-6987-d78-6035'} <= leaders)

    def test_aqshy_aggradon_still_joins_as_favoured_spawning(self):
        # Battle Profiles, September 2026, p. 18 keeps the note; BSData drops it.
        hero = by_id('Seraphon.cat', 'f43e-a514-0668-d66a')
        joins = [m for m in hero.findall('{*}modifierGroups/{*}modifierGroup/{*}modifiers/{*}modifier')
                 if m.get('value') == 'd252-534-cc7e-8040' and not m.get('affects')]
        self.assertEqual(len(joins), 1)

    def test_oracular_visions_changes_only_the_foot_hero(self):
        file = 'Slaves to Darkness - Library.cat'
        updated = values(by_id(file, '2f2c-ab67-f9b5-e2fe'))
        self.assertNotIn('roll a dice', updated['Declare'])
        self.assertIn('successfully cast a spell', updated['Effect'])
        self.assertIn('Ward (5+)', updated['Effect'])
        self.assertIn('Ward (6+)', updated['Effect'])
        self.assertIn('On a 3+', values(by_id(file, 'dc61-d4a6-5995-14aa'))['Effect'])

    def test_aqshy_gatebreaker_uses_new_profile(self):
        file = 'Sons of Behemat - Library.cat'
        unit = by_id(file, '87c2-9b68-f753-4b5c')
        stats = values(by_id(file, 'eedb-8155-f730-95f8'))
        self.assertEqual((stats['Health'], stats['Control']), ('25', '10'))
        weapons = {e.get('name'): values(e) for e in unit.iter()
                   if e.get('typeName') in ['Melee Weapon', 'Ranged Weapon']}
        self.assertEqual(set(weapons), {'Hurled Boulder', 'Fortcrusha Flail: Calamitous Sweep',
                                       'Fortcrusha Flail: Crushing Blow', 'Almighty Stomp'})
        self.assertEqual(weapons['Fortcrusha Flail: Calamitous Sweep']['Atk'], '16')
        self.assertEqual(weapons['Fortcrusha Flail: Crushing Blow']['Atk'], '6')
        self.assertEqual(weapons['Almighty Stomp']['Atk'], '3')
        self.assertEqual(weapons['Hurled Boulder']['Rnd'], '2')
        self.assertIn('BIG', [c.get('name') for c in unit.findall('{*}categoryLinks/{*}categoryLink')])
        self.assertEqual(values(by_id(file, 'cc15-3916-c7f2-cb9a'))['Timing'],
                         'Once Per Battle (Army), Your Hero Phase')
        self.assertFalse(unit.findall('{*}infoLinks/{*}infoLink'))


    def test_knight_zephyros_is_legends(self):
        # Moved to Warhammer Legends on 1 June 2025; BSData issue #1075 was
        # closed without the categoryLink ever being added.
        unit = by_id('Stormcast Eternals - Library.cat', 'f0d9-5cb2-345b-565e')
        self.assertIn('Legends', [c.get('name') for c in unit.findall('{*}categoryLinks/{*}categoryLink')])


    def test_kurnoth_greatswords_follow_the_battle_profiles(self):
        # From 4 to 25 November 2026 the fork priced both at 220 by team decision.
        # December 2026 brings the Scourge of Aqshy version down to 210 too.
        for file in ['Sylvaneth.cat', 'Sylvaneth - Lords of the Clan.cat', 'Sylvaneth - The Evergreen Hunt.cat']:
            for name, points in [('Kurnoth Hunters with Kurnoth Greatswords', '210'),
                                 ('Kurnoth Hunters with Kurnoth Greatswords (Scourge of Aqshy)', '210')]:
                with self.subTest(file=file, name=name):
                    self.assertEqual(named(file, name).find('{*}costs/{*}cost').get('value'), points)

    def test_december_2026_battle_profiles(self):
        cost = lambda e: e.find('{*}costs/{*}cost').get('value')
        units = [('Cities of Sigmar.cat', 'Conqueror Cogfort', '400'),
                 ('Daughters of Khaine.cat', 'Melusai Ironscale', '170'),
                 ('Seraphon.cat', 'Lord Kroak', '330'),
                 ('Sylvaneth.cat', 'Alarielle the Everqueen', '660'),
                 ('Sons of Behemat.cat', 'Ma Maegran, Chooser of the Mighty', '350')]
        for file, name, points in units:
            for f in (file, file.replace('.cat', '_es.cat')):
                with self.subTest(file=f, name=name):
                    self.assertEqual(cost(by_id(f, named(file, name).get('id'))), points)
        # An enhancement that was free now has a cost, in both languages.
        for f in ('Daughters of Khaine.cat', 'Daughters of Khaine_es.cat'):
            with self.subTest(file=f):
                self.assertEqual(cost(by_id(f, 'd60a-298e-9b66-7b30')), '20')

    def test_december_2026_scourge_of_aqshy_rules(self):
        effect = lambda f, id: next(c.text for c in by_id(f, id).iter()
                                    if c.tag.endswith('characteristic') and c.get('name') == 'Effect')
        chant = lambda f, id: next(c.text for c in by_id(f, id).iter()
                                   if c.tag.endswith('characteristic') and c.get('name') == 'Chanting Value')
        for f in ('Lores.cat', 'Lores_es.cat'):
            with self.subTest(file=f):
                self.assertIn('**^^Ward (5+)^^**', effect(f, 'f182-c3ff-e45b-7576'))  # Rock Bottom
                self.assertEqual(chant(f, '8316-9ff7-5e3d-278f'), '4')  # Vocal Tectonics
        self.assertTrue(effect('Slaves to Darkness.cat', 'e04f-d6fa-d3c2-0eab').startswith('Subtract 1 from the Damage'))
        self.assertTrue(effect('Sylvaneth.cat', 'cafd-9cf1-871c-f47e').startswith('Each turn,'))
        self.assertTrue(effect('Soulblight Gravelords.cat', '827c-8389-7db8-275a').startswith('Each turn,'))

    def test_december_2026_rules_updates(self):
        char = lambda f, id, name: next(c.text or '' for c in by_id(f, id).iter()
                                        if c.tag.endswith('characteristic') and c.get('name') == name)
        for f in ('Maggotkin of Nurgle.cat', 'Maggotkin of Nurgle_es.cat'):
            with self.subTest(file=f):
                for id in ('d217-ccaa-75b1-7c7f', 'e0f8-2573-5a85-5af6', '7469-2877-3da7-2d5f'):
                    self.assertEqual(by_id(f, id).get('typeName'), 'Ability (Activated)')
        self.assertEqual(by_id('Soulblight Gravelords.cat', '25c-9f-c164-4dce').get('typeName'), 'Ability (Activated)')
        self.assertEqual(char('Ossiarch Bonereapers.cat', '8bbf-eac3-b018-c9cb', 'Effect'), 'You can re-roll charge rolls for this unit.')
        self.assertEqual(char('Daughters of Khaine - Library.cat', '5a00-c86a-30ba-19c0', 'Timing'), 'Once Per Turn (Army), Your Combat Phase')
        self.assertIn('this turn', char('Ogor Mawtribes.cat', 'eb4f-7ba2-6a2d-988d', 'Declare'))
        for id in ('7b0e-47f0-fa4e-8522', 'ef6c-2d70-85d1-eeb2', '800f-8fa4-8f5b-3bf1', '4e24-a4b2-a5e7-5e34'):
            self.assertTrue(char('Sons of Behemat.cat', id, 'Effect').startswith('Roll a dice and add the current battle round number'))
        self.assertNotIn('96b9-33d9-f523-ce98', open('Sons of Behemat.cat', encoding='utf-8').read())


if __name__ == '__main__':
    unittest.main()
