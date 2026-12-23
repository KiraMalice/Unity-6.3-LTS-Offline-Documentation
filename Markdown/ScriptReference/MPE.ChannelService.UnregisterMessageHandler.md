---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.UnregisterMessageHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.UnregisterMessageHandler.html"
source_sha256: 85c4bcd9f8d352d187dd57a176d3830549ef35246ab62447bba05eefd129f35e
---

# [ChannelService](MPE.ChannelService.md).UnregisterMessageHandler

## Declaration

```csharp
public static void UnregisterMessageHandler(string channelName,
Action<int,byte[]> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The channel to stop processing messages on. |
| handler | The handler to unregister. |

### Description

Unregisters a specific handler from a Channel.
