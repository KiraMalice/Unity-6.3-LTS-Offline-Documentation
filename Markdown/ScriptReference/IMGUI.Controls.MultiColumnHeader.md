---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.html"
source_sha256: 05d221bc219f6b9dd0104d509bc696272027ac637a51f889adcc14bf2439ef4a
---

# MultiColumnHeader

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

The MultiColumnHeader is a general purpose class that e.g can be used with the TreeView to create multi-column tree views and list views.

It supports resizing of columns widths by dragging and provides useful callbacks for reacting to user input.
Note that columns can be hidden by the user using the context menu of the MultiColumnHeader.  
  
Terminology used in the API: The parameter name `columnIndex` is used for indices into the columns array in the [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md) object. While the parameter name `visibleColumnIndex` refers to the currently visible column index shown in the MultiColumnHeader.

### Properties

| Property | Description |
| --- | --- |
| [allowDraggingColumnsToReorder](IMGUI.Controls.MultiColumnHeader-allowDraggingColumnsToReorder.md) | Use this property to control whether the user can drag and drop columns to re-order them. |
| [canSort](IMGUI.Controls.MultiColumnHeader-canSort.md) | Use this property to control whether sorting is enabled for all the columns. |
| [currentColumnIndex](IMGUI.Controls.MultiColumnHeader-currentColumnIndex.md) | The index of the column that is currently being handled during an event. This property can be used for column specific handling when overriding AddColumnHeaderContextMenuItems |
| [height](IMGUI.Controls.MultiColumnHeader-height.md) | Customizable height of the multi column header. |
| [sortedColumnIndex](IMGUI.Controls.MultiColumnHeader-sortedColumnIndex.md) | The index of the column that is set to be the primary sorting column. This is the column that shows the sorting arrow above the header text. |
| [state](IMGUI.Controls.MultiColumnHeader-state.md) | This is the state of the MultiColumnHeader. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCellRect](IMGUI.Controls.MultiColumnHeader.GetCellRect.md) | Calculates a cell rect for a column and row using the visibleColumnIndex and rowRect parameters. |
| [GetColumn](IMGUI.Controls.MultiColumnHeader.GetColumn.md) | Returns the column data for a given column index. |
| [GetColumnRect](IMGUI.Controls.MultiColumnHeader.GetColumnRect.md) | Returns the header column Rect for a given visible column index. |
| [GetVisibleColumnIndex](IMGUI.Controls.MultiColumnHeader.GetVisibleColumnIndex.md) | Convert from column index to visible column index. |
| [IsColumnVisible](IMGUI.Controls.MultiColumnHeader.IsColumnVisible.md) | Check if a column is currently visible in the MultiColumnHeader. |
| [IsSortedAscending](IMGUI.Controls.MultiColumnHeader.IsSortedAscending.md) | Check the sorting order state for a column. |
| [OnGUI](IMGUI.Controls.MultiColumnHeader.OnGUI.md) | Render and handle input for the MultiColumnHeader at the given rect. |
| [Repaint](IMGUI.Controls.MultiColumnHeader.Repaint.md) | Requests the window which contains the MultiColumnHeader to repaint. |
| [ResizeToFit](IMGUI.Controls.MultiColumnHeader.ResizeToFit.md) | Resizes the column widths of the columns that have auto-resize enabled to make all the columns fit to the width of the MultiColumnHeader render rect. |
| [SetSortDirection](IMGUI.Controls.MultiColumnHeader.SetSortDirection.md) | Change sort direction for a given column. |
| [SetSorting](IMGUI.Controls.MultiColumnHeader.SetSorting.md) | Sets the primary sorting column and its sorting order. |
| [SetSortingColumns](IMGUI.Controls.MultiColumnHeader.SetSortingColumns.md) | Sets multiple sorting columns and the associated sorting orders. |

### Protected Methods

| Method | Description |
| --- | --- |
| [AddColumnHeaderContextMenuItems](IMGUI.Controls.MultiColumnHeader.AddColumnHeaderContextMenuItems.md) | Override this method to extend the default context menu items shown when context clicking the header area. |
| [ColumnHeaderClicked](IMGUI.Controls.MultiColumnHeader.ColumnHeaderClicked.md) | Override to customize the behavior when clicking a column header. |
| [ColumnHeaderGUI](IMGUI.Controls.MultiColumnHeader.ColumnHeaderGUI.md) | Override to customize the GUI of a single column header. |
| [OnSortingChanged](IMGUI.Controls.MultiColumnHeader.OnSortingChanged.md) | Called when sorting changes and dispatches the sortingChanged event. |
| [OnVisibleColumnsChanged](IMGUI.Controls.MultiColumnHeader.OnVisibleColumnsChanged.md) | Called when the number of visible column changes and dispatches the visibleColumnsChanged event. |
| [SortingButton](IMGUI.Controls.MultiColumnHeader.SortingButton.md) | Provides the button logic for a column header and the rendering of the sorting arrow (if visible). |
| [ToggleVisibility](IMGUI.Controls.MultiColumnHeader.ToggleVisibility.md) | Method for toggling the visibility of a column. |

### Events

| Event | Description |
| --- | --- |
| [columnSettingsChanged](IMGUI.Controls.MultiColumnHeader-columnSettingsChanged.md) | Event raised when any settings from a column has changed (for example, a column width was resized). |
| [columnsSwapped](IMGUI.Controls.MultiColumnHeader-columnsSwapped.md) | Event raised when the user switches the order of two columns. |
| [sortingChanged](IMGUI.Controls.MultiColumnHeader-sortingChanged.md) | Subscribe to this event to get notified when sorting has changed. |
| [visibleColumnsChanged](IMGUI.Controls.MultiColumnHeader-visibleColumnsChanged.md) | Subscribe to this event to get notified when the number of visible columns has changed. |

### Delegates

| Delegate | Description |
| --- | --- |
| [HeaderCallback](IMGUI.Controls.MultiColumnHeader.HeaderCallback.md) | Delegate used for events from the MultiColumnHeader. |
