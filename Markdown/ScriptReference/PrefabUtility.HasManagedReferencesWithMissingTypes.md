---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.HasManagedReferencesWithMissingTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.HasManagedReferencesWithMissingTypes.html"
source_sha256: a109508fe37acf78e69316f03b81b066fb30cfbba3647e6bbdcf7c93fb742861
---

# [PrefabUtility](PrefabUtility.md).HasManagedReferencesWithMissingTypes

## Declaration

```csharp
public static bool HasManagedReferencesWithMissingTypes(Object assetComponentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | An object which is part of a Prefab asset. |

### Returns

**bool**
Returns true if there are missing SerializeReference types directly within a Prefab asset excluding nested Prefab.

### Description

Determines whether the object Prefab asset contains any MonoBehaviours with missing SerializeReference types.

This method returns true if the prefab asset contains missing SerializeReference types. Applying property modifications
to a prefab asset removes missing type information from the prefab asset. However, editing a prefab asset in prefab editing mode
preserves missing type information. If you are on an instance, you can use [PrefabUtility.GetCorrespondingObjectFromSource](PrefabUtility.GetCorrespondingObjectFromSource.md)
to validate if the prefab asset has missing types.
Additional resources: [SerializationUtility.HasManagedReferencesWithMissingTypes](SerializationUtility.HasManagedReferencesWithMissingTypes.md), [SerializeReference](SerializeReference.md)
