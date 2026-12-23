---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorSearch.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorSearch.RegisterEngine.html"
source_sha256: 497fc9a5a1d6d9264136d530c460402949846a3b604a816811af33d3205b32d7
---

# [ObjectSelectorSearch](SearchService.ObjectSelectorSearch.md).RegisterEngine

## Declaration

```csharp
public static void RegisterEngine(SearchService.IObjectSelectorEngine engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The ObjectSelector search engine to register. |

### Description

Registers an ObjectSelector search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: [ObjectSelectorSearch.UnregisterEngine](SearchService.ObjectSelectorSearch.UnregisterEngine.md).
