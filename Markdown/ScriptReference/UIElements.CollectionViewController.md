---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CollectionViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CollectionViewController.html"
source_sha256: 944c6d162ee4ce8020b6428643ff61a5234dc6b94554163ae3d0ec442bafb194
---

# CollectionViewController

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Base collection view controller. View controllers are meant to take care of data virtualized by any [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md) inheritor.

For the difference between IDs and indices, refer to [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).

### Properties

| Property | Description |
| --- | --- |
| [itemsSource](UIElements.CollectionViewController-itemsSource.md) | The items source stored in a non-generic list. |
| [view](UIElements.CollectionViewController-view.md) | The view for this controller. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](UIElements.CollectionViewController.Dispose.md) | Called when this controller is not longer needed to provide a way to release resources. |
| [GetIdForIndex](UIElements.CollectionViewController.GetIdForIndex.md) | Returns the id for the specified index. |
| [GetIndexForId](UIElements.CollectionViewController.GetIndexForId.md) | Returns the index for the specified id. |
| [GetItemForId](UIElements.CollectionViewController.GetItemForId.md) | Returns the item with the specified ID. |
| [GetItemForIndex](UIElements.CollectionViewController.GetItemForIndex.md) | Returns the item with the specified index. |
| [GetItemsCount](UIElements.CollectionViewController.GetItemsCount.md) | Returns the expected item count in the source. |
| [SetView](UIElements.CollectionViewController.SetView.md) | Sets the view for this controller. |

### Protected Methods

| Method | Description |
| --- | --- |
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
| [itemIndexChanged](UIElements.CollectionViewController-itemIndexChanged.md) | Raised when an item in the source changes index. The first argument is source index, second is destination index. |
| [itemsSourceChanged](UIElements.CollectionViewController-itemsSourceChanged.md) | Raised when the itemsSource changes. |
