---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.SceneSearch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.SceneSearch.html"
source_sha256: 59e13d1aa43696c323052f8f1a80082ea16c7d9575c39905033c4f4f3c9366af
---

# SceneSearch

class in
UnityEditor.SearchService

## Declaration

```csharp

```

### Description

Use this API to perform searches in the Scene. Engines for this type of search implement the SearchService.ISceneSearchEngine interface.

Registered Scene search engines are called during searches in the Scene hierarchy. When the default object selector is used, they are also called for GameObject searches.  
  
The following example creates a Scene search engine:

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

### Static Properties

| Property | Description |
| --- | --- |
| [EngineScope](SearchService.SceneSearch.EngineScope.md) | A enum that indicates the search scope for SceneSearch engines. It is used by SceneSearchContext. |

### Static Methods

| Method | Description |
| --- | --- |
| [RegisterEngine](SearchService.SceneSearch.RegisterEngine.md) | Registers a Scene search engine dynamically. |
| [UnregisterEngine](SearchService.SceneSearch.UnregisterEngine.md) | Unregisters a dynamically registered engine. |
