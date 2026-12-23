---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.Bake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.Bake.html"
source_sha256: 8f1db31e7eb0b77321edde2e093bb6d239cf828607b041538e69ef32d7d26373
---

# [Lightmapping](Lightmapping.md).Bake

## Declaration

```csharp
public static bool Bake();
```

### Returns

**bool**
Returns true if the bake ran successfully. Will return false and print a warning message if it's not possible to start the bake.

### Description

Starts a synchronous bake job.

Returns when the lightmapping has finished. [bakeStarted](Lightmapping-bakeStarted.md) will be called when the bake starts, and [bakeCompleted](Lightmapping-bakeCompleted.md) when it is done.  
Only works in [Lightmapping.GIWorkflowMode.OnDemand](Lightmapping.GIWorkflowMode.OnDemand.md) mode.   
  
For asynchronous bakes see [BakeAsync](Lightmapping.BakeAsync.md).
