---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-currentForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-currentForce.html"
source_sha256: 386f71b17a9ae9d81e69c9ffe49b1f8b598eaa3d4eee6678dfc27b6f0c4c031e
---

# [Joint](Joint.md).currentForce

## Declaration

```csharp
public Vector3 currentForce;
```

### Description

The force applied by the solver to satisfy all constraints.

The returned value is relative to [Joint.connectedBody](Joint-connectedBody.md) if it's set. Otherwise, in world space. Additional resources: [Joint.currentTorque](Joint-currentTorque.md).
