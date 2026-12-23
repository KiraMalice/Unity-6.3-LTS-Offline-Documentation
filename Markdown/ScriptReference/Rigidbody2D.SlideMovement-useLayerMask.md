---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-useLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-useLayerMask.html"
source_sha256: b10e64cd1fbd0be049f4902bc65decf924a40c46a6ba95aedbe1bfa689988ce2
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).useLayerMask

## Declaration

```csharp
public bool useLayerMask;
```

### Description

Whether the specified [Rigidbody2D.SlideMovement.layerMask](Rigidbody2D.SlideMovement-layerMask.md) should be used or not when determining what [Collider2D](Collider2D.md) should be detected.

When false, the layers already associated with the [Collider2D](Collider2D.md) attached to the [Rigidbody2D](Rigidbody2D.md) will be used along with the Layer Collision Matrix configuration to determine which [Collider2D](Collider2D.md) will be detected.  
  
When true, the specified [Rigidbody2D.SlideMovement.layerMask](Rigidbody2D.SlideMovement-layerMask.md) will be used to determine which [Collider2D](Collider2D.md) will be detected and any Layer Collision Matrix configuration will be ignored.  
  
Additional resources: [Rigidbody2D.SlideMovement.layerMask](Rigidbody2D.SlideMovement-layerMask.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
