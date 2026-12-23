---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SketchUpImporter.GetDefaultCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SketchUpImporter.GetDefaultCamera.html"
source_sha256: d57191c885e8e68568fa010123a859113e2b4537e2d591294c415aa9b287cab4
---

# [SketchUpImporter](SketchUpImporter.md).GetDefaultCamera

[Switch to Manual](../Manual/class-SketchUpImporter.md "Go to SketchUpImporter Component in the Manual")

## Declaration

```csharp
public SketchUpImportCamera GetDefaultCamera();
```

### Returns

**SketchUpImportCamera**
The default camera.

### Description

The default camera or the camera of the active Scene which the SketchUp file was saved with.

The following is an example of extracting the default camera and logging if the camera is a perspective camera stored in [SketchUpImportCamera](SketchUpImportCamera.md).

```csharp
using UnityEngine;
using UnityEditor;

public class SketchUpUtility
{
    public static void IsDefaultCameraPerspective(GameObject go)
    {
        string assetPath = AssetDatabase.GetAssetPath(go); // get asset path
        // get SketchUpImporter
        SketchUpImporter importer = AssetImporter.GetAtPath(assetPath) as SketchUpImporter;
        if (importer == null)
        {
            Debug.Log("This object is not imported by SketchUpImporter");
            return;
        }

        SketchUpImportCamera camera = importer.GetDefaultCamera();  // get all the scenes

        Debug.Log("The default camera is " + (camera.isPerspective ? "perspective" : "orthogonal"));
    }
}
```
