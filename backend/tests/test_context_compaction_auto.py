import os
import tempfile
import unittest
from unittest.mock import AsyncMock, patch

os.environ.setdefault('WEBUI_SECRET_KEY', 'context-compaction-test-key')
if 'DATA_DIR' not in os.environ:
    os.environ['DATA_DIR'] = tempfile.mkdtemp()
os.environ.setdefault('OFFLINE_MODE', 'true')

from open_webui.utils import context_compaction


class ContextCompactionAutoTest(unittest.IsolatedAsyncioTestCase):
    async def split(self, messages, auto):
        config = {'enable': True, 'auto': auto, 'token_threshold': 1, 'token_cap': 1, 'retention_percentage': 40}
        with patch.object(context_compaction, '_load_config', AsyncMock(return_value=config)):
            return await context_compaction.split_messages(messages, {})

    async def test_over_threshold(self):
        messages = [{'role': role, 'content': 'hello ' * 100} for role in ('user', 'assistant', 'user', 'assistant')]
        manual = await self.split(messages, auto=False)
        self.assertEqual(manual.compacted, [])
        self.assertEqual(manual.messages, messages)

        automatic = await self.split(messages, auto=True)
        self.assertEqual(automatic.compacted, messages[:2])
        self.assertEqual(automatic.messages, messages[2:])

    async def test_manual_only_applies_checkpoint(self):
        messages = [
            {'role': 'system', 'content': 'System prompt'},
            {'role': 'user', 'content': 'Earlier message'},
            {'role': 'assistant', 'content': 'Last reply', 'contextSummary': 'Earlier summary'},
            {'role': 'user', 'content': 'Next question'},
        ]
        result = await self.split(messages, auto=False)
        self.assertEqual(result.system_messages, messages[:1])
        self.assertEqual(result.summary, 'Earlier summary')
        self.assertEqual(result.messages, messages[2:])
        self.assertEqual(result.compacted, [])

    async def test_missing_auto_defaults_to_true(self):
        with patch.object(context_compaction.Config, 'get_many', AsyncMock(return_value={})):
            self.assertIs((await context_compaction._load_config())['auto'], True)
