---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-overrideTextureCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-overrideTextureCompression.html"
source_sha256: 07699e3eb45823e7ff64ca6ff29bdcf30ca21d72ebf95cb2a36b64c88015dc75
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).overrideTextureCompression

## Declaration

```csharp
public static Build.OverrideTextureCompression overrideTextureCompression;
```

### Description

The asset importing override of texture compression.

This setting lets you override the texture compression settings that Unity uses when it imports assets. This is mostly useful for local development, to speed up texture importing or build target switching.  
  
This setting affects all textures in your project, and overrides the import settings for individual textures. For example, if a texture's import settings indicate that a "Normal" compressor quality should be used, but `overrideTextureCompression` is set to [OverrideTextureCompression.ForceFastCompressor](Build.OverrideTextureCompression.ForceFastCompressor.md), the texture will be compressed with "Fast" compressor quality setting.  
  
Overriding the texture compression format can increase the speed of the import process considerably, but it is important to understand the implications. For information on the effects of the different values, see the documentation for the [OverrideTextureCompression](Build.OverrideTextureCompression.md) enum.  
  
The Unity Editor command line argument `-overrideTextureCompression` can also be used to set this. **Important**: This setting persists in the `Library/EditorUserBuildSettings.asset` file even if you remove the command line flag.  
  
Additional resources: [OverrideTextureCompression](Build.OverrideTextureCompression.md), [EditorUserBuildSettings.overrideMaxTextureSize](EditorUserBuildSettings-overrideMaxTextureSize.md), [Texture Importer](../Manual/class-TextureImporter.md), [command line arguments](../Manual/CommandLineArguments.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ExampleScript : MonoBehaviour
{
    [MenuItem("Example/Switch textures to import with Fast compressor")]
    public static void OverrideToFastCompressor()
    {
        EditorUserBuildSettings.overrideTextureCompression = OverrideTextureCompression.ForceFastCompressor;
        AssetDatabase.Refresh();
    }
}
```
