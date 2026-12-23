---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.SelectMultipleItems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.SelectMultipleItems.html"
source_sha256: b3c1d2490ff70467ef91903173bb5bd43ddc10e4d4b45293dcd1ca40ef8e5f66
---

# [SearchUtils](Search.SearchUtils.md).SelectMultipleItems

## Declaration

```csharp
public static void SelectMultipleItems(IEnumerable<SearchItem> items,
bool focusProjectBrowser,
bool pingSelection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| items | Search Items to select and ping. |
| focusProjectBrowser | If true, will focus the project browser before pinging the objects. |
| pingSelection | If true, will ping the selected objects. |

### Description

Select and ping multiple objects in the Project Browser.

```csharp
private static void DeleteAssets(IEnumerable<SearchItem> items)
{
    var oldSelection = Selection.objects;
    SearchUtils.SelectMultipleItems(items, pingSelection: false);
    // We call ProjectBrowser.DeleteSelectedAssets for the confirmation popup.
    ProjectBrowser.DeleteSelectedAssets(true);
    Selection.objects = oldSelection;
}
```
