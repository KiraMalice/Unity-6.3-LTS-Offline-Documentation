---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.Project.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.Project.RegisterEngine.html"
source_sha256: fcd363dece7289c67497f80f3fa3841142e116c45e1e3d632498fc90f2d87fb5
---

**Removed**

# [Project](SearchService.Project.md).RegisterEngine

## Declaration

```csharp
Obsolete 


public static void RegisterEngine(SearchService.IProjectSearchEngine engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The Project search engine to register. |

### Description

Registers a Project search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: SearchService.Project.UnregisterEngine.
