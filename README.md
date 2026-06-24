# Astral Sigil: Pixel Covenant  
## 星痕刻印：像素契约

> 一个面向“二游角色机制二创”的轻量级像素小游戏原型项目。  
> 用角色设定、技能描述、战斗气质，转化成可玩的 2D 像素小游戏 Demo。

---

## 1. 项目定位

**中文名**：星痕刻印：像素契约  
**英文名**：Astral Sigil: Pixel Covenant  
**项目简称**：ASPC

这个项目不是要直接复刻任何商业二游，也不是做大型 RPG。  
它的目标很明确：

> 每次选择一个角色原型，把角色的“战斗幻想”转化成一个 30 秒到 3 分钟的小型像素玩法 Demo。

例如：

- 风属性高速角色 → 冲刺、残影、风刃、闪避奖励
- 火属性爆发角色 → 蓄力、范围爆炸、过热风险
- 冰属性控制角色 → 冻结、减速、区域封锁
- 雷属性连击角色 → 连锁电击、节奏攻击、能量叠层
- 治疗/辅助角色 → 守护目标、净化、阵地防御

---

## 2. 当前版本内容

当前仓库提供一个最小可运行原型：

- Python + Pygame
- 一个玩家角色
- 移动、普攻、冲刺技能
- 敌人自动追踪
- 生命值、能量值、击杀数
- 60 秒生存胜利条件
- JSON 角色数据读取
- 无官方素材，全部使用占位像素图形

---

## 3. 技术栈

- Python 3.10+
- Pygame 2.x

不使用 Unity。  
不追求一开始就工程化到窒息。先让角色“动起来”，这才是第一要务。

---

## 4. 快速启动

### Windows / PowerShell

```powershell
cd AstralSigilPixelCovenant
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_game.py
```

### Windows / 双击方式

也可以直接双击：

```text
start_windows.bat
```

首次运行会自动创建虚拟环境并安装依赖。

---

## 5. 操作方式

| 按键 | 作用 |
|---|---|
| W / A / S / D | 移动 |
| J | 普攻 |
| K | 冲刺技能 |
| R | 游戏结束后重开 |
| ESC | 退出 |

---

## 6. 项目结构

```text
AstralSigilPixelCovenant/
├─ README.md
├─ requirements.txt
├─ pyproject.toml
├─ run_game.py
├─ start_windows.bat
├─ .gitignore
│
├─ src/
│  └─ astral_sigil/
│     ├─ __init__.py
│     ├─ main.py
│     ├─ config.py
│     ├─ data_loader.py
│     ├─ entities.py
│     ├─ combat.py
│     ├─ ui.py
│     └─ utils.py
│
├─ data/
│  └─ characters/
│     └─ example_wind_sigil.json
│
├─ assets/
│  ├─ README.md
│  ├─ sprites/
│  └─ sounds/
│
├─ docs/
│  ├─ PROJECT_CHARTER.md
│  ├─ CHARACTER_DESIGN_TEMPLATE.md
│  ├─ GAME_DESIGN_TEMPLATE.md
│  ├─ FANWORK_POLICY.md
│  └─ GITHUB_SETUP.md
│
└─ tools/
   └─ new_character_template.json
```

---

## 7. 后续开发路线

### Phase 1：角色机制原型

目标是做出多个“单角色玩法 Demo”。

每个角色只做：

- 1 个核心机制
- 1 个普攻
- 1 个技能
- 1 个胜利条件
- 1 个失败条件

### Phase 2：角色模板系统

把角色 JSON 数据做成统一格式，让新角色可以快速接入。

### Phase 3：像素素材替换

先用方块和简单形状跑通玩法，后续再替换成原创像素素材。

### Phase 4：Godot 迁移候选

如果以后 Pygame 原型足够多，再考虑把成熟玩法迁移到 Godot。  
现在不要急，先把第一个 Demo 做出来。

---

## 8. 版权与二创原则

本项目默认使用原创占位素材。  
如果参考商业二游角色，请遵守：

- 不使用官方立绘
- 不使用官方音乐
- 不使用官方语音
- 不直接商用
- 公开展示时尽量改名、改外观、改设定
- 保留“灵感来源”，不要 1:1 复制

精神可以继承，脸不要偷。  
这句话很土，但很救命。

---

## 9. 给 ChatGPT 的角色转化 Prompt

```text
我要为《Astral Sigil: Pixel Covenant / 星痕刻印：像素契约》制作一个角色像素小游戏原型。

角色资料如下：
【角色名】
【来源游戏】
【属性】
【武器/战斗方式】
【普通攻击】
【技能】
【大招】
【被动】
【角色性格】
【视觉关键词】

请你帮我输出：
1. 角色核心幻想
2. 适合的小游戏类型
3. 核心玩法循环
4. 操作方式
5. 技能转化方案
6. 第一版最小可行 Demo 范围
7. JSON 角色数据
8. Python/Pygame 实现建议
```
