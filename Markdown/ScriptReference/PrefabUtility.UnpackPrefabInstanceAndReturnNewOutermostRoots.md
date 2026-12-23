---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.UnpackPrefabInstanceAndReturnNewOutermostRoots.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.UnpackPrefabInstanceAndReturnNewOutermostRoots.html"
source_sha256: 2e26187230b9687fb374c6ff03ef9b3217de407313d925235b1599df2c0513a7
---

# [PrefabUtility](PrefabUtility.md).UnpackPrefabInstanceAndReturnNewOutermostRoots

## Declaration

```csharp
public static GameObject[] UnpackPrefabInstanceAndReturnNewOutermostRoots(GameObject instanceRoot,
PrefabUnpackMode unpackMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceRoot | Root GameObject of the Prefab instance. |
| unpackMode | The unpack mode to use. |

### Returns

**GameObject[]**
Array of GameObjects representing roots of unpacked Prefab instances.

### Description

Unpacks the given Prefab instance using the behaviour specified by unpackMode.

If the PrefabUnpackMode is the PrefabUnpackMode.OutermostRoot this function will return any new Prefab root GameObjects from any nested Prefabs at the first level.  
  
Unlike [UnpackPrefabInstance](PrefabUtility.UnpackPrefabInstance.md), this function can’t be made undoable. You will have to handle undo yourself.  
  
See [UnpackPrefabInstance](PrefabUtility.UnpackPrefabInstance.md) for a full description of the unpacking behaviour.
