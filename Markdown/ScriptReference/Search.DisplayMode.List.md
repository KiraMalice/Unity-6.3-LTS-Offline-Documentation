---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.DisplayMode.List.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.DisplayMode.List.html"
source_sha256: f2aa767c10f8d5c7557edf6421097c74aad7583b64910dd6f84e01da162fb07a
---

# [DisplayMode](Search.DisplayMode.md).List

## Declaration

```csharp

```

### Description

Display as a list view.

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
