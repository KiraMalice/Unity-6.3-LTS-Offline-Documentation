---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-gravitySlipAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-gravitySlipAngle.html"
source_sha256: 3afe2699d3402d20a03f67f0ade044e518d89573d5f38460e0111ce949366fb3
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).gravitySlipAngle

## Declaration

```csharp
public float gravitySlipAngle;
```

### Description

When the gravity movement causes a contact with a [Collider2D](Collider2D.md), slippage maybe occur if the surface angle is greater than this angle.

Use this angle threshold to control whether slippage will occur on surface slopes above the threshold.  
  
The angle is in degrees and is relative to the [Rigidbody2D.SlideMovement.surfaceUp](Rigidbody2D.SlideMovement-surfaceUp.md) vector.  
  
**NOTE:** Slippage will only occur if no initial `velocity` is passed to the [Rigidbody2D.Slide](Rigidbody2D.Slide.md) method. Slippage will always occur if [Rigidbody2D.SlideMovement.surfaceUp](Rigidbody2D.SlideMovement-surfaceUp.md) has zero magnitude.  
  
Additional resources: [Rigidbody2D.SlideMovement.surfaceSlideAngle](Rigidbody2D.SlideMovement-surfaceSlideAngle.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
