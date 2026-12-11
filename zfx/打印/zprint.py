"""调试打印的历史导入入口，保留共享的输出开关。"""

_enabled = True

if __package__:
    from .打印_调试_开启 import 打印_调试_开启
    from .打印_调试_关闭 import 打印_调试_关闭
    from .打印_调试_普通打印 import 打印_调试_普通打印
    from .打印_调试_强制打印 import 打印_调试_强制打印
else:
    from 打印_调试_开启 import 打印_调试_开启
    from 打印_调试_关闭 import 打印_调试_关闭
    from 打印_调试_普通打印 import 打印_调试_普通打印
    from 打印_调试_强制打印 import 打印_调试_强制打印
