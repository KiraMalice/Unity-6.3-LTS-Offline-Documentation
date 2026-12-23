---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-selectedIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-selectedIndices.html"
source_sha256: e58a3d376112bd4db7bcd00746b5be7a6ea9e1f2223528725a3c973209b3bd92
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).selectedIndices

## Declaration

```csharp
public IEnumerable<int> selectedIndices;
```

### Description

Returns the indices of selected items in the data source. Always returns an enumerable, even if no item is selected, or a
single item is selected.

In a tree, if a child item is collapsed, its index is not included in the selection. To get selected items regardless of whether they are collapsed or not, use selectedIds instead.
