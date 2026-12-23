---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToEntityIdsSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToEntityIdsSlow.html"
source_sha256: 97a44b103bfd4e472c8b5df7e737447494c0e2fc02c2dce93c3b07093f8db3a9
---

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifiersToEntityIdsSlow

## Declaration

```csharp
public static void GlobalObjectIdentifiersToEntityIdsSlow(GlobalObjectId[] identifiers,
out EntityId[] outputEntityIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifiers | Array of GlobalObjectIds to convert to EntityIds. |
| outputEntityIds | Array of `EntityId` objects to write to. |

### Description

Creates an array of instance IDs based on an array of unique object identifiers.

For each item in `identifiers`, this method obtains its `EntityId` and writes it to the corresponding element in `outputEntityIds`. Both arrays must be the same size.  
  
 Any `GlobalObjectIds` in the `identifiers` array that can't be resolved are given a value of `0` in the output `EntityId` array.  
  
 This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
 Additional resources: [GlobalObjectId.GlobalObjectIdentifierToEntityIdSlow](GlobalObjectId.GlobalObjectIdentifierToEntityIdSlow.md)
