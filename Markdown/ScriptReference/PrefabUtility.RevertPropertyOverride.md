---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.RevertPropertyOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.RevertPropertyOverride.html"
source_sha256: 75326ffc1f5310ed0a3088d5500a856fc2265049409da47e51a8b983f522a982
---

# [PrefabUtility](PrefabUtility.md).RevertPropertyOverride

## Declaration

```csharp
public static void RevertPropertyOverride(SerializedProperty instanceProperty,
InteractionMode action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The interaction mode for this action. |
| instanceProperty | The SerializedProperty representing the property to revert. |

### Description

Reverts a single property override on a Prefab instance.

After the apply action, the property on the Prefab instance is no longer marked as an override and now reflects the value of the Prefab Asset.  
  
Note that you can revert [default override](PrefabUtility.IsDefaultOverride.md) properties with this method, unlike with other apply methods, which will not apply default override properties.
