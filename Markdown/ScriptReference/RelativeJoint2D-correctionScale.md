---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RelativeJoint2D-correctionScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RelativeJoint2D-correctionScale.html"
source_sha256: 29533f42163512dc3f99f408924f9053bfbddbb53f007f7f15659d463db56a2c
---

# [RelativeJoint2D](RelativeJoint2D.md).correctionScale

## Declaration

```csharp
public float correctionScale;
```

### Description

Scales both the linear and angular forces used to correct the required relative orientation.

Adjusting the correction scale will scale the amount of force and torque applied by the joint. No more than the specified [maxForce](RelativeJoint2D-maxForce.md) or [maxTorque](RelativeJoint2D-maxTorque.md) will be applied however.  
  
Additional resources: [maxForce](RelativeJoint2D-maxForce.md) or [maxTorque](RelativeJoint2D-maxTorque.md).
