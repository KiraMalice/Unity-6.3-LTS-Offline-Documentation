---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.OpenAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.OpenAsset.html"
source_sha256: 3c4ef2bfb4af0f919fa0669f70c2171146f88237ffabec8d332d7f0e7d8f7bfd
---

# [AssetDatabase](AssetDatabase.md).OpenAsset

## Declaration

```csharp
public static bool OpenAsset(EntityId entityId,
int lineNumber = -1);
```

## Declaration

```csharp
public static bool OpenAsset(EntityId entityId,
int lineNumber,
int columnNumber);
```

## Declaration

```csharp
Obsolete 


public static bool OpenAsset(int instanceID,
int lineNumber = -1);
```

## Declaration

```csharp
Obsolete 


public static bool OpenAsset(int instanceID,
int lineNumber,
int columnNumber);
```

## Declaration

```csharp
public static bool OpenAsset(Object target,
int lineNumber = -1);
```

## Declaration

```csharp
public static bool OpenAsset(Object target,
int lineNumber,
int columnNumber);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | The EntityID of the asset. |
| lineNumber | The line number to open the text editor at, if appropriate. |
| columnNumber | The column number to open the text editor at, if appropriate. |
| instanceID | The InstanceID of the asset. |
| target | The asset object. |

### Returns

**bool**
Returns true if the asset opened successfully, otherwise false.

### Description

Opens the asset with associated application.

Opens asset in an external editor, texture application or modelling tool depending on what type of asset it is.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Manually Check Textures")]
    static void OpenAssetExample()
    {
        for (var i = 0; i < 10; i++)
        {
            var texturePath = AssetDatabase.LoadMainAssetAtPath($"Assets/Textures/GroundTexture{i}.jpg");
            if(!EditorUtility.DisplayDialog($"Open next texture", $"Open GroundTexture{i}.jpg texture?", "Yes", "Cancel"))
                break;
            AssetDatabase.OpenAsset(texturePath);
        }
    }
}
```

---

## Declaration

```csharp
public static bool OpenAsset(Object[] objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objects | An array of asset objects to open. |

### Returns

**bool**
Returns true if all assets opened successfully.

### Description

Opens multiple assets with their associated applications.

Opens the assets in an external editor, texture application or modelling tool depending on what type of asset it is.
