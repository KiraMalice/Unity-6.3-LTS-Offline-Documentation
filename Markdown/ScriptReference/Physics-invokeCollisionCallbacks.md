---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-invokeCollisionCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-invokeCollisionCallbacks.html"
source_sha256: db34c31ea61c4c3300ff1c0cf8342c8d0be6b6e7213e05fa91b3b8c34261f52c
---

# [Physics](Physics.md).invokeCollisionCallbacks

## Declaration

```csharp
public static bool invokeCollisionCallbacks;
```

### Description

Whether or not [MonoBehaviour](MonoBehaviour.md) collision messages will be sent by the physics system.

If this property is set to `true`, [MonoBehaviour.OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md), [MonoBehaviour.OnCollisionStay](MonoBehaviour.OnCollisionStay.md), and [MonoBehaviour.OnCollisionExit](MonoBehaviour.OnCollisionExit.md) messages will be sent to the corresponding scripts that have these methods implemented.  
  
If this property is set to `false`, no [MonoBehaviour.OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md), [MonoBehaviour.OnCollisionStay](MonoBehaviour.OnCollisionStay.md), or [MonoBehaviour.OnCollisionExit](MonoBehaviour.OnCollisionExit.md) messages will be sent. This can be beneficial when only the [Physics.ContactEvent](Physics.ContactEvent.md) is used to read contacts as this will stop the physics system from iterating simulation results.  
  
Note: This does not affect trigger events.
