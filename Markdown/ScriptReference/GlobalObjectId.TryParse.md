---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.TryParse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.TryParse.html"
source_sha256: c8f7f40ec6a449d38b652a1f55c43397af25e180d99e390a5db01f5dde014d07
---

# [GlobalObjectId](GlobalObjectId.md).TryParse

## Declaration

```csharp
public static bool TryParse(string stringValue,
out GlobalObjectId id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stringValue | The string representation of a `GlobalObjectId`.   The following is an example of the string representation: `GlobalObjectId_V1-2-74c253e3f16be4776bb2d88e01f77c8a-902906726-0`. For more information on the composition, refer to [GlobalObjectId](GlobalObjectId.md). |
| id | The `GlobalObjectId` struct to populate with the parsed values. |

### Returns

**bool**
Returns `true` if the string representation is successfully parsed. Otherwise, returns `false`

### Description

Tries to parse the string representation of a GlobalObjectId into a GlobalObjectId struct.

This method takes the string representation of a unique object identifier and converts it to a `GlobalObjectId` struct.  
  
Calling this method sets the state of the provided `GlobalObjectId`, but doesn't attempt to resolve it to an object reference. A return value of `true` doesn't guarantee that a call to [GlobalObjectId.GlobalObjectIdentifierToObjectSlow](GlobalObjectId.GlobalObjectIdentifierToObjectSlow.md) or similar method will succeed.  
  
Additional resources: [GlobalObjectId.ToString](GlobalObjectId.ToString.md)
