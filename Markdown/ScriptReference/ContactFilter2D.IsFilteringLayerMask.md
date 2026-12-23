---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D.IsFilteringLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D.IsFilteringLayerMask.html"
source_sha256: 0bb5e797eb2aca8c49487e1587a5c8fd88e35e7eb058222246338fd6a5561299
---

# [ContactFilter2D](ContactFilter2D.md).IsFilteringLayerMask

## Declaration

```csharp
public bool IsFilteringLayerMask(GameObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The [GameObject](GameObject.md) used to check the [GameObject.layer](GameObject-layer.md). |

### Returns

**bool**
Returns true when `obj` is excluded by the filter and false if otherwise.

### Description

Checks if the [GameObject.layer](GameObject-layer.md) for `obj` is included in the [layerMask](ContactFilter2D-layerMask.md) to be filtered.

Filtering is defined as including or excluding objects based upon a specific condition. Layer mask filtering checks the [GameObject.layer](GameObject-layer.md) and includes it when it is within the layer mask and excludes it if otherwise.
IsFilteringLayerMask returns true when [useLayerMask](ContactFilter2D-useLayerMask.md) is set to true and the `obj` layer mask is not included by [layerMask](ContactFilter2D-layerMask.md). This indicates the `obj` is filtered which means it should be excluded. IsFilteringLayerMask returns false if otherwise.  
  
Additional resources: [useDepth](ContactFilter2D-useDepth.md), ::ref:minDepth & [maxDepth](ContactFilter2D-maxDepth.md).
