---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedTime.html"
source_sha256: 0b0731b3c1765c0f68d0a154fd1ccc3064617e59829fb60dcbec86b1c59d794a
---

# [Time](Time.md).fixedTime

## Declaration

```csharp
public static float fixedTime;
```

### Description

The time at which the last [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) started in seconds since the start of the game (Read Only).

This value is updated in fixed increments equal to [Time.fixedDeltaTime](Time-fixedDeltaTime.md).  
  
 In almost all cases, for greater precision, prefer the double-precision alternative [Time.fixedTimeAsDouble](Time-fixedTimeAsDouble.md) over [Time.fixedTime](Time-fixedTime.md).
