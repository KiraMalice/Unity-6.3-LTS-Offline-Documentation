---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-unscaledTimeAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-unscaledTimeAsDouble.html"
source_sha256: 6a852e72218c83b15f77170aab92498424de75d2357a118cc4e346f7c0b6ade1
---

# [Time](Time.md).unscaledTimeAsDouble

## Declaration

```csharp
public static double unscaledTimeAsDouble;
```

### Description

The double precision timeScale-independent time for this frame (Read Only). This is the time in seconds since the start of the game.

Double precision version of [Time.unscaledTime](Time-unscaledTime.md). This offers more precision than a float or single value, particularly
over extended periods of real-world time. In almost all cases, use the `unscaledTimeAsDouble` equivalent over [Time.unscaledTime](Time-unscaledTime.md).  
  
When called from inside MonoBehaviour's [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md), it returns the unscaled fixed time.  
  
Returns the same value if called multiple times in a single frame. Unlike [Time.timeAsDouble](Time-timeAsDouble.md) this value is not affected by [Time.timeScale](Time-timeScale.md).
