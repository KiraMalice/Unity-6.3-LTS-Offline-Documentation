---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnTreeView-sortingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnTreeView-sortingMode.html"
source_sha256: a319e44133728c9a0be54ea5f7b66d0d26f594390d11ceda08eae147bb3cd7c3
---

# [MultiColumnTreeView](UIElements.MultiColumnTreeView.md).sortingMode

## Declaration

```csharp
public UIElements.ColumnSortingMode sortingMode;
```

### Description

Indicates how to sort columns. To enable sorting, set it to [ColumnSortingMode.Default](UIElements.ColumnSortingMode.Default.md) or [ColumnSortingMode.Custom](UIElements.ColumnSortingMode.Custom.md).
The `Default` mode uses the sorting algorithm provided by [MultiColumnController](UIElements.MultiColumnController.md), acting on indices. You can also implement your
own sorting with the `Custom` mode, by responding to the columnSortingChanged event.

**Note**: If there is at least one sorted column, reordering is temporarily disabled.
