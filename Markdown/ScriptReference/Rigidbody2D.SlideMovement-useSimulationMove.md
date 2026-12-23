---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-useSimulationMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-useSimulationMove.html"
source_sha256: 962a9354904f6588efc579dcdc9142ca94c971a27d88b2d703c358e12a503968
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).useSimulationMove

## Declaration

```csharp
public bool useSimulationMove;
```

### Description

Controls whether the [Rigidbody2D](Rigidbody2D.md) is instantly moved to the calculated position or is moved with [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md).

When a slide movement is complete, a new [Rigidbody2D](Rigidbody2D.md) position has been calculated however, the [Rigidbody2D](Rigidbody2D.md) hasn't actually been moved at this stage. It is here that the [Rigidbody2D](Rigidbody2D.md) can be instantly positioned at the new position or the move can be deferred using [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md).   
  
When this is enabled, [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md) is used to perform the move when the simulation next runs.
When this is disabled, the [Rigidbody2D](Rigidbody2D.md) is instantly set at its new position. It should be noted that both the [Rigidbody2D](Rigidbody2D.md) and the [Transform](Transform.md) will be updated when this happens and that any [Rigidbody2D](Rigidbody2D.md) interpolation continues to work as expected.  
  
**NOTE:** If [Rigidbody2D.SlideMovement.useNoMove](Rigidbody2D.SlideMovement-useNoMove.md) is enabled then a simulation move cannot be used and should be disabled.  
  
Additional resources: [Rigidbody2D.SlideMovement.useNoMove](Rigidbody2D.SlideMovement-useNoMove.md), [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
