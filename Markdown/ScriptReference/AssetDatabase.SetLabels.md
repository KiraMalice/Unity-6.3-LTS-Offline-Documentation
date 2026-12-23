---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.SetLabels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.SetLabels.html"
source_sha256: 57a2fa1365e48a218a93afb4a9f2d65f3d588178acf8ea6dd14af0c7f42559b4
---

# [AssetDatabase](AssetDatabase.md).SetLabels

## Declaration

```csharp
public static void SetLabels(Object obj,
string[] labels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The asset object. |
| labels | An array of labels. |

### Description

Replaces the list of labels on an asset.

`SetLabels(obj, null)` is safe and is equivalent to clearing the labels.  
  
 Don't set labels between calls to [AssetDatabase.StartAssetEditing](AssetDatabase.StartAssetEditing.md) and [AssetDatabase.StopAssetEditing](AssetDatabase.StopAssetEditing.md). Labels are only visible to [AssetDatabase.GetLabels](AssetDatabase.GetLabels.md) after [AssetDatabase.StopAssetEditing](AssetDatabase.StopAssetEditing.md) is called.  
  
 The following example adds the `Vegetation` label to the assets selected in the **Project** window:

```csharp
using System.Linq;
using UnityEditor;
using UnityEngine;

static class VegetationLabeler
{
    [MenuItem("Tools/Add Vegetation Label")]
    static void AddVegetationLabelToSelection()
    {
        foreach (string guid in Selection.assetGUIDs)
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            Object asset = AssetDatabase.LoadMainAssetAtPath(path);
            string[] currentLabels = AssetDatabase.GetLabels(asset);

            if (currentLabels.Contains("Vegetation"))
            {
                continue;
            }

            // SetLabels replaces the whole list, so append to the labels
            // the asset already has.
            AssetDatabase.SetLabels(
                asset, currentLabels.Append("Vegetation").ToArray());
        }
    }
}
```
