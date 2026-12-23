---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedUnscaledTimeAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedUnscaledTimeAsDouble.html"
source_sha256: f47a8331af70d200f04de2c5cc7b4ade06a7b9e1af6e1e00688f44f4cee1d4ae
---

# [Time](Time.md).fixedUnscaledTimeAsDouble

## Declaration

```csharp
public static double fixedUnscaledTimeAsDouble;
```

### Description

The double precision timeScale-independent time at the beginning of the last [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) (Read Only). This is the time in seconds since the start of the game.

Returns the same value if called multiple times in a single frame. Unlike [Time.fixedTimeAsDouble](Time-fixedTimeAsDouble.md) this value is not affected by
[Time.timeScale](Time-timeScale.md). Double precision version of [Time.fixedUnscaledTime](Time-fixedUnscaledTime.md). This offers more precision than a float or single value, particularly
over extended periods of real-world time. In almost all cases, you should use the [Time.fixedUnscaledTimeAsDouble](Time-fixedUnscaledTimeAsDouble.md) equivalent over [Time.fixedUnscaledTime](Time-fixedUnscaledTime.md).
