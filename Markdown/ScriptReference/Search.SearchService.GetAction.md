---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.GetAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.GetAction.html"
source_sha256: 340ffa10f41c43c0c9708d4b4e46b5629c8c66827b32a5431e9a413b3a78240f
---

# [SearchService](Search.SearchService.md).GetAction

## Declaration

```csharp
public static Search.SearchAction GetAction(Search.SearchProvider provider,
string actionId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| provider | Search provider to look up. |
| actionId | Unique action ID within the search provider. |

### Returns

**SearchAction**
The matching action.

### Description

Returns the search action for a given search provider and search action ID.

```csharp
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchService_GetAction
{
    [MenuItem("Examples/SearchService/GetAction")]
    public static void Run()
    {
        var menuProvider = SearchService.GetProvider("menu");
        Debug.Assert(menuProvider != null);

        var execMenuAction = SearchService.GetAction(menuProvider, "select");
        Debug.Assert(execMenuAction != null);

        using var context = SearchService.CreateContext(menuProvider, "Search All...");
        using var results = SearchService.Request(context, SearchFlags.Synchronous);
        execMenuAction.handler(results.First());
    }
}
```
