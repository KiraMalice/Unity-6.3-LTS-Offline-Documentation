---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-entityIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-entityIds.html"
source_sha256: bbceaf79206fc1ccce16ffd0fb69d1729cdb20c645e92cf365adda5d5b159ef8
---

# [Selection](Selection.md).entityIds

## Declaration

```csharp
public static EntityId[] entityIds;
```

### Description

The actual unfiltered selection from the Scene returned as entityIds instead of [objects](Selection-objects.md).

All objects will be returned, including assets in projects. You can also assign objects to the selection.  
  
The entityId of an object is always guaranteed to be unique.  
  
Additional resources: [Selection.objects](Selection-objects.md), [Object.GetEntityId](Object.GetEntityId.md).
