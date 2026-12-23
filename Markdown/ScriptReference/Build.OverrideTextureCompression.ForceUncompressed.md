---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.OverrideTextureCompression.ForceUncompressed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.OverrideTextureCompression.ForceUncompressed.html"
source_sha256: 64cf5791e968af8b79449a1205d002f8b29b4734b8bb4e96dcd6402bcf4733c1
---

# [OverrideTextureCompression](Build.OverrideTextureCompression.md).ForceUncompressed

## Declaration

```csharp

```

### Description

Import textures with texture compression off.

You can set [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md) to `ForceUncompressed` to import
all textures into uncompressed texture formats. This is the same as if all the textures had "Compression: None"
option set in their import settings.  
  
This setting is mostly useful for local development, to speed up texture importing or a platform
switch process. Some compressed texture formats are slow to compress, and for local development
you might want to skip that. Note however that uncompressed textures do take up more memory
and might be slower for GPU to render with.  
  
Additional resources: [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md), [Texture Importer](../Manual/class-TextureImporter.md), [command line arguments](../Manual/CommandLineArguments.md).
