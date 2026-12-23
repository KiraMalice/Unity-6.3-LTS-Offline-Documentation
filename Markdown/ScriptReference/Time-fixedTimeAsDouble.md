---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedTimeAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedTimeAsDouble.html"
source_sha256: c9dc3ad4e55f759c2a2256d8dd84c563f3b37e47d1483b3512aeeb8b2a5b5c4f
---

# [Time](Time.md).fixedTimeAsDouble

## Declaration

```csharp
public static double fixedTimeAsDouble;
```

### Description

The double-precision time at which the last [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) started in seconds since the start of the game (Read Only).

Fixed time is updated in regular intervals (equal to [fixedDeltaTime](Time-fixedDeltaTime.md)) until the [timeAsDouble](Time-timeAsDouble.md) property is reached. This property is the double precision version of [Time.fixedTime](Time-fixedTime.md) and offers more precision than a float or single value, particularly over extended periods of real-world time. In almost all cases, prefer [Time.fixedTimeAsDouble](Time-fixedTimeAsDouble.md) over [Time.fixedTime](Time-fixedTime.md).
