---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.Start.html"
source_sha256: dc666092b004c20a21ac6f099b1905bb80d21e36b4f9a18f62d31e88cd4ef2f0
---

# [ChannelService](MPE.ChannelService.md).Start

## Declaration

```csharp
public static void Start();
```

### Description

Starts the ChannelService. After you start the ChannelService it listens to connection at the URL provided by: <ChannelService Address>:<ChannelServicePort>/<channelName>, for example, 127.0.0.1:9976/events. See [ChannelService.GetAddress](MPE.ChannelService.GetAddress.md) and ChannnelService.GetPort.
