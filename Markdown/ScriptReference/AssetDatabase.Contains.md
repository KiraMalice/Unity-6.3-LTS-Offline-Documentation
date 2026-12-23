---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.Contains.html"
source_sha256: 81a9c8f0eb17453dde19d358148c5608907c2952723ec6768de56fd2ab405499
---

# [AssetDatabase](AssetDatabase.md).Contains

## Declaration

```csharp
public static bool Contains(Object obj);
```

## Declaration

```csharp
public static bool Contains(EntityId entityId);
```

## Declaration

```csharp
Obsolete 


public static bool Contains(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The asset object to check. |
| entityId | The EntityID of an asset to check. |
| instanceID | The InstanceID of an asset to check. |

### Returns

**bool**
Returns true if the object, EntityID, or InstanceID corresponds to a file in the Assets folder. Otherwise, returns false.

### Description

Checks whether a given object is an asset.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Contains Example")]
    static void ContainsExample()
    {
        //Material is created in memory and the Asset Database does not know about it
        var material = new Material(Shader.Find("Specular"));
        Debug.Log(AssetDatabase.Contains(material)); //Output will be false
        //Material is then saved to disk as an asset and therefore Asset Database knows that it exists
        AssetDatabase.CreateAsset(material, "Assets/Materials/MyMaterial.mat");
        Debug.Log(AssetDatabase.Contains(material)); //Output will be true
    }
}
```
