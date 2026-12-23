---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.SetIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.SetIcon.html"
source_sha256: aa3d9f01d507346bdf837c697cfac1f90b54f9a5b6ec8c6d8e5c6342d7d2bb28
---

# [PluginImporter](PluginImporter.md).SetIcon

## Declaration

```csharp
public void SetIcon(string className,
Texture2D icon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | The fully qualified class name of a [MonoScript](MonoScript.md) imported by this managed plugin. |
| icon | The custom icon to associate with the imported [MonoScript](MonoScript.md). When the value is null, Unity restores the default icon. |

### Description

Sets the custom icon to associate with a [MonoScript](MonoScript.md) imported by a managed plugin.

Each [MonoScript](MonoScript.md) imported by managed plugins can have an associated custom icon. This icon is used in the Scene view, the Inspector, and the Project window. To remove a [MonoScript](MonoScript.md)'s associated custom icon, pass null to this method.  
  
Additional resources: [MonoScript.GetClass](MonoScript.GetClass.md), Type.FullName, [PluginImporter.GetIcon](PluginImporter.GetIcon.md), [MonoImporter.SetIcon](MonoImporter.SetIcon.md), [EditorGUIUtility.SetIconForObject](EditorGUIUtility.SetIconForObject.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example
{
    [MenuItem("Examples/Set Custom Icon on Managed Plugin MonoScript")]
    static void SetCustomIconOnManagedPluginMonoScript()
    {
        var dllPath = "Assets/MyManagedPlugin.dll";
        var iconPath = "Assets/MyIcon.png";
        var pluginImporter = AssetImporter.GetAtPath(dllPath) as PluginImporter;
        var monoScript = AssetDatabase.LoadAssetAtPath<MonoScript>(dllPath);
        var icon = AssetDatabase.LoadAssetAtPath<Texture2D>(iconPath);

        pluginImporter.SetIcon(monoScript.GetClass().FullName, icon);
        pluginImporter.SaveAndReimport();
    }
}
```
