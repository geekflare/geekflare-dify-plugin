from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.utils import invoke, site_scope


class GeekflareCrawlTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = tool_parameters
        try:
            payload = site_scope(params, default_pages=20, max_pages=500)
        except ValueError as e:
            yield self.create_text_message(str(e))
            return
        render_js = params.get("render_js")
        payload["format"] = params.get("format") or "markdown"
        payload["renderJS"] = None if render_js is None else bool(render_js)
        yield from invoke(self, "crawl/sync", payload)
