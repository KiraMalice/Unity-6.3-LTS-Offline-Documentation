---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IRealtime.EarlyProcessing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IRealtime.EarlyProcessing.html"
source_sha256: 6c6fbfb8ecd800aebe19923aee9a005749a14a826e71f9ab7ec01d7b8741fc6e
---

# [RootOutputInstance.IRealtime](Audio.RootOutputInstance.IRealtime.md).EarlyProcessing(RealtimeContext,Pipe)

## Declaration

```csharp

```

### Returns

**void**
Optionally an async dependency that will be fed into every other RootOutputInstance.IRealtime

### Description

Perform any tasks necessary before any other resource managed by this [RootOutputInstance](Audio.RootOutputInstance.md) is being used by anything else.

For instance, a [GeneratorInstance](Audio.GeneratorInstance.md) hardware input may sample its data here once, and that would then be available afterwards
without changing for this mixing update.
