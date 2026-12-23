---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ProjectSearch.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ProjectSearch.RegisterEngine.html"
source_sha256: 873a7133828a0f02158da3dd3e8bb02ca94f5af46b79c8dc5947715253e16602
---

# [ProjectSearch](SearchService.ProjectSearch.md).RegisterEngine

## Declaration

```csharp
public static void RegisterEngine(SearchService.IProjectSearchEngine engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The Project search engine to register. |

### Description

Registers a Project search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: [ProjectSearch.UnregisterEngine](SearchService.ProjectSearch.UnregisterEngine.md).
