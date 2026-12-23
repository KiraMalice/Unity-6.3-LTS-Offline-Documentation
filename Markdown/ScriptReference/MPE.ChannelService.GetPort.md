---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.GetPort.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.GetPort.html"
source_sha256: 19d29f938e02d922ef1a2db77d4082e444d452a53c6b8c51f79f2177590e2b22
---

# [ChannelService](MPE.ChannelService.md).GetPort

## Declaration

```csharp
public static int GetPort();
```

### Returns

**int**
The port number of the ChannelService.

### Description

Retrieves the port where the ChannelService runs. This port is chosen randomly when the ChannelService first starts. Alternatively you can specify the port from the command line, using the --ump-channel-service-port <portNumber> switch.
