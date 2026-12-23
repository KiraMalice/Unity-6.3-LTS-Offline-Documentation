---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.GetIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.GetIcon.html"
source_sha256: 441bd145580c3b8d767dd22a0d019bfb698d673b507faa91bfa3ad0e96e272cb
---

# [PluginImporter](PluginImporter.md).GetIcon

## Declaration

```csharp
public Texture2D GetIcon(string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| className | The fully qualified class name of a [MonoScript](MonoScript.md) imported by this plugin. |

### Returns

**Texture2D**
Returns the custom icon that will be associated with the imported [MonoScript](MonoScript.md). If no custom icon will be associated with the imported [MonoScript](MonoScript.md), returns null.

### Description

Gets the custom icon to associate with a MonoScript at import time.

Additional resources: [MonoScript.GetClass](MonoScript.GetClass.md), Type.FullName, [PluginImporter.SetIcon](PluginImporter.SetIcon.md), [EditorGUIUtility.GetIconForObject](EditorGUIUtility.GetIconForObject.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Icon for MonoScript from PluginImporter")]
    public static void GetIconForMonoScriptFromPluginImporter()
    {
        var assetPath = "Assets/MyManagedPlugin.dll";
        var pluginImporter = AssetImporter.GetAtPath(assetPath) as PluginImporter;
        var monoScript = AssetDatabase.LoadAssetAtPath<MonoScript>(assetPath);

        var icon = pluginImporter.GetIcon(monoScript.GetClass().FullName);
        Debug.Log("Icon for " + monoScript.GetClass().FullName + " in " + assetPath + " is " + icon);
    }
}
```
