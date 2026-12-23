---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SketchUpImporter.GetScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SketchUpImporter.GetScenes.html"
source_sha256: e567613ff5b18840a9be314ac32e7ddedc273df5c9cfbf95185f90893f961662
---

# [SketchUpImporter](SketchUpImporter.md).GetScenes

[Switch to Manual](../Manual/class-SketchUpImporter.md "Go to SketchUpImporter Component in the Manual")

## Declaration

```csharp
public SketchUpImportScene[] GetScenes();
```

### Returns

**SketchUpImportScene[]**
Array of scenes extracted from a SketchUp file.

### Description

The method returns an array of SketchUpImportScene which represents SketchUp scenes.

[SketchUpImportScene](SketchUpImportScene.md) is the structure to represent the Scene that was extracted from the SketchUp file.

```csharp
using UnityEngine;
using UnityEditor;

public class SketchUpUtility
{
    public static void PrintSketchUpSceneName(GameObject go)
    {
        string assetPath = AssetDatabase.GetAssetPath(go); // get asset path
        // get SketchUpImporter
        SketchUpImporter importer = AssetImporter.GetAtPath(assetPath) as SketchUpImporter;
        if (importer == null)
        {
            Debug.Log("This object is not imported by SketchUpImporter");
            return;
        }

        SketchUpImportScene[] scenes = importer.GetScenes();  // get all the scenes

        foreach (SketchUpImportScene scene in scenes)
        {
            Debug.Log(scene.name);
        }
    }
}
```

The above example takes a GameObject that is imported from a SketchUp file and prints the name of the scenes in the SketchUp file.
