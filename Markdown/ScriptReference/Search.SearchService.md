---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.html"
source_sha256: f44c570af38ca9581065fab169723413486c7b0f9da07b741423a44fc343f06b
---

# SearchService

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Principal Search API to initiate searches and fetch results.

Make sure to check [SearchService.Request](Search.SearchService.Request.md) for a complete list of all the different ways to execute a search request.

```csharp
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchService
{
    [MenuItem("Examples/SearchService/Class")]
    public static void Run()
    {
        void OnSearchCompleted(SearchContext context, IList<SearchItem> items)
        {
            foreach (var item in items)
                Debug.Log(item);
        }

        SearchService.Request("*.cs", OnSearchCompleted);
    }

    [MenuItem("Examples/SearchService/Providers")]
    public static void RunProviders()
    {
        // Print special search providers
        foreach (var provider in SearchService.Providers.Where(p => p.isExplicitProvider))
            Debug.Log($"Special Search Provider {provider.name} ({provider.id})");
    }

    [MenuItem("Examples/SearchService/OrderedProviders")]
    public static void RunOrderedProviders()
    {
        // Print providers by their search priority when a query is executed.
        foreach (var provider in SearchService.OrderedProviders)
            Debug.Log($"[{provider.priority}] {provider.name} ({provider.id})");
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [OrderedProviders](Search.SearchService.OrderedProviders.md) | Returns the list of search providers sorted by priority. |
| [Providers](Search.SearchService.Providers.md) | Returns the list of all search providers (active or not). |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateContext](Search.SearchService.CreateContext.md) | Creates context from a list of search provider IDs. |
| [CreateIndex](Search.SearchService.CreateIndex.md) | Create a new search index. |
| [EnumerateDatabases](Search.SearchService.EnumerateDatabases.md) | Enumerate search databases. |
| [GetAction](Search.SearchService.GetAction.md) | Returns the search action for a given search provider and search action ID. |
| [GetActiveProviders](Search.SearchService.GetActiveProviders.md) | Returns all active providers. |
| [GetItems](Search.SearchService.GetItems.md) | Initiates a search and returns all search items matching the search context. Other items can be found later using asynchronous searches. |
| [GetProvider](Search.SearchService.GetProvider.md) | Returns the data of a search provider given its ID. |
| [IsIndexReady](Search.SearchService.IsIndexReady.md) | Indicates if a search index is ready to be used. |
| [Refresh](Search.SearchService.Refresh.md) | Clears everything and reloads all search providers. Use with care. Useful for unit tests. |
| [RefreshWindows](Search.SearchService.RefreshWindows.md) | Refresh all currently opened Search windows. |
| [Request](Search.SearchService.Request.md) | Executes a search request that will fetch search results asynchronously. |
| [SetActive](Search.SearchService.SetActive.md) | Activates or deactivates a search provider. Call Refresh after this to take effect on the next search. |
| [ShowContextual](Search.SearchService.ShowContextual.md) | Open the search window using a specific context (activating specific filters). |
| [ShowObjectPicker](Search.SearchService.ShowObjectPicker.md) | Open a Search Picker window for Unity objects. |
| [ShowPicker](Search.SearchService.ShowPicker.md) | Open a search item picker window. |
| [ShowWindow](Search.SearchService.ShowWindow.md) | Creates a new search window. |
