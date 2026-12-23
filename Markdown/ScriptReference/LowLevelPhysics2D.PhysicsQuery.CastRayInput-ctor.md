---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastRayInput-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastRayInput-ctor.html"
source_sha256: deee20d40281312363f40cf9709fe8a33a7b05ca1285ed1f0e08f566f34e02e6
---

# PhysicsQuery.CastRayInput Constructor

## Declaration

```csharp
public PhysicsQuery.CastRayInput();
```

### Description

Create a default Cast Ray input.

---

## Declaration

```csharp
public PhysicsQuery.CastRayInput(Vector2 origin,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The origin (start) of the ray. |
| translation | The translation relative to the CastRayInput.origin of the ray. |

### Description

Create a Cast-Ray with a default fraction of 1.
