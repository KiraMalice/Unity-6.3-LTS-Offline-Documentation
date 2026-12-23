---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-surfaceUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-surfaceUp.html"
source_sha256: d65adcadcdad4fa62f50cd5e5204892449d38f5607a64b34abd6caa7377dce98
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).surfaceUp

## Declaration

```csharp
public Vector2 surfaceUp;
```

### Description

A reference direction used to calculate contact angles.

Both [Rigidbody2D.SlideMovement.surfaceSlideAngle](Rigidbody2D.SlideMovement-surfaceSlideAngle.md) and [Rigidbody2D.SlideMovement.gravitySlipAngle](Rigidbody2D.SlideMovement-gravitySlipAngle.md) use this to determine the surface angle.  
  
The magnitude of this vector is typically unimportant as it is automatically normalized, however, if the magnitude is zero then both the [Rigidbody2D.SlideMovement.surfaceSlideAngle](Rigidbody2D.SlideMovement-surfaceSlideAngle.md) and [Rigidbody2D.SlideMovement.gravitySlipAngle](Rigidbody2D.SlideMovement-gravitySlipAngle.md) will be ignored resulting in always sliding and slipping. This can be used for moving in a "top down" view where gravity is not used and slipping is always required in all directions.  
  
**NOTE:** By default, this value is [Vector2.up](Vector2-up.md).   
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
