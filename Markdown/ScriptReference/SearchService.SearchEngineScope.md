---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.SearchEngineScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.SearchEngineScope.html"
source_sha256: 32df3b81c9ee6895665b78989fd4766e21e3713c176cd16c901c1d29e7459a05
---

# SearchEngineScope

enumeration

## Declaration

```csharp

```

### Description

An enumeration that contains the available search engine scopes.

A search engine scope identifies where a search comes from. This is useful when implementing a single entry point for the base engine functions:

```csharp
using System;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.SearchService;

class BaseEngine : ISearchEngineBase
{
    public virtual void BeginSession(ISearchContext context)
    {
        if (context.engineScope == ObjectSelectorSearch.EngineScope || context.engineScope == ProjectSearch.EngineScope)
        {
            // Cache Assets.
        }
        if (context.engineScope == ObjectSelectorSearch.EngineScope || context.engineScope == SceneSearch.EngineScope)
        {
            // Cache Scene objects.
        }
    }

    public virtual void EndSession(ISearchContext context)
    {
        // Flush any cached data.
    }

    public virtual void BeginSearch(ISearchContext context, string query)
    {
    }

    public virtual void EndSearch(ISearchContext context)
    {
    }

    public string name => "My Engine Service";
}

[SceneSearchEngine]
class SampleSceneFilterEngine : BaseEngine, ISceneSearchEngineV2
{
    public bool Filter(ISearchContext context, string query, HierarchyIterator objectToFilter)
    {
        // Use cached Scene objects.
        // ...
        return true;
    }
}

[ProjectSearchEngine]
class SampleProjectSearchEngine : BaseEngine, IProjectSearchEngine
{
    public IEnumerable<string> Search(ISearchContext context, string query, Action<IEnumerable<string>> asyncItemsReceived)
    {
        // Use cached Assets.
        // ...
        return new List<string>();
    }
}

[ObjectSelectorEngine]
class SampleObjectSelectorEngine : BaseEngine, IObjectSelectorEngine
{
    public bool SelectObject(ISearchContext context, Action<UnityEngine.Object, bool> onObjectSelectorClosed, Action<UnityEngine.Object> onObjectSelectedUpdated)
    {
        // Use cached Assets and Scene objects.
        return true;
    }

    public void SetSearchFilter(ISearchContext context, string searchFilter)
    {}
}
```

### Properties

| Property | Description |
| --- | --- |
| [Scene](SearchService.SearchEngineScope.Scene.md) | Identifies a search for Scene engines. |
| [Project](SearchService.SearchEngineScope.Project.md) | Identifies a search for Project engines. |
| [ObjectSelector](SearchService.SearchEngineScope.ObjectSelector.md) | Identifies a search for ObjectSelector engines. |
