---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView-displayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView-displayMode.html"
source_sha256: a077ac909ab10b63f85b450d57d40b682d45849f4ff26f6d96d11f0db87091aa
---

# [ISearchView](Search.ISearchView.md).displayMode

## Declaration

```csharp
public Search.DisplayMode displayMode;
```

### Description

Indicates how the data is displayed in the UI.

![](../../StaticFiles/ScriptRefImages/Example_ISearchView_displayMode.png).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_displayMode
{
    [MenuItem("Examples/ISearchView/displayMode")]
    public static void Run()
    {
        // SearchService can open a SearchView.
        var view = SearchService.ShowContextual("asset");

        // You can assign DisplayMode as iconSizeValue...
        view.itemIconSize = (float)DisplayMode.List;

        // ... and this will update displayMode
        Debug.Assert(view.displayMode == DisplayMode.List);
    }
}
```
