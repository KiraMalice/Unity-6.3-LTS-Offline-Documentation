---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ManagedReferenceMissingType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ManagedReferenceMissingType.html"
source_sha256: 235d597a3aecc81ffa466d726b4fbea86045ae710401f38314b0704f1be7efd9
---

# ManagedReferenceMissingType

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Represents a managed reference object that has a missing type.

ManagedReferenceMissingType describes a managed reference object that could not be deserialized because it is missing its type.  
  
It includes the details of the type (expressed by its assembly, class and namespace) that is expected in order to reinstantiate the object.  
  
A type can be missing if the class was renamed, moved to another assembly, or moved inside a different namespace.
A missing type may be a sign that an entire assembly or source script is missing from the project.  
  
If the original types are not available, this info can aid in migrating data to new types, or making a decision to clear the associated data.  
  
Additional resources: [SerializationUtility.HasManagedReferencesWithMissingTypes](SerializationUtility.HasManagedReferencesWithMissingTypes.md), [SerializationUtility.GetManagedReferencesWithMissingTypes](SerializationUtility.GetManagedReferencesWithMissingTypes.md), [SerializationUtility.ClearManagedReferenceWithMissingType](SerializationUtility.ClearManagedReferenceWithMissingType.md), [SerializeReference](SerializeReference.md)

### Properties

| Property | Description |
| --- | --- |
| [assemblyName](ManagedReferenceMissingType-assemblyName.md) | Name of the Assembly where Unity expects to find the class. (Read Only) |
| [className](ManagedReferenceMissingType-className.md) | Name of the class that is needed to instantiate the Managed Reference. (Read Only) |
| [namespaceName](ManagedReferenceMissingType-namespaceName.md) | Namespace where Unity expects to find the class. Namespaces are optional so this might contain an empty string. (Read Only) |
| [referenceId](ManagedReferenceMissingType-referenceId.md) | The Managed Reference ID. (Read Only) |
| [serializedData](ManagedReferenceMissingType-serializedData.md) | String summarizing the content of the serialized data of the missing object. (Read Only) |
