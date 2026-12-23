---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-surfaceSlideAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-surfaceSlideAngle.html"
source_sha256: 337832ec2a90d1541f6954bc454b74b1833e95aa72af83147025b84795a67b46
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).surfaceSlideAngle

## Declaration

```csharp
public float surfaceSlideAngle;
```

### Description

When the velocity movement causes a contact with a [Collider2D](Collider2D.md), a slide maybe occur if the surface angle is less than this angle.

Use this angle threshold to control whether slippage will occur on surface slopes above the threshold.  
  
The angle is in degrees and is relative to the [Rigidbody2D.SlideMovement.surfaceUp](Rigidbody2D.SlideMovement-surfaceUp.md) vector.  
  
**NOTE:** Slide will only occur if some initial `velocity` is passed to the [Rigidbody2D.Slide](Rigidbody2D.Slide.md) method. Sliding will always occur if [Rigidbody2D.SlideMovement.surfaceUp](Rigidbody2D.SlideMovement-surfaceUp.md) has zero magnitude.  
  
Additional resources: [Rigidbody2D.SlideMovement.gravitySlipAngle](Rigidbody2D.SlideMovement-gravitySlipAngle.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
