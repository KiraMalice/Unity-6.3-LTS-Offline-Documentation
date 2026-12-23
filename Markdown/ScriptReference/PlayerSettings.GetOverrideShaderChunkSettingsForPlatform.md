---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetOverrideShaderChunkSettingsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetOverrideShaderChunkSettingsForPlatform.html"
source_sha256: 7857fbc3e09a844b807790647bab7990df9ad1bc75107af83f6bd3de0fd75c58
---

# [PlayerSettings](PlayerSettings.md).GetOverrideShaderChunkSettingsForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetOverrideShaderChunkSettingsForPlatform(BuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to check the override for. |

### Description

If the value is `true`, settings for the `buildTarget` override the default settings.

Additional resources: [PlayerSettings.SetOverrideShaderChunkSettingsForPlatform](PlayerSettings.SetOverrideShaderChunkSettingsForPlatform.md).
