---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetOverrideShaderChunkSettingsForPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetOverrideShaderChunkSettingsForPlatform.html"
source_sha256: 109574cd8ff5d50a6ad6b66a7b4762239b68f938123a7457a30543338c268d48
---

# [PlayerSettings](PlayerSettings.md).SetOverrideShaderChunkSettingsForPlatform

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetOverrideShaderChunkSettingsForPlatform(BuildTarget buildTarget,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The build target to set the override for. |
| value | Set the value to `true` if you want settings for the `buildTarget` to override the default settings. |

### Description

Enable this to override the default shader variant chunk settings.

If you set `SetOverrideShaderChunkSettingsForPlatform` to `true` for a build target, you can do the following:

- Use [PlayerSettings.SetShaderChunkCountForPlatform](PlayerSettings.SetShaderChunkCountForPlatform.md) to override [PlayerSettings.SetDefaultShaderChunkCount](PlayerSettings.SetDefaultShaderChunkCount.md).
- Use [PlayerSettings.SetShaderChunkSizeInMBForPlatform](PlayerSettings.SetShaderChunkSizeInMBForPlatform.md) to override [PlayerSettings.SetDefaultShaderChunkSizeInMB](PlayerSettings.SetDefaultShaderChunkSizeInMB.md).

Additional resources: [PlayerSettings.GetOverrideShaderChunkSettingsForPlatform](PlayerSettings.GetOverrideShaderChunkSettingsForPlatform.md).
