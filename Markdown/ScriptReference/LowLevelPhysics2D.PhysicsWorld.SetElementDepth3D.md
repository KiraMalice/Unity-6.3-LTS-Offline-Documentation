---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SetElementDepth3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SetElementDepth3D.html"
source_sha256: b74ec068798d7288c00263abf17ccebc4100b21890d26fb9dc50e9e079718cb3
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SetElementDepth3D

## Declaration

```csharp
public void SetElementDepth3D(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 3D position to extract the element depth from. |

### Description

Set the element depth using the specified 3D position. The relevant axis will be extracted using the current [PhysicsWorld.transformPlane](LowLevelPhysics2D.PhysicsWorld-transformPlane.md).
This is only used in the Unity Editor or in a Development Player.  
  
 For more details, see [PhysicsWorld.elementDepth](LowLevelPhysics2D.PhysicsWorld-elementDepth.md).
