---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetAndWriteTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetAndWriteTransform.html"
source_sha256: 8fbaefcc69a12d2110c3cc0cd0d0b4f5ef91930f32429b541843e1e29723d0a6
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetAndWriteTransform

## Declaration

```csharp
public bool SetAndWriteTransform(LowLevelPhysics2D.PhysicsTransform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The full transform of the body composed of position and rotation. |

### Returns

**bool**
Whether the [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) was written to.

### Description

Set the full transform of the body composed of position and rotation and also write to the associated [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md).
The [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) won't be written to if it isn't assigned or the [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md) are off. The body will always be updated however.
See [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md).
