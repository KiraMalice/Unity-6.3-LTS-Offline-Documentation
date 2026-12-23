---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement.html"
source_sha256: 5a172703e350feee6bc41748b17ad2dce25e7ad9a894b0368e410597cd01cc87
---

# SlideMovement

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The configuration that controls how a [Rigidbody2D.Slide](Rigidbody2D.Slide.md) method behaves.

**NOTE:** This struct can be used in the Unity Inspector for configuration purposes.  
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).

### Properties

| Property | Description |
| --- | --- |
| [gravity](Rigidbody2D.SlideMovement-gravity.md) | The gravity to be applied to the slide position. |
| [gravitySlipAngle](Rigidbody2D.SlideMovement-gravitySlipAngle.md) | When the gravity movement causes a contact with a Collider2D, slippage maybe occur if the surface angle is greater than this angle. |
| [layerMask](Rigidbody2D.SlideMovement-layerMask.md) | A LayerMask that will be used when determining what Collider2D should be detected. |
| [maxIterations](Rigidbody2D.SlideMovement-maxIterations.md) | Controls the maximum number of iterations to perform when determining how a Rigidbody2D will slide. |
| [selectedCollider](Rigidbody2D.SlideMovement-selectedCollider.md) | The specific Collider2D attached to this Rigidbody2D to be used to detect contacts. |
| [startPosition](Rigidbody2D.SlideMovement-startPosition.md) | The start position to slide the Rigidbody2D from. |
| [surfaceAnchor](Rigidbody2D.SlideMovement-surfaceAnchor.md) | The direction and distance to use when detecting if a surface is nearby during a slide iteration. |
| [surfaceSlideAngle](Rigidbody2D.SlideMovement-surfaceSlideAngle.md) | When the velocity movement causes a contact with a Collider2D, a slide maybe occur if the surface angle is less than this angle. |
| [surfaceUp](Rigidbody2D.SlideMovement-surfaceUp.md) | A reference direction used to calculate contact angles. |
| [useAttachedTriggers](Rigidbody2D.SlideMovement-useAttachedTriggers.md) | Can be used to select whether any Collider2D attached to this Rigidbody2D (that are configured as a trigger) are used to detect contacts. |
| [useLayerMask](Rigidbody2D.SlideMovement-useLayerMask.md) | Whether the specified Rigidbody2D.SlideMovement.layerMask should be used or not when determining what Collider2D should be detected. |
| [useNoMove](Rigidbody2D.SlideMovement-useNoMove.md) | Controls if any Rigidbody2D movement will happen or not. |
| [useSimulationMove](Rigidbody2D.SlideMovement-useSimulationMove.md) | Controls whether the Rigidbody2D is instantly moved to the calculated position or is moved with Rigidbody2D.MovePosition. |
| [useStartPosition](Rigidbody2D.SlideMovement-useStartPosition.md) | Whether the specified Rigidbody2D.SlideMovement.startPosition should be used or not. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetLayerMask](Rigidbody2D.SlideMovement.SetLayerMask.md) | A helper method that simultaneously sets both the Rigidbody2D.SlideMovement.layerMask to the specified mask but also sets Rigidbody2D.SlideMovement.useLayerMask to true. |
| [SetStartPosition](Rigidbody2D.SlideMovement.SetStartPosition.md) | A helper method that simultaneously sets both the Rigidbody2D.SlideMovement.startPosition to the specified /position but also sets Rigidbody2D.SlideMovement.useStartPosition to true. |
