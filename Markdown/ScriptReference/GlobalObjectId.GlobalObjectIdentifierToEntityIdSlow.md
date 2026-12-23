---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifierToEntityIdSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifierToEntityIdSlow.html"
source_sha256: a95eef2b2287b82c0b681d81769a72f0b1b3b317d572550c41be9e73b417166c
---

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifierToEntityIdSlow

## Declaration

```csharp
public static EntityId GlobalObjectIdentifierToEntityIdSlow(GlobalObjectId id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The `GlobalObjectId` to lookup. |

### Returns

**EntityId**
Returns the `EntityId` of the object.  
  
 If the `GlobalObjectId` can't be found, or if the scene isn't loaded, returns `0`.

### Description

Obtains the EntityId of the object from its unique object identifier.

This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
 Additional resources: GlobalObjectId.GlobalObjectIdentifiersToInstanceIDsSlow
