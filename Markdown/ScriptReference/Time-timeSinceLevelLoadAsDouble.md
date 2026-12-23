---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-timeSinceLevelLoadAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-timeSinceLevelLoadAsDouble.html"
source_sha256: d3f9bf394881be3504cdccc0ddfac5843f804aa003a326acb549f21f321f77fc
---

# [Time](Time.md).timeSinceLevelLoadAsDouble

## Declaration

```csharp
public static double timeSinceLevelLoadAsDouble;
```

### Description

The double precision time in seconds since the last non-additive scene finished loading (Read Only).

Double precision version of [Time.timeSinceLevelLoad](Time-timeSinceLevelLoad.md). This offers more precision than a float or single value, particularly over extended periods
of real-world time. In almost all cases, use the [Time.timeSinceLevelLoadAsDouble](Time-timeSinceLevelLoadAsDouble.md) equivalent over [Time.timeSinceLevelLoad](Time-timeSinceLevelLoad.md).
