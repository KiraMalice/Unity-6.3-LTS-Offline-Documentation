---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.Simulate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.Simulate.html"
source_sha256: d6c47f90eda62cef9c774caca9488051c8492df581c23788f262fc48d4edc716
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).Simulate

## Declaration

```csharp
public void Simulate(float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deltaTime | The amount of time to forward simulate the world. |

### Description

Simulate the world.
The world should must have its [PhysicsWorld.simulationType](LowLevelPhysics2D.PhysicsWorld-simulationType.md) set to [PhysicsWorld.SimulationType.Script](LowLevelPhysics2D.PhysicsWorld.SimulationType.Script.md) for this to work.

---

## Declaration

```csharp
public static void Simulate(ReadOnlySpan<PhysicsWorld> worlds,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worlds | The worlds to forward simulate. |
| deltaTime | The amount of time to forward simulate the world. |

### Description

Simulate a batch of worlds.
The worlds can be simulated concurrently depending on the setting of [PhysicsLowLevelSettings2D.concurrentSimulations](LowLevelPhysics2D.PhysicsLowLevelSettings2D-concurrentSimulations.md).
The worlds in the batch must have their [PhysicsWorld.simulationType](LowLevelPhysics2D.PhysicsWorld-simulationType.md) set to [PhysicsWorld.SimulationType.Script](LowLevelPhysics2D.PhysicsWorld.SimulationType.Script.md).
