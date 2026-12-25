---
title: "先配品牌、再做自动化；别押注私有 onboarding 接口"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# 先配品牌、再做自动化；别押注私有 onboarding 接口

Onboarding 是第一次进系统的引导。走正常浏览器流程，按设备逐个验证，不依据品牌名或旧接入矩阵下结论。

| 每个设备要查什么 | 要记下的结果 |
| --- | --- |
| 型号、区服、协议、是否需要配套网关 | 明确到设备型号和固件，不把品牌级经验推广到全系列 |
| 连接方式 | 本地、云端或两者；是否需要账户、人工授权、网关或特定网络 |
| 最小验收 | 实际实体 ID、手动控制与状态回报；断网时哪些功能还在，恢复网络后能否重连 |

### 示例：门打开，只在天黑时开走廊灯

先在 UI 单独点亮测试灯，再建规则。**触发器**决定什么时候开始（门打开），**条件**决定是否继续（天黑），**动作**决定控制谁（指定走廊灯）。在新测试场景装入前，把占位实体换成自己验证过的实体；不要把门锁、加热或报警设备拿来做练习。

```yaml
alias: 测试场景－门开后点亮走廊灯
triggers:
  - trigger: state
    entity_id: binary_sensor.test_door
    to: "on"
conditions:
  - condition: sun
    after: sunset
actions:
  - action: light.turn_on
    target:
      entity_id: light.test_hallway
mode: single
```

检查白天不触发、天黑能触发、门磁抖动或手动关灯后的表现；上面的条件仅用于验证「日落后」样例，不等同于覆盖整个跨午夜夜间。第二个房间复用时再做 Blueprint（有输入的模板）；需要把模式开关、动作脚本和自动化一起管理时再用 packages。模式变量记录的是逻辑状态，不保证设备已执行，用真实状态回报验收。[自动化触发器](https://www.home-assistant.io/docs/automation/trigger/)
