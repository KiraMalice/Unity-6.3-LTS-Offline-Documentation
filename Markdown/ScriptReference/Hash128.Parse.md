---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Hash128.Parse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Hash128.Parse.html"
source_sha256: eb805e0dda839b48cff5ebb7ce3a0092deb400922283bce46f4909eb7c425619
---

# [Hash128](Hash128.md).Parse

## Declaration

```csharp
public static Hash128 Parse(string hashString);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hashString | A hexadecimal-encoded hash string. |

### Returns

**Hash128**
The 128-bit hash.

### Description

Convert a hex-encoded string into Hash128 value.

This function is the opposite of [ToString](Hash128.ToString.md) - given a 32-character string it creates the 128-bit hash value.  
  
Additional resources: [ToString](Hash128.ToString.md).
