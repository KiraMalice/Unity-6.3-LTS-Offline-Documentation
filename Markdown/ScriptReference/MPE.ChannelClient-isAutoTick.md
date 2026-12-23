---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient-isAutoTick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient-isAutoTick.html"
source_sha256: 6c8329771cd79a00488ede7647c64f91cb22c0c07a4e146b9d5b3251cd525925
---

# [ChannelClient](MPE.ChannelClient.md).isAutoTick

## Declaration

```csharp
public bool isAutoTick;
```

### Description

Specifies whether Unity processes (ticks) this ChannelClient's incoming and outgoing messages automatically, or the user processes (ticks) them manually, either in the main thread or a dedicated thread.

This property is read only. For information about starting a ChannelClient in auto tick mode, see [ChannelClient.Start](MPE.ChannelClient.Start.md).
