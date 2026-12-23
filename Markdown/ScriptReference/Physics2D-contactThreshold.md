---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-contactThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-contactThreshold.html"
source_sha256: 541ba808d94eed6ae609a2a63161a5b820cc25dfb233ed6449681eb12e788527
---

# [Physics2D](Physics2D.md).contactThreshold

## Declaration

```csharp
public static float contactThreshold;
```

### Description

A threshold below which a contact is automatically disabled.

Colliders placed side-by-side do not form a continuous surface which can result in unwanted contacts (known as "ghost collisions") when moving across these colliders. The main use-case here is to try to suppress these kinds of contacts.  
  
When using a [Rigidbody2D](Rigidbody2D.md) set to [CollisionDetectionMode2D.Continuous](CollisionDetectionMode2D.Continuous.md), if a contact overlaps with a distance less than this threshold, it is automatically disabled as indicated in [Collision2D.enabled](Collision2D-enabled.md).  
  
The threshold is not used when the [Rigidbody2D](Rigidbody2D.md) is set to [CollisionDetectionMode2D.Discrete](CollisionDetectionMode2D.Discrete.md) or the threshold is set to zero.  
  
**NOTES**: Caution is advised against changing this threshold as increasing it may cause valid contacts to be disabled resulting in collider penetration/tunnelling and reducing it may allow unwanted contacts to be left enabled. Also, there is no guarantee that all such unwanted contacts can be suppressed with the contact threshold.
