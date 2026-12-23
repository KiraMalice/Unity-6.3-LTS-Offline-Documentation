---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.GetOrCreateClient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.GetOrCreateClient.html"
source_sha256: d781635515a00fae235a767c9cf4614cb99a8a3ca2401e720a00f7eb8e10d89f
---

# [ChannelClient](MPE.ChannelClient.md).GetOrCreateClient

## Declaration

```csharp
public static MPE.ChannelClient GetOrCreateClient(string channelName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The name of the channel to open. This matches the last part of a WebSocket URL. For example, "127.0.0.1:9090/<channelName>". |

### Returns

**ChannelClient**
Instance of the newly-created or existing ChannelClient.

### Description

Creates a new ChannelClient on a specific channel. If a client already exists, this method gets the client.

This method does not automatically start clients that it creates. For information about starting a client, see [ChannelClient.Start](MPE.ChannelClient.Start.md).
