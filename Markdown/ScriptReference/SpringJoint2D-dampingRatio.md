---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpringJoint2D-dampingRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpringJoint2D-dampingRatio.html"
source_sha256: 360d5ead8c86a4898f3203fdcec33772b6f093ef7dcbbe84ac3992e09494c390
---

# [SpringJoint2D](SpringJoint2D.md).dampingRatio

## Declaration

```csharp
public float dampingRatio;
```

### Description

The amount by which the spring force is reduced in proportion to the movement speed.

The spring will oscillate with a certain frequency as it attempts to reestablish the desired distance between the objects. The higher the damping ratio, the quicker the oscillation will die down to zero.  
  
Additional resources: [frequency](SpringJoint2D-frequency.md).
