# Deploy：深时档案 / Deep Time Archive

## 一、创建 GitHub 仓库时这样填

| 字段 | 建议 |
|---|---|
| Owner / 所有者 | `shiduqiejiankangdepaxing` |
| Repository name / 仓库名称 | `deep-time-archive` |
| Description / 描述 | 《深时档案 / Deep Time Archive》— 把地球 4.54 Ga 压缩成一天的暗色视觉档案。HTML/CSS/WebGL，滚动视差、3D 封面流与 24 小时深时表盘。 |
| Visibility / 可见性 | **Public / 公开**（免费 GitHub Pages 需要公开仓库） |
| Add README / 添加 README | **关闭**（仓库已经有 README.md） |
| Add .gitignore / 添加 .gitignore | **无 / 关闭**（仓库已经有 .gitignore） |
| Choose a license / 许可证 | **None / 无**（个人作品默认保留版权；如果你希望别人复用代码，见文末） |

推荐 Topics：`deep-time`、`geology`、`webgl`、`creative-coding`、`scroll-animation`、`visual-archive`、`portfolio`。

预计线上地址：

```text
https://shiduqiejiankangdepaxing.github.io/deep-time-archive/
```

## 二、上传文件

把**下面这些内容放在仓库根目录**（不要多套一层 `深时档案/` 文件夹）：

```text
index.html                 ← 站点入口，必须保留这个文件名
assets/                    ← images + fonts，缺一不可
README.md
DEPLOY.md
preview.png                ← 仓库首页预览图
.nojekyll                  ← 阻止 GitHub Pages 走 Jekyll 处理
.gitignore
深时档案.html              ← 可选：单文件离线版，方便直接下载
构建单文件.py              ← 可选：重新生成单文件的脚本
```

`截图/` 已在 `.gitignore` 中忽略，不需要上传。

## 三、命令推送（推荐）

在 `深时档案` 文件夹中执行：

```powershell
cd "C:\Users\HP\Documents\deepseek-harness\default-workspace\深时档案"
git init -b main
git add .
git commit -m "feat: Deep Time Archive"
git remote add origin https://github.com/shiduqiejiankangdepaxing/deep-time-archive.git
git push -u origin main
```

如果创建仓库时误加了 README / .gitignore / license，先执行：

```powershell
git pull --rebase origin main
```

再推送。

## 四、开启 GitHub Pages

1. 打开仓库 → **Settings**
2. 左侧 **Pages**
3. Build and deployment → Source 选择 **Deploy from a branch**
4. Branch 选择 **main**，目录选择 **/(root)**
5. 点击 **Save**
6. 等 1–2 分钟，访问上面的线上地址

## 五、上线验收

- 首屏 `DEEP TIME` 是否出现
- 开屏动画是否自动进入；`?nointro=1` 可跳过
- 15 张图片是否全部加载
- 鼠标：原生光标应始终可见，自定义外环应在移动后出现
- 滚动：背景光晕、封面、馆藏、全幅峡谷是否有不同幅度视差
- 390px 手机宽度是否无横向滚动
- 控制台无 error，Network 无外部请求

## 六、许可证建议

- **个人展览 / 作品集**：选 **None**，保留版权即可。
- 如果希望别人复用代码：选 **MIT**，但在 README 里补充一句：图片、文字和视觉设计不随 MIT 授权，仅用于浏览。
