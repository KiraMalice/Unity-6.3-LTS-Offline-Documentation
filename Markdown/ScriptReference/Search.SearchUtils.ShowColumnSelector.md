---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.ShowColumnSelector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.ShowColumnSelector.html"
source_sha256: 9cefd69cc9eaa6f43aefd06f33d5aeaa2701fdc2891d54ae4d8375e42c82d184
---

# [SearchUtils](Search.SearchUtils.md).ShowColumnSelector

## Declaration

```csharp
public static void ShowColumnSelector(Action<IEnumerable<SearchColumn>,int> columnsAddedHandler,
IEnumerable<SearchColumn> columns,
Vector2 mousePosition,
int activeColumnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnsAddedHandler | Select handler invoked when columns are selected. |
| columns | A set of existing columns. This set can help populate the column selector. |
| mousePosition | Mouse position when the window needs to be opened. |
| activeColumnIndex | Any active column index that we pass back to the select handler. |

### Description

Opens an auxiliary column selector window to allow the user to search for a column to be added.

In example, the selected column could be added to an existing search property table.
