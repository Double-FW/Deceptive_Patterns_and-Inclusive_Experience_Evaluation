import copy,json,unittest
from pathlib import Path
from jsonschema import Draft202012Validator
R=Path(__file__).resolve().parents[1]
def load(p):return json.loads((R/p).read_text())
class SchemaChecks(unittest.TestCase):
 def setUp(self):
  self.s=Draft202012Validator(load('schemas/finding.schema.json'));self.p=Draft202012Validator(load('schemas/pattern.schema.json'));self.t=load('templates/finding.json');self.t.update(synthetic=False,task='A task',journey='A journey')
 def test_invalid_finding_cases(self):
  cases=[{'classifications':['deceptive_mechanism_supported'],'evidence_status':'not_assessed'},{'classifications':[]},{'task':''},{'pattern_ids':['DP-999']},{'disposition':'closed_verified','evidence_status':'not_assessed','evidence_references':['fictional'], 'verification_criteria':['fictional'], 'owner':'fictional'}]
  for case in cases:
   with self.subTest(case=case):
    d=copy.deepcopy(self.t);d.update(case);self.assertFalse(self.s.is_valid(d))
 def test_generated_index_inventory(self):
  import importlib.util
  spec=importlib.util.spec_from_file_location("catalogue",R/"scripts/render_catalogue.py")
  mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
  rows=load('data/patterns.json');generated=mod.render(rows)
  self.assertEqual(generated,(R/'docs/Pattern_and_Practice_Catalogue.md').read_text())
  for row in rows:self.assertEqual(generated.count('| ['+row['id']+': '),1)
  with self.assertRaisesRegex(ValueError,'Duplicate pattern ID'):mod.render(rows+[rows[0]])
 def test_empty_pattern_arrays_fail(self):
  p=load('data/patterns.json')[0]
  for k,v in list(p.items()):
   if isinstance(v,list):p[k]=[]
  self.assertFalse(self.p.is_valid(p))
 def test_blank_template_requires_synthetic_choice(self):
  t=load('templates/finding.json');self.assertFalse(self.s.is_valid(t));t['synthetic']=False;self.assertFalse(self.s.is_valid(t))
 def test_honest_unassessed_finding(self):self.assertTrue(self.s.is_valid(self.t))
 def test_fictional_examples_validate(self):
  for p in (R/'examples').glob('*.json'):
   with self.subTest(file=p.name):self.assertTrue(self.s.is_valid(json.loads(p.read_text())))
if __name__=='__main__':unittest.main()
