---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnController.PrepareView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnController.PrepareView.html"
source_sha256: 91e27e061ea0b2e36eca25d8ecfc6e4d99beb3f830b406c46a62014488e7a247
---

# [MultiColumnController](UIElements.MultiColumnController.md).PrepareView

## Declaration

```csharp
public void PrepareView(UIElements.BaseVerticalCollectionView collectionView);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collectionView | The view to register to. |

### Description

Initialization step once the view is set.
It will insert the multi column header in the hierarchy and register to important callbacks.
