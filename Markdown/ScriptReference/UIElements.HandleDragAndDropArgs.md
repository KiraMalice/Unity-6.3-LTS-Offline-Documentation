---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.HandleDragAndDropArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.HandleDragAndDropArgs.html"
source_sha256: ce2cc6dd33e5ec603caaf9db358573277b402e328fa7951a5deb3fd415a7d7fc
---

# HandleDragAndDropArgs

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Information about a drag-and-drop operation in progress.
See [BaseVerticalCollectionView.dragAndDropUpdate](UIElements.BaseVerticalCollectionView-dragAndDropUpdate.md) and [BaseVerticalCollectionView.handleDrop](UIElements.BaseVerticalCollectionView-handleDrop.md).

### Properties

| Property | Description |
| --- | --- |
| [childIndex](UIElements.HandleDragAndDropArgs-childIndex.md) | The child index under the parentId that the drag-and-drop operation targets. Used only for trees. |
| [dragAndDropData](UIElements.HandleDragAndDropArgs-dragAndDropData.md) | Data stored for the drag-and-drop operation. |
| [dropPosition](UIElements.HandleDragAndDropArgs-dropPosition.md) | The type of drop position. |
| [insertAtIndex](UIElements.HandleDragAndDropArgs-insertAtIndex.md) | The index at which the drop operation wants to happen. |
| [parentId](UIElements.HandleDragAndDropArgs-parentId.md) | The new parent targeted by the drag-and-drop operation. Used only for trees. |
| [position](UIElements.HandleDragAndDropArgs-position.md) | The world position of the pointer. |
| [target](UIElements.HandleDragAndDropArgs-target.md) | The target of the drop. There is only a target when hovering over an item. DropPosition.OverItem |
