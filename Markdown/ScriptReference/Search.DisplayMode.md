---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.DisplayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.DisplayMode.html"
source_sha256: 1ff7c6a102b0f06272db4b87c5fd6c101e3f9d53e748e017986b766eb2d26fc1
---

# DisplayMode

enumeration

## Declaration

```csharp

```

### Description

Options for setting the display mode to use for a search view.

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

### Properties

| Property | Description |
| --- | --- |
| [None](Search.DisplayMode.None.md) | Unspecified ISearchView display mode. |
| [Compact](Search.DisplayMode.Compact.md) | Display as a compact list view. |
| [List](Search.DisplayMode.List.md) | Display as a list view. |
| [Grid](Search.DisplayMode.Grid.md) | Display as a grid of icons of various sizes. |
| [Table](Search.DisplayMode.Table.md) | Display search results in a table. |
