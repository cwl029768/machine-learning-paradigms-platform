"""业务异常定义。

路由/服务层可以抛出 AppError，由全局异常处理器转换为统一 JSON。
"""

from __future__ import annotations


class AppError(Exception):
    """可预期的业务异常。"""

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        code: int | None = None,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.code = status_code if code is None else code
        super().__init__(message)
