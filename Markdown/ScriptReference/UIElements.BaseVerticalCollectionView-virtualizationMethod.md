---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-virtualizationMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-virtualizationMethod.html"
source_sha256: 8e8a966b8233be45396a9e8361a5607cc2693217cd12fcb815cd86905f4bac7d
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).virtualizationMethod

## Declaration

```csharp
public UIElements.CollectionVirtualizationMethod virtualizationMethod;
```

### Description

The virtualization method to use for this collection when a scroll bar is visible.
Takes a value from the [CollectionVirtualizationMethod](UIElements.CollectionVirtualizationMethod.md) enum.

The default value is `FixedHeight`.
When using fixed height, specify the fixedItemHeight property.
Fixed height is more performant but offers less flexibility on content.
When using `DynamicHeight`, the collection will wait for the actual height to be computed.
Dynamic height is more flexible but less performant.
