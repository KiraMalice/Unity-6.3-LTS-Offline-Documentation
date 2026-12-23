---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelector.RegisterEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelector.RegisterEngine.html"
source_sha256: 413aa1fdb9cf734330c3eb7ea725d7df12e618fef5de320405d8822720e351dd
---

**Removed**

# [ObjectSelector](SearchService.ObjectSelector.md).RegisterEngine

## Declaration

```csharp
Obsolete 


public static void RegisterEngine(SearchService.IObjectSelectorEngine engine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| engine | The ObjectSelector search engine to register. |

### Description

Registers an ObjectSelector search engine dynamically.

If you set a dynamically registered engine as the active search engine via the Settings window, you must make sure to register it in subsequent Unity sessions before it is used. If you do not register it, Unity reverts to the default search engine.  
  
Additional resources: SearchService.ObjectSelector.UnregisterEngine.
