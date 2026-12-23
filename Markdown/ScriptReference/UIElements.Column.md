---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Column.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Column.html"
source_sha256: eae2c32290cc0ecb9d27b1df821f3d073b1ac12f2fabfd134dbedfc61a4a7e1a
---

# Column

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[INotifyBindablePropertyChanged](UIElements.INotifyBindablePropertyChanged.md)

## Declaration

```csharp

```

### Description

Represents a column in multi-column views such as multi-column list view or multi-column tree view.
Provides the properties to define how user interacts with a column in a multi-column view, how its data and the data of each
cell in this column are represented.

### Properties

| Property | Description |
| --- | --- |
| [bindCell](UIElements.Column-bindCell.md) | Callback for binding the specified data item at the given row to the visual element. |
| [bindHeader](UIElements.Column-bindHeader.md) | Callback for binding the header element to this column. |
| [bindingPath](UIElements.Column-bindingPath.md) | Path of the target property to be bound. |
| [cellTemplate](UIElements.Column-cellTemplate.md) | The VisualElement that is the template for each cell of the column. |
| [collection](UIElements.Column-collection.md) | The column collection that contains this column. |
| [comparison](UIElements.Column-comparison.md) | The comparison to use when using ColumnSortingMode.Default. Compares two items by their index in the source. |
| [destroyCell](UIElements.Column-destroyCell.md) | Callback for destroying the VisualElement that was built for this column. |
| [destroyHeader](UIElements.Column-destroyHeader.md) | Callback for destroying the visual representation of the column in the header. |
| [headerTemplate](UIElements.Column-headerTemplate.md) | The VisualElement that is the template for the header of the column. |
| [icon](UIElements.Column-icon.md) | The icon of the column. |
| [makeCell](UIElements.Column-makeCell.md) | Callback for constructing the VisualElement that is the template for each cell of the column. |
| [makeHeader](UIElements.Column-makeHeader.md) | Callback for constructing the visual representation of the column in the header. |
| [maxWidth](UIElements.Column-maxWidth.md) | The maximum width of the column. |
| [minWidth](UIElements.Column-minWidth.md) | The minimum width of the column. |
| [name](UIElements.Column-name.md) | The name of the column. |
| [optional](UIElements.Column-optional.md) | Indicates whether the column is optional. Optional columns be shown or hidden interactively by the user. |
| [resizable](UIElements.Column-resizable.md) | Indicates whether the column can be resized interactively by the user. |
| [sortable](UIElements.Column-sortable.md) | Indicates whether the column can be sorted. |
| [stretchable](UIElements.Column-stretchable.md) | Indicates whether the column will be automatically resized to fill the available space within its container. |
| [title](UIElements.Column-title.md) | The title of the column. |
| [unbindCell](UIElements.Column-unbindCell.md) | Callback for unbinding the specified data item at the given row from the visual element. |
| [unbindHeader](UIElements.Column-unbindHeader.md) | Callback for unbinding the header element to this column. |
| [visible](UIElements.Column-visible.md) | Indicates whether the column is visible. |
| [width](UIElements.Column-width.md) | The desired width of the column. |

### Events

| Event | Description |
| --- | --- |
| [propertyChanged](UIElements.Column-propertyChanged.md) | Called when a property has changed. |
