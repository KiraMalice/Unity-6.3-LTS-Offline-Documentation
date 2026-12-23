---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-reuseCollisionCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-reuseCollisionCallbacks.html"
source_sha256: ecc2c65a6d462c1bab0f8e430e07e60d4b994e4f26f3ae625304b6a0bc28bca9
---

# [Physics](Physics.md).reuseCollisionCallbacks

## Declaration

```csharp
public static bool reuseCollisionCallbacks;
```

### Description

Determines whether the garbage collector should reuse only a single instance of a Collision type for all collision callbacks.

When an [MonoBehaviour.OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md), [MonoBehaviour.OnCollisionStay](MonoBehaviour.OnCollisionStay.md) or [MonoBehaviour.OnCollisionExit](MonoBehaviour.OnCollisionExit.md) collision callback occurs, the [Collision](Collision.md) object passed to it is created for each individual callback. This means the garbage collector has to remove each object, which reduces performance.  
  
When this option is true, only a single instance of the [Collision](Collision.md) type is created and reused for each individual callback. This reduces waste for the garbage collector to handle and improves performance.  
  
You would only set this option to false if the [Collision](Collision.md) object is referenced outside of the collision callback for processing later, so recycling the [Collision](Collision.md) object is not desired.
