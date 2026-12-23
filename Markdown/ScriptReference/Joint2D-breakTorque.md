---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-breakTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-breakTorque.html"
source_sha256: 28a4649e97e3cb56c04f781857523b21bb88914576d11030c1bd0b67e02c28c3
---

# [Joint2D](Joint2D.md).breakTorque

## Declaration

```csharp
public float breakTorque;
```

### Description

The torque that needs to be applied for this joint to break.

When a joint tries to constrain a [Rigidbody2D](Rigidbody2D.md) it may need to apply torque to do so. This is known as the [reactionTorque](Joint2D-reactionTorque.md). Each physics update, the [breakTorque](Joint2D-breakTorque.md) is compared to the [reactionTorque](Joint2D-reactionTorque.md); if it exceeds it then [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) is called with a reference to the joint that broke. Knowing the joint that broke you can check the actual reaction torque that broke the joint using [reactionTorque](Joint2D-reactionTorque.md) or [Joint2D.GetReactionTorque](Joint2D.GetReactionTorque.md).  
  
The break torque can be set to [Mathf.Infinity](Mathf.Infinity.md) to make the joint unbreakable by any amount of reaction torque. Alternately, setting the [breakAction](Joint2D-breakAction.md) to [JointBreakAction2D.Ignore](JointBreakAction2D.Ignore.md) will make the joint unbreakable by either [breakForce](Joint2D-breakForce.md) or [breakTorque](Joint2D-breakTorque.md).  
  
The action taken when a joint exceeds the breakForce is controlled by [breakAction](Joint2D-breakAction.md).  
  
Note: [breakTorque](Joint2D-breakTorque.md) is not available on [DistanceJoint2D](DistanceJoint2D.md), [SpringJoint2D](SpringJoint2D.md) or [TargetJoint2D](TargetJoint2D.md).  
  
Additional resources: [Joint2D.reactionTorque](Joint2D-reactionTorque.md), [Joint2D.GetReactionTorque](Joint2D.GetReactionTorque.md) & [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md).
