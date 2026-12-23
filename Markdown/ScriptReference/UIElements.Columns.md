---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Columns.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Columns.html"
source_sha256: ed80aeda330a01c55b31c295151d6661466bed1ad332dd32374b42e8946659d5
---

# Columns

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[INotifyBindablePropertyChanged](UIElements.INotifyBindablePropertyChanged.md)

## Declaration

```csharp

```

### Description

Represents a collection of columns.

### Properties

| Property | Description |
| --- | --- |
| [Count](UIElements.Columns.Count.md) | Gets the number of columns in the collection. |
| [IsReadOnly](UIElements.Columns.IsReadOnly.md) | Gets a value indicating whether the collection is readonly. |
| [primaryColumnName](UIElements.Columns-primaryColumnName.md) | Indicates the column that needs to be considered as the primary column, by ID. |
| [reorderable](UIElements.Columns-reorderable.md) | Indicates whether the columns can be reordered interactively by user. |
| [resizable](UIElements.Columns-resizable.md) | Indicates whether the columns can be resized interactively by user. |
| [resizePreview](UIElements.Columns-resizePreview.md) | Indicates whether columns are resized as the user drags resize handles or only upon mouse release. |
| [stretchMode](UIElements.Columns-stretchMode.md) | Indicates how the size of columns in this collection is automatically adjusted as other columns or the containing view get resized. The default value is StretchMode.GrowAndFill |
| [this[int]](UIElements.Columns.Index_operator.md) | Returns the column at the specified index. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](UIElements.Columns.Add.md) | Adds a column at the end of the collection. |
| [Clear](UIElements.Columns.Clear.md) | Removes all columns from the collection. |
| [Contains](UIElements.Columns.Contains.md) | Whether the columns contain the specified name. |
| [CopyTo](UIElements.Columns.CopyTo.md) | Copies the elements of the current collection to a Array, starting at the specified index. |
| [GetEnumerator](UIElements.Columns.GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
| [IndexOf](UIElements.Columns.IndexOf.md) | Returns the index of the specified column if it is contained in the collection; returns -1 otherwise. |
| [Insert](UIElements.Columns.Insert.md) | Inserts a column into the current instance at the specified index. |
| [IsPrimary](UIElements.Columns.IsPrimary.md) | Checks if the specified column is the primary one. |
| [Remove](UIElements.Columns.Remove.md) | Removes the first occurence of a column from the collection. |
| [RemoveAt](UIElements.Columns.RemoveAt.md) | Removes the column at the specified index. |
| [ReorderDisplay](UIElements.Columns.ReorderDisplay.md) | Reorders the display of a column at the specified source index, to the destination index. |

### Events

| Event | Description |
| --- | --- |
| [propertyChanged](UIElements.Columns-propertyChanged.md) | Called when a property has changed. |
