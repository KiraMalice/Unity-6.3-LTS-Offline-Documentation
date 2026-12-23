---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-currentTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-currentTorque.html"
source_sha256: df42c514839fb6b874cbdcabab450575e8c197593113e502ce07b3c88f6592f5
---

# [Joint](Joint.md).currentTorque

## Declaration

```csharp
public Vector3 currentTorque;
```

### Description

The torque applied by the solver to satisfy all constraints.

The returned value is relative to [Joint.connectedBody](Joint-connectedBody.md) if it's set. Otherwise, in world space. Additional resources: [Joint.currentForce](Joint-currentForce.md).
