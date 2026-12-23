---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterJoint-projectionAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterJoint-projectionAngle.html"
source_sha256: eafb4e2aac191293e73c3c1b6d93a2551bbaf7f06957897b49270e36b95e7c62
---

# [CharacterJoint](CharacterJoint.md).projectionAngle

[Switch to Manual](../Manual/class-CharacterJoint.md "Go to CharacterJoint Component in the Manual")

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
