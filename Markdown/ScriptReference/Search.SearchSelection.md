---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchSelection.html"
source_sha256: 4cd989f33f3571b53fa0515ca4c997dd4df7120f9408b84144b33217f9fb7fe4
---

# SearchSelection

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Provides methods to give readonly access to the current list of selected items in Search.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_AddSelection
{
    static ISearchView s_View;

    [MenuItem("Examples/ISearchView/AddSelection")]
    public static void Run()
    {
        s_View = SearchService.ShowContextual("asset");
        s_View.SetSearchText("t:MonoScript");

        EditorApplication.delayCall += DisplayResultsWhenReady;
    }

    public static void DisplayResultsWhenReady()
    {
        // Wait until results are ready to process.
        if (s_View.results.pending || s_View.results.Count == 0)
        {
            EditorApplication.delayCall += DisplayResultsWhenReady;
            return;
        }

        // Use AddSelection to append to the current selection.
        s_View.AddSelection(0);
        s_View.AddSelection(2);
        s_View.AddSelection(4);

        // Validate what is actually selected:
        var selection = s_View.selection;
        Debug.Log(selection.Count); // 3
        Debug.Log(selection.MinIndex()); // 0
        Debug.Log(selection.MaxIndex()); // 4
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Count](Search.SearchSelection.Count.md) | The number of items selected. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchSelection](Search.SearchSelection-ctor.md) | Creates a new SearchSelection. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](Search.SearchSelection.Contains.md) | Checks if the search item is contained in the current selection. |
| [First](Search.SearchSelection.First.md) | Gets the first selected item in the selection. |
| [GetEnumerator](Search.SearchSelection.GetEnumerator.md) | Gets an enumerator on the currently selected SearchItems. |
| [Last](Search.SearchSelection.Last.md) | Gets the last selected item in the selection. |
| [MaxIndex](Search.SearchSelection.MaxIndex.md) | Highest selected index of any item in the selection. |
| [MinIndex](Search.SearchSelection.MinIndex.md) | Lowest selected index of any item in the selection. |
