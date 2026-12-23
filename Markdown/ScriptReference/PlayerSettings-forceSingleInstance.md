---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-forceSingleInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-forceSingleInstance.html"
source_sha256: bc4b7c097f80b0b979f433238ef90b72cb149f89dc05026c1d5bb23d6eeb5ca8
---

# [PlayerSettings](PlayerSettings.md).forceSingleInstance

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool forceSingleInstance;
```

### Description

Restrict standalone players to a single concurrent running instance.

This detects at startup whether another instance of the same player is already running,
and aborts with an error message if so.
