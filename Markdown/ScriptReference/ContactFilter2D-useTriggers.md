---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-useTriggers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-useTriggers.html"
source_sha256: 57d8ef2271f9455fd37f89cce433ce1555f698ff6d658e87806b678218e14749
---

# [ContactFilter2D](ContactFilter2D.md).useTriggers

## Declaration

```csharp
public bool useTriggers;
```

### Description

Sets to filter contact results based on trigger collider involvement.

Set to false to ignore any contacts involving trigger colliders. Set to true, to filter any contacts involving triggers and return such contacts.  
  
**Note:** Contacts filtered by involved trigger colliders, are not filtered by the normal angles of the collisions, so [useNormalAngle](ContactFilter2D-useNormalAngle.md), [minNormalAngle](ContactFilter2D-minNormalAngle.md) and [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) are ignored. Other active contacts will continue to be filtered by the normal angles of the collisions.
