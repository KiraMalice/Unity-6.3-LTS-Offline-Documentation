---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState.html"
source_sha256: 31ef44ad9b5d1a2e74f8dba1df0caa6cdeb7a0e317e2896a658e2520f83505c3
---

# MultiColumnHeaderState

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

State used by the [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).

This state object.

### Properties

| Property | Description |
| --- | --- |
| [columns](IMGUI.Controls.MultiColumnHeaderState-columns.md) | The array of column states used by the MultiColumnHeader class. |
| [maximumNumberOfSortedColumns](IMGUI.Controls.MultiColumnHeaderState-maximumNumberOfSortedColumns.md) | This property controls the maximum number of columns returned by the sortedColumns property. |
| [sortedColumnIndex](IMGUI.Controls.MultiColumnHeaderState-sortedColumnIndex.md) | This property holds the index to the primary sorted column. |
| [sortedColumns](IMGUI.Controls.MultiColumnHeaderState-sortedColumns.md) | The array of column indices for multiple column sorting. |
| [visibleColumns](IMGUI.Controls.MultiColumnHeaderState-visibleColumns.md) | This is the array of currently visible column indices. |
| [widthOfAllVisibleColumns](IMGUI.Controls.MultiColumnHeaderState-widthOfAllVisibleColumns.md) | Returns the sum of all the widths of the visible columns in the visibleColumns array. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState-ctor.md) | Constructor. |

### Static Methods

| Method | Description |
| --- | --- |
| [CanOverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.CanOverwriteSerializedFields.md) | Checks if the source state can transfer its serialized data to the destination state. |
| [OverwriteSerializedFields](IMGUI.Controls.MultiColumnHeaderState.OverwriteSerializedFields.md) | Overwrites the seralized fields from the source state to the destination state. |
