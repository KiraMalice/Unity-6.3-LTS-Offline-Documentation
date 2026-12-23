---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.BakeAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.BakeAsync.html"
source_sha256: 375e6edd65aa6309581c0274a4b8932649d21262cf2f020defbff2da00532f71
---

# [Lightmapping](Lightmapping.md).BakeAsync

## Declaration

```csharp
public static bool BakeAsync();
```

### Returns

**bool**
Returns true if the bake was successfully started. Will return false and print a warning message if it's not possible to start the bake.

### Description

Starts an asynchronous bake job.

The progress can be monitored via [isRunning](Lightmapping-isRunning.md) property. [bakeStarted](Lightmapping-bakeStarted.md) will be called when the bake starts, and [bakeCompleted](Lightmapping-bakeCompleted.md) when it is done.  
Only works in [Lightmapping.GIWorkflowMode.OnDemand](Lightmapping.GIWorkflowMode.OnDemand.md) mode.   
  
For synchronous bakes see [Bake](Lightmapping.Bake.md).
