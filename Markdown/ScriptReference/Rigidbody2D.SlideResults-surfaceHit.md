---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideResults-surfaceHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideResults-surfaceHit.html"
source_sha256: c5b50551c819b78a39af54c0b886dce8fd9f8685b7077207e6870ca66d2c81e0
---

# [Rigidbody2D.SlideResults](Rigidbody2D.SlideResults.md).surfaceHit

## Declaration

```csharp
public RaycastHit2D surfaceHit;
```

### Description

The specific contact found when a slide movement is performed with [Rigidbody2D.Slide](Rigidbody2D.Slide.md).

When a slide along a surface occurs, a surface contact will be detected either from using a [Rigidbody2D.SlideMovement.surfaceAnchor](Rigidbody2D.SlideMovement-surfaceAnchor.md) or using Rigidbody2D.SlideMovement.gravityScale.  
  
In short, if the movement anchors to a surface or if gravity causes a contact with the surface, this [RaycastHit2D](RaycastHit2D.md) represents that contact.  
  
**NOTE:** This contact does not necessarily represent the surface that movement is tangent to. That is represented by [Rigidbody2D.SlideResults.slideHit](Rigidbody2D.SlideResults-slideHit.md).  
  
Additional resources: [Rigidbody2D.SlideResults.slideHit](Rigidbody2D.SlideResults-slideHit.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideMovement](Rigidbody2D.SlideMovement.md).
