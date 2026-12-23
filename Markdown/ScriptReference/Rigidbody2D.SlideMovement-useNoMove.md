---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-useNoMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-useNoMove.html"
source_sha256: 850b867e89e75adafd4dd31fd1ff623b5e66242078c96fa3d5610d7d7d7609ed
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).useNoMove

## Declaration

```csharp
public bool useNoMove;
```

### Description

Controls if any [Rigidbody2D](Rigidbody2D.md) movement will happen or not.

When a slide movement is complete, a new [Rigidbody2D](Rigidbody2D.md) position has been calculated, however it may be preferred to not perform the movement of the [Rigidbody2D](Rigidbody2D.md) at all.  
  
When this is enabled, no movement will occur. The [Rigidbody2D.SlideResults.position](Rigidbody2D.SlideResults-position.md) always returns the calculated position so that can be used to move the [Rigidbody2D](Rigidbody2D.md).  
  
**NOTE:** If this is enabled then a [Rigidbody2D.SlideMovement.useSimulationMove](Rigidbody2D.SlideMovement-useSimulationMove.md) cannot be used and should be disabled.  
  
Additional resources: [Rigidbody2D.SlideResults.position](Rigidbody2D.SlideResults-position.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
