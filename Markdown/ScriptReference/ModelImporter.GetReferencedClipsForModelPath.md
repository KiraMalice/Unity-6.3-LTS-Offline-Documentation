---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter.GetReferencedClipsForModelPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter.GetReferencedClipsForModelPath.html"
source_sha256: 443a5e660234dac9ca21d89d479c8a8b360b5bfc5eb5ca4534644c19905d8890
---

# [ModelImporter](ModelImporter.md).GetReferencedClipsForModelPath

## Declaration

```csharp
public static string[] GetReferencedClipsForModelPath(string modelPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modelPath | The model for which to find matching referenced clips. |

### Returns

**string[]**
Array of referenced clip GUIDs matching the given model.

### Description

Returns all the referenced clips matching the given model name.

Note: referenced clips are matched against the given model by respecting the EditorSettings.referencedClipsExactNaming project setting.

```csharp
using UnityEditor;
using UnityEngine;

public class TestMenus
{
    // Create a menu named "Log Referenced Clips" in the "Tests" menu
    [MenuItem("Tests/Log Referenced Clips")]
    static void LogReferencedClips()
    {
        var modelPath = "Assets/Characters/Asset.fbx";
        Debug.Log($"Referenced Clips for {modelPath}:");

        var referencedClips = ModelImporter.GetReferencedClipsForModelPath(modelPath);
        foreach (var referencedClip in referencedClips)
            Debug.Log($"--Clip: {AssetDatabase.GUIDToAssetPath(referencedClip)}");

        // Output:
        // Referenced Clips for Assets/Characters/Asset.fbx:
        // --Clip: Assets/Characters/Asset@Jump.fbx
        // --Clip: Assets/Characters/Asset@Run.fbx
        // --Clip: Assets/Characters/Asset@Walk.fbx
    }
}
```
