---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingDataAsset.SetLights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingDataAsset.SetLights.html"
source_sha256: 8755da1079f3a2e4a1b8912aef56abef1b914983cc70264e2e4804b41903730d
---

# [LightingDataAsset](LightingDataAsset.md).SetLights

## Declaration

```csharp
public void SetLights(Light[] lights);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lights | The array of Lights to overwrite the LightingDataAssets storage with. |

### Description

Overwrites the Lights referenced by a LightingDataAsset.

This method can be used to change per-light data stored in the Lighting Data Asset without having to re-bake the scene. Most of this data exists in [Light.bakingOutput](Light-bakingOutput.md).
