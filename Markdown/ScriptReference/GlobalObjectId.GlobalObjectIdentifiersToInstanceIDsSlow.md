---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToInstanceIDsSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToInstanceIDsSlow.html"
source_sha256: 015dec0414d23783934052fb11a708b3c4f447828101de5f66f666673c3d5b72
---

**Method group is Obsolete**

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifiersToInstanceIDsSlow

## Declaration

```csharp
Obsolete 


public static void GlobalObjectIdentifiersToInstanceIDsSlow(GlobalObjectId[] identifiers,
out int[] outputInstanceIDs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifiers | Array of GlobalObjectIds to convert to instance IDs. |
| outputInstanceIDs | Array of `InstanceID` objects to write to. |

### Description

Creates an array of instance IDs based on an array of unique object identifiers.

For each item in `identifiers`, this method obtains its `InstanceID` and writes it to the corresponding element in `outputInstanceIDs`. Both arrays must be the same size.  
  
Any `GlobalObjectIds` in the `identifiers` array that can't be resolved are given a value of `0` in the output `InstanceID` array.  
  
This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: GlobalObjectId.GlobalObjectIdentifierToInstanceIDSlow
