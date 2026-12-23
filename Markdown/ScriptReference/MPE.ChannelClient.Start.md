---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.Start.html"
source_sha256: 575328c1a58b194ed0c09baec4104ef156c5a14141325ce986ab944a8b34d722
---

# [ChannelClient](MPE.ChannelClient.md).Start

## Declaration

```csharp
public void Start(bool autoTick);
```

### Parameters

| Parameter | Description |
| --- | --- |
| autoTick | Specifies whether Unity processes (ticks) this ChannelClient's incoming and outgoing messages automatically, or the user processes (ticks) them manually, either in the main thread or a dedicated thread. |

### Description

Starts an existing ChannelClient so it listens to incoming and outgoing messages.
