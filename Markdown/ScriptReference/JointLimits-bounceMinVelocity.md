---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointLimits-bounceMinVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointLimits-bounceMinVelocity.html"
source_sha256: af34c59e590b42303b4225ef8e8a1faba7a189687faf5ee10dcdc1a6f2b6cf3f
---

# [JointLimits](JointLimits.md).bounceMinVelocity

## Declaration

```csharp
public float bounceMinVelocity;
```

### Description

The minimum impact velocity which will cause the joint to bounce.

Additional resources: [bounciness](JointLimits-bounciness.md).  
  
Setting this very low, like zero, will cause the joint to never stop bouncing. This can lead to jittering and performance problems.
  
Setting this very high will cause to joint to never bounce.
