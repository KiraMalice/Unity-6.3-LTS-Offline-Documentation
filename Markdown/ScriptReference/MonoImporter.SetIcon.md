---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.SetIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.SetIcon.html"
source_sha256: 1ccca6b253dfa5b9a117095b9f3ced54c321c652250a3c21fefde921e41672db
---

# [MonoImporter](MonoImporter.md).SetIcon

## Declaration

```csharp
public void SetIcon(Texture2D icon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| icon | The custom icon to associate with the imported [MonoScript](MonoScript.md). When the value is null, Unity restores the default icon. |

### Description

Sets a custom icon to associate with the imported [MonoScript](MonoScript.md).

MonoScripts can have an associated custom icon. This icon is used in the Scene view, the Inspector, and the Project window.  
  
Additional resources: [MonoImporter.GetIcon](MonoImporter.GetIcon.md), [PluginImporter.SetIcon](PluginImporter.SetIcon.md), [EditorGUIUtility.SetIconForObject](EditorGUIUtility.SetIconForObject.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example
{
    [MenuItem("Examples/Set Custom Icon on MonoScript")]
    static void SetCustomIconOnMonoScript()
    {
        var monoImporter = AssetImporter.GetAtPath("Assets/MyMonoBehaviour.cs") as MonoImporter;
        var icon = AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/MyIcon.png");

        monoImporter.SetIcon(icon);
        monoImporter.SaveAndReimport();
    }
}
```
