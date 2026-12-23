---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IRealtime.RemovedFromProcessing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IRealtime.RemovedFromProcessing.html"
source_sha256: e7a1d7b818fbfaf2e3135348f1c05aa9485b4689b9661f479e129de7055005f4
---

# [RootOutputInstance.IRealtime](Audio.RootOutputInstance.IRealtime.md).RemovedFromProcessing

## Declaration

```csharp
public void RemovedFromProcessing();
```

### Description

Called potentially after a sequence of [ProcessorInstance.IRealtime.Update](Audio.ProcessorInstance.IRealtime.Update.md),
when a [ProcessorInstance](Audio.ProcessorInstance.md) has been disposed from eg. [ControlContext.Destroy](Audio.ControlContext.Destroy.md).

This is a chance to sync any work done or ongoing before leaving the processing thread.
This will always be called after EndProcessing.
