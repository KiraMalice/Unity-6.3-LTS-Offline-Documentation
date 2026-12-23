---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.Equals.html"
source_sha256: 34c29cbe103fa1c81e08e7478a3224d471c40631ba47d1f1d4139d477b4c62c0
---

# [GlobalObjectId](GlobalObjectId.md).Equals

## Declaration

```csharp
public bool Equals(GlobalObjectId other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other GlobalObjectId to compare with this instance. |

### Returns

**bool**
Returns `true` if the two instances of GlobalObjectId are value equivalent. Otherwise, returns `false`.

### Description

Checks if this unique object identifier and another are equal.

This method performs a value equality check. It returns true if the values of every property on this `GlobalObjectId` match the values of the equivalent properties on the `GlobalObjectId` supplied as a parameter. Any two instances of `GlobalObjectId` that are value equivalent must by definition identify the same object.  
  
 Additional resources: [GlobalObjectId.CompareTo](GlobalObjectId.CompareTo.md)
