---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifierToObjectSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifierToObjectSlow.html"
source_sha256: 4c9d6aeba0b0a0f09036e69d4d90335b501b741a6519fbe6a8abcabb9ccd8224
---

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifierToObjectSlow

## Declaration

```csharp
public static Object GlobalObjectIdentifierToObjectSlow(GlobalObjectId id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The `GlobalObjectId` to lookup. |

### Returns

**Object**
Returns a reference to the object.  
  
Returns `null` if the `GlobalObjectId` can't be found, or if the object is inside a scene and the scene isn't loaded.

### Description

Obtains a reference to an object from its unique object identifier.

This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: [GlobalObjectId.GlobalObjectIdentifiersToObjectsSlow](GlobalObjectId.GlobalObjectIdentifiersToObjectsSlow.md)
