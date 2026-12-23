---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.FindPrefabRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.FindPrefabRoot.html"
source_sha256: e1175a50b94b1c6224451fc9d6790078a9ec4af4318f24375735e4e8ecc37a09
---

**Method group is Obsolete**

# [PrefabUtility](PrefabUtility.md).FindPrefabRoot

## Declaration

```csharp
Obsolete 


public static GameObject FindPrefabRoot(GameObject source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The object to check. |

### Returns

**GameObject**
The Prefab root.

### Description

Retrieves the root GameObject of the Prefab that the supplied GameObject is part of.

This method checks if the object is part of a Prefab (either a Prefab instance or a Prefab Asset) and if so, returns the root GameObject of the Prefab.  
  
This method is used internally in the Editor to help the user select the correct object when GameObjects are clicked in the Scene view.
