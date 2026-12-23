---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ITableView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ITableView.html"
source_sha256: 164a2d23cdd08412c5f7c5f40255f02b4f8f04b97e8deae441109b6705f09c87
---

# ITableView

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Table view interface.

### Properties

| Property | Description |
| --- | --- |
| [context](Search.ITableView-context.md) | Returns the search context driving the table view. |
| [readOnly](Search.ITableView-readOnly.md) | Invoked to check if the table view is read-only. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddColumn](Search.ITableView.AddColumn.md) | Invoked when the table view need to add a new column at a specific location. |
| [AddColumns](Search.ITableView.AddColumns.md) | Invoked when a set of columns are inserted. |
| [GetColumns](Search.ITableView.GetColumns.md) | Invoked when the table needs to get the list of columns to be displayed. |
| [GetElements](Search.ITableView.GetElements.md) | Invoked when the property table needs all view elements not necessarily sorted. |
| [GetRows](Search.ITableView.GetRows.md) | Invoked when the property table needs all search items sorted. |
| [GetSearchTable](Search.ITableView.GetSearchTable.md) | Invoked to get the table configuration. |
| [OnItemExecuted](Search.ITableView.OnItemExecuted.md) | Invoked when the user double click on a search item row. |
| [OpenContextualMenu](Search.ITableView.OpenContextualMenu.md) | Invoked when the user opens a contextual menu on the selected search item row. |
| [RemoveColumn](Search.ITableView.RemoveColumn.md) | Invoked when a column gets removed. |
| [SetDirty](Search.ITableView.SetDirty.md) | Invoked when the table view gets dirty. |
| [SetSelection](Search.ITableView.SetSelection.md) | Invoked when the table view selection has changed. |
| [SetupColumns](Search.ITableView.SetupColumns.md) | Invoked when columns are being intialized. |
| [SwapColumns](Search.ITableView.SwapColumns.md) | Invoked when two columns are being swapped. |
