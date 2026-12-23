---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.Send.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.Send.html"
source_sha256: 2f492a4dfa02b43e2c6f32a8b35a0f90ab50dce30b86ea4ee70a7820a44c80b9
---

# [ChannelClient](MPE.ChannelClient.md).Send

## Declaration

```csharp
public void Send(string data);
```

## Declaration

```csharp
public void Send(byte[] data);
```

## Declaration

```csharp
public static void Send(int connectionId,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Data to send. |
| connectionId | The connection ID of the client sending the data. |

### Description

Sends an ASCII or binary message to the [ChannelService](MPE.ChannelService.md). Depending on how the channel's handler processes the message, it may also be sent to other connections.
