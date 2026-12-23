---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedUnscaledTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedUnscaledTime.html"
source_sha256: e25a3a177da485d98442b580e88aa5cb90755d98f5755b9193afa8d8a9bd3d0c
---

# [Time](Time.md).fixedUnscaledTime

## Declaration

```csharp
public static float fixedUnscaledTime;
```

### Description

The timeScale-independent time at the beginning of the last [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) phase (Read Only). This is the time in seconds since the start of the game.

This value is updated in fixed increments equal to [Time.fixedUnscaledDeltaTime](Time-fixedUnscaledDeltaTime.md).  
  
 Unlike [Time.fixedTime](Time-fixedTime.md) this value is not affected by [Time.timeScale](Time-timeScale.md).
