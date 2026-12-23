---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.GetHashCode.html"
source_sha256: 284479ac78ca118de8ebe03b112e8b84d751a07499a3ba959b5549247ec6c1f8
---

# [Object](Object.md).GetHashCode

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
The hash code for the object.

### Description

Returns the hash code for the object.

The hash code is stable for the object and doesn't change if you modify the object's fields, so you can safely use an object as a key in a hash-based collection such as a `Dictionary` or `HashSet`. The hash code is consistent with [Object.Equals](Object.Equals.md): two references that are equal return the same hash code.
