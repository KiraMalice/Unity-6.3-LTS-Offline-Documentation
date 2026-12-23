---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.UnregisterMessageHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.UnregisterMessageHandler.html"
source_sha256: 54bca66d0b8a9fb185104803e7602333e7b0c63de94c89de73937c4685c27420
---

# [ChannelClient](MPE.ChannelClient.md).UnregisterMessageHandler

## Declaration

```csharp
public void UnregisterMessageHandler(Action<string> handler);
```

## Declaration

```csharp
public void UnregisterMessageHandler(Action<byte[]> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The handler to unregister. |

### Description

Unregisters a specific channel handler from a ChannelClient.
