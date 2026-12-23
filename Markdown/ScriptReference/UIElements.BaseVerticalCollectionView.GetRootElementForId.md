---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView.GetRootElementForId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView.GetRootElementForId.html"
source_sha256: 6ae7ae129ff5a96e2786bdc184badb5ed1f3fb0c6a4a8a82092ecdd64495eda0
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).GetRootElementForId

## Declaration

```csharp
public UIElements.VisualElement GetRootElementForId(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item identifier. |

### Returns

**VisualElement**
The item's root element.

### Description

Gets the root element of the specified collection view item.

This method provides an entry point to re-style elements added by Unity over the user-driven content.
Ex. the drag handle in a ListView, or the Toggle in a TreeView.
