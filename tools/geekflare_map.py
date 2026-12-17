from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import invoke, site_scope


class GeekflareMapTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            payload = site_scope(tool_parameters, default_pages=500, max_pages=10_000)
        except ValueError as e:
            yield self.create_text_message(str(e))
            return
        yield from invoke(self, "map", payload)
