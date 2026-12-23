---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConfigurableJoint-projectionDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConfigurableJoint-projectionDistance.html"
source_sha256: 851df6bbeffe1e7631f97c9a5bab55d9f1efcb4c2bc68f50b0a7d3af92440524
---

# [ConfigurableJoint](ConfigurableJoint.md).projectionDistance

[Switch to Manual](../Manual/class-ConfigurableJoint.md "Go to ConfigurableJoint Component in the Manual")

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
