---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchFlags.html"
source_sha256: 641017028c7831a4cd64f1c74483a2ce3ff89b47044ab4bc41ecd0f3111fc40b
---

# SearchFlags

enumeration

## Declaration

```csharp

```

### Description

Search options used to fetch items. Mostly with [SearchContext](Search.SearchContext.md) to specify how a search should be handled.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

public class SearchFlags_NoIndexing
{
    [MenuItem("Examples/SearchFlags/NoIndexing")]
    public static void RequestAll()
    {
        // Find all assets matching the word Search without using any indexed data (will rely on the Find Files provider).
        SearchService.Request("p: Search", (SearchContext context, IList<SearchItem> items) =>
        {
            foreach (var item in items)
                Debug.Log(item);
        }, SearchFlags.NoIndexing);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](Search.SearchFlags.None.md) | No specific search options. Result will be unsorted. |
| [Synchronous](Search.SearchFlags.Synchronous.md) | Search items are fetched synchronously. This can take a long time for some SearchProvider (like asset). Use at your own risk. |
| [Sorted](Search.SearchFlags.Sorted.md) | Fetched items are sorted by the search service. |
| [FirstBatchAsync](Search.SearchFlags.FirstBatchAsync.md) | Sends the first items asynchronously. |
| [WantsMore](Search.SearchFlags.WantsMore.md) | Sets the search to search for all results. This might take longer than unusual if SearchProvider are using multiple sources of items (files on disk, AssetDatabase...) |
| [Debug](Search.SearchFlags.Debug.md) | Adds debugging information to SearchItem while looking for results. |
| [NoIndexing](Search.SearchFlags.NoIndexing.md) | Prevents the search from using indexing. Asset Provider will use its builtin Find in Files provider. |
| [Expression](Search.SearchFlags.Expression.md) | Indicates that the search query will be evaluated as a search expression. |
| [QueryString](Search.SearchFlags.QueryString.md) | Evaluate the search text as a pure query string (do not evaluate the text as a search expression). |
| [Packages](Search.SearchFlags.Packages.md) | The Object Picker window will include any results from packages. |
| [Default](Search.SearchFlags.Default.md) | Default Search Flag (SearchFlags.Sorted). |
| [AllProvidersAvailable](Search.SearchFlags.AllProvidersAvailable.md) | All SearchProviders are available in the SearchWindow dropdown menu. |
| [UseSessionSettings](Search.SearchFlags.UseSessionSettings.md) | Persist the SearchContext state in between sessions using the SearchViewState.sessionName as its data key. |
| [ShowErrorsWithResults](Search.SearchFlags.ShowErrorsWithResults.md) | Always show query errors even when there are results available. This flag is only usable with internal API. |
| [ReuseExistingWindow](Search.SearchFlags.ReuseExistingWindow.md) | Indicates that the search view will find any existing window instances that are already opened before creating a new one. This flag is only usable with internal API. |
| [Multiselect](Search.SearchFlags.Multiselect.md) | Indicates that the search view will allow multi-selection. This flag is only usable with internal API. |
| [Dockable](Search.SearchFlags.Dockable.md) | Indicates that the search view is dockable. This flag is only usable with internal API. |
| [FocusContext](Search.SearchFlags.FocusContext.md) | Indicates that the search view will focus on the first contextual search provider available when it opens. This flag is only usable with internal API. |
| [HidePanels](Search.SearchFlags.HidePanels.md) | Indicates that the search view will hide its side panels when it opens. This flag is only usable with internal API. |
| [GeneralSearchWindow](Search.SearchFlags.GeneralSearchWindow.md) | This is a general purpose search window that has access to all Providers in the SearchService. |
| [OpenDefault](Search.SearchFlags.OpenDefault.md) | Opens a search view with default options. This flag is only usable with internal API. |
| [OpenGlobal](Search.SearchFlags.OpenGlobal.md) | Opens a search view for a global search. This flag is only usable with internal API. |
| [OpenContextual](Search.SearchFlags.OpenContextual.md) | Opens a search view with default contextual options. This flag is only usable with internal API. |
| [OpenPicker](Search.SearchFlags.OpenPicker.md) | Opens a search view as an object picker. This flag is only usable with internal API. |
