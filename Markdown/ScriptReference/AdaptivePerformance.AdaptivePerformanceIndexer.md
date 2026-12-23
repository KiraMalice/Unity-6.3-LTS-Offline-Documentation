---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceIndexer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceIndexer.html"
source_sha256: ba3cdfe9c2807a7572f644656e1d25c511c10cf3eb70223bc8e87cd62bd56955
---

# AdaptivePerformanceIndexer

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Higher level implementation of Adaptive performance that tracks performance and thermal states of the device and provides them to [AdaptivePerformanceScaler](AdaptivePerformance.AdaptivePerformanceScaler.md) which use the information to increase or decrease performance levels.
System acts as [AdaptivePerformanceScaler](AdaptivePerformance.AdaptivePerformanceScaler.md) manager and handles the lifetime of the scalers in the scenes.

### Properties

| Property | Description |
| --- | --- |
| [PerformanceAction](AdaptivePerformance.AdaptivePerformanceIndexer.PerformanceAction.md) | Current determined action needed from performance state. Action StateAction.Increase will be ignored if ThermalAction is decreasing. |
| [ThermalAction](AdaptivePerformance.AdaptivePerformanceIndexer.ThermalAction.md) | Current determined action needed from thermal state. Action StateAction.Increase will be ignored if PerformanceAction is decreasing. |
| [TimeUntilNextAction](AdaptivePerformance.AdaptivePerformanceIndexer.TimeUntilNextAction.md) | Time left until next action. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAllRegisteredScalers](AdaptivePerformance.AdaptivePerformanceIndexer.GetAllRegisteredScalers.md) | Returns all scalers independent of their state. |
| [GetAppliedScalers](AdaptivePerformance.AdaptivePerformanceIndexer.GetAppliedScalers.md) | Returns all currently applied scalers. |
| [GetDisabledScalers](AdaptivePerformance.AdaptivePerformanceIndexer.GetDisabledScalers.md) | Returns all currently disabled scalers. |
| [GetUnappliedScalers](AdaptivePerformance.AdaptivePerformanceIndexer.GetUnappliedScalers.md) | Returns all currently unapplied scalers. |
| [UnapplyAllScalers](AdaptivePerformance.AdaptivePerformanceIndexer.UnapplyAllScalers.md) | Unapply all currently active scalers. |

### Protected Methods

| Method | Description |
| --- | --- |
| [DeltaTime](AdaptivePerformance.AdaptivePerformanceIndexer.DeltaTime.md) | Returns Time.deltaTime only and is primarily encapsulated for tests. |
