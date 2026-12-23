---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandFlags.html"
source_sha256: d50d005d34a8ce08f1081bfc2566787f7b5bec4f919553fd54ab69ff0348ba9a
---

# BatchDrawCommandFlags

enumeration

## Declaration

```csharp

```

### Description

Rendering options for the [BatchDrawCommand](Rendering.BatchDrawCommand.md) struct.

.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.BatchDrawCommandFlags.None.md) | This draw command does not have any special settings. |
| [FlipWinding](Rendering.BatchDrawCommandFlags.FlipWinding.md) | Unity reverses the triangle winding in this draw command. Usage example: the transform has a negative scale. |
| [HasMotion](Rendering.BatchDrawCommandFlags.HasMotion.md) | The draw command renders per-object motion vectors. |
| [IsLightMapped](Rendering.BatchDrawCommandFlags.IsLightMapped.md) | The draw command uses light maps. Light maps might not work correctly unless this flag is set when a draw command uses them. |
| [HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) | Instances in the draw command have explicit world space sorting positions in the instanceSortingPositions array. Unity uses those sorting positions for depth sorting. |
| [LODCrossFadeKeyword](Rendering.BatchDrawCommandFlags.LODCrossFadeKeyword.md) | The draw command has LOD\_FADE\_CROSSFADE keyword enabled. |
| [LODCrossFadeValuePacked](Rendering.BatchDrawCommandFlags.LODCrossFadeValuePacked.md) | The draw command has instances that have an 8-bit crossfade dither factor in the highest bits of their visible instance index. |
| [LODCrossFade](Rendering.BatchDrawCommandFlags.LODCrossFade.md) | The draw command has both LOD\_FADE\_CROSSFADE keyword enabled and has instances that have an 8-bit crossfade dither factor in the highest bits of their visible instance index. |
| [UseLegacyLightmapsKeyword](Rendering.BatchDrawCommandFlags.UseLegacyLightmapsKeyword.md) | The draw command has USE\_LEGACY\_LIGHTMAPS keyword enabled. When this flag is set, BatchDrawCommand.lightmapIndex is used to determine batching. |
