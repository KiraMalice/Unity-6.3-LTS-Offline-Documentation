---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetTransformWriteTweens.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetTransformWriteTweens.html"
source_sha256: 4c3d64f00f7233c7a5a33d7097c9888e273b963b6a4bb6847345ddf7a2291a20
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetTransformWriteTweens

## Declaration

```csharp
public NativeArray<TransformWriteTween> GetTransformWriteTweens();
```

### Returns

**NativeArray<TransformWriteTween>**
A world-owned view of the existing Transform Write Tweens that are handled per-frame.
Contents are invalidated by the next simulation step.

### Description

Gets all the existing Transform Write Tweens that are handled per-frame.  
  
 The returned NativeArray\_1 aliases the per-frame internal buffer owned by the world; it does not own its memory (so disposing it does nothing).
The contents are only valid until the next simulation step runs, after which the buffer may be reused or destroyed.
If a longer-lived copy is required, copy the contents into a caller-owned NativeArray\_1.
