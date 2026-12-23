---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-instanceIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-instanceIDs.html"
source_sha256: ac5a44df5f687ee5b1f731d44e46dbb161dd7d57ca03997f820271baa17a6801
---

**Method group is Obsolete**

# [Selection](Selection.md).instanceIDs

## Declaration

```csharp
Obsolete 

public static int[] instanceIDs;
```

### Description

The actual unfiltered selection from the Scene returned as instance ids instead of [objects](Selection-objects.md).

All objects will be returned, including assets in projects. You can also assign objects to the selection.  
  
The instance ID of an object is always guaranteed to be unique.  
  
Additional resources: [Selection.objects](Selection-objects.md), [Object.GetInstanceID](Object.GetInstanceID.md).
