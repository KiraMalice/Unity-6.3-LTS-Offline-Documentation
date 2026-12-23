---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UIDocument-sortingOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UIDocument-sortingOrder.html"
source_sha256: 6abebf108a24ef4ce2bb0d54480c647f680e74f05ca8b36f3276725571763275
---

# [UIDocument](UIElements.UIDocument.md).sortingOrder

## Declaration

```csharp
public float sortingOrder;
```

### Description

The order in which this UIDocument will show up on the hierarchy in relation to other UIDocuments either
attached to the same PanelSettings, or with the same UIDocument parent.

A UIDocument with a higher sorting order is displayed above one with a lower sorting order. In the case of identical sorting order,
an older UIDocument is drawn first, appearing behind new ones.
  
  
Additional resources: [PanelSettings.sortingOrder](UIElements.PanelSettings-sortingOrder.md)
