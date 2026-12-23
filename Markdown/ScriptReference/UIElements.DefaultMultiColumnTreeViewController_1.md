---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DefaultMultiColumnTreeViewController_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DefaultMultiColumnTreeViewController_1.html"
source_sha256: fb13b058c86845f022e6493778858e67322e2bf751b04b9876188e2d21ebaa90
---

# DefaultMultiColumnTreeViewController<T0>

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.MultiColumnTreeViewController](UIElements.MultiColumnTreeViewController.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Default implementation of a [MultiColumnTreeViewController](UIElements.MultiColumnTreeViewController.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [DefaultMultiColumnTreeViewController\_1](UIElements.DefaultMultiColumnTreeViewController_1-ctor.md) | The constructor for DefaultMultiColumnTreeViewController. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddItem](UIElements.DefaultMultiColumnTreeViewController_1.AddItem.md) | Adds an item to the tree. |
| [GetDataForId](UIElements.DefaultMultiColumnTreeViewController_1.GetDataForId.md) | Gets data for the specified TreeView item ID. |
| [GetDataForIndex](UIElements.DefaultMultiColumnTreeViewController_1.GetDataForIndex.md) | Gets data for the specified TreeView item index. |
| [GetTreeViewItemDataForId](UIElements.DefaultMultiColumnTreeViewController_1.GetTreeViewItemDataForId.md) | Gets the tree item data for the specified TreeView item ID. |
| [GetTreeViewItemDataForIndex](UIElements.DefaultMultiColumnTreeViewController_1.GetTreeViewItemDataForIndex.md) | Gets the tree item data for the specified TreeView item index. |
| [SetRootItems](UIElements.DefaultMultiColumnTreeViewController_1.SetRootItems.md) | Sets the root items. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [baseTreeView](UIElements.BaseTreeViewController-baseTreeView.md) | View for this controller, cast as a BaseTreeView. |
| [itemsSource](UIElements.BaseTreeViewController-itemsSource.md) | Items for this tree. |
| [view](UIElements.CollectionViewController-view.md) | The view for this controller. |
| [columnController](UIElements.MultiColumnTreeViewController-columnController.md) | The column controller, taking care of operations on the header. |

### Public Methods

| Method | Description |
| --- | --- |
| [CanChangeExpandedState](UIElements.BaseTreeViewController.CanChangeExpandedState.md) | Determines whether the item with the specified ID can be expanded or collapsed. |
| [CollapseAll](UIElements.BaseTreeViewController.CollapseAll.md) | Collapses all items in the tree and refreshes the view. |
| [CollapseItem](UIElements.BaseTreeViewController.CollapseItem.md) | Collapses the item with the specified ID, hiding its children. Allows to collapse the whole hierarchy under that item. |
| [CollapseItemByIndex](UIElements.BaseTreeViewController.CollapseItemByIndex.md) | Collapses the item with the specified index, hiding its children. Allows to collapse the whole hierarchy under that item. |
| [Exists](UIElements.BaseTreeViewController.Exists.md) | Checks if an ID exists within this tree. |
| [ExpandAll](UIElements.BaseTreeViewController.ExpandAll.md) | Expands all items in the tree and refreshes the view. |
| [ExpandItem](UIElements.BaseTreeViewController.ExpandItem.md) | Expands the item with the specified ID, making its children visible. Allows to expand the whole hierarchy under that item. |
| [ExpandItemByIndex](UIElements.BaseTreeViewController.ExpandItemByIndex.md) | Expands the item with the specified index, making his children visible. Allows to expand the whole hierarchy under that item. |
| [GetAllItemIds](UIElements.BaseTreeViewController.GetAllItemIds.md) | Returns all item IDs that can be found in the tree, optionally specifying root IDs from where to start. |
| [GetChildIndexForId](UIElements.BaseTreeViewController.GetChildIndexForId.md) | Gets the child index under the parent of the item with the specified ID. |
| [GetChildrenIds](UIElements.BaseTreeViewController.GetChildrenIds.md) | Get all children of a specific ID in the tree. |
| [GetChildrenIdsByIndex](UIElements.BaseTreeViewController.GetChildrenIdsByIndex.md) | Gets the children IDs of the item with the specified index. |
| [GetIdForIndex](UIElements.BaseTreeViewController.GetIdForIndex.md) | Returns the ID for a specified index in the visible items source. |
| [GetIndentationDepth](UIElements.BaseTreeViewController.GetIndentationDepth.md) | Returns the depth of the element at that ID. |
| [GetIndentationDepthByIndex](UIElements.BaseTreeViewController.GetIndentationDepthByIndex.md) | Return the depth of the element at that index. |
| [GetIndexForId](UIElements.BaseTreeViewController.GetIndexForId.md) | Returns the index in the source of the item, by ID. |
| [GetParentId](UIElements.BaseTreeViewController.GetParentId.md) | Returns the parent ID of an item, by ID. |
| [GetRootItemIds](UIElements.BaseTreeViewController.GetRootItemIds.md) | Returns the root items of the tree, by IDs. |
| [GetTreeItemsCount](UIElements.BaseTreeViewController.GetTreeItemsCount.md) | Get the number of items in the whole tree. |
| [HasChildren](UIElements.BaseTreeViewController.HasChildren.md) | Return whether the item with the specified ID has one or more child. |
| [HasChildrenByIndex](UIElements.BaseTreeViewController.HasChildrenByIndex.md) | Return whether the item with the specified index has one or more child. |
| [IsExpanded](UIElements.BaseTreeViewController.IsExpanded.md) | Return whether the item with the specified ID is expanded in the tree. |
| [IsExpandedByIndex](UIElements.BaseTreeViewController.IsExpandedByIndex.md) | Return whether the item with the specified index is expanded in the tree. |
| [Move](UIElements.BaseTreeViewController.Move.md) | Moves an item by ID, to a new parent and child index. |
| [TryRemoveItem](UIElements.BaseTreeViewController.TryRemoveItem.md) | Removes an item by id. |
| [GetItemForId](UIElements.CollectionViewController.GetItemForId.md) | Returns the item with the specified ID. |
| [GetItemForIndex](UIElements.CollectionViewController.GetItemForIndex.md) | Returns the item with the specified index. |
| [GetItemsCount](UIElements.CollectionViewController.GetItemsCount.md) | Returns the expected item count in the source. |
| [SetView](UIElements.CollectionViewController.SetView.md) | Sets the view for this controller. |
| [Dispose](UIElements.MultiColumnTreeViewController.Dispose.md) | Unregisters events and removes the header from the hierarchy. |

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
