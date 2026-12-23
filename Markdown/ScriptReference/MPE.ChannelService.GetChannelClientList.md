---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.GetChannelClientList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.GetChannelClientList.html"
source_sha256: 472f99e4516c8de719712179afee05d902ab5e94c9ae9091f75f3da51a5ab529
---

# [ChannelService](MPE.ChannelService.md).GetChannelClientList

## Declaration

```csharp
public static ChannelClientInfo[] GetChannelClientList();
```

### Returns

**ChannelClientInfo[]**
A list that contains the ChannelInfo for every channel client.

### Description

Gets a list of all channel clients connected to the [ChannelService](MPE.ChannelService.md).

This method lists all connections to the [ChannelService](MPE.ChannelService.md), regardless of which channels they are connected to. For example, the "events" channel might have multiple [ChannelClient](MPE.ChannelClient.md)s connected to it.
