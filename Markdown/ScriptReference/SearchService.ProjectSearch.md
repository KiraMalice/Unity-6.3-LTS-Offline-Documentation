---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ProjectSearch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ProjectSearch.html"
source_sha256: 42e7d80673a4fdf25edcc30dfa3e367269b9c8e264d47ff1a27f9a3c5f09461e
---

# ProjectSearch

class in
UnityEditor.SearchService

## Declaration

```csharp

```

### Description

Use this API to perform searches in the Project. Engines for this type of search implement the [IProjectSearchEngine](SearchService.IProjectSearchEngine.md) interface.

Registered Project search engines are called during searches in the Project browser. When the default object selector is used, they are also called for Asset searches.  
  
The following example creates a Project search engine:

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEditor.SearchService;
using UnityEngine;
using Object = UnityEngine.Object;

[ProjectSearchEngine]
class TestProjectSearchEngine : IProjectSearchEngine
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

    public IEnumerable<string> Search(ISearchContext context, string query, Action<IEnumerable<string>> asyncItemsReceived)
    {
        var allPaths = AssetDatabase.GetAllAssetPaths();
        var filteredPaths = allPaths.Where(path => !path.StartsWith("Library")).Where(path => path.IndexOf(query, StringComparison.InvariantCultureIgnoreCase) >= 0).ToList();
        return filteredPaths;
    }
}
```

Additional resources: [ProjectSearchEngineAttribute](SearchService.ProjectSearchEngineAttribute.md), [IProjectSearchEngine](SearchService.IProjectSearchEngine.md).

### Static Properties

| Property | Description |
| --- | --- |
| [EngineScope](SearchService.ProjectSearch.EngineScope.md) | A enum that indicates the search scope for ProjectSearch engines. It is used by ProjectSearchContext. |

### Static Methods

| Method | Description |
| --- | --- |
| [RegisterEngine](SearchService.ProjectSearch.RegisterEngine.md) | Registers a Project search engine dynamically. |
| [UnregisterEngine](SearchService.ProjectSearch.UnregisterEngine.md) | Unregisters a dynamically registered engine. |
