---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.GetIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.GetIcon.html"
source_sha256: c0187d44b091e2df7c0e87803f6b25f6a544da92f538856d1afdd4143aa89d97
---

# [MonoImporter](MonoImporter.md).GetIcon

## Declaration

```csharp
public Texture2D GetIcon();
```

### Returns

**Texture2D**
Returns the custom icon that will be associated with the imported [MonoScript](MonoScript.md). If no custom icon will be associated with the imported [MonoScript](MonoScript.md), returns null.

### Description

Gets the icon to associate with the imported [MonoScript](MonoScript.md).

Additional resources: [MonoImporter.SetIcon](MonoImporter.SetIcon.md), [EditorGUIUtility.GetIconForObject](EditorGUIUtility.GetIconForObject.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Icon for MonoScript from MonoImporter")]
    public static void GetIconForMonoScriptFromMonoImporter()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;
        var icon = monoImporter.GetIcon();
        Debug.Log($"Icon for {assetPath} is {icon}");
    }
}
```
