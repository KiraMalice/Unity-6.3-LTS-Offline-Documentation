---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.OverrideTextureCompression.ForceFastCompressor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.OverrideTextureCompression.ForceFastCompressor.html"
source_sha256: 65cf901bf14287a74e17ee59c169e6d7687872d20c875669f826a5d32c08c4f2
---

# [OverrideTextureCompression](Build.OverrideTextureCompression.md).ForceFastCompressor

## Declaration

```csharp

```

### Description

Import textures with fast, but lower quality, texture compression.

You can set [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md) to `ForceFastCompressor` to import
all compressed textures with a faster (but possibly lower quality) texture compression. This is the same as if all the textures had "Compressor Quality: Fast" option set in their per-platform import settings.  
  
This setting is mostly useful for local development, to speed up texture importing or a platform
switch process. "Fast" compressor in particular only affects the texture pixels: the compression artifacts are in
some cases more visible, but the import process can be up to 10 times faster.  
  
Additional resources: [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md), [Texture Importer](../Manual/class-TextureImporter.md), [command line arguments](../Manual/CommandLineArguments.md).
