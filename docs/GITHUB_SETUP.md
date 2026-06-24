# GitHub Setup  
# 放进 GitHub 的步骤

## 1. 解压项目

把 `AstralSigilPixelCovenant` 文件夹放到你平时放项目的位置，例如：

```text
C:\Users\你的用户名\GitHub\AstralSigilPixelCovenant
```

## 2. 初始化 Git

PowerShell 进入项目目录：

```powershell
cd C:\Users\你的用户名\GitHub\AstralSigilPixelCovenant
git init
git add .
git commit -m "Initial commit: Astral Sigil Pixel Covenant"
```

## 3. GitHub 创建仓库

仓库名建议：

```text
AstralSigilPixelCovenant
```

不要勾选自动生成 README，因为本项目已经有 README。

## 4. 关联远程仓库

把下面的 URL 换成你的 GitHub 仓库地址：

```powershell
git remote add origin https://github.com/YOUR_NAME/AstralSigilPixelCovenant.git
git branch -M main
git push -u origin main
```

## 5. 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_game.py
```

或者双击：

```text
start_windows.bat
```
