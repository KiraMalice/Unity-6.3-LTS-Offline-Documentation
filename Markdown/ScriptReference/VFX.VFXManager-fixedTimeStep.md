---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager-fixedTimeStep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager-fixedTimeStep.html"
source_sha256: f6d7f3456902a0ebfd565700044a51b8806ae50d74edc1a9fab6786e17502391
---

# [VFXManager](VFX.VFXManager.md).fixedTimeStep

## Declaration

```csharp
public static float fixedTimeStep;
```

### Description

The fixed interval in which the frame rate updates. The tick rate is in seconds.

At run-time, [Time.timeScale](Time-timeScale.md) affects the `fixedDeltaTime` and `deltaTime` intervals. These values are less than or equal to [VFXManager.maxDeltaTime](VFX.VFXManager-maxDeltaTime.md).  
  
The `fixedDeltaTime` interval can be an integer multiple of [VFXManager.fixedTimeStep](VFX.VFXManager-fixedTimeStep.md).
