---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.Send.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.Send.html"
source_sha256: fc1d199c47d292de52aa12b8438323baea92065caf64250916ec022afe59a7f6
---

# [ChannelService](MPE.ChannelService.md).Send

## Declaration

```csharp
public static void Send(int connectionId,
byte[] data);
```

## Declaration

```csharp
public static void Send(int connectionId,
string data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| connectionId | The connection ID. This matches ChannelClientInfo.channelClientId. |
| data | Data to send to the connected client. |

### Description

Sends a message to a specific connection. The message can be binary or UTF8.
