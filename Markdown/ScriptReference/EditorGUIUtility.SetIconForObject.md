---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.SetIconForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.SetIconForObject.html"
source_sha256: ade5eed006ca82dd0cc22ef913f55cc0039b4f42761b2261ae93299c6183dde1
---

# [EditorGUIUtility](EditorGUIUtility.md).SetIconForObject

## Declaration

```csharp
public static void SetIconForObject(Object obj,
Texture2D icon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The [GameObject](GameObject.md) or [MonoScript](MonoScript.md) to associate the icon with. |
| icon | The custom icon to associate with the [GameObject](GameObject.md) or [MonoScript](MonoScript.md). When this value is null, the default icon is restored. |

### Description

Sets a custom icon to associate with a [GameObject](GameObject.md) or [MonoScript](MonoScript.md). The custom icon is displayed in the Scene view and the Inspector.

Custom icons for GameObjects are saved in the scene.

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Set Custom Icon on GameObject")]
    public static void SetCustomIconOnGameObject()
    {
        var go = new GameObject();
        var icon = AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/MyIcon.png");

        EditorGUIUtility.SetIconForObject(go, icon);
    }
}
```

Using this function, you can set custom icons directly on a [MonoScript](MonoScript.md). However the next time the script is reimported, the change will be lost.  
  
To make the custom icon persistent, call [MonoImporter.SetIcon](MonoImporter.SetIcon.md) and [AssetImporter.SaveAndReimport](AssetImporter.SaveAndReimport.md). If the script is in a managed plugin, call [PluginImporter.SetIcon](PluginImporter.SetIcon.md) instead of [MonoImporter.SetIcon](MonoImporter.SetIcon.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Set Custom Icon on MonoScript")]
    public static void SetCustomIconOnMonoScript()
    {
        var monoImporter = AssetImporter.GetAtPath("Assets/MyMonoBehaviour.cs") as MonoImporter;
        var monoScript = monoImporter.GetScript();
        var icon = AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/MyIcon.png");

        EditorGUIUtility.SetIconForObject(monoScript, icon);

        // make the custom icon persistent
        monoImporter.SetIcon(icon);
        monoImporter.SaveAndReimport();
    }
}
```

When you set custom icons from a GUI, it is recommended that you defer reimport until the GUI is closed. If you reimport before the GUI is closed, the domain reload caused by recompiling the script could lead to a poor user experience.  
  
Additional resources: [MonoImporter](MonoImporter.md), [PluginImporter](PluginImporter.md).
