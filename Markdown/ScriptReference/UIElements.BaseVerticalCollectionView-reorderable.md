---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-reorderable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-reorderable.html"
source_sha256: 5ca78e4b81cfc76299ff251d80ef32a52a5f9e6692cf97ce0ea2676e7adb664b
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).reorderable

## Declaration

```csharp
public bool reorderable;
```

### Description

Gets or sets a value that indicates whether the user can drag list items to reorder them.

The default value is `false` which allows the user to drag items to and from other views
when you implement canStartDrag, setupDragAndDrop, dragAndDropUpdate, and handleDrop.
Set this value to `true` to allow the user to reorder items in the list.
