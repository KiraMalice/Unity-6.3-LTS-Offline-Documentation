---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnListView-sortingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnListView-sortingMode.html"
source_sha256: 602811ccadeaaf52440077b1e8d8bfe93508de0b39d8fd0520554709fd8a8097
---

# [MultiColumnListView](UIElements.MultiColumnListView.md).sortingMode

## Declaration

```csharp
public UIElements.ColumnSortingMode sortingMode;
```

### Description

Indicates how to sort columns. To enable sorting, set it to [ColumnSortingMode.Default](UIElements.ColumnSortingMode.Default.md) or [ColumnSortingMode.Custom](UIElements.ColumnSortingMode.Custom.md).
The `Default` mode uses the sorting algorithm provided by [MultiColumnController](UIElements.MultiColumnController.md), acting on indices. You can also implement your
own sorting with the `Custom` mode, by responding to the columnSortingChanged event.

**Note**: If there is at least one sorted column, reordering is temporarily disabled.
