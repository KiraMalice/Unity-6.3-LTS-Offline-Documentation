---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-reorderMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-reorderMode.html"
source_sha256: dfc4048a33740faaa3cfe0d94934c1f4a59276abdb83cb457afa34e40b77d9b7
---

# [BaseListView](UIElements.BaseListView.md).reorderMode

## Declaration

```csharp
public UIElements.ListViewReorderMode reorderMode;
```

### Description

This property controls the drag and drop mode for the list view.

The default value is `Simple`.
When this property is set to `Animated`, Unity adds drag handles in front of every item and the drag and
drop manipulation pushes items with an animation when the reordering happens.
Multiple item reordering is only supported with the `Simple` drag mode.
