---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideResults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideResults.html"
source_sha256: 72bea5974807ae8289faba34d202922bf492c215effaeed0c747894b5ea8228d
---

# SlideResults

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The results of a slide movement performed with [Rigidbody2D.Slide](Rigidbody2D.Slide.md).

These results can be used to both tune movement configuration and to implement further logic to react to the specific surfaces encountered when a slide occurs.  
  
**NOTE:** This struct can be used in the Unity Inspector for display purposes.  
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideMovement](Rigidbody2D.SlideMovement.md).

### Properties

| Property | Description |
| --- | --- |
| [iterationsUsed](Rigidbody2D.SlideResults-iterationsUsed.md) | Returns the number of iterations used when performing a Rigidbody2D.Slide. |
| [position](Rigidbody2D.SlideResults-position.md) | The position that was calculate as a target position to move to when performing a Rigidbody2D.Slide. |
| [remainingVelocity](Rigidbody2D.SlideResults-remainingVelocity.md) | Returns the remaining velocity that couldn't be used when performing a Rigidbody2D.Slide. |
| [slideHit](Rigidbody2D.SlideResults-slideHit.md) | The specific contact found when a slide movement is performed with Rigidbody2D.Slide. |
| [surfaceHit](Rigidbody2D.SlideResults-surfaceHit.md) | The specific contact found when a slide movement is performed with Rigidbody2D.Slide. |
