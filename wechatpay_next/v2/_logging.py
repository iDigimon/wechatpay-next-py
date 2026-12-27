"""应用可选的 V2 签约日志保护."""

import logging
import re

_H5_QUERY = re.compile(
    r"(https://api2?\.mch\.weixin\.qq\.com/papay/(?:partner/)?h5entrustweb)\?\S+"
)


class H5EntrustLogFilter(logging.Filter):
    """由应用显式安装在 httpx 日志器上，隐藏 H5 纯签约查询串."""

    def filter(self, record: logging.LogRecord) -> bool:
        """只替换日志消息里的查询串，保留原始请求 URL 和 HTTP 状态.

        Args:
            record: HTTPX 生成的日志记录。

        Returns:
            始终允许处理记录，其他路径的日志不变。
        """
        if record.name == "httpx":
            message, matches = _H5_QUERY.subn(r"\1?[REDACTED]", record.getMessage())
            if matches:
                record.msg = message
                record.args = ()
        return True
