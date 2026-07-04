<div align="center">
    <a href="https://docs.astrbot.app">
      <img src="./logo.png" width="180" height="180" alt="Logo">
    </a>
  </div>
</div>


<div align="center">

# astrbot_plugin_fakemsg

_⭐基于`AstrBot`的合并转发伪造消息插件⭐_

<a href="https://www.python.org/downloads/release/python-390/" class="badge">
<img src="https://img.shields.io/badge/python-3.8+-blue">
</a>
<a href="https://github.com/Cvandia/nonebot-plugin-fakemsg/blob/main/LICENSE" class="badge">
<img src="https://img.shields.io/badge/license-MIT-blue">
</a>
<a href="https://docs.astrbot.app" class="badge">
<img src="https://img.shields.io/badge/AstrBot-4.0+-red">
</a>
<a href="https://onebot.adapters.nonebot.dev" class="badge">
<img src="https://img.shields.io/badge/Onebot%2011-2.2.4+-green">
</a>
</div>

## ⭐ 介绍

<div align="center">  

## 目前仅支持文字格式消息伪造
</div>

> 什么？你也想让你朋友出糗？！来试试伪造他的消息吧，



<div align="center">

#### 纯AI生成修改 (>A<)修改自nonebot-plugin-fakemsg-main

</div>

## 💿 安装

<details>
<summary>安装</summary>

1. 下载本插件源码
2. 将 `astrbot_plugin_fakemsg` 文件夹复制到 AstrBot 的 `data/plugins` 目录下
3. 在 AstrBot WebUI 的插件管理中启用本插件

</details>
 
 <details>
 <summary>注意</summary>
 
 推荐使用 OneBot V11 适配器（如 NapCatQQ）配合本插件使用

</details>


## ⚙️ 配置

### 通过 WebUI 配置

在 AstrBot WebUI 的插件管理中找到本插件，点击"配置"按钮，可以设置以下参数：

|       配置         | 类型  | 默认值 |                     说明                     |
| :----------------: | :---: | :----: | :------------------------------------------: |
|   admin_qq_list    | list  |   空   | 管理员QQ列表，被添加的QQ无法被伪造消息 |
|    daily_limit     |  int  |   0    | 每日伪造消息限额，0表示无限制 |
| show_processing_msg | bool  |  true  | 接收到指令后是否回复"正在伪造消息……" |

**管理员保护机制**：当尝试伪造管理员的消息时，会提示"伟大的造物主无法被伪造消息"。

**每日限额机制**：当今日伪造消息数量达到上限时，会提示"今日伪造消息已达上限（X条），请明天再试"。

## ⭐ 使用
<details>
<summary>使用说明</summary>

> 指令格式：`/fake @群友 内容`

示例：
- `/fake @群友1 你好啊`
- `/fake @群友1 你好啊 @群友2 我很好！`

**支持识别`@xxx`的消息，可同时伪造多个群友的消息**

</details>

---

**注意**
> 指令触发方式是`/fake`命令，需要加指令前缀

## 🌙 目前以及未来
 - [x] 支持[NapcatQQ](https://github.com/NapNeko/NapCatQQ)伪造消息
 - [x] 支持[go-cqhttp](https://github.com/Mrs4s/go-cqhttp)伪造消息
 - [x] 支持`白名单`模式，仅管理员可伪造位于白名单账号的消息，建议填入Bot本身和管理员的账号
 - [ ] 支持`图片,卡片`等格式消息

<div align="center">

_喜欢记得点个[star](https://github.com/Cvandia/nonebot-plugin-fakemsg)哦!⭐_

</div>

## 💝 特别鸣谢

- [x] [AstrBot](https://github.com/AstrBotDevs/AstrBot): 本项目的基础，非常好用的聊天机器人框架。
- [x] [Nonebot](https://github.com/nonebot/nonebot2): 原项目的基础框架。
- [x] [Onebot](https://onebot.dev/): 统一的聊天机器人应用接口标准。