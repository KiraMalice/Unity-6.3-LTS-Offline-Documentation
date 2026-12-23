---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-layerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-layerMask.html"
source_sha256: 388c5175419266ff287a6645ac6e57dd29f29e0076657f640986394843fb9c30
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).layerMask

## Declaration

```csharp
public LayerMask layerMask;
```

### Description

A [LayerMask](LayerMask.md) that will be used when determining what [Collider2D](Collider2D.md) should be detected.

This [Layer](Experimental.GraphView.GraphView.Layer.md) will only be used when [Rigidbody2D.SlideMovement.useLayerMask](Rigidbody2D.SlideMovement-useLayerMask.md) is true in which case, the specified [LayerMask](LayerMask.md) will be used to determine which [Collider2D](Collider2D.md) will be detected and any Layer Collision Matrix configuration will be ignored.  
  
In other words, this [LayerMask](LayerMask.md) can be used to override and explicitly specify which layers will be used to detect [Collider2D](Collider2D.md).  
  
Additional resources: [Rigidbody2D.SlideMovement.useLayerMask](Rigidbody2D.SlideMovement-useLayerMask.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
