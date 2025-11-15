# jisuanqi

#### 介绍
这是一个基于 Python 实现的简易命令行计算器，支持多种基本数学运算，并能记录计算历史，方便用户追溯之前的计算过程。
功能特点
支持多种运算：包括加法、减法、乘法、除法、取余、取整除法、幂运算
历史记录：自动保存所有计算过程到本地文件，可随时查看
输入校验：对用户输入的数字和操作选择进行合法性校验，确保程序稳定运行
精确计算：使用decimal模块处理数字，减少浮点数计算误差
这是一个基于 Python 实现的简易命令行计算器，支持多种基本数学运算，并能记录计算历史，方便用户追溯之前的计算过程。

#### 软件架构
软件架构说明
**功能特点**
- 支持多种运算：包括加法、减法、乘法、除法、取余、取整除法、幂运算
- 历史记录：自动保存所有计算过程到本地文件，可随时查看
- 输入校验：对用户输入的数字和操作选择进行合法性校验，确保程序稳定运行
- 精确计算：使用 `decimal` 模块处理数字，减少浮点数计算误差

#### 软件架构
本项目采用模块化设计，主要由两个模块组成：
- `ini.py`：定义了用户交互、输入校验、运算逻辑以及历史记录功能。
- `main.py`：整合 `ini.py` 的功能，实现主程序逻辑，支持循环计算和退出机制。

#### 安装教程
1. 确保已安装 Python 3.6 环境。
2. 克隆仓库到本地：
   ```bash
   git clone https://gitee.com/xue-haotong-1/jisuanqi.git
   ```
3. 进入项目目录并运行程序：
   ```bash
   cd jisuanqi
   python main.py
   ```

#### 使用说明

1.  xxxx
2.  xxxx
3.  xxxx
1. 运行程序后，会显示操作菜单（1-8）：
   - 1-7：选择不同的数学运算（加、减、乘、除、取余、取整除法、幂运算）
   - 8：查看历史记录
2. 根据提示输入对应选项，并输入两个数字进行运算。
3. 每次运算结果会自动保存到 `history.txt` 文件中。
4. 输入 `y` 或 `Y` 可继续计算，否则按任意键退出程序。

#### 参与贡献

1.  Fork 本仓库
2.  新建 Feat_xxx 分支
3.  提交代码
4.  新建 Pull Request

1. Fork 本仓库
2. 新建 Feat_xxx 分支
3. 提交代码
4. 新建 Pull Request

#### 特技

1.  使用 Readme\_XXX.md 来支持不同的语言，例如 Readme\_en.md, Readme\_zh.md
2.  Gitee 官方博客 [blog.gitee.com](https://blog.gitee.com)
3.  你可以 [https://gitee.com/explore](https://gitee.com/explore) 这个地址来了解 Gitee 上的优秀开源项目
4.  [GVP](https://gitee.com/gvp) 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目
5.  Gitee 官方提供的使用手册 [https://gitee.com/help](https://gitee.com/help)
6.  Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)
1. 使用 Readme_XXX.md 来支持不同的语言，例如 Readme_en.md, Readme_zh.md
2. Gitee 官方博客 [blog.gitee.com](https://blog.gitee.com)
3. 你可以 [https://gitee.com/explore](https://gitee.com/explore) 这个地址来了解 Gitee 上的优秀开源项目
4. [GVP](https://gitee.com/gvp) 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目
5. Gitee 官方提供的使用手册 [https://gitee.com/help](https://gitee.com/help)
6. Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)
\ No newline at end of file