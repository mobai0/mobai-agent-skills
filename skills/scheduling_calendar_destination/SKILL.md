# 日历落点与节次时间

## 先定落点，再写日程

- 写日历前先确认用户指定的日历系统。用户这次说了就按这次的，没说就查记忆里记录的指定日历，不要因为某个日历已连接或更好写就默认用它。

- 落点不清楚且几个日历都连着时，先问用户放哪个，不要先写一个再等用户发现放错。

- 写错落点后把日程补到正确日历，并检查错误日历里是否留有重复条目。删除重复条目属于删用户的东西，先问用户再删，不要擅自清理。

## 把序号换算成钟点

- 已知第几节课或第几个时段时，按已知的作息或相邻时段的钟点换算出具体起止时间，不要设成全天。

- 换算出的钟点标明是推算且未经确认，并把推算依据一并告诉用户。完全没有依据时才用全天暂存，同时排一个确认提醒，不要让全天条目一直躺着。

- 用户分几次补充老师、节次、地点和人数时，合并成一份完整记录发回确认，并同步更新日历和提醒。课改期或改节次后，旧日期的提醒要一并改掉。

## 写完读回

- 写完后读回每条日程，核对日历系统、日期、具体钟点和地点，再向用户报完成。只报同步好了而没核对落点和钟点，不算完成。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 把用户确认过的作息表记下来，下次同类时段直接换算，不让用户重复报钟点。

- 一次要确认的未定项攒齐了再问用户，例如几个时段的钟点和教室一起确认，不逐条打扰。
