---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GetGlobalObjectIdSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GetGlobalObjectIdSlow.html"
source_sha256: 6dc3e3b3e2b059624ce8d1ea073cb7076f32329ad5eedde8ab75f9e4d6790fde
---

# [GlobalObjectId](GlobalObjectId.md).GetGlobalObjectIdSlow

## Declaration

```csharp
public static GlobalObjectId GetGlobalObjectIdSlow(Object targetObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetObject | The object to obtain the unique identifier for. |

### Returns

**GlobalObjectId**
The `GlobalObjectId` for the object. If the conversion is unsuccessful, then the `GlobalObjectId` is set to the default null ID. The null ID has the string representation `GlobalObjectId_V1-0-00000000000000000000000000000000-0-0`

### Description

Obtains the unique object identifiers based on an object reference.

This method is slow. Use it sparingly. To get unique identifiers for multiple objects, it's recommended to use [GlobalObjectId.GetGlobalObjectIdsSlow](GlobalObjectId.GetGlobalObjectIdsSlow.md) instead of making multiple calls to this method.
If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: [GlobalObjectId.GetGlobalObjectIdsSlow](GlobalObjectId.GetGlobalObjectIdsSlow.md), [Object.GetInstanceID](Object.GetInstanceID.md)

---

## Declaration

```csharp
Obsolete 


public static GlobalObjectId GetGlobalObjectIdSlow(int instanceId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the object to obtain the unique identifier for. |

### Returns

**GlobalObjectId**
The `GlobalObjectId` for the object. If the conversion is unsuccessful, then the `GlobalObjectId` is set to the default null ID. The null ID has the string representation `GlobalObjectId_V1-0-00000000000000000000000000000000-0-0`

### Description

Obtains the unique object identifiers based on an instance ID.

This method is slow. Use it sparingly. To get unique identifiers for multiple objects, it's recommended to use [GlobalObjectId.GetGlobalObjectIdsSlow](GlobalObjectId.GetGlobalObjectIdsSlow.md) instead of making multiple calls to this method.
If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: [GlobalObjectId.GetGlobalObjectIdsSlow](GlobalObjectId.GetGlobalObjectIdsSlow.md), [Object.GetInstanceID](Object.GetInstanceID.md)
