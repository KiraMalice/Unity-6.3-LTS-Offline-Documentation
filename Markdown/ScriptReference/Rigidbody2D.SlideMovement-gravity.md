---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-gravity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-gravity.html"
source_sha256: a3c8cddc372c3baf65e5725dbc69539665d81896a22b0a7480b204b7847327dd
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).gravity

## Declaration

```csharp
public Vector2 gravity;
```

### Description

The gravity to be applied to the slide position.

In a similar way to how the [Physics2D.gravity](Physics2D-gravity.md) works, the gravity vector here is scaled by time and applied as movement to the slide position. However, unlike [Physics2D.gravity](Physics2D-gravity.md), this has no way of increasing the velocity to produce an acceleration so if this is required then this should be maintained and the current accumulated gravity velocity passed in. The reason that gravity is separated from the provided `velocity` is that it has a different behaviour in that it can produce slippage on surfaces where the angle is higher than [Rigidbody2D.SlideMovement.gravitySlipAngle](Rigidbody2D.SlideMovement-gravitySlipAngle.md).  
  
**NOTE:** By default this is (0, -9.81). Using [Vector2.zero](Vector2-zero.md) results in no gravity being applied.  
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
