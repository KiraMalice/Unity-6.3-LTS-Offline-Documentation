---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetPrefabObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetPrefabObject.html"
source_sha256: 993838aca6e9961534873f0f8665d01d4bb16c7cf3856905960ddbfd94c3ef0e
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).GetPrefabObject

## Declaration

```csharp
Obsolete 


public static Object GetPrefabObject(Object targetObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetObject | An object contained within a Prefab object. |

### Returns

**Object**
The Prefab the object is contained in.

### Description

Retrieves the enclosing Prefab for any object contained within.

A Prefab internally consists of a Prefab object and the list of objects used for the Prefab. The Prefab object has a pointer to the root game object and if the Prefab is an instance then it also contains a pointer to the asset it was created from and a list of modifications done to the instance.  
  
This checks if the object is part of a Prefab, either instance or asset. If so it returns the Prefab object.
