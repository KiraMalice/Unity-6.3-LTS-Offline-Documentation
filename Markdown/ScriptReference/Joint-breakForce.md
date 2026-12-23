---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-breakForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-breakForce.html"
source_sha256: 241651a627d495e759efe8c128cc74448e5794666e28b16d55cef1e503ee8321
---

# [Joint](Joint.md).breakForce

## Declaration

```csharp
public float breakForce;
```

### Description

The force that needs to be applied for this joint to break.

The force might come from collisions with other objects, forces applied with [Rigidbody.AddTorque](Rigidbody.AddTorque.md) or from other joints.
The break force can be set to [Mathf.Infinity](Mathf.Infinity.md) to render the joint unbreakable.
Additional resources: [Joint.OnJointBreak](Joint.OnJointBreak.md).
