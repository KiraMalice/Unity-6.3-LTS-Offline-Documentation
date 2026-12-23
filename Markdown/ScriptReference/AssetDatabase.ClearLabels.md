---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ClearLabels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ClearLabels.html"
source_sha256: d07907159f503f12ba8c808264fd1a8112135945b8e5eb1836f1832ab17be6f7
---

# [AssetDatabase](AssetDatabase.md).ClearLabels

## Declaration

```csharp
public static void ClearLabels(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The asset object to remove labels from. |

### Description

Removes all labels attached to an asset.

The following example removes all labels from the assets selected in the **Project** window:

```csharp
using UnityEditor;
using UnityEngine;

static class AssetLabelCleanup
{
    [MenuItem("Tools/Clear Labels On Selected Assets")]
    static void ClearLabelsOnSelection()
    {
        foreach (string guid in Selection.assetGUIDs)
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            Object asset = AssetDatabase.LoadMainAssetAtPath(path);
            AssetDatabase.ClearLabels(asset);
        }
    }
}
```
