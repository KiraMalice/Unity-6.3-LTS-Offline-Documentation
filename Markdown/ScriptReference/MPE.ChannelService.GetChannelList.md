---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.GetChannelList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.GetChannelList.html"
source_sha256: a695fe6a72fa08a37dd203143b7300c08ef87397486758eec369869d46f1102f
---

# [ChannelService](MPE.ChannelService.md).GetChannelList

## Declaration

```csharp
public static ChannelInfo[] GetChannelList();
```

### Returns

**ChannelInfo[]**
A list that contains the ChannelInfo for every open channel.

### Description

Gets a list of channels open in the ChannelService. By default the ChannelService always has a "status" channel and an "events" channel.
