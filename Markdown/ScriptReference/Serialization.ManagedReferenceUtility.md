---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Serialization.ManagedReferenceUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Serialization.ManagedReferenceUtility.html"
source_sha256: 3c2381d8bfa8cf448d1a8efa28b3f27be4725d84ab3d61f9424ee4e8c66ff6ef
---

# ManagedReferenceUtility

class in
UnityEngine.Serialization

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Utility functions related to SerializeReference manipulation and access.

Additional resources: [SerializeReference](SerializeReference.md), [SerializedProperty](SerializedProperty.md), [SerializationUtility](SerializationUtility.md).

### Static Properties

| Property | Description |
| --- | --- |
| [RefIdNull](Serialization.ManagedReferenceUtility.RefIdNull.md) | Special value, -2, used as the managed reference Id of any field decorated with SerializeReference that has no object assigned to it. |
| [RefIdUnknown](Serialization.ManagedReferenceUtility.RefIdUnknown.md) | Special value, -1, used when the managed reference Id for an object is unknown, for example if GetManagedReferenceIdForObject is called with invalid arguments. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetManagedReference](Serialization.ManagedReferenceUtility.GetManagedReference.md) | Retrieves an object based on its managed reference Id. |
| [GetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.md) | Retrieves the managed reference Id for an object that is referenced using SerializeReference. |
| [GetManagedReferenceIds](Serialization.ManagedReferenceUtility.GetManagedReferenceIds.md) | Retrieves a list of managed reference Ids assigned to objects that are referenced using SerializeReference on a specified host. |
| [SetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.SetManagedReferenceIdForObject.md) | Assigns a managed reference Id to an object that is referenced using SerializeReference on a specified host. |
