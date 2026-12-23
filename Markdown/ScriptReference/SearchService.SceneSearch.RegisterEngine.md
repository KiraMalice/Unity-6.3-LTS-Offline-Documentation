---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.SceneSearch.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.SceneSearch.RegisterEngine.html"
source_sha256: 60739608627ea0bf9563e7a13ca657acaccf49e1e93734b80afd555d10e4cd16
---

# [SceneSearch](SearchService.SceneSearch.md).RegisterEngine

## Declaration

```csharp
public static void RegisterEngine(SearchService.ISceneSearchEngineV2 engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The Scene search engine to register. |

### Description

Registers a Scene search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: [SceneSearch.UnregisterEngine](SearchService.SceneSearch.UnregisterEngine.md).

---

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
  
Additional resources: [SceneSearch.UnregisterEngine](SearchService.SceneSearch.UnregisterEngine.md).
