---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetStaticBatchingForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetStaticBatchingForPlatform.html"
source_sha256: 630a30ee24654183f1991f59023303caf6f0c9a0be89201e1e5b6c1dd4c5d070
---

# [PlayerSettings](PlayerSettings.md).GetStaticBatchingForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetStaticBatchingForPlatform(BuildTarget platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | BuildTarget to check if static batching is enabled for. |

### Returns

**bool**
Is static batching enabled for the platform.

### Description

Returns true if static batching is enabled for the given BuildTarget.
