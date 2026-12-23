---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-gpuSkinning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-gpuSkinning.html"
source_sha256: 922405c7ec4410fd9eef5441079fe06cbfeb653e8b47840744c851657b7c10f4
---

# [PlayerSettings](PlayerSettings.md).gpuSkinning

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool gpuSkinning;
```

### Description

Marked for deprecation in the future. Use [PlayerSettings.meshDeformation](PlayerSettings-meshDeformation.md) instead.

If you change the value of `gpuSkinning`, Unity sets `PlayerSettings.meshDeformation` in the following way:

- If you set `gpuSkinning` to false, Unity sets `PlayerSettings.meshDeformation` to `MeshDeformation.CPU`.
- If you set `gpuSkinning` to true, Unity sets `PlayerSettings.meshDeformation` to `MeshDeformation.GPUBatched`.

See [PlayerSettings.meshDeformation](PlayerSettings-meshDeformation.md).
