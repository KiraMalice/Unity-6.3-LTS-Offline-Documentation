---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TreeView-destroyItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TreeView-destroyItem.html"
source_sha256: 918a71c41e6e9b31583ff05553d26f8d5eaee382d35e4d386f66f093d0014ff6
---

# [TreeView](UIElements.TreeView.md).destroyItem

## Declaration

```csharp
public Action<VisualElement> destroyItem;
```

### Description

Callback invoked when a [VisualElement](UIElements.VisualElement.md) created via makeItem is no longer needed and will be destroyed.

The method called by this callback receives the VisualElement that will be destroyed from the pool.
