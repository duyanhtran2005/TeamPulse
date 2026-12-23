import sys
import json
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import integrations


class ProviderErrorsTests(unittest.TestCase):
    def test_truncated_model_output_falls_back_in_same_request(self):
        text = 'Build a comments dashboard with CSV export.'
        request = integrations.Suggestion('blue:gemini-4-hydrogen', [{'filename': 'spec.txt', 'text': text}])
        complete = {'choices': [{'finish_reason': 'stop', 'message': {'content': json.dumps({'tasks': [
            {'title': 'Dashboard', 'description': 'Mục tiêu: hiển thị. Hướng làm: đọc CSV. Bàn giao: dashboard.', 'document': 1, 'evidence': text}
        ]})}}]}
        partial = {'choices': [{'finish_reason': 'length', 'message': {'content': '{"tasks":['}}]}
        with patch.object(integrations, 'scope_chain', return_value=[('blue_decision', 'scope')]), \
             patch.object(integrations.Suggestion, 'check_scope', return_value={1: text}), \
             patch.object(integrations, 'task_chain', return_value=[('blue', 'gemini-4-hydrogen'), ('blue', 'gemini-3.8-flash')]), \
             patch.object(integrations, 'blue_request', side_effect=[partial, complete]) as provider:
            result = request.generate()
        self.assertEqual(result['model'], 'blue:gemini-3.8-flash')
        self.assertEqual(result['tasks'][0]['source'], 'spec.txt')
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args_list[0].args[1]['max_tokens'], 10000)

    def test_timeout_is_distinct_from_connectivity_without_leaking_credentials(self):
        for error in (TimeoutError(), URLError(TimeoutError())):
            with self.subTest(error=type(error).__name__), patch.object(integrations, 'urlopen', side_effect=error):
                with self.assertRaises(integrations.ServiceError) as raised:
                    integrations.http_json('https://example.invalid', 'private-test-key', timeout=90, provider_label='Blue LLM')
                self.assertEqual(raised.exception.status, 504)
                self.assertIn('90', str(raised.exception))
                self.assertNotIn('private-test-key', str(raised.exception))
        with patch.object(integrations, 'urlopen', side_effect=URLError('private-test-key')):
            with self.assertRaises(integrations.ServiceError) as raised:
                integrations.http_json('https://example.invalid', 'private-test-key')
            self.assertEqual(raised.exception.status, 503)
            self.assertNotIn('private-test-key', str(raised.exception))
