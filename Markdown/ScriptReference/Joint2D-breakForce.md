---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-breakForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-breakForce.html"
source_sha256: 47046123b1f527baaf66b7be1a05f9f81a27edad10b405270aafafe32575a315
---

# [Joint2D](Joint2D.md).breakForce

## Declaration

```csharp
public float breakForce;
```

### Description

The force that needs to be applied for this joint to break.

When a joint tries to constrain a [Rigidbody2D](Rigidbody2D.md) it may need to apply a force to do so. This is known as the [reactionForce](Joint2D-reactionForce.md). Each physics update, the [breakForce](Joint2D-breakForce.md) is compared to the size of the [reactionForce](Joint2D-reactionForce.md); if it exceeds it then [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) is called with a reference to the joint that broke. Knowing the joint that broke, you can check the actual reaction force that broke the joint using [reactionForce](Joint2D-reactionForce.md) or [Joint2D.GetReactionForce](Joint2D.GetReactionForce.md).  
  
The break force can be set to [Mathf.Infinity](Mathf.Infinity.md) to make the joint unbreakable by any amount of reaction force. Alternately, setting the [breakAction](Joint2D-breakAction.md) to [JointBreakAction2D.Ignore](JointBreakAction2D.Ignore.md) will make the joint unbreakable by either [breakForce](Joint2D-breakForce.md) or [breakTorque](Joint2D-breakTorque.md).  
  
The action taken when a joint exceeds the breakForce is controlled by [breakAction](Joint2D-breakAction.md).  
  
Additional resources: [Joint2D.reactionForce](Joint2D-reactionForce.md), [Joint2D.GetReactionForce](Joint2D.GetReactionForce.md) & [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md).
