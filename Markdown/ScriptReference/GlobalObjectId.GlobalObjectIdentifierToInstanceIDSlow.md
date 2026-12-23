---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifierToInstanceIDSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifierToInstanceIDSlow.html"
source_sha256: f5e143c58a78c082c7366bd64f2593f904745b01282aaba95b19461736c480d2
---

**Method group is Obsolete**

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifierToInstanceIDSlow

## Declaration

```csharp
Obsolete 


public static int GlobalObjectIdentifierToInstanceIDSlow(GlobalObjectId id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The `GlobalObjectId` to lookup. |

### Returns

**int**
Returns the `InstanceID` of the object.  
  
 If the `GlobalObjectId` can't be found, or if the scene isn't loaded, returns `0`.

### Description

Obtains the instance ID of the object from its unique object identifier.

This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: GlobalObjectId.GlobalObjectIdentifiersToInstanceIDsSlow
