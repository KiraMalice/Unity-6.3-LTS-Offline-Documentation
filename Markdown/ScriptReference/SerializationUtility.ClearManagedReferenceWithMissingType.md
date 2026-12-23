---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializationUtility.ClearManagedReferenceWithMissingType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializationUtility.ClearManagedReferenceWithMissingType.html"
source_sha256: de733c84a2b81bff9f64963ee40fb690974b6dc4aaa22dadbf3833b2e47d2fd0
---

# [SerializationUtility](SerializationUtility.md).ClearManagedReferenceWithMissingType

## Declaration

```csharp
public static bool ClearManagedReferenceWithMissingType(Object obj,
long id);
```

### Description

Drop the serialized data associated with a specific managed reference object that is missing its type.

This method returns false if there is no reference with a missing type matching the specified Id.  
  
Additional resources: [ClearAllManagedReferencesWithMissingTypes](SerializationUtility.ClearAllManagedReferencesWithMissingTypes.md), [GetManagedReferencesWithMissingTypes](SerializationUtility.GetManagedReferencesWithMissingTypes.md), [SerializeReference](SerializeReference.md).
