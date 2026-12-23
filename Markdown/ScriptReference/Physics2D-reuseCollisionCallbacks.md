---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-reuseCollisionCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-reuseCollisionCallbacks.html"
source_sha256: be8ef485f8343c2d775dc93872558fa398663d25a22a5bf2f5f6b020d88b1b8c
---

# [Physics2D](Physics2D.md).reuseCollisionCallbacks

## Declaration

```csharp
public static bool reuseCollisionCallbacks;
```

### Description

Determines whether the garbage collector should reuse only a single instance of a Collision2D type for all collision callbacks.

When an [MonoBehaviour.OnCollisionEnter2D](MonoBehaviour.OnCollisionEnter2D.md), [MonoBehaviour.OnCollisionStay2D](MonoBehaviour.OnCollisionStay2D.md) or [MonoBehaviour.OnCollisionExit2D](MonoBehaviour.OnCollisionExit2D.md) collision callback occurs, the [Collision2D](Collision2D.md) object passed to it is created for each individual callback. This means the garbage collector has to remove each object, which reduces performance.  
  
When this option is true, only a single instance of the [Collision2D](Collision2D.md) type is created and reused for each individual callback. This reduces waste for the garbage collector to handle and improves performance.  
  
You would only set this option to false if the [Collision2D](Collision2D.md) object is referenced outside of the collision callback for processing later, so recycling the [Collision2D](Collision2D.md) object is not required.
