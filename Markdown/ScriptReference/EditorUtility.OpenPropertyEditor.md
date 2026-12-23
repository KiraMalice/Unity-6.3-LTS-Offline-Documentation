---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.OpenPropertyEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.OpenPropertyEditor.html"
source_sha256: 3fd3b0193553919e354db1b53250c999e9e3e0f0adf7ec8fd8ff440ce53f5a5f
---

# [EditorUtility](EditorUtility.md).OpenPropertyEditor

## Declaration

```csharp
public static void OpenPropertyEditor(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to open in the properties editor. |

### Description

Open properties editor for an Object.

Opens an Inspector-like window to show and edit the properties of an Object.

```csharp
using UnityEditor;
using UnityEngine;

public class EditorUtilityOpenPropertyEditor
{
    [MenuItem("Examples/OpenPropertyEditor")]
    public static void OpenSceneProperties()
    {
        var scene = AssetDatabase.LoadAssetAtPath<UnityEngine.Object>("Assets/Scenes/SampleScene.unity");
        EditorUtility.OpenPropertyEditor(scene);
    }
}
```
