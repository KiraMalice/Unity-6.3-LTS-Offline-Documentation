---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.GetIconForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.GetIconForObject.html"
source_sha256: 4d9543f698fdd1e2ac8d2fa442eb78d397ee846fac01a632e66fcf5fd0c95c6d
---

# [EditorGUIUtility](EditorGUIUtility.md).GetIconForObject

## Declaration

```csharp
public static Texture2D GetIconForObject(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The [GameObject](GameObject.md) or [MonoScript](MonoScript.md) to query |

### Returns

**Texture2D**
Returns the custom icon associated with the object. If there is no custom icon associated with the object, returns null.

### Description

Gets the custom icon associated with an object. Only GameObjects and MonoScripts have associated custom icons.

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Icon for GameObject")]
    public static void GetIconForGameObject()
    {
        var go = GameObject.Find("Main Camera");
        var icon = EditorGUIUtility.GetIconForObject(go);
        Debug.Log("Icon for " + go + " is " + icon);
    }

    [MenuItem("Examples/Get Icon for MonoScript")]
    public static void GetIconForMonoScript()
    {
        var monoScript = AssetDatabase.LoadAssetAtPath<MonoScript>("Assets/MyMonoBehaviour.cs");
        var icon = EditorGUIUtility.GetIconForObject(monoScript);
        Debug.Log("Icon for " + monoScript.GetClass().FullName + " is " + icon);
    }
}
```
