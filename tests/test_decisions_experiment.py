"""Local contract tests only: mocked responses are NOT live Decisions evidence."""
import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from unittest.mock import patch, MagicMock

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'experiments' / 'openai-decisions'
sys.path.insert(0, str(HERE))
import adapter
import policy
spec = importlib.util.spec_from_file_location('decisions_runner', HERE/'run.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def response():
    return {'model':'gpt-6-luna', 'answers':[
        {'type':'predicate','name':'context_sufficient','probability':0.9},
        {'type':'predicate','name':'evidence_sufficient','probability':0.8},
        {'type':'predicate','name':'contradiction_present','probability':0.1},
        {'type':'score','name':'handoff_quality','score':1.7,'confidence':0.8,
         'probabilities':[{'value':0,'label':'insufficient','probability':0.1},
                          {'value':1,'label':'usable','probability':0.1},
                          {'value':2,'label':'strong','probability':0.8}]},
        {'type':'choice','name':'next_actor','choice':'codex','confidence':0.8,
         'probabilities':[{'value':'codex','probability':0.8},
                          {'value':'claude','probability':0.1},
                          {'value':'human_review','probability':0.1}]}],
        'usage':{'input_tokens':1000,'output_tokens':20,'total_tokens':1020}}


class DecisionsExperimentTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((HERE/'config.json').read_text())
        self.state = adapter.snapshot(HERE/'fixtures'/'baseline.md', 'Bounded fixture handoff.', 'Fixture test passed.')

    def test_real_core_memory_read_and_serialization(self):
        state = adapter.snapshot(ROOT/'PROJECT_MEMORY.md')
        self.assertEqual(state['state_sha256'], adapter.digest((ROOT/'PROJECT_MEMORY.md').read_bytes()))
        self.assertIn('Next action',state['sections'])
        self.assertEqual(json.loads(adapter.request_body(state,self.config)['input'])['memory'],state['memory'])

    def test_request_has_five_documented_question_types_without_labels(self):
        body = adapter.request_body(self.state,self.config)
        self.assertEqual([q['type'] for q in body['questions']],['predicate']*3+['score','choice'])
        self.assertNotIn('expected',json.loads(body['input']))
        self.assertEqual([x['value'] for x in body['questions'][-1]['choices']],['codex','claude','human_review'])

    def test_invalid_memory_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'PROJECT_MEMORY.md'
            path.write_text('# Missing sections')
            with self.assertRaises(ValueError): adapter.snapshot(path)

    def test_secret_and_oversized_attachments_rejected(self):
        with self.assertRaises(ValueError): adapter.snapshot(HERE/'fixtures'/'baseline.md',evidence='sk-'+'z'*30)
        with self.assertRaises(ValueError): adapter.snapshot(HERE/'fixtures'/'baseline.md',evidence='x'*100_001)

    def test_fixture_expected_outcomes_and_valid_pmp(self):
        cases = json.loads((HERE/'fixtures'/'cases.json').read_text())
        self.assertEqual(len(cases),10)
        self.assertEqual(len({c['id'] for c in cases}),10)
        with tempfile.TemporaryDirectory() as folder:
            for c in cases:
                self.assertEqual(set(c['expected']),{'actor','context','evidence','contradiction','quality'})
                path = Path(folder)/'PROJECT_MEMORY.md'
                path.write_text(runner.render(self.state['memory'],c['sections']),encoding='utf-8')
                self.assertFalse(adapter.validate(path))

    def test_normalization_preserves_distributions_and_score(self):
        result = adapter.normalize(response(),self.config)
        self.assertEqual(result['quality']['level'],'strong')
        self.assertEqual(result['quality']['score'],1.7)
        self.assertEqual(result['actor']['confidence'],0.8)
        self.assertEqual(sum(p['probability'] for p in result['actor']['probabilities']),1)

    def test_malformed_answers_fail_closed(self):
        variants=[]
        raw=response(); raw['model']='other'; variants.append(raw)
        raw=response(); raw['answers'].pop(); variants.append(raw)
        raw=response(); raw['answers'][0]['name']='next_actor'; variants.append(raw)
        raw=response(); raw['answers'][0]['probability']=float('nan'); variants.append(raw)
        raw=response(); raw['answers'][0]['probability']=True; variants.append(raw)
        raw=response(); raw['answers'][-1]['probabilities'][0]['probability']=0.9; variants.append(raw)
        raw=response(); raw['answers'][-2]['score']=0.2; variants.append(raw)
        raw=response(); raw['answers'][-2]['probabilities'][0]['label']='wrong'; variants.append(raw)
        raw=response(); raw['answers'][-1]['choice']='claude'; variants.append(raw)
        for raw in variants:
            with self.subTest(raw=raw), self.assertRaises(ValueError): adapter.normalize(raw,self.config)

    def test_refusal_recorded_without_fabricated_result(self):
        raw=response(); raw['answers'][0]={'type':'refusal','name':'context_sufficient'}
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only'}), patch.object(runner,'send',return_value=raw):
            record=runner.evaluate(self.state,'live',self.config)
        self.assertEqual(record['refusals'],['context_sufficient'])
        self.assertEqual(record['routing']['actor'],'human_review')
        self.assertFalse(record['provider_evaluated'])
        self.assertEqual(record['usage']['total_tokens'],1020)

    def test_routing_boundary_thresholds(self):
        result=adapter.normalize(response(),self.config)
        result['predicates'].update(context_sufficient=0.7,evidence_sufficient=0.7,contradiction_present=0.699)
        result['actor']['confidence']=0.65
        self.assertEqual(policy.route(result,self.config)['actor'],'codex')
        for key,value in [('context_sufficient',0.699),('evidence_sufficient',0.699),('contradiction_present',0.7)]:
            candidate=copy.deepcopy(result); candidate['predicates'][key]=value
            self.assertEqual(policy.route(candidate,self.config)['actor'],'human_review')
        result['actor']['confidence']=0.649
        self.assertEqual(policy.route(result,self.config)['actor'],'human_review')
        self.assertTrue(policy.route(None,self.config)['fallback'])

    def test_invalid_config_rejected(self):
        for key,value in [('max_calls',11),('timeout_seconds',0),('model','other')]:
            config=copy.deepcopy(self.config); config[key]=value
            with self.assertRaises(ValueError): policy.validate_config(config)

    def test_missing_key_and_call_limit_never_send(self):
        with patch.dict(os.environ,{},clear=True), patch.object(runner,'send') as send:
            record=runner.evaluate(self.state,'live',self.config)
            send.assert_not_called()
        self.assertEqual(record['errors'],['missing_api_key'])
        self.assertEqual(record['estimated_cost_usd'],0)
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only'}), patch.object(runner,'send') as send:
            self.assertEqual(runner.evaluate(self.state,'live',self.config,False)['errors'],['call_limit'])
            send.assert_not_called()

    def test_live_contract_cost_and_routing_with_mock(self):
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only'}), patch.object(runner,'send',return_value=response()):
            record=runner.evaluate(self.state,'live',self.config)
        self.assertEqual(record['routing']['actor'],'codex')
        self.assertAlmostEqual(record['estimated_cost_usd'],0.0001)
        self.assertIsNone(record['actual_cost_usd'])
        self.assertNotIn('test-only',json.dumps(record))

    def test_transport_fixed_endpoint_no_retry_and_sanitized_errors(self):
        opener=MagicMock(); opener.open.side_effect=urllib.error.HTTPError(adapter.ENDPOINT,401,'private-body',{},None)
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only'}), patch.object(adapter.urllib.request,'build_opener',return_value=opener):
            with self.assertRaisesRegex(RuntimeError,'^http_401$'): adapter.send({},3)
        self.assertEqual(opener.open.call_count,1)
        request=opener.open.call_args.args[0]
        self.assertEqual(request.full_url,adapter.ENDPOINT)
        self.assertEqual(request.method,'POST')
        self.assertIsNone(adapter.NoRedirect().redirect_request(None,None,None,None,None,None))

    def test_usage_validation(self):
        self.assertEqual(adapter.usage(response())['input_tokens'],1000)
        raw=response(); raw['usage']['total_tokens']=0
        self.assertIsNone(adapter.usage(raw))

    def test_handoff_evidence_and_next_action_recover_without_chat(self):
        before=(HERE/'fixtures'/'baseline.md').read_bytes()
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder)/'result'
            record=runner.evaluate(self.state,'rules',self.config)
            runner.persist(out,self.state,record)
            recovered=runner.recover(out)
            self.assertIn(self.state['sections']['Next action'],recovered['next_action'])
            self.assertEqual((out/'INPUT.md').read_bytes(),before)
            self.assertEqual((out/'INPUT_EVIDENCE.txt').read_text(),self.state['evidence'])
            self.assertFalse(adapter.validate(out/'PROJECT_MEMORY.md'))
            process=subprocess.run([sys.executable,str(HERE/'run.py'),'--recover',str(out)],capture_output=True,text=True)
            self.assertEqual(process.returncode,0,process.stderr)
            self.assertEqual(json.loads(process.stdout)['actor'],recovered['actor'])
            self.assertTrue((out/'HANDOFF.md').is_file())
        self.assertEqual((HERE/'fixtures'/'baseline.md').read_bytes(),before)

    def test_recovery_detects_input_route_and_output_tampering(self):
        for target in ['INPUT.md','decision.json','PROJECT_MEMORY.md']:
            with self.subTest(target=target),tempfile.TemporaryDirectory() as folder:
                out=Path(folder)/'result'; runner.persist(out,self.state,runner.evaluate(self.state,'rules',self.config))
                if target=='decision.json':
                    record=json.loads((out/target).read_text()); record['routing']['actor']='claude'; runner.write_json(out/target,record)
                else:
                    data=(out/target).read_bytes().replace(b'Add a regression',b'Change a regression')
                    (out/target).write_bytes(data+b'\n')
                with self.assertRaises(ValueError): runner.recover(out)

    def test_blocked_benchmark_has_no_accuracy_or_confidence(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ,{},clear=True), patch.object(runner,'send') as send:
            with patch('builtins.print'):
                self.assertEqual(runner.main(['--mode','live','--out',folder]),1)
            send.assert_not_called()
            report=json.loads(next(Path(folder).glob('*/report.json')).read_text())
        metrics=report['metrics']
        self.assertIsNone(metrics['routing_accuracy'])
        self.assertIsNone(metrics['average_confidence'])
        self.assertIsNone(metrics['predicate_errors'])
        self.assertEqual(metrics['total_tokens'],0)
        self.assertEqual(metrics['calls_attempted'],0)
        self.assertEqual(metrics['fallback_rate'],1)

    def test_tracked_experiment_has_no_credential_assignments(self):
        for path in HERE.rglob('*'):
            if not path.is_file() or any(x in path.parts for x in ('runs','__pycache__','evidence')): continue
            self.assertIsNone(adapter.SECRET_ASSIGNMENT.search(path.read_text(encoding='utf-8')),str(path))


if __name__=='__main__': unittest.main()
