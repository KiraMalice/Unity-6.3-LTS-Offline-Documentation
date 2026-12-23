---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.ResetInertiaTensor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.ResetInertiaTensor.html"
source_sha256: 9566cc8e1fc63279777a747e1800f9a018e05e4ba4c5c585a2b2b5254754f386
---

# [Rigidbody](Rigidbody.md).ResetInertiaTensor

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void ResetInertiaTensor();
```

### Description

Reset the inertia tensor value and rotation.

Computes the inertia tensor, and the inertia tensor rotation from the colliders attached to this rigidbody and stores it. After calling this function, the inertia tensor and tensor rotation will be updated automatically after any modification of the rigidbody.
