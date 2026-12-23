---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-simulationLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-simulationLayers.html"
source_sha256: 446f6627b077b364ab76cd224a09f7447049d67104e0a85fa6861947328b65f2
---

# [Physics2D](Physics2D.md).simulationLayers

## Declaration

```csharp
public static LayerMask simulationLayers;
```

### Description

The [Rigidbody2D](Rigidbody2D.md) and [Collider2D](Collider2D.md) layers to simulate.

By default, [All Layers](Physics2D.AllLayers.md) are simulated, however if you specify layers in this property then only the [Rigidbody2D](Rigidbody2D.md) on those layers will be simulated. Along with this, only contacts for [Collider2D](Collider2D.md) on the specified layer(s) will be handled. Finally, only [joints](Joint2D.md) or [effectors](Effector2D.md) on the specified layer(s) will be handled.  
  
This property is only used when the Physics2D.SimulationMode is in one of the automatic simulation modes i.e. [SimulationMode2D.FixedUpdate](SimulationMode2D.FixedUpdate.md) or [SimulationMode2D.Update](SimulationMode2D.Update.md). When using [SimulationMode2D.Script](SimulationMode2D.Script.md) and calling [Physics2D.Simulate](Physics2D.Simulate.md), the simulation layers are pass as an argument.  
  
Additional resources: [Physics2D.simulationMode](Physics2D-simulationMode.md) and [Physics2D.Simulate](Physics2D.Simulate.md).
