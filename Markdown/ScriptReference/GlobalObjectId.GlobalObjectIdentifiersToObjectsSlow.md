---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToObjectsSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GlobalObjectIdentifiersToObjectsSlow.html"
source_sha256: d4823b60d5a9841d8bd11c6c0e87fc63acc161e298cf29816a15fc395858901d
---

# [GlobalObjectId](GlobalObjectId.md).GlobalObjectIdentifiersToObjectsSlow

## Declaration

```csharp
public static void GlobalObjectIdentifiersToObjectsSlow(GlobalObjectId[] identifiers,
out Object[] outputObjects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifiers | Array of GlobalObjectIds to convert to object references. |
| outputObjects | Array of `Objects` to write object references to. |

### Description

Creates an array of object references based on an array of unique object identifiers.

For each item in `identifiers`, this method obtains a reference to the underlying object and writes it to the corresponding element in `outputObjects`. Both arrays must be the same size.  
  
Any `GlobalObjectIds` in the `identifiers` array that can't be resolved are given a value of `null` in the output `outputObjects` array.  
  
This method is slow. Use it sparingly. If you use this method in a large project within other performance-sensitive contexts such as [ISerializationCallbackReceiver.OnBeforeSerialize](ISerializationCallbackReceiver.OnBeforeSerialize.md) or [ISerializationCallbackReceiver.OnAfterDeserialize](ISerializationCallbackReceiver.OnAfterDeserialize.md), it's strongly recommended to profile the performance impact.  
  
Additional resources: [GlobalObjectId.GlobalObjectIdentifierToObjectSlow](GlobalObjectId.GlobalObjectIdentifierToObjectSlow.md)
