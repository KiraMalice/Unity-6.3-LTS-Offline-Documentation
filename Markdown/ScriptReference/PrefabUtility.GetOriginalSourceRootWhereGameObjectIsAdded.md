---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetOriginalSourceRootWhereGameObjectIsAdded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetOriginalSourceRootWhereGameObjectIsAdded.html"
source_sha256: a05677d302d0b88854ceb3d49b8f5b37497125298398b6872f91622a8a689abb
---

# [PrefabUtility](PrefabUtility.md).GetOriginalSourceRootWhereGameObjectIsAdded

## Declaration

```csharp
public static GameObject GetOriginalSourceRootWhereGameObjectIsAdded(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject from a Prefab instance or from a Prefab Asset. |

### Returns

**GameObject**
The Prefab Asset root where the input GameObject was added.

### Description

Use this method to find the Prefab Asset root where a Prefab instance or Prefab Asset object was added originally.

Use this method to find the "original source" where the input object was added. This is useful in situations where you are working with nested prefabs, and you need to in which prefab your instance of a nested prefab was originally added.  
  
For example, in the following diagram, prefab asset A contains a child nested prefab B, which contains a child nested prefab C.  
  
![](../../StaticFiles/ScriptRefImages/nested-prefab-instance-example.png)  
  
The image shows the nested prefab assets, with B and C nested under A, and C nested under B, and how this structure carries over to their nested instances in the Hierarchy window.  
  
Due to this structure, prefab C exists in both A and B, but was originally added in B.  
  
In this example scenario, if you call `GetOriginalSourceRootWhereGameObjectIsAdded` and supply the instance of GameObject C as the `gameObject`, then the method returns the asset B.  
  
The **Open Prefab** button in the Restructure Dialog uses this method to determine the correct prefab asset to open in prefab editing mode.  
  
The example script below adds a menu item to the editor, which launches a simple wizard that allows you to test the results of this method.

```csharp
using UnityEditor;
using UnityEngine;
public class AssetSourceTestWizard : ScriptableWizard
{
    public GameObject instance;

    [MenuItem("Test/Asset Source Test Wizard")]
    static void CreateWizard()
    {
        ScriptableWizard.DisplayWizard<AssetSourceTestWizard>("Asset Source Test Wizard", "Do Test");
    }

    void OnWizardCreate()
    {
        var o1 = PrefabUtility.GetOriginalSourceRootWhereGameObjectIsAdded(instance);
        Debug.Log("Original source root where GameObject is added: " + o1.name + " from: " + AssetDatabase.GetAssetPath(o1));
    }
}
```

If you need to know the original source for a given GameObject or Component (not where it is added) then use [GetCorrespondingObjectFromOriginalSource](PrefabUtility.GetCorrespondingObjectFromOriginalSource.md).  
  
See also: [GetCorrespondingObjectFromSource](PrefabUtility.GetCorrespondingObjectFromSource.md), [GetCorrespondingObjectFromSourceAtPath](PrefabUtility.GetCorrespondingObjectFromSourceAtPath.md), [GetCorrespondingObjectFromOriginalSource](PrefabUtility.GetCorrespondingObjectFromOriginalSource.md).
