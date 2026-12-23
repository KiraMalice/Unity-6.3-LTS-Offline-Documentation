---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D.GetReactionForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D.GetReactionForce.html"
source_sha256: 248fcbd9b1b63727216a0940cd628f6f3bea775212e5c3e347daba7a15336669
---

# [Joint2D](Joint2D.md).GetReactionForce

## Declaration

```csharp
public Vector2 GetReactionForce(float timeStep);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeStep | The time to calculate the reaction force for. |

### Returns

**Vector2**
The reaction force of the joint in the specified `timeStep`.

### Description

Gets the reaction force of the joint given the specified `timeStep`.

When a joint tries to constrain a Rigidbody2D it may need to apply a force to do so. This is known as the reaction force.  
  
Additional resources: [reactionForce](Joint2D-reactionForce.md), [breakForce](Joint2D-breakForce.md).
