---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.Close.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.Close.html"
source_sha256: c01375ab50b5b3dc2449945b8597f43772a3841d123e8577318b4844ed0534b6
---

# [ChannelClient](MPE.ChannelClient.md).Close

## Declaration

```csharp
public void Close();
```

## Declaration

```csharp
public static void Close(string channelName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The name of the channel to close. |

### Description

Closes the [ChannelClient](MPE.ChannelClient.md). This closes the WebSocket client but not the Channel in the [ChannelService](MPE.ChannelService.md). Other [ChannelClient](MPE.ChannelClient.md)s can still connect on the same Channel.

For information about closing a channel permanently, see [ChannelService.CloseChannel](MPE.ChannelService.CloseChannel.md).
