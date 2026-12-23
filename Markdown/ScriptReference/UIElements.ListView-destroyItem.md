---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ListView-destroyItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ListView-destroyItem.html"
source_sha256: 80cc8b57e6702442ca8c45775c535906f25e7a816ffd79934bae1c4762ef38d5
---

# [ListView](UIElements.ListView.md).destroyItem

## Declaration

```csharp
public Action<VisualElement> destroyItem;
```

### Description

Callback invoked when a [VisualElement](UIElements.VisualElement.md) created via makeItem is no longer needed and will be destroyed.

The method called by this callback receives the VisualElement that will be destroyed from the pool.
