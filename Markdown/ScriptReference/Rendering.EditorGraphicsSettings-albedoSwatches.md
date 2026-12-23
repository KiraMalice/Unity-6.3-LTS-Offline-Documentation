---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings-albedoSwatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings-albedoSwatches.html"
source_sha256: d6b81b429c7330005a7ed076c65b3cc9dca8012a8a4319c69f5e02327f966578
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).albedoSwatches

## Declaration

```csharp
public static AlbedoSwatchInfo[] albedoSwatches;
```

### Description

Returns an array of [AlbedoSwatchInfo](Rendering.AlbedoSwatchInfo.md).

The physically based rendering validation tools have a set of built-in albedo values it will validate your materials against. Every game may have different albedo values it wants to validate against. This property will override the default albedo values with an array of user specified data. See [AlbedoSwatchInfo](Rendering.AlbedoSwatchInfo.md) for albedo swatch information. Also see [DrawCameraMode.ValidateAlbedo](DrawCameraMode.ValidateAlbedo.md) and [DrawCameraMode.ValidateMetalSpecular](DrawCameraMode.ValidateMetalSpecular.md) for information enabling the validation tools.
