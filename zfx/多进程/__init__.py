"""用多个进程分担独立计算，支持进程池、子进程通信、共享计数和协作停止。

Windows 中把池和子进程的启动放进 if __name__ == "__main__": 保护块，
目标函数定义在模块顶层。限并发执行任务 返回按输入顺序排列的结果。
池的提交、等待、取消和逐项读取接口与多线程分类通用。
"""

from .共享值_累加 import 共享值_累加 as 共享值_累加
from .创建停止事件 import 创建停止事件 as 创建停止事件
from .创建共享值 import 创建共享值 as 创建共享值
from .创建有界信号量 import 创建有界信号量 as 创建有界信号量
from .创建管理器 import 创建管理器 as 创建管理器
from .创建进程池 import 创建进程池 as 创建进程池
from .创建进程锁 import 创建进程锁 as 创建进程锁
from .创建进程队列 import 创建进程队列 as 创建进程队列
from .取可用CPU数 import 取可用CPU数 as 取可用CPU数
from .取当前进程信息 import 取当前进程信息 as 取当前进程信息
from .启动进程 import 启动进程 as 启动进程
from .查询进程状态 import 查询进程状态 as 查询进程状态
from .等待多个进程结束 import 等待多个进程结束 as 等待多个进程结束
from .等待进程结束 import 等待进程结束 as 等待进程结束
from .终止进程 import 终止进程 as 终止进程
from .进程是否运行 import 进程是否运行 as 进程是否运行
from .限并发执行任务 import 限并发执行任务 as 限并发执行任务

# 以下任务和队列操作也适用于线程，两个分类共用实现。
from ..多线程.任务是否完成 import 任务是否完成 as 任务是否完成
from ..多线程.取任务结果 import 取任务结果 as 取任务结果
from ..多线程.取消任务 import 取消任务 as 取消任务
from ..多线程.按完成顺序取任务 import 按完成顺序取任务 as 按完成顺序取任务
from ..多线程.提交任务 import 提交任务 as 提交任务
from ..多线程.等待一组任务 import 等待一组任务 as 等待一组任务
from ..多线程.逐项获取执行结果 import 逐项获取执行结果 as 逐项获取执行结果
from ..多线程.队列_尝试取出 import 队列_尝试取出 as 队列_尝试取出
from ..多线程.队列_尝试放入 import 队列_尝试放入 as 队列_尝试放入
