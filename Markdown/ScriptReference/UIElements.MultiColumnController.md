---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnController.html"
source_sha256: d56d04dc4606f9fd48a9bcfd71130c5e43477e2ce61b6af1648a6986b7825afd
---

# MultiColumnController

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

The default controller for a multi column view. Takes care of adding the MultiColumnCollectionHeader and
reacting to the various callbacks.

### Static Properties

| Property | Description |
| --- | --- |
| [cellLabelUssClassName](UIElements.MultiColumnController-cellLabelUssClassName.md) | The USS class name for default labels cells inside a multi column view. |
| [cellUssClassName](UIElements.MultiColumnController-cellUssClassName.md) | The USS class name for all cells inside a multi column view. |
| [headerContainerUssClassName](UIElements.MultiColumnController-headerContainerUssClassName.md) | The USS class name for the header container inside a multi column view. |
| [rowContainerUssClassName](UIElements.MultiColumnController-rowContainerUssClassName.md) | The USS class name for all row containers inside a multi column view. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultiColumnController](UIElements.MultiColumnController-ctor.md) | Constructor. It will create the MultiColumnCollectionHeader to use for the view. |

### Public Methods

| Method | Description |
| --- | --- |
| [BindItem](UIElements.MultiColumnController.BindItem.md) | Binds a row of multiple cells to an item index. |
| [DestroyItem](UIElements.MultiColumnController.DestroyItem.md) | Destroys a VisualElement when the view is rebuilt or cleared. |
| [Dispose](UIElements.MultiColumnController.Dispose.md) | Unregisters events and removes the header from the hierarchy. |
| [MakeItem](UIElements.MultiColumnController.MakeItem.md) | Creates a VisualElement to use in the virtualization of the collection view. It will create a cell for every visible column. |
| [PrepareView](UIElements.MultiColumnController.PrepareView.md) | Initialization step once the view is set. It will insert the multi column header in the hierarchy and register to important callbacks. |
| [UnbindItem](UIElements.MultiColumnController.UnbindItem.md) | Unbinds the row at the item index. |

### Events

| Event | Description |
| --- | --- |
| [columnSortingChanged](UIElements.MultiColumnController-columnSortingChanged.md) | Raised when sorting changes for a column. |
| [headerContextMenuPopulateEvent](UIElements.MultiColumnController-headerContextMenuPopulateEvent.md) | Raised when a column is right-clicked to bring context menu options. |
