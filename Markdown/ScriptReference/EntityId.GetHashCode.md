---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.GetHashCode.html"
source_sha256: cd6c1a70746c1fcabf248a41ae81b60fadff9930edc1b885d1b45a67d7bfaae1
---

# [EntityId](EntityId.md).GetHashCode

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
A 32-bit signed integer hash code.

### Description

Returns a hash code for this EntityId.

The hash code is computed from the internal representation of the `EntityId` and does not reflect creation order or any other meaningful property. Do not use the hash code to infer ordering or relationships between `EntityId` values, and do not use it as a substitute for the `EntityId` itself.
