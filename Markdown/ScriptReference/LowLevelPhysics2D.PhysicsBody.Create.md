---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.Create.html"
source_sha256: 5c6450fa6d073631a1dcc33d9c965b1bae2fc680981e030150c3b49ed9bf051c
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).Create

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsBody Create(LowLevelPhysics2D.PhysicsWorld world);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world to create the body in. |

### Returns

**PhysicsBody**
The created body.

### Description

Create a body using [PhysicsBodyDefinition.defaultDefinition](LowLevelPhysics2D.PhysicsBodyDefinition-defaultDefinition.md) in the specified world.

---

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsBody Create(LowLevelPhysics2D.PhysicsWorld world,
LowLevelPhysics2D.PhysicsBodyDefinition definition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world to create the body in. |
| definition | The body definition to use. |

### Returns

**PhysicsBody**
The created body.

### Description

Create a body in the specified world.
