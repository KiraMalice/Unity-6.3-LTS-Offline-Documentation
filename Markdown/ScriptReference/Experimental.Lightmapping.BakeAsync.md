---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping.BakeAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping.BakeAsync.html"
source_sha256: 3ee2a91e7d50c1dc9cafe05afa34c13c84bff675e0f182200688175265a00763
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).BakeAsync

## Declaration

```csharp
public static bool BakeAsync(SceneManagement.Scene targetScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetScene | The Scene to generate lighting data for. |

### Returns

**bool**
Returns true if Unity successfully starts the lighting bake job. Returns false if Unity does not successfully start the lighting bake job.

### Description

Starts an asynchronous lighting bake job for the target Scene.

Unity generates lighting data for the target Scene only, but Lights, Renderers, Terrains and emissive Materials from all open Scenes contribute to the lighting. Note that Renderers and Terrains contribute to the lighting only if their [StaticEditorFlags.ContributeGI](StaticEditorFlags.ContributeGI.md) flag is enabled.  
  
Unity calls [bakeStarted](Lightmapping-bakeStarted.md) when it starts the bake, and [bakeCompleted](Lightmapping-bakeCompleted.md) when it completes the bake. You can monitor the progress of the bake using the [isRunning](Lightmapping-isRunning.md) property. If Unity cannot start the bake, it prints a warning to the console.  
  
Note that Unity only performs the bake if Lightmapping.giWorkflowMode is set to [Lightmapping.GIWorkflowMode.OnDemand](Lightmapping.GIWorkflowMode.OnDemand.md). If this is not the case, this function immediately returns false.  
  
For synchronous bakes see [Bake](Lightmapping.Bake.md).  
  
Additional resources: [Scene](SceneManagement.Scene.md).
