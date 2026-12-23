---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideResults-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideResults-position.html"
source_sha256: cd07ee79aa172c862578105f7e3d9af89172083d096a9deaa5adc861d692d9be
---

# [Rigidbody2D.SlideResults](Rigidbody2D.SlideResults.md).position

## Declaration

```csharp
public Vector2 position;
```

### Description

The position that was calculate as a target position to move to when performing a [Rigidbody2D.Slide](Rigidbody2D.Slide.md).

When a [Rigidbody2D.Slide](Rigidbody2D.Slide.md) command is complete, this will be the position that both the [Rigidbody2D.position](Rigidbody2D-position.md) and [Transform.position](Transform-position.md) are set to however, if [Rigidbody2D.SlideMovement.useSimulationMove](Rigidbody2D.SlideMovement-useSimulationMove.md) is enabled, then neither the [Rigidbody2D.position](Rigidbody2D-position.md) and [Transform.position](Transform-position.md) will be changd upon return but a [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md) would have been called using this position. If [Rigidbody2D.SlideMovement.useNoMove](Rigidbody2D.SlideMovement-useNoMove.md) is enabled then no move is processed at all but is simply returned here.  
  
Additional resources: [Rigidbody2D.SlideMovement.useNoMove](Rigidbody2D.SlideMovement-useNoMove.md), [Rigidbody2D.SlideMovement.useSimulationMove](Rigidbody2D.SlideMovement-useSimulationMove.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideMovement](Rigidbody2D.SlideMovement.md).
