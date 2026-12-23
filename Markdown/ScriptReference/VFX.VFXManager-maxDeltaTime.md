---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager-maxDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager-maxDeltaTime.html"
source_sha256: f6e577c9d4444935162a8834ce5184523ed1db349899bbee5f8ef0c113841bdb
---

# [VFXManager](VFX.VFXManager.md).maxDeltaTime

## Declaration

```csharp
public static float maxDeltaTime;
```

### Description

The maximum allowed delta time for an update interval. This limit affects `fixedDeltaTime` and `deltaTime`. The tick rate is in seconds.

At run-time, [Time.timeScale](Time-timeScale.md) affects the `fixedDeltaTime` and `deltaTime` intervals. These values are less than or equal to [VFXManager.maxDeltaTime](VFX.VFXManager-maxDeltaTime.md).  
  
The `fixedDeltaTime` interval can be an integer multiple of [VFXManager.fixedTimeStep](VFX.VFXManager-fixedTimeStep.md).
