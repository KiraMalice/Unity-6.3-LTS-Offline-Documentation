---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.GetTypeForObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.GetTypeForObjects.html"
source_sha256: e3746de65dbcd937fc245a7b5fc8099792263c02102de254a751509061b871d1
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).GetTypeForObjects

## Declaration

```csharp
public static Type[] GetTypeForObjects(ObjectIdentifier[] objectIDs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectIDs | The specific objects. |

### Returns

**Type[]**
The array of unique types.

### Description

Returns the System.Type of the [ObjectIdentifier](Build.Content.ObjectIdentifier.md)s and the referenced [SerializeReference](SerializeReference.md) class types specified by `objectIDs`.

The results do not directly correspond to the input ObjectIdentifiers by index as a single [ObjectIdentifier](Build.Content.ObjectIdentifier.md) can return multiple types.
Use [ContentBuildInterface.GetTypesForObject](Build.Content.ContentBuildInterface.GetTypesForObject.md) or [ContentBuildInterface.GetTypeForObject](Build.Content.ContentBuildInterface.GetTypeForObject.md) if you want that information.
Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
