---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping.Bake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping.Bake.html"
source_sha256: 10d087214f46ca192cfcd5b7d953dbc384e1fd2e270c83b46288bb32651a3eb0
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).Bake

## Declaration

```csharp
public static bool Bake(SceneManagement.Scene targetScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetScene | The Scene to generate lighting data for. |

### Returns

**bool**
Returns true if Unity successfully completes the lighting bake job. Returns false if Unity does not successfully complete the lighting bake job.

### Description

Starts a synchronous lighting bake job for the target Scene.

Unity generates lighting data for the target Scene only, but Lights, Renderers, Terrains and emissive Materials from all open Scenes contribute to the lighting. Note that Renderers and Terrains contribute to the lighting only if their [StaticEditorFlags.ContributeGI](StaticEditorFlags.ContributeGI.md) flag is enabled.  
  
Unity calls [bakeStarted](Lightmapping-bakeStarted.md) when it starts the bake, and [bakeCompleted](Lightmapping-bakeCompleted.md) when it completes the bake. This function returns when Unity completes the bake. If the bake was not successful, Unity prints a warning to the console.  
  
Note that Unity only performs the bake if Lightmapping.giWorkflowMode is set to [Lightmapping.GIWorkflowMode.OnDemand](Lightmapping.GIWorkflowMode.OnDemand.md). If this is not the case, this function immediately returns false.  
  
For asynchronous bakes see [BakeAsync](Lightmapping.BakeAsync.md).  
  
Additional resources: [Scene](SceneManagement.Scene.md).
