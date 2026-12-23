---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideResults-slideHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideResults-slideHit.html"
source_sha256: 2cbe36588c2b5248b32535362445b70fa5ac1ff3274d1a73afcea199fc4ca89c
---

# [Rigidbody2D.SlideResults](Rigidbody2D.SlideResults.md).slideHit

## Declaration

```csharp
public RaycastHit2D slideHit;
```

### Description

The specific contact found when a slide movement is performed with [Rigidbody2D.Slide](Rigidbody2D.Slide.md).

When a slide along a surface occurs, the slide may hit a surface tangent to the movement. This [RaycastHit2D](RaycastHit2D.md) represents that contact.  
  
It is possible that movement along a surface occurs without any contact to a surface. In this case, the [RaycastHit2D](RaycastHit2D.md) will be invalid.  
  
**NOTE:** This contact does not represent the surface itself that the movement is tangent to. That is represented by [Rigidbody2D.SlideResults.surfaceHit](Rigidbody2D.SlideResults-surfaceHit.md).  
  
Additional resources: [Rigidbody2D.SlideResults.surfaceHit](Rigidbody2D.SlideResults-surfaceHit.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideMovement](Rigidbody2D.SlideMovement.md).
