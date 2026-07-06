# terminal-demo-script-planner-20260706

根据 CLI 示例生成安全可审查的终端演示脚本，帮助维护者录制一致的视频、GIF 或 asciinema。

## 解决的痛点
AI 编码 Agent、MCP 注册表、提示词包、依赖升级和开发者演示内容变化很快，团队经常来不及逐项审查。本工具提供一个很小的本地检查器，在发布前输出可操作报告。

## 为什么现在值得做
当前趋势显示：终端 AI Agent、MCP Server、Agent Skills、成本/安全审查、多媒体开发者内容都在进入日常工作流。轻量自动护栏比引入大型平台更容易落地。

## 安装
需要 Python 3.9+，无第三方依赖。

```bash
python terminal_demo_script_planner.py --help
```

## 运行
```bash
python terminal_demo_script_planner.py examples/sample_input.txt
```

如果是目录对比类工具，请使用 `examples/` 下的两个示例目录。

## 示例输出
```text
见 examples/expected_output.txt
```

## 自检
```bash
python tests/test_self.py
```

## 路线图
- 增加 SARIF 和 GitHub Actions 输出。
- 基于社区案例补充更多规则。
- 在保持默认离线的前提下增加可选网络检查。
- 打包成适合 pipx 安装的 CLI。

## License
MIT
