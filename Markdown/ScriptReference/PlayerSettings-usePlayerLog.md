---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-usePlayerLog.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-usePlayerLog.html"
source_sha256: 11c68c5876304152ee81de07f0f4da4006e3a0ec67c0c1669177a26663190336
---

# [PlayerSettings](PlayerSettings.md).usePlayerLog

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool usePlayerLog;
```

### Description

Write a log file with debugging information.

This is useful to find out what happened if there are problems with your game.
When publishing games for Apple's Mac App Store, it is recommended to turn this off,
because Apple may reject your submission otherwise.
