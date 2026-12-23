---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterJoint-projectionDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterJoint-projectionDistance.html"
source_sha256: fd1a1e25724d9a427edc12bdb97d3e3243be5b500eba01d335f4baad7cbb769c
---

# [CharacterJoint](CharacterJoint.md).projectionDistance

[Switch to Manual](../Manual/class-CharacterJoint.md "Go to CharacterJoint Component in the Manual")

## Declaration

```csharp
public float projectionDistance;
```

### Description

Set the linear tolerance threshold for projection.

If the joint separates by more than this distance along its locked degrees of freedom, the solver
will move the bodies to close the distance.  
  
Setting a very small tolerance may result in simulation jitter or other artifacts.  
  
Sometimes it is not possible to project (for example when the joints form a cycle).
