---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.Tick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.Tick.html"
source_sha256: 44025f2d08d5eedffed47b4a2f1374bb812167ddb665f12e2a0ba8512237e94c
---

# [ChannelClient](MPE.ChannelClient.md).Tick

## Declaration

```csharp
public void Tick();
```

### Description

Ticks the ChannelClient. When you call this method, it checks whether any incoming messages from the server need to be processed, and whether any outgoing messages need to be sent to the server.

Call this method from the main thread. Call it only if auto-tick is set to false. If a ChannelClient is set to ChannelClient.IsAutoTick, Unity ticks it automatically in [EditorApplication.update](EditorApplication-update.md).
