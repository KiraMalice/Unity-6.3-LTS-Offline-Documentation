---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetPath.html"
source_sha256: 2bc989be999c63d48f6e8d549a85024f6632f1811489f5f9189fa4125a00c486
---

# [AssetDatabase](AssetDatabase.md).GetAssetPath

## Declaration

```csharp
public static string GetAssetPath(EntityId entityId);
```

## Declaration

```csharp
public static string GetAssetPath(Object assetObject);
```

## Declaration

```csharp
Obsolete 


public static string GetAssetPath(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | The EntityId of the asset. |
| assetObject | A reference to the asset. |
| instanceID | The instance ID of the asset. |

### Returns

**string**
The asset path name, or an empty string if the asset doesn't exist.

### Description

Returns the path name relative to the project folder where the asset is stored.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEngine;
using UnityEditor;

public class CreateMaterialExample : MonoBehaviour
{
    [MenuItem("GameObject/Create Material")]
    static void CreateMaterial()
    {
        // Create a simple material asset

        Material material = new Material(Shader.Find("Specular"));
        AssetDatabase.CreateAsset(material, "Assets/MyMaterial.mat");

        // Print the path of the created asset
        Debug.Log(AssetDatabase.GetAssetPath(material));
    }
}
```
