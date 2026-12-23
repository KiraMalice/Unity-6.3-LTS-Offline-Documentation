---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-surfaceAnchor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-surfaceAnchor.html"
source_sha256: 4bb9fdb518f87b2fd1c21dcb27b069fc34e514f1c03a7e888038cd867b3ff4dd
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).surfaceAnchor

## Declaration

```csharp
public Vector2 surfaceAnchor;
```

### Description

The direction and distance to use when detecting if a surface is nearby during a slide iteration.

During a Rigiodbody2D.Slide this vector is used to detect if a surface is nearby and will cause the slide to be anchored in that direction to the surface.  
  
The default is [Vector2.down](Vector2-down.md) which is a typical direction and distance used in platformers however this can be reduced in distance so that the surface anchoring is more subtle. If the surface anchor is [Vector2.zero](Vector2-zero.md) then surface anchoring will be disabled.  
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
