---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnListViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnListViewController.html"
source_sha256: b53a49e78f27406336e7bab691c4728c34216f9de735d3e6d32d4fbd582e8be7
---

# MultiColumnListViewController

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.BaseListViewController](UIElements.BaseListViewController.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Multi-column list view controller. View controllers of this type are meant to take care of data virtualized by any [MultiColumnListView](UIElements.MultiColumnListView.md) inheritor.

### Properties

| Property | Description |
| --- | --- |
| [columnController](UIElements.MultiColumnListViewController-columnController.md) | The column controller, taking care of operations on the header. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultiColumnListViewController](UIElements.MultiColumnListViewController-ctor.md) | The constructor for MultiColumnListViewController. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](UIElements.MultiColumnListViewController.Dispose.md) | Unregisters events and removes the header from the hierarchy. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [baseListView](UIElements.BaseListViewController-baseListView.md) | View for this controller, cast as a BaseListView. |
| [itemsSource](UIElements.CollectionViewController-itemsSource.md) | The items source stored in a non-generic list. |
| [view](UIElements.CollectionViewController-view.md) | The view for this controller. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddItems](UIElements.BaseListViewController.AddItems.md) | Adds a certain amount of items at the end of the collection. |
| [ClearItems](UIElements.BaseListViewController.ClearItems.md) | Removes all items from the source. |
| [Move](UIElements.BaseListViewController.Move.md) | Moves an item in the source. |
| [NeedsDragHandle](UIElements.BaseListViewController.NeedsDragHandle.md) | Returns whether this item needs a drag handle or not with the Animated drag mode. |
| [RemoveItem](UIElements.BaseListViewController.RemoveItem.md) | Removes an item from the source, by index. |
| [RemoveItems](UIElements.BaseListViewController.RemoveItems.md) | Removes items from the source, by indices. |
| [GetIdForIndex](UIElements.CollectionViewController.GetIdForIndex.md) | Returns the id for the specified index. |
| [GetIndexForId](UIElements.CollectionViewController.GetIndexForId.md) | Returns the index for the specified id. |
| [GetItemForId](UIElements.CollectionViewController.GetItemForId.md) | Returns the item with the specified ID. |
| [GetItemForIndex](UIElements.CollectionViewController.GetItemForIndex.md) | Returns the item with the specified index. |
| [GetItemsCount](UIElements.CollectionViewController.GetItemsCount.md) | Returns the expected item count in the source. |
| [SetView](UIElements.CollectionViewController.SetView.md) | Sets the view for this controller. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RaiseItemsAdded](UIElements.BaseListViewController.RaiseItemsAdded.md) | Invokes the itemsAdded event. |
| [RaiseItemsRemoved](UIElements.BaseListViewController.RaiseItemsRemoved.md) | Invokes the itemsRemoved event. |
| [RaiseOnSizeChanged](UIElements.BaseListViewController.RaiseOnSizeChanged.md) | Invokes the itemsSourceSizeChanged event. |
| [BindItem](UIElements.CollectionViewController.BindItem.md) | Binds a row to an item index. |
| [DestroyItem](UIElements.CollectionViewController.DestroyItem.md) | Destroys a VisualElement when the view is rebuilt or cleared. |
| [MakeItem](UIElements.CollectionViewController.MakeItem.md) | Creates a VisualElement to use in the virtualization of the collection view. |
| [PrepareView](UIElements.CollectionViewController.PrepareView.md) | Initialization step once the view is set. |
| [RaiseItemIndexChanged](UIElements.CollectionViewController.RaiseItemIndexChanged.md) | Invokes the itemIndexChanged event. |
| [RaiseItemsSourceChanged](UIElements.CollectionViewController.RaiseItemsSourceChanged.md) | Invokes the itemsSourceChanged event. |
| [SetItemsSourceWithoutNotify](UIElements.CollectionViewController.SetItemsSourceWithoutNotify.md) | Set the itemsSource without raising the itemsSourceChanged event. |
| [UnbindItem](UIElements.CollectionViewController.UnbindItem.md) | Unbinds a row to an item index. |

### Events

| Event | Description |
| --- | --- |
| [itemsAdded](UIElements.BaseListViewController-itemsAdded.md) | Raised when an item is added to the CollectionViewController.itemsSource. |
| [itemsRemoved](UIElements.BaseListViewController-itemsRemoved.md) | Raised when an item is removed from the CollectionViewController.itemsSource. |
| [itemsSourceSizeChanged](UIElements.BaseListViewController-itemsSourceSizeChanged.md) | Raised when the CollectionViewController.itemsSource size changes. |
| [itemIndexChanged](UIElements.CollectionViewController-itemIndexChanged.md) | Raised when an item in the source changes index. The first argument is source index, second is destination index. |
| [itemsSourceChanged](UIElements.CollectionViewController-itemsSourceChanged.md) | Raised when the itemsSource changes. |
