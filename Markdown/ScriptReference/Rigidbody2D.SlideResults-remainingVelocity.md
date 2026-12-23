---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideResults-remainingVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideResults-remainingVelocity.html"
source_sha256: 347ecad92607d91312abbee579c145154d78d550481e70f1e03000179cad0032
---

# [Rigidbody2D.SlideResults](Rigidbody2D.SlideResults.md).remainingVelocity

## Declaration

```csharp
public Vector2 remainingVelocity;
```

### Description

Returns the remaining velocity that couldn't be used when performing a [Rigidbody2D.Slide](Rigidbody2D.Slide.md).

There are a few reasons why all the specified velocity may not be used:

- An error occured due to an invalid argument provided.
- The [Rigidbody2D.SlideMovement.maxIterations](Rigidbody2D.SlideMovement-maxIterations.md) was reached so movement was stopped.

Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideMovement](Rigidbody2D.SlideMovement.md).
