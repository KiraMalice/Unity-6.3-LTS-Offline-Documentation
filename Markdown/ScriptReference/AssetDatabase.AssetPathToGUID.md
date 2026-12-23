---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.AssetPathToGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.AssetPathToGUID.html"
source_sha256: 6de0ff7cf54a57275854e4fe913e60438bcf0d0d826b1d82149316b146354555
---

# [AssetDatabase](AssetDatabase.md).AssetPathToGUID

## Declaration

```csharp
public static string AssetPathToGUID(string path);
```

## Declaration

```csharp
public static string AssetPathToGUID(string path,
AssetPathToGUIDOptions options = AssetPathToGUIDOptions.IncludeRecentlyDeletedAssets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path for the asset. |
| options | Specifies whether this method should return a GUID for recently deleted assets. The default value is [AssetPathToGUIDOptions.IncludeRecentlyDeletedAssets](AssetPathToGUIDOptions.IncludeRecentlyDeletedAssets.md). |

### Returns

**string**
GUID of the asset.

### Description

Get the GUID for the asset at `path`.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".  
  
When you delete an asset, the GUID for that asset remains in Unity's asset database until you close the Editor. As a result, by default this method will still return GUIDs for assets that were deleted in the current session of the Unity Editor.  
  
For assets that do not exist, and were not deleted in the current Editor session, this method returns an empty string.  
  
If you need it to return an empty string for assets that were deleted in the current Editor session, pass the value [AssetPathToGUIDOptions.OnlyExistingAssets](AssetPathToGUIDOptions.OnlyExistingAssets.md) as the "options" parameter.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("AssetDatabase/AssetPathToGUID")]
    static void Doit()
    {
        // texture.jpg exists or was recently deleted
        string t = AssetDatabase.AssetPathToGUID("Assets/texture.jpg");
        Debug.Log(t); // t will be not null
    }

    [MenuItem("AssetDatabase/AssetPathToGUID Existing Assets Only")]
    static void DoitExistingAssetsOnly()
    {
        // texture.jpg does not exist on disk
        string t = AssetDatabase.AssetPathToGUID("Assets/texture.jpg", AssetPathToGUIDOptions.OnlyExistingAssets);
        Debug.Log(t); // t will be null
    }
}
```

See [AssetDatabase.GUIDFromAssetPath](AssetDatabase.GUIDFromAssetPath.md) for a version that returns a UnityEditor.GUID instead of a string.
