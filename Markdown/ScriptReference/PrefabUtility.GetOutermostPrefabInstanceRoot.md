---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetOutermostPrefabInstanceRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetOutermostPrefabInstanceRoot.html"
source_sha256: 3d83f1e05f209ed9a9655e98505a43151bc8f57f45dfcf0c249423f66f9495f0
---

# [PrefabUtility](PrefabUtility.md).GetOutermostPrefabInstanceRoot

## Declaration

```csharp
public static GameObject GetOutermostPrefabInstanceRoot(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**GameObject**
The outermost Prefab instance root.

### Description

Retrieves the GameObject that is the root of the outermost Prefab instance the object is part of.

The method will search up the parents in the Transform hierarchy until it finds the root of a Prefab instance which is not an applied nested Prefab inside another Prefab.  
  
If the method finds a Prefab instance root which is an added GameObject to another Prefab instance, it will return that root, since it it not an applied nested Prefab root.  
  
The method will return null if the given object is not part of a Prefab instance. This includes GameObjects or components that have been added and not applied to a Prefab instance.  
  
![](../../StaticFiles/ScriptRefImages/PrefabInstanceRoots.png)  
*Overview of which objects are Prefab instance roots.*  
  
In the editor, outermost Prefab instance roots have the Overrides dropdown, whereas other Prefab instance roots don’t.  
  
Additional resources: [GetNearestPrefabInstanceRoot](PrefabUtility.GetNearestPrefabInstanceRoot.md).
