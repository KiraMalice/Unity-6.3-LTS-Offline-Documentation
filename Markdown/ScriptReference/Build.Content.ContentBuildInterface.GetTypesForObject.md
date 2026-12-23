---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.GetTypesForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.GetTypesForObject.html"
source_sha256: 06f7343bcc64ea8769824dabda7a92a898b80254f8d778c1a71856cd6351d1b2
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).GetTypesForObject

## Declaration

```csharp
public static Type[] GetTypesForObject(Build.Content.ObjectIdentifier objectID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectID | The specific object. |

### Returns

**Type[]**
The array of unique types.

### Description

Returns the System.Type of the [ObjectIdentifier](Build.Content.ObjectIdentifier.md) and the referenced [SerializeReference](SerializeReference.md) class types specified by `objectID`.

Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
