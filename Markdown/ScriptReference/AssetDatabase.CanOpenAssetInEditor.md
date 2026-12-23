---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.CanOpenAssetInEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.CanOpenAssetInEditor.html"
source_sha256: 4338ddc353f0c647f682783073215180db17a14eac03206c9e1344dc7d65e2f3
---

# [AssetDatabase](AssetDatabase.md).CanOpenAssetInEditor

## Declaration

```csharp
public static bool CanOpenAssetInEditor(EntityId entityId);
```

## Declaration

```csharp
Obsolete 


public static bool CanOpenAssetInEditor(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | The EntityId of the asset. |
| instanceID | The instance ID of the asset. |

### Returns

**bool**
Returns true if Unity can successfully open the asset in the Editor, otherwise returns false.

### Description

Checks if Unity can open an asset in the Editor.

Checks if Unity can open a given asset instance in the Editor if [AssetDatabase.OpenAsset](AssetDatabase.OpenAsset.md) is executed.
Note: The asset must be written to disk, or this function always returns false.

```csharp
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEngine;

[CreateAssetMenu(fileName = "MyObject", menuName = "ScriptableObjects/MyObject", order = 1)]
public class MyObject : ScriptableObject
{
    public string myData;

    [OnOpenAsset]
    public static bool Open(EntityId entityId)
    {
        if (AssetDatabase.GetMainAssetTypeAtPath(AssetDatabase.GetAssetPath(entityId)) == typeof(MyObject))
        {
            Debug.Log("Opening asset");
            return true;
        }
        else  return false; // This method doesn't handle opening of different asset types
    }

    [OnOpenAsset(OnOpenAssetAttributeMode.Validate)]
    public static bool WillOpen(EntityId entityId)
    {
        if (AssetDatabase.GetMainAssetTypeAtPath(AssetDatabase.GetAssetPath(entityId)) == typeof(MyObject))
        {
            // We can open MyObject asset using MyObject opening method
            Debug.Log("This asset can be opened by OnOpenAsset marked method");
            return true;
        }
        else  return false; // The passed instance doesn't belong to MyObject type asset so we won't be able to open it using opening method inside MyObject
    }

    [MenuItem("Test/WillOpenInUnity")]
    public static void WillSelectionBeOpenedInUnity()
    {
        AssetDatabase.CanOpenAssetInEditor(Selection.activeObject.GetEntityId());
    }
}
```
