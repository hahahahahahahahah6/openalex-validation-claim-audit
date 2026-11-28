import json
from pathlib import Path
import tempfile
import unittest
from openalex_validation_claim_audit.audit import audit, claims, evidence, main, prose
from openalex_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate openalex\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_openalex(x)', 'import idutils as iu\niu.is_openalex(x)', 'from idutils import is_openalex as check\ncheck(x)', 'from idutils import is_openalex\nis_openalex(x)', 'result = factory()\nresult.validate_openalex(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'from idutils import *\nis_openalex(x)', 'import idutils.is_openalex\nidutils.is_openalex(x)', 'is_openalex(x)', 'obj.is_openalex(x)', 'validate_openalex(x)', 'import idutils\nidutils.normalize_pid(x, "openalex")', 'import idutils\nidutils.normalize_openalex(x)', 'import idutils\nidutils.to_url(x, "openalex")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.openalex_regexp.match(x)', 'import openalex\nopenalex.client(x)', 'import openalex\nopenalex.Author(x)', 'import openalex\nopenalex.models.Work.model_validate(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("W", x)', 'import re\nre.search("W", x)', 'import re\nre.fullmatch("W", x)', 'import subprocess\nsubprocess.run(["checker", x])', 'openalex', 'to_url(x)', 'detect_identifier_schemes(x)', 'normalize_pid(x)', 'openalex_regexp(x)', 'obj.openalex(x)', 'obj.to_url(x)', 'obj.detect_identifier_schemes(x)', 'obj.normalize_pid(x)', 'obj.openalex_regexp(x)', 'obj.validate_openalex', '# validate openalex', 'x.isdigit()', 'x.startswith("W")', 'len(x)', '"validate openalex"', 'from idutils import is_openalex\nis_openalex = x\nis_openalex(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_openalex(x)', 'def validate_openalex(x): pass\nobj.validate_openalex(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr wikidata viaf gnd hal swh rrid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate openalex')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_openalex(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_openalex(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no openalex validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(['audit', d, '--json']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 0)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('openalex-validation-claim-audit', 'documented-openalex-validation-claim-false', 'documented-no-openalex-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)
