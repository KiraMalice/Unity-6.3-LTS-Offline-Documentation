---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.GetDefaultSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.GetDefaultSubsystem.html"
source_sha256: 908f9309e737c971bb788e2885e8f71b465c8951d476de16f2acd314d5a30920
---

# [SimulatorProviderLoader](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.md).GetDefaultSubsystem

## Declaration

```csharp
public ISubsystem GetDefaultSubsystem();
```

### Returns

**ISubsystem**
The Simulator as currently loaded default subststem. Adaptive Performance always initializes the first subsystem and uses it as a default, because only one subsystem can be present at a given time. You can change subsystem order in the Adaptive Performance Provider Settings.

### Description

Implementation of [AdaptivePerformanceLoader.GetDefaultSubsystem](AdaptivePerformance.AdaptivePerformanceLoader.GetDefaultSubsystem.md)
