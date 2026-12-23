---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.CopySerializedManagedFieldsOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.CopySerializedManagedFieldsOnly.html"
source_sha256: ca64a4d39b682369e342bd2468e80da560bab0bff41448fd9e899e764298760b
---

# [EditorUtility](EditorUtility.md).CopySerializedManagedFieldsOnly

## Declaration

```csharp
public static void CopySerializedManagedFieldsOnly(object source,
object dest);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The object to copy data from. |
| dest | The object to copy data to. |

### Description

Copies the serializable fields from one managed object to another.

This is similar to CopySerialized, but you can use it with any two managed objects, rather than two instances of the same Object subclass.  
  
`CopySerializedManagedFieldsOnly` copies all fields supported by the Unity serializer. If the destination object is not of the same class as the source object, then the function matches fields by name, or by using the FormerlySerializedAs attribute. The function does not modify any fields on the destination object which are not serializable, or which do not have corresponding fields in the source object.  
  
If the source object implements the [ISerializationCallbackReceiver](ISerializationCallbackReceiver.md) interface, then its OnBeforeSerialize method is called before any data is read. Similarly, if the destination object implements the [ISerializationCallbackReceiver](ISerializationCallbackReceiver.md), then its OnAfterDeserialize method is called after data has been copied into its fields.  
  
`CopySerializedManagedFieldsOnly` only copies fields defined in managed code. This means that if you attempt to copy engine objects such as [Transform](Transform.md) or [Light](Light.md), `CopySerializedManagedFieldsOnly` does not copy any data, since all of their serializable fields are defined in native code.
