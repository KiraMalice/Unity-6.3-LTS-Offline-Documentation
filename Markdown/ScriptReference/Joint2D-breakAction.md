---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint2D-breakAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint2D-breakAction.html"
source_sha256: fea1c5962255c45fa45b3d7400fbd6d1e12a91487200ecccd812560360b8315f
---

# [Joint2D](Joint2D.md).breakAction

## Declaration

```csharp
public JointBreakAction2D breakAction;
```

### Description

The action to take when the joint breaks the [breakForce](Joint2D-breakForce.md) or [breakTorque](Joint2D-breakTorque.md).

A joint breaks when the force a joint exerts exceeds [breakForce](Joint2D-breakForce.md) or when the torque a joint exerts exceeds [breakTorque](Joint2D-breakTorque.md). The joint action happens after the call to [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) has completed. If the [breakAction](Joint2D-breakAction.md) is changed during the [Joint2D.OnJointBreak2D](Joint2D.OnJointBreak2D.md) callback then that updated action happens.  
  
Additional resources: [JointBreakAction2D](JointBreakAction2D.md).
