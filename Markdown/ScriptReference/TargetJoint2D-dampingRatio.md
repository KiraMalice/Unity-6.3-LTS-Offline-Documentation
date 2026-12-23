---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TargetJoint2D-dampingRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TargetJoint2D-dampingRatio.html"
source_sha256: 31b78580298da5210ceb89a5a23c8cc1709f83a3190d6d09c7fa24d7f1c6d00b
---

# [TargetJoint2D](TargetJoint2D.md).dampingRatio

## Declaration

```csharp
public float dampingRatio;
```

### Description

The amount by which the target spring force is reduced in proportion to the movement speed.

The target spring will oscillate with a certain frequency as it attempts to reestablish the target position. The higher the damping ratio, the quicker the oscillation will die down to zero.  
  
Additional resources: [frequency](TargetJoint2D-frequency.md).
