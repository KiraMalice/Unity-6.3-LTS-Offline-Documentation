---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-breakTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-breakTorque.html"
source_sha256: f76f642a36530aea844d51423b03f61e2b596c53a7d799fa56316865da973f36
---

# [Joint](Joint.md).breakTorque

## Declaration

```csharp
public float breakTorque;
```

### Description

The torque that needs to be applied for this joint to break. To be able to break, a joint must be \_Locked\_ or \_Limited\_ on the axis of rotation where the torque is being applied. This means that some joints cannot break, such as an unconstrained Configurable Joint.

The torque might come from collisions with other objects, forces applied with [Rigidbody.AddTorque](Rigidbody.AddTorque.md) or from other joints.
The break torque can be set to [Mathf.Infinity](Mathf.Infinity.md) to render the joint unbreakable.
Additional resources: [Joint.OnJointBreak](Joint.OnJointBreak.md).
