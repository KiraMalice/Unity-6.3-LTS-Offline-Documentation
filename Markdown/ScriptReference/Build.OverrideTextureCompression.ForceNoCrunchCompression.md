---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.OverrideTextureCompression.ForceNoCrunchCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.OverrideTextureCompression.ForceNoCrunchCompression.html"
source_sha256: 73ca9b2b88cceb84a7f1f428cd4a4219510adbeeb339cb29351dcd380b9bb6e8
---

# [OverrideTextureCompression](Build.OverrideTextureCompression.md).ForceNoCrunchCompression

## Declaration

```csharp

```

### Description

Import textures with crunch compression disabled.

You can set [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md) to `ForceNoCrunchCompression` to import
all textures with Crunch compression disabled. This is the same as if all the textures had their Crunch compression option disabled in their per-platform import settings.  
  
This setting is mostly useful for local development as Crunch compressing textures can take a long time, disabling it can speed up texture importing or a platform switch process significantly.  
  
Note: `ForceFastCompressor` also disables Crunch compression.   
  
Additional resources: [EditorUserBuildSettings.overrideTextureCompression](EditorUserBuildSettings-overrideTextureCompression.md), [Texture Importer](../Manual/class-TextureImporter.md), [command line arguments](../Manual/CommandLineArguments.md).
