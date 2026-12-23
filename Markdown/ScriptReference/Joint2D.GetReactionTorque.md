---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D.GetReactionTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D.GetReactionTorque.html"
source_sha256: 317a3e6da1895bc3daff28310729b43c4a792c89fb2ed2aa38b98c44074747fb
---

# [Joint2D](Joint2D.md).GetReactionTorque

## Declaration

```csharp
public float GetReactionTorque(float timeStep);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeStep | The time to calculate the reaction torque for. |

### Returns

**float**
The reaction torque of the joint in the specified `timeStep`.

### Description

Gets the reaction torque of the joint given the specified `timeStep`.

When a joint tries to constrain a Rigidbody2D it may need to apply torque to do so. This is known as the reaction torque.  
  
Additional resources: [reactionTorque](Joint2D-reactionTorque.md), [breakTorque](Joint2D-breakTorque.md).
