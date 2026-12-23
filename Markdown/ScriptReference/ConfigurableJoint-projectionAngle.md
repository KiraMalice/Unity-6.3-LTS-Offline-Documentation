---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConfigurableJoint-projectionAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConfigurableJoint-projectionAngle.html"
source_sha256: 2aeab1a348d00e145a1049c597f26cafdeb28195860b2dcb4735cbc8989f9a52
---

# [ConfigurableJoint](ConfigurableJoint.md).projectionAngle

[Switch to Manual](../Manual/class-ConfigurableJoint.md "Go to ConfigurableJoint Component in the Manual")

## Declaration

```csharp
public float projectionAngle;
```

### Description

Set the angular tolerance threshold (in degrees) for projection.  
  
If the joint deviates by more than this angle around its locked angular degrees of freedom,
the solver will move the bodies to close the angle.  
  
Setting a very small tolerance may result in simulation jitter or other artifacts.  
  
Sometimes it is not possible to project (for example when the joints form a cycle).
