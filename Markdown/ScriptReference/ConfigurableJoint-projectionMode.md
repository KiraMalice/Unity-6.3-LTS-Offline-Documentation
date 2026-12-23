---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConfigurableJoint-projectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConfigurableJoint-projectionMode.html"
source_sha256: 15efcff0b92f8a1c235f8d581ca10aa05ef390ca0361029bd62d2bcf2313f847
---

# [ConfigurableJoint](ConfigurableJoint.md).projectionMode

[Switch to Manual](../Manual/class-ConfigurableJoint.md "Go to ConfigurableJoint Component in the Manual")

## Declaration

```csharp
public JointProjectionMode projectionMode;
```

### Description

Brings violated constraints back into alignment even when the solver fails. Projection is not a physical process and does not preserve momentum or respect collision geometry. It is best avoided if practical, but can be useful in improving simulation quality where joint separation results in unacceptable artifacts.
