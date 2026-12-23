---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-fixedUnscaledDeltaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-fixedUnscaledDeltaTime.html"
source_sha256: b1774b86ed3d1b31b62203f8b23d8c16b7fbafa08ae7234dbcac7c789c8cb8ba
---

# [Time](Time.md).fixedUnscaledDeltaTime

## Declaration

```csharp
public static float fixedUnscaledDeltaTime;
```

### Description

The interval in seconds of timeScale-independent ("real") time at which physics and other fixed frame rate updates (like MonoBehaviour's [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md)) are performed.(Read Only).

Unlike [Time.fixedDeltaTime](Time-fixedDeltaTime.md) this value is in real time rather than scaled game-time and therefore not affected by [Time.timeScale](Time-timeScale.md).
