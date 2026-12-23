---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetNearestPrefabInstanceRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetNearestPrefabInstanceRoot.html"
source_sha256: 725a14151062826d704da47de875844708f74c23d347eb251de9d70c7e73d505
---

# [PrefabUtility](PrefabUtility.md).GetNearestPrefabInstanceRoot

## Declaration

```csharp
public static GameObject GetNearestPrefabInstanceRoot(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**GameObject**
The nearest Prefab instance root.

### Description

Retrieves the GameObject that is the root of the nearest Prefab instance the object is part of.

The method searches the Transform hierarchy until it finds the root of any Prefab instance, regardless of whether that instance is an applied nested Prefab inside another Prefab, or not.  
  
The method returns null if the given object is not part of a Prefab instance. This includes GameObjects or components that have been added and not applied to a Prefab instance.  
  
![](../../StaticFiles/ScriptRefImages/PrefabInstanceRoots.png)  
*Overview of which objects are Prefab instance roots.*  
  
In the editor, Prefab instance roots have Open and Select buttons, and in the case of an outermost Prefab instance root, an Overrides dropdown.  
  
Additional resources: [GetOutermostPrefabInstanceRoot](PrefabUtility.GetOutermostPrefabInstanceRoot.md).
