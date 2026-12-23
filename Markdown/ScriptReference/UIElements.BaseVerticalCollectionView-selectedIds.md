---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-selectedIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-selectedIds.html"
source_sha256: a12c2342f20c867d1b6115fda04b3f28095750e437621e122b5222175686aa18
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).selectedIds

## Declaration

```csharp
public IEnumerable<int> selectedIds;
```

### Description

Returns the persistent IDs of selected items in the data source, regardless of whether they are collapsed or not. Always returns an enumerable, even if no item is selected, or a
single item is selected.

In a tree, if a child item is collapsed, its ID is included in the persistent selection.
