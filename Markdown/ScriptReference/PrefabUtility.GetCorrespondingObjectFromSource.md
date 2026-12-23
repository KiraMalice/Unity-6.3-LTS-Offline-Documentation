---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetCorrespondingObjectFromSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetCorrespondingObjectFromSource.html"
source_sha256: 1aef00527c5925bdcb31f727bea808da34319f570b73c5d5624e3b7568de8353
---

# [PrefabUtility](PrefabUtility.md).GetCorrespondingObjectFromSource

## Declaration

```csharp
public static TObject GetCorrespondingObjectFromSource(TObject componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to find the corresponding object from. |

### Returns

**TObject**
The corresponding object or null.

### Description

Retrieves the corresponding source prefab asset object of a given GameObject or component, or null if it can't be found.

Use this method to get the source prefab asset object the GameObject or component was instantiated from.  
  
For example, in the diagram shown below, prefab asset A contains a child nested prefab B, which contains a child nested prefab C.  
  
![](../../StaticFiles/ScriptRefImages/nested-prefab-instance-example.png)  
  
The image shows the nested prefab assets, with B and C nested under A, and C nested under B, and how this structure carries over to their nested instances in the Hierarchy window.  
  
In this example scenario, if you supply the instance of GameObject C as the `componentOrGameObject` parameter to `GetCorrespondingObjectFromSource`, then the method returns the object C from the asset Prefab A.  
  
For more information about source objects, refer to [Introduction to prefabs](../Manual/prefabs-introduction.md).  
  
The following example adds a menu item to the Editor, which launches a simple wizard that allows you to test the results of this method.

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
        var o1 = PrefabUtility.GetCorrespondingObjectFromSource(instance);
        Debug.Log("Corresponding object from source: " + o1.name + " from: " + AssetDatabase.GetAssetPath(o1));
    }
}
```

See also: [GetCorrespondingObjectFromSourceAtPath](PrefabUtility.GetCorrespondingObjectFromSourceAtPath.md), [GetOriginalSourceRootWhereGameObjectIsAdded](PrefabUtility.GetOriginalSourceRootWhereGameObjectIsAdded.md), [GetCorrespondingObjectFromOriginalSource](PrefabUtility.GetCorrespondingObjectFromOriginalSource.md).
