---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView-itemIconSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView-itemIconSize.html"
source_sha256: fe30db3a360b8ff68d036d8bad8cb0e8466001710ea21219cdce51443f866abd
---

# [ISearchView](Search.ISearchView.md).itemIconSize

## Declaration

```csharp
public float itemIconSize;
```

### Description

Defines the size of items in the search view.

![](../../StaticFiles/ScriptRefImages/Example_ISearchView_itemIconSize.png).

```csharp
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_itemIconSize
{
    [MenuItem("Examples/ISearchView/itemIconSize")]
    public static void Run()
    {
        // SearchService can open a SearchView.
        var view = SearchService.ShowContextual("asset");
        view.itemIconSize = 45;
    }
}
```
