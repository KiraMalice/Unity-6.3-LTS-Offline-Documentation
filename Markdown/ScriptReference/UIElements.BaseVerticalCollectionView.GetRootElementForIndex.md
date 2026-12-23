---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView.GetRootElementForIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView.GetRootElementForIndex.html"
source_sha256: 297ee7cf3768089d0665ad3c8c9b06b20e341a5834cd972d392c057fe5363a57
---

# [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md).GetRootElementForIndex

## Declaration

```csharp
public UIElements.VisualElement GetRootElementForIndex(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The item index. |

### Returns

**VisualElement**
The item's root element.

### Description

Gets the root element of the specified collection view item.

This method provides an entry point to re-style elements added by Unity over the user-driven content.
Ex. the drag handle in a ListView, or the Toggle in a TreeView.
