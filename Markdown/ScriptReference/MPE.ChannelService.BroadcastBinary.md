---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.BroadcastBinary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.BroadcastBinary.html"
source_sha256: f05a28760424f3251c1e9ad582206900161d7cbc7c2360f95a4ab89e7fedaa17
---

# [ChannelService](MPE.ChannelService.md).BroadcastBinary

## Declaration

```csharp
public static void BroadcastBinary(int channelId,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelId | The ID of the channel to send the message to. |
| data | The binary data to send. |

### Description

Sends a message to all of a specific channel's [ChannelClient](MPE.ChannelClient.md) connections.
