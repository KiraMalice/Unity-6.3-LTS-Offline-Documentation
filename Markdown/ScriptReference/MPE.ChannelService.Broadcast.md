---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.Broadcast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.Broadcast.html"
source_sha256: a6ae87cee571bd44de4c849e9a304a0f52f8a0065bddf31d88e583adc4b2ac07
---

# [ChannelService](MPE.ChannelService.md).Broadcast

## Declaration

```csharp
public static void Broadcast(int channelId,
byte[] data);
```

## Declaration

```csharp
public static void Broadcast(int channelId,
string data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelId | The ID of the channel to send the message to. |
| data | The message to send. It can be binary or UTF8. |

### Description

Sends a message to all of a specific channel's [ChannelClient](MPE.ChannelClient.md) connections.
