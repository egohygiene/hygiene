"""Cross-consumer portability and fail-closed declaration qualification."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import portable_foundation as pf


class PortableFoundationTests(unittest.TestCase):
    def setUp(self):
        self.p = pf.load(pf.FIXTURES / 'consumer.external.json')
        self.d = pf.load(pf.FIXTURES / 'distribution.synthetic.json')
        self.s = pf.load(pf.FIXTURES / 'state.external.json')

    def rebind(self):
        self.p['distribution'] = pf.binding(self.d)
        self.s['profile'] = pf.binding(self.p)
        self.s['distribution'] = pf.binding(self.d)

    def check(self, public=False):
        return pf.validate(self.p, self.d, self.s, as_of='2026-12-06T12:00:00Z', public_output=public)

    def reject(self, code):
        with self.assertRaisesRegex(pf.ContractError, '^'+code+'$'):
            self.check()

    def test_clean_offline_organization_user_and_ego_candidates(self):
        self.assertEqual(3, pf.validate_fixtures()['consumers'])
        self.assertEqual(['PF-NATIVE-QUALIFICATION-PENDING','PF-SOURCE-PREVIEW'], self.check()['diagnostics'])
        self.assertFalse(self.check()['adoption_authorized'])
        self.assertEqual('not-verified', self.check()['native_conformance'])

    def test_semantic_identity_survives_provider_move_without_state_reuse(self):
        original = self.p['id']
        self.p['provider'] = {'provider':'github','login':'new-person','kind':'User'}
        self.p['kind'] = 'User'
        self.p['control_repository']['name'] = 'new-person/.github'
        self.p['repository_selections'][0]['repository']['name'] = 'new-person/.github'
        self.rebind()
        self.reject('PF-REPOSITORY-BINDING')
        self.s['repositories'][0]['repository']['name'] = 'new-person/.github'
        self.assertTrue(self.check()['valid'])
        self.assertEqual(original, self.p['id'])

    def test_exact_profile_and_lock_bindings_and_stale_state(self):
        self.p['display_name'] = 'Reviewed rename'
        self.reject('PF-STALE-STATE')
        self.rebind()
        self.d['version'] = '2.0.0'
        self.reject('PF-DISTRIBUTION-BINDING')

    def test_unknown_required_disabled_duplicate_and_unsupported_choices(self):
        cases = [({'id':'unregistered'},'PF-UNKNOWN-CAPABILITY'),
                 ({'profile':'unknown'},'PF-UNKNOWN-PROFILE'),
                 ({'selection':'disabled'},'PF-REQUIRED-EXCLUSION'),
                 ({'overrides':[{'key':'unknown','value':True}]},'PF-UNSUPPORTED-OVERRIDE')]
        for patch, code in cases:
            with self.subTest(patch=patch):
                self.setUp(); self.p['capabilities'][0].update(patch); self.rebind(); self.reject(code)
        self.setUp();self.p['capabilities'] *= 2;self.rebind();self.reject('PF-DUPLICATE-ID')

    def test_native_contract_compatibility_is_exact_and_not_semver_guessing(self):
        self.d['capabilities'][0]['requires'] = [{'capability_id':'repository-foundation',
            'contract':{'id':'synthetic.example-contract/v1','version':'1.1.0'}}]
        self.rebind();self.reject('PF-INCOMPATIBLE-CONTRACT')

    def test_optional_repository_selection_does_not_weaken_required_floor(self):
        optional=copy.deepcopy(self.d['capabilities'][0]);optional['id']='optional-docs';optional['required']=False
        self.d['capabilities'].append(optional)
        self.p['capabilities'].append({'id':'optional-docs','selection':'optional','profile':None,'overrides':[]})
        self.rebind();self.assertTrue(self.check()['valid'])
        self.p['repository_selections'][0]['include']=['optional-docs'];self.rebind()
        self.reject('PF-STATE-CAPABILITIES')
        self.s['repositories'][0]['capabilities'].append({'id':'optional-docs','artifact_sha256':optional['artifact']['sha256'],'status':'planned','evidence':[]})
        self.assertTrue(self.check()['valid'])
        self.p['repository_selections'][0]['exclude']=['repository-foundation'];self.rebind()
        self.reject('PF-REQUIRED-EXCLUSION')

    def test_unused_optional_unavailable_or_deprecated_input_is_not_an_active_gate(self):
        optional=copy.deepcopy(self.d['capabilities'][0]);optional.update(id='optional-docs',required=False,availability='unavailable',lifecycle='deprecated')
        self.d['capabilities'].append(optional)
        self.p['capabilities'].append({'id':'optional-docs','selection':'optional','profile':None,'overrides':[]})
        self.rebind();self.assertNotIn('PF-UNAVAILABLE',self.check()['diagnostics']);self.assertNotIn('PF-DEPRECATED',self.check()['diagnostics'])
        self.p['repository_selections'][0]['include']=['optional-docs'];self.rebind()
        self.s['repositories'][0]['capabilities'].append({'id':'optional-docs','artifact_sha256':optional['artifact']['sha256'],'status':'planned','evidence':[]})
        self.assertIn('PF-UNAVAILABLE',self.check()['diagnostics']);self.assertIn('PF-DEPRECATED',self.check()['diagnostics'])

    def test_foreign_owner_report_subject_and_changed_inputs_are_rejected(self):
        cap=self.d['capabilities'][0]
        native={'producer':cap['producer'],'consumer_id':self.p['id'],'repository':self.s['repositories'][0]['repository'],
                'profile_sha256':pf.digest(self.p),'distribution_sha256':pf.digest(self.d),'capability_id':cap['id'],
                'artifact_sha256':cap['artifact']['sha256'],'manifest':cap['artifact'],'report':{**cap['artifact'],'type':'evidence'}}
        self.s['repositories'][0]['native_state']=[native]
        self.assertTrue(self.check()['valid'])
        for key,value in [('consumer_id','different.consumer'),('profile_sha256','0'*64),('distribution_sha256','0'*64),
                          ('repository',{'provider':'github','name':'foreign/.github'}),('artifact_sha256','0'*64)]:
            with self.subTest(key=key):
                old=native[key];native[key]=value;self.reject('PF-NATIVE-SUBJECT');native[key]=old

    def test_policy_contract_selection_requires_exact_registered_owner_artifact(self):
        cap=self.d['capabilities'][0]
        choice={'capability_id':cap['id'],'contract':copy.deepcopy(cap['contracts'][0]),'artifact':copy.deepcopy(cap['artifact'])}
        self.p['policy_selections']=[choice];self.rebind();self.assertTrue(self.check()['valid'])
        choice['contract']['version']='99.0.0';self.rebind();self.reject('PF-UNSUPPORTED-POLICY')

    def test_typed_override_values_cannot_turn_one_into_true_or_weaken_floor(self):
        self.p['capabilities'][0]['overrides']=[{'key':'observe-only','value':True}];self.rebind()
        self.assertTrue(self.check()['valid'])
        for value in (1,False,'true'):
            self.p['capabilities'][0]['overrides'][0]['value']=value;self.rebind();self.reject('PF-UNSUPPORTED-OVERRIDE')

    def test_offline_content_addressed_catalog_requires_matching_digest(self):
        self.p['repository_catalog']['uri']='urn:sha256:'+self.p['repository_catalog']['sha256'];self.rebind()
        self.assertTrue(self.check()['valid'])
        self.p['repository_catalog']['uri']='urn:sha256:'+'0'*64;self.rebind();self.reject('PF-ARTIFACT-BINDING')

    def test_unavailable_unknown_deprecated_retired_have_explicit_gates(self):
        for field, value, expected in [('availability','unknown','PF-UNKNOWN'),('availability','unavailable','PF-UNAVAILABLE'),
                                      ('lifecycle','deprecated','PF-DEPRECATED'),('lifecycle','retired','PF-RETIRED')]:
            with self.subTest(value=value):
                self.setUp();self.d['capabilities'][0][field] = value;self.rebind()
                self.assertIn(expected,self.check()['diagnostics'])

    def test_source_contract_cannot_be_labeled_released_or_assured_without_evidence(self):
        self.d['lifecycle']='released';self.d['capabilities'][0]['artifact']['type']='source-contract'
        self.rebind();self.reject('PF-SOURCE-RELEASE')
        self.setUp();self.d['capabilities'][0]['assurance']['checksum']='verified'
        self.rebind();self.reject('PF-ASSURANCE-EVIDENCE')

    def test_adoption_does_not_replace_native_owner_state_and_ledger(self):
        adoption=self.s['repositories'][0]['capabilities'][0];adoption['status']='adopted'
        self.reject('PF-NATIVE-EVIDENCE')
        adoption['status']='planned';adoption['artifact_sha256']='0'*64
        self.reject('PF-ARTIFACT-BINDING')

    def test_private_profile_stays_local_and_output_is_text_free(self):
        self.p['privacy']['visibility']='private';self.p['display_name']='PRIVATE-SENTINEL'
        self.rebind();self.assertNotIn('PRIVATE-SENTINEL',json.dumps(self.check()))
        with self.assertRaisesRegex(pf.ContractError,'PF-PRIVATE-PROJECTION'):self.check(public=True)
        self.p['privacy']['publication']='allow-public-allowlist';self.rebind();self.reject('PF-PRIVATE-PUBLICATION')

    def test_credential_mutable_machine_uri_and_unknown_properties_rejected(self):
        for uri in ['https://user:password@example.invalid/data','file:///home/person/catalog',
                    'https://example.invalid/main/catalog','https://example.invalid/a?token=secret']:
            with self.subTest(uri=uri):
                self.setUp();self.p['repository_catalog']['uri']=uri;self.rebind()
                with self.assertRaises(pf.ContractError):self.check()
        self.setUp();self.p['credentials']={'token':'PRIVATE-SENTINEL'};self.rebind();self.reject('PF-SHAPE')

    def test_proposed_expired_exception_and_rollback_are_never_implicit_approval(self):
        item={'id':'temporary','capability_id':'repository-foundation','owner':'Synthetic reviewer',
              'rationale':'Fixture only','status':'proposed','approval':None,'review_at':'2026-12-01T00:00:00Z',
              'expires_at':'2026-12-05T00:00:00Z','compatibility':'preserved'}
        self.p['exceptions']=[item];self.rebind()
        self.assertIn('PF-EXCEPTION-BLOCKED',self.check()['diagnostics'])
        item['status']='approved';self.rebind();self.reject('PF-EXCEPTION-APPROVAL')
        self.setUp();self.s['rollback']={'profile':pf.binding(self.p),'distribution':pf.binding(self.d),
                                       'evidence':self.d['capabilities'][0]['artifact']}
        self.reject('PF-ROLLBACK-NOOP')

    def test_export_is_deterministic_offline_private_mode_and_non_overwriting(self):
        with tempfile.TemporaryDirectory() as temporary:
            output=Path(temporary)/'packet.json'
            cmd=[sys.executable,'-I',str(ROOT/'tools/portable_foundation.py'),'export','--profile',str(pf.FIXTURES/'consumer.external.json'),
                 '--distribution',str(pf.FIXTURES/'distribution.synthetic.json'),'--state',str(pf.FIXTURES/'state.external.json'),
                 '--as-of','2026-12-06T12:00:00Z','--output',str(output)]
            first=subprocess.run(cmd,capture_output=True,text=True)
            self.assertEqual(0,first.returncode,first.stdout+first.stderr)
            raw=output.read_bytes();self.assertEqual(0o600,output.stat().st_mode & 0o777)
            second=subprocess.run(cmd,capture_output=True,text=True);self.assertEqual(2,second.returncode)
            self.assertEqual(raw,output.read_bytes())
            packet=pf.load(output);self.assertEqual(pf.binding(self.p),pf.binding(packet['profile']))
            check=subprocess.run([sys.executable,'-I',str(ROOT/'tools/portable_foundation.py'),'validate-export',
                '--bundle',str(output),'--as-of','2026-12-06T12:00:00Z'],capture_output=True,text=True)
            self.assertEqual(0,check.returncode,check.stdout+check.stderr)
            output.unlink();third=subprocess.run(cmd,capture_output=True,text=True)
            self.assertEqual(0,third.returncode);self.assertEqual(raw,output.read_bytes())

    def test_strict_loader_refuses_duplicate_nonfinite_symlink_and_nonregular_input(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);target=root/'data.json'
            for raw in ('{"id":1,"id":2}','{"bad":NaN}'):
                target.write_text(raw)
                with self.assertRaises(pf.ContractError):pf.load(target)
            alias=root/'alias';alias.symlink_to(target)
            with self.assertRaises(OSError):pf.load(alias)
            fifo=root/'fifo';os.mkfifo(fifo)
            with self.assertRaises(pf.ContractError):pf.load(fifo)


if __name__=='__main__':unittest.main()
