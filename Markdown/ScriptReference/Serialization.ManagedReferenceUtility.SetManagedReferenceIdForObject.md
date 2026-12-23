---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Serialization.ManagedReferenceUtility.SetManagedReferenceIdForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Serialization.ManagedReferenceUtility.SetManagedReferenceIdForObject.html"
source_sha256: aae976b37b3770c4f7c4309897b2bd79710da2c2351d64d58dfe07ef26c89c3d
---

# [ManagedReferenceUtility](Serialization.ManagedReferenceUtility.md).SetManagedReferenceIdForObject

## Declaration

```csharp
public static bool SetManagedReferenceIdForObject(Object obj,
object scriptObj,
long refId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hostObj | The "host" object that supports [SerializeReference](SerializeReference.md). For example, [MonoBehaviour](MonoBehaviour.md) or [ScriptableObject](ScriptableObject.md). |
| refObj | The C# object, to which the reference Id will be assigned. |
| refId | A positive number between 0 and Int64.MaxValue. This managed reference Id cannot be used by another object on the same host object. You can reuse the same managed reference Id on separate hosts. |

### Returns

**bool**
Returns true if the Id was successfully set false otherwise.

### Description

Assigns a managed reference Id to an object that is referenced using [SerializeReference](SerializeReference.md) on a specified host.

In normal usage, it is not necessary to use this method. By default, the Unity Editor automatically generates a unique id for the object when it is first serialized.  
  
 If you use this method, it should be called after the referenced object is created and before the next serialization of the host object that references it. If the object is not referenced when the host object is serialized, Unity prunes the object and discards its assigned Id. An object is "referenced" if it is directly assigned to at least one field of the host object, or is referenced indirectly via fields on other referenced objects.  
  
 After being assigned, the managed reference id persists as a permanent local identifier for the object provided the object is referenced by the host. This identifier is retained even when the host object is unloaded and reloaded.  
  
 Additional resources: [GetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.md), [GetManagedReference](Serialization.ManagedReferenceUtility.GetManagedReference.md), [SerializeReference](SerializeReference.md), [SerializedProperty.managedReferenceId](SerializedProperty-managedReferenceId.md).
