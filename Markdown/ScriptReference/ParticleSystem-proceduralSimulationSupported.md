---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem-proceduralSimulationSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem-proceduralSimulationSupported.html"
source_sha256: 672fc146d70f9720823618ccfe9f0dddbc7c1cf0ef63549f36f1820951132f71
---

# [ParticleSystem](ParticleSystem.md).proceduralSimulationSupported

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool proceduralSimulationSupported;
```

### Description

Determines whether this system supports Procedural Simulation.

Internally, each of the Built-In Particle Systems has two modes of operation: procedural and non-procedural.  
  
In procedural mode, it is possible to know the state of a Built-in Particle System for any point in time (past and future) whereas a non-procedural system is unpredictable. This means that it is possible to prewarm a system quickly by fast forwarding the procedural system. This also allows Unity to calculate the bounding box of the Built-in Particle System more efficiently.  
  
In order to support Procedural Simulation, you can only use a subset of the Built-in Particle System modules and properties. For example, using the [Limit Velocity over Lifetime module](ParticleSystem-limitVelocityOverLifetime.md) will disable Procedural Simulation. Additionally, modifying any properties from script whilst the system is playing will also disable Procedural Simulation.  
  
To discover if you are using any properties that disable this feature, a small speech bubble appears in the upper right corner of the **Inspector** window. The tooltip for this icon gives you details about why Procedural Simulation is disabled.
