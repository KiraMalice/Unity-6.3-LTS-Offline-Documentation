---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-realtimeSinceStartup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-realtimeSinceStartup.html"
source_sha256: df649533bbfd46a6890f0de6216c20fd72587f9111e6d28575a3ea4e53e5a447
---

# [Time](Time.md).realtimeSinceStartup

## Declaration

```csharp
public static float realtimeSinceStartup;
```

### Description

The real time in seconds since the game started (Read Only).

In most cases, use [Time.realtimeSinceStartupAsDouble](Time-realtimeSinceStartupAsDouble.md), which offers more precision, particularly over extended periods of real-world time.
Refer to its documentation for information about both properties.
Use `Time.realtimeSinceStartup` with other single-precision properties that return float instead of double such as `fixedTime`, `fixedUnscaledTime`, `time`, `timeSinceLevelLoad`, and `unscaledTime`.
