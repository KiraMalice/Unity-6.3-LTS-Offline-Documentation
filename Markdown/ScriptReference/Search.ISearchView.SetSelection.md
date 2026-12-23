---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView.SetSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView.SetSelection.html"
source_sha256: 6a08e464fd30ae9f907f1eb9751b2ed3bbadbe5bc8d588c01fee4011df4d7385
---

# [ISearchView](Search.ISearchView.md).SetSelection

## Declaration

```csharp
public void SetSelection(params int[] selection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selection | Array of item indices to select. |

### Description

Updates the search view with a new selection.

![](../../StaticFiles/ScriptRefImages/Example_ISearchView_SetSelection.png).

```csharp
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_SetSelection
{
    static ISearchView s_View;
    [MenuItem("Examples/ISearchView/SetSelection")]
    public static void Run()
    {
        s_View = SearchService.ShowContextual("asset");
        s_View.SetSearchText("t:MonoScript");

        // Calling SetSelection when no results are available has no effect.
        // Wait until some results are available.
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

        // Use SetSelection to specify which items should be selected.
        s_View.SetSelection(0, 2, 4);
    }
}
```
