---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.Scene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.Scene.html"
source_sha256: abe21adeae690690e33611b49747a92278b8c3dbf295348a00a543b42159c9c5
---

**Removed**

# Scene

class in
UnityEditor.SearchService

## Declaration

```csharp
Obsolete
```

### Description

Use this API to perform searches in the Scene. Engines for this type of search implement the SearchService.ISceneSearchEngine interface.

Registered Scene engines are called during searches in the Scene hierarchy. When the default object selector is used, they are also called for GameObject searches.  
  
The following example creates a Scene engine:

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEditor.SearchService;
using UnityEngine;
using Object = UnityEngine.Object;

[SceneSearchEngine]
class TestSceneFilterEngine : ISceneSearchEngine
{
    public string name => "My Custom Engine";

    public void BeginSession(ISearchContext context)
    {
    }

    public void EndSession(ISearchContext context)
    {
    }

    public void BeginSearch(ISearchContext context, string query)
    {
    }

    public void EndSearch(ISearchContext context)
    {
    }

    public bool Filter(ISearchContext context, string query, HierarchyProperty objectToFilter)
    {
        var instanceId = objectToFilter.instanceID;
        var obj = Object.FindObjectsOfType<GameObject>().FirstOrDefault(o => o.GetInstanceID() == instanceId);
        return obj != null && obj.name.IndexOf(query, StringComparison.InvariantCultureIgnoreCase) >= 0;
    }
}
```

Additional resources: [SceneSearchEngineAttribute](SearchService.SceneSearchEngineAttribute.md), SearchService.ISceneSearchEngine.
