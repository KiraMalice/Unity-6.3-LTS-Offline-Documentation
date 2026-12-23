---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.html"
source_sha256: 9edf863b6f883b72c8698b1f995934056e06c2cd2bc2b041cd9961c8953bed82
---

# [ManagedReferenceUtility](Serialization.ManagedReferenceUtility.md).GetManagedReferenceIdForObject

## Declaration

```csharp
public static long GetManagedReferenceIdForObject(Object obj,
object scriptObj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hostObj | The host object that supports [SerializeReference](SerializeReference.md). For example, [MonoBehaviour](MonoBehaviour.md) or [ScriptableObject](ScriptableObject.md). |
| refObj | The C# object, to which the reference Id is associated. |

### Returns

**long**
Returns the managed reference Id. Returns [ManagedReferenceUtility.RefIdUnknown](Serialization.ManagedReferenceUtility.RefIdUnknown.md) if the managed reference Id has not been assigned yet.

### Description

Retrieves the managed reference Id for an object that is referenced using [SerializeReference](SerializeReference.md).

Unity assigns an Id for an object when the Unity Object referencing the object has been serialized, or when [SetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.SetManagedReferenceIdForObject.md) is called.  
  
 Additional resources: [SetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.SetManagedReferenceIdForObject.md), [GetManagedReference](Serialization.ManagedReferenceUtility.GetManagedReference.md), [SerializeReference](SerializeReference.md).
