---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.GetChannelClientInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.GetChannelClientInfo.html"
source_sha256: 44adff4f7b6b9d8ee4f57d2ce09dfaea66acaffc7cc5840f329776842892842d
---

# [ChannelClient](MPE.ChannelClient.md).GetChannelClientInfo

## Declaration

```csharp
public MPE.ChannelClientInfo GetChannelClientInfo();
```

## Declaration

```csharp
public static MPE.ChannelClientInfo GetChannelClientInfo(string channelName);
```

## Declaration

```csharp
public static MPE.ChannelClientInfo GetChannelClientInfo(int clientId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channelName | The name of the channel to get information about. |
| clientId | The ID of the channel to get information about. |

### Returns

**ChannelClientInfo**
A structure that describes the channel.

### Description

Gets the ChannelClientInfo for a specific channel.
