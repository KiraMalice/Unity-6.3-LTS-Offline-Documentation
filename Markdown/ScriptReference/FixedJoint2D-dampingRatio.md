---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FixedJoint2D-dampingRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FixedJoint2D-dampingRatio.html"
source_sha256: 9ec4978b1ecd65e53371947674febdcc2849d7b903d92014cbcf088576a441da
---

# [FixedJoint2D](FixedJoint2D.md).dampingRatio

## Declaration

```csharp
public float dampingRatio;
```

### Description

The amount by which the spring force is reduced in proportion to the movement speed.

The spring will oscillate with a certain frequency as it attempts to reestablish the desired distance between the objects. The higher the damping ratio, the quicker the oscillation will die down to zero.  
  
Additional resources: [frequency](FixedJoint2D-frequency.md).
