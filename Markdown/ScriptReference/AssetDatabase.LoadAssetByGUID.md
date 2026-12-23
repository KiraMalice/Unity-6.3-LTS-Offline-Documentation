---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.LoadAssetByGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.LoadAssetByGUID.html"
source_sha256: 2fa0bf0999f692f82f4c2c3f5ea20b6a302acb5a0b1e1bc6457babd125f6d6e2
---

# [AssetDatabase](AssetDatabase.md).LoadAssetByGUID

## Declaration

```csharp
public static Object LoadAssetByGUID(GUID assetGUID,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetGUID | GUID of the object. |
| type | Data type of the asset. |

### Returns

**Object**
The asset matching the parameters.

### Description

Loads an asset object of type `type` by given GUID `assetGUID`.

A GUID (Globally Unique Identifier) is a 128-bit value used to uniquely identify assets, such as scenes, prefabs, and other files, within a Unity project  
  
**Note:**  
This returns only an asset object that is visible in the Project view. If the asset is not found `LoadAssetByGUID` returns Null.

```csharp
using UnityEngine;
using UnityEditor;

public class Example
{
    [MenuItem("Example/LoadAssetByGUID Example")]
    static void ExampleScript()
    {
        // Find assets named 'MyTexture' and load it using its GUID:
        GUID[] guids = AssetDatabase.FindAssetGUIDs("MyTexture t:texture2D", new[] {"Assets/MyAwesomeProps"});
        var myTexture = AssetDatabase.LoadAssetByGUID<Texture2D>(guids[0]);
        if (myTexture)
        {
            Debug.Log("Found and loaded MyTexture");
        }        
    }
}
```
