---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.Scene.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.Scene.RegisterEngine.html"
source_sha256: d3b5a90ea37686436ac09f30d0884adf0b020d285c563341c55eb9ac12b98ce4
---

**Removed**

# [Scene](SearchService.Scene.md).RegisterEngine

## Declaration

```csharp
Obsolete 


public static void RegisterEngine(ISceneSearchEngine engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The Scene search engine to register. |

### Description

Registers a Scene search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: SearchService.Scene.UnregisterEngine.
