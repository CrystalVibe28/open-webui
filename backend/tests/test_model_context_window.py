import os
import tempfile
import unittest

os.environ.setdefault('WEBUI_SECRET_KEY', 'context-window-test-key')
if 'DATA_DIR' not in os.environ:
    os.environ['DATA_DIR'] = tempfile.mkdtemp()
os.environ.setdefault('OFFLINE_MODE', 'true')

from open_webui.models.models import ModelMeta
from open_webui.utils.models import inherit_context_windows


def model(model_id, base_id=None, window=None):
    return {'id': model_id, 'info': {'base_model_id': base_id, 'meta': {'context_window': window}}}


class ModelContextWindowTest(unittest.TestCase):
    def test_chain_and_overrides(self):
        base = model('llama:latest', window=8192)
        parent = model('parent', 'llama')
        child = model('child', 'parent')
        own = model('own', 'llama:latest', 2048)
        grandchild = model('grandchild', 'own')
        router = {**model('router', window=4096), 'router': True, 'owned_by': 'router'}
        routed = model('routed', 'router')
        child['info']['meta'] = parent['info']['meta']
        shared_meta = parent['info']['meta']

        inherit_context_windows(
            [child, grandchild, own, parent, routed, router, base],
            {'llama': base, 'llama:latest': base, 'router': router},
        )

        for entry, expected in [(parent, 8192), (child, 8192), (own, 2048), (grandchild, 2048), (routed, 4096)]:
            self.assertEqual(entry['info']['meta']['context_window'], expected)
        self.assertIsNone(shared_meta['context_window'])

    def test_cycle_and_missing_base(self):
        entries = [model('a', 'b'), model('b', 'a'), model('orphan', 'missing')]
        inherit_context_windows(entries, {})
        for entry in entries:
            self.assertIsNone(entry['info']['meta']['context_window'])

    def test_base_without_info(self):
        base = {'id': 'base'}
        child = model('child', 'base')
        inherit_context_windows([base, child], {'base': base})
        self.assertIsNone(child['info']['meta']['context_window'])

    def test_tagless_fallback(self):
        base = model('llama3:8b', window=8192)
        child = model('child', 'llama3:latest')
        inherit_context_windows([base, child], {'llama3': base, 'llama3:8b': base})
        self.assertEqual(child['info']['meta']['context_window'], 8192)

    def test_zero_is_unset(self):
        self.assertIsNone(ModelMeta(context_window=0).context_window)
