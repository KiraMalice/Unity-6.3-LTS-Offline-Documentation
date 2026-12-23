---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.CompareTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.CompareTo.html"
source_sha256: ba386b260efaaf55093cc3b559c517534cd36e89331a470015bc072eb8a46e1a
---

# [GlobalObjectId](GlobalObjectId.md).CompareTo

## Declaration

```csharp
public int CompareTo(GlobalObjectId other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other GlobalObjectId to compare with this instance. |

### Returns

**int**
Returns an integer that represents the relative sort order positions of the current instance and the other `GlobalObjectId`. Returns a negative integer if this instance precedes `other`. Returns a positive integer if this instance follows `other`. Returns zero if this instance and `other` have the same position in the sort order.

### Description

Compares this unique object identifier with another to determine their relative positions in the sort order.

The sort order for comparison is [GlobalObjectId.assetGUID](GlobalObjectId-assetGUID.md), [GlobalObjectId.targetObjectId](GlobalObjectId-targetObjectId.md), [GlobalObjectId.targetPrefabId](GlobalObjectId-targetPrefabId.md), then [GlobalObjectId.identifierType](GlobalObjectId-identifierType.md).  
  
**Note**: To check if two instances of `GlobalObjectId` are equivalent, use [GlobalObjectId.Equals](GlobalObjectId.Equals.md) instead.
