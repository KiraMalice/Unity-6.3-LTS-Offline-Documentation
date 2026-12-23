---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-fixedItemHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-fixedItemHeight.html"
source_sha256: a5a6378debfcc3c65bf1d69dafca8d6813100c7055b9d8ec8d9cd54534af597e
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).fixedItemHeight

## Declaration

```csharp
public float fixedItemHeight;
```

### Description

The height of a single item in the list, in pixels.

This property must be set when using the virtualizationMethod is set to `FixedHeight`, for the collection view to function.
If set when virtualizationMethod is `DynamicHeight`, it serves as the default height to help calculate the
number of items necessary and the scrollable area, before items are laid out. It should be set to the minimum expected height of an item.
