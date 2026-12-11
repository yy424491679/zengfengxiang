"""用线程同时处理文件、网络和其他需要等待的工作。

第一次使用可从 限并发执行任务 开始：传入目标函数和参数清单，按输入顺序取得结果。
需要超时、取消或观察进度时，用 with 创建线程池，再用 提交任务 取得任务对象。
创建停止事件 可让正在工作的线程在检查点主动退出。
"""

from .任务是否完成 import 任务是否完成 as 任务是否完成
from .创建信号量 import 创建信号量 as 创建信号量
from .创建停止事件 import 创建停止事件 as 创建停止事件
from .创建线程本地存储 import 创建线程本地存储 as 创建线程本地存储
from .创建线程池 import 创建线程池 as 创建线程池
from .创建线程锁 import 创建线程锁 as 创建线程锁
from .创建线程队列 import 创建线程队列 as 创建线程队列
from .取任务结果 import 取任务结果 as 取任务结果
from .取当前线程名称 import 取当前线程名称 as 取当前线程名称
from .取消任务 import 取消任务 as 取消任务
from .启动线程 import 启动线程 as 启动线程
from .安全打印 import 安全打印 as 安全打印
from .延时执行 import 延时执行 as 延时执行
from .按完成顺序取任务 import 按完成顺序取任务 as 按完成顺序取任务
from .提交任务 import 提交任务 as 提交任务
from .等待一组任务 import 等待一组任务 as 等待一组任务
from .等待多个线程结束 import 等待多个线程结束 as 等待多个线程结束
from .等待线程结束 import 等待线程结束 as 等待线程结束
from .线程是否运行 import 线程是否运行 as 线程是否运行
from .逐项获取执行结果 import 逐项获取执行结果 as 逐项获取执行结果
from .队列_尝试取出 import 队列_尝试取出 as 队列_尝试取出
from .队列_尝试放入 import 队列_尝试放入 as 队列_尝试放入
from .限并发执行任务 import 限并发执行任务 as 限并发执行任务
