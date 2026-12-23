---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CreateBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CreateBody.html"
source_sha256: 319072c104cbcd1a55abd608f7107e1800b2f04787e6c2e4cadcf3fcc5451f7c
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CreateBody

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsBody CreateBody();
```

### Returns

**PhysicsBody**
The created body.

### Description

Create a body using the [PhysicsBodyDefinition.defaultDefinition](LowLevelPhysics2D.PhysicsBodyDefinition-defaultDefinition.md) in the world.
See [PhysicsBody.Create](LowLevelPhysics2D.PhysicsBody.Create.md).

---

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsBody CreateBody(LowLevelPhysics2D.PhysicsBodyDefinition definition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| definition | The body definition to use. |

### Returns

**PhysicsBody**
The created body.

### Description

Create a body in the world.
See [PhysicsBody.Create](LowLevelPhysics2D.PhysicsBody.Create.md).
