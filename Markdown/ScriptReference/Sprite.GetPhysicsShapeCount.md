---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.GetPhysicsShapeCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.GetPhysicsShapeCount.html"
source_sha256: f7c5faad3052e94cc04de58c83a3b6f29b97dd1716b4b7b76f74f19bb09fcbff
---

# [Sprite](Sprite.md).GetPhysicsShapeCount

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public int GetPhysicsShapeCount();
```

### Returns

**int**
The number of physics shapes for the Sprite.

### Description

The number of physics shapes for the Sprite.

A *physics shape* is a cyclic sequence of line segments between points that define the outline of the Sprite used for physics. Since the Sprite can have holes and discontinuous parts, its outline is not necessarily defined by a single physics shape.
