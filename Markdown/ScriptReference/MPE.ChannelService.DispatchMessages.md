---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelService.DispatchMessages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelService.DispatchMessages.html"
source_sha256: 2c9b1f15432b02e9b6f0ec5f6a75b058ac56e23c457ecde6f759bbad6728f793
---

# [ChannelService](MPE.ChannelService.md).DispatchMessages

## Declaration

```csharp
public static void DispatchMessages();
```

### Description

Dispatches any messages that have been received since the last dispatch. This happens automatically every editor tick, but this method can be used to force dispatching to occur during thread-blocking operations.
