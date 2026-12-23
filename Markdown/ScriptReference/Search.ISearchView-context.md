---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView-context.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView-context.html"
source_sha256: b030f276edd2a5c6e94ecf393678600816771aa4351b4b613c401d86bbdaac98
---

# [ISearchView](Search.ISearchView.md).context

## Declaration

```csharp
public Search.SearchContext context;
```

### Description

Returns the current view search context.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_context
{
    [MenuItem("Examples/ISearchView/context")]
    public static void Run()
    {
        var view = SearchService.ShowContextual("asset");

        view.SetSearchText("t:material");

        // Search text corresponds to the searchText of the view SearchContext.
        Debug.Assert(view.context.searchText == "t:material");
    }
}
```
