---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClientInfo-connectionId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClientInfo-connectionId.html"
source_sha256: 3ca1c513395d1e3f4d38f9377b0042ebaed14b1bf72e7501d16e97db161c31ba
---

# [ChannelClientInfo](MPE.ChannelClientInfo.md).connectionId

## Declaration

```csharp
public int connectionId;
```

### Description

The ChannelClient's connection ID.

The [ChannelService](MPE.ChannelService.md) sends this connection ID when is establishes a connection. It sends the ID during the handshake. The connection allows multiple ChannelClients on the same channelName to identify themselves.
