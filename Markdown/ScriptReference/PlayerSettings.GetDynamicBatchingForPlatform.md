---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetDynamicBatchingForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetDynamicBatchingForPlatform.html"
source_sha256: f184c48efb30154f5be0a52510f5760219468fd69ff436e821420119ab101878
---

# [PlayerSettings](PlayerSettings.md).GetDynamicBatchingForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetDynamicBatchingForPlatform(BuildTarget platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | BuildTarget to check if dynamic batching is enabled for. |

### Returns

**bool**
Is dynamic batching enabled for the BuildTarget.

### Description

Returns true if dynamic batching is enabled for the given BuildTarget.
