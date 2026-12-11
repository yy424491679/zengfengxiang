"""验证用户通过 zfx 顶层分类完成配置、导表、打包和还原的完整流程。"""

import tempfile
import unittest
from pathlib import Path

import zfx


class 发布与还原测试(unittest.TestCase):
    def test_配置驱动的采集记录往返(self):
        with tempfile.TemporaryDirectory() as 临时目录:
            根 = Path(临时目录)
            工作区 = 根 / "采集数据"
            工作区.mkdir()
            设置 = 工作区 / "app.ini"
            设置.write_bytes(b"; local settings\r\n[Export]\r\nBatchSize = 2\r\n")
            新增 = zfx.配置文件.补齐默认配置(设置, {"Export": {"BatchSize": 500, "Enabled": "true"}})
            self.assertEqual(新增, 1)
            self.assertTrue(zfx.配置文件.读取开关(设置, "Export", "Enabled"))
            self.assertTrue(zfx.配置文件.批量写入配置项(设置, "Export", {"BatchSize": 1}))
            self.assertIn(b"; local settings\r\n[Export]\r\nBatchSize = 1", 设置.read_bytes())

            表格 = 工作区 / "用户.csv"
            第一条 = {"用户ID": "0007", "昵称": "甲", "留言": '含逗号,"引号"\n和换行'}
            第二条 = {"留言": "", "昵称": "乙", "用户ID": "0013"}
            zfx.CSV.追加一行(表格, 第一条)
            zfx.CSV.追加多行(表格, [第二条])
            (工作区 / "运行.log").write_text("本地调试", encoding="utf-8")

            备份 = 根 / "备份.zip"
            zfx.压缩包.压缩目录(工作区, 备份, 保留顶层目录=False, 排除规则=["*.log"])
            self.assertEqual(set(zfx.压缩包.列出成员(备份)), {"app.ini", "用户.csv"})
            self.assertTrue(zfx.压缩包.校验完整性(备份))
            self.assertEqual(zfx.压缩包.读取包内字节(备份, "用户.csv"), 表格.read_bytes())

            恢复到 = 根 / "恢复"
            zfx.压缩包.解压全部(备份, 恢复到)
            每批行数 = zfx.配置文件.读取整数(恢复到 / "app.ini", "Export", "BatchSize")
            self.assertEqual(每批行数, 1)
            批次 = list(zfx.CSV.分批读取(恢复到 / "用户.csv", 每批行数=每批行数))
            self.assertEqual(批次, [[第一条], [第二条]])


if __name__ == "__main__":
    unittest.main()
